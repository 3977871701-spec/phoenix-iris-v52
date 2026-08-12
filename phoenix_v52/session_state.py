from __future__ import annotations

from pathlib import Path

from phoenix_v52.automation import ActionLedger, BudgetGuard, BudgetLimits
from phoenix_v52.memory_ops import phoenix_v52_home


class PhoenixV52MCPSession:
    """MCP 进程内会话：预算 + 审计（跨工具调用保持状态）。"""

    def __init__(self):
        self.guard = BudgetGuard()
        self.ledger = ActionLedger(path=phoenix_v52_home() / "memory" / "action_ledger.jsonl")
        self.default_cwd = str(phoenix_v52_home() / "workspace")

    def reset_budget(
        self,
        max_actions: int = 40,
        max_tokens_est: int = 100_000,
        max_vision_calls: int = 5,
        max_retries_same_step: int = 3,
    ) -> None:
        self.guard.limits = BudgetLimits(
            max_actions=max_actions,
            max_tokens_est=max_tokens_est,
            max_vision_calls=max_vision_calls,
            max_retries_same_step=max_retries_same_step,
        )
        self.guard.reset_usage()

    def abs_path(self, path: str) -> str:
        p = Path(path)
        if p.is_absolute():
            return str(p.resolve())
        return str((Path(self.default_cwd) / path).resolve())
