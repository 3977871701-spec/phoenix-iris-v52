from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Any, Callable, Optional

from phoenix_v52.automation.action_ledger import ActionLedger
from phoenix_v52.automation.budget_guard import BudgetGuard
from phoenix_v52.automation.risk_policy import classify_action, requires_confirmation


@dataclass
class StepOutcome:
    """对齐 GenericAgent agent_loop.StepOutcome 语义。"""

    data: Any
    next_prompt: Optional[str] = None
    should_exit: bool = False


@dataclass
class AutoExecLoopConfig:
    max_turns: int = 40


def run_auto_exec_turn(
    *,
    tool_name: str,
    tool_args: dict[str, Any],
    guard: BudgetGuard,
    ledger: ActionLedger,
    execute: Callable[[str, dict[str, Any]], StepOutcome],
    user_confirmed_high_risk: bool = False,
) -> StepOutcome:
    """
    单步执行封装：预算 → 风险 → 审计 → 调用真实工具实现。

    Hermes 侧仍是大循环；此处是 Phoenix AutoExec 的「确定性外壳」。
    后续可把 execute 接到 browser_ops / terminal_ops 或 MCP handler。
    """
    ok, reason = guard.check()
    if not ok:
        return StepOutcome({"error": reason}, next_prompt=None, should_exit=True)

    level = classify_action(tool_name)
    if requires_confirmation(level) and not user_confirmed_high_risk:
        return StepOutcome(
            {
                "error": "high_risk_requires_confirmation",
                "action_type": tool_name,
                "risk_level": int(level),
            },
            next_prompt=None,
            should_exit=True,
        )

    guard.record_action(tokens_est=0, vision="vision" in tool_name.lower())
    t0 = time.time()
    try:
        out = execute(tool_name, tool_args)
    except Exception as e:
        ledger.append(
            action_type=tool_name,
            target=str(tool_args)[:500],
            result_summary=f"exception: {e!s}",
            risk_level=int(level),
            duration_ms=int((time.time() - t0) * 1000),
        )
        raise
    dur = int((time.time() - t0) * 1000)
    ledger.append(
        action_type=tool_name,
        target=str(tool_args)[:500],
        result_summary=str(out.data)[:2000] if out.data is not None else "",
        risk_level=int(level),
        duration_ms=dur,
    )
    return out
