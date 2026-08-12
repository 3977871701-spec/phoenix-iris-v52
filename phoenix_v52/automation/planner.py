from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class AutoExecPlan:
    """短规划结构（供 RouteBrain / 模型填充；执行器只消费字典）。"""

    goal: str
    key_steps: list[str] = field(default_factory=list)
    risks: list[str] = field(default_factory=list)
    done_criteria: list[str] = field(default_factory=list)
    budget_hint: dict[str, Any] = field(default_factory=dict)


def plan_from_dict(data: dict[str, Any]) -> AutoExecPlan:
    return AutoExecPlan(
        goal=str(data.get("goal", "")),
        key_steps=list(data.get("key_steps") or []),
        risks=list(data.get("risks") or []),
        done_criteria=list(data.get("done_criteria") or []),
        budget_hint=dict(data.get("budget_hint") or {}),
    )


def plan_to_state_summary(plan: AutoExecPlan, **extra: Any) -> dict[str, Any]:
    """AutoExecStateSummary 雏形 — 只保留摘要，不把完整 HTML/截图塞进上下文。"""
    return {
        "goal": plan.goal,
        "completed_steps": [],
        "next_step": plan.key_steps[0] if plan.key_steps else None,
        "errors": [],
        "budget_used": {},
        **extra,
    }
