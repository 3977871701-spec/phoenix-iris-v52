from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class BudgetLimits:
    max_actions: int = 40
    max_tokens_est: int = 100_000
    max_vision_calls: int = 5
    max_retries_same_step: int = 3


@dataclass
class BudgetUsage:
    actions: int = 0
    tokens_est: int = 0
    vision_calls: int = 0
    retries_same_step: int = 0


@dataclass
class BudgetGuard:
    """Token / 步数 / 视觉 / 重试 预算守卫（V5.2 核心约束）。"""

    limits: BudgetLimits = field(default_factory=BudgetLimits)
    usage: BudgetUsage = field(default_factory=BudgetUsage)

    def reset_usage(self) -> None:
        self.usage = BudgetUsage()

    def record_action(self, *, tokens_est: int = 0, vision: bool = False) -> None:
        self.usage.actions += 1
        self.usage.tokens_est += max(0, tokens_est)
        if vision:
            self.usage.vision_calls += 1

    def record_retry(self) -> None:
        self.usage.retries_same_step += 1

    def reset_step_retries(self) -> None:
        self.usage.retries_same_step = 0

    def check(self) -> tuple[bool, str]:
        """
        在当前已用量下是否还能继续执行（在记入下一步之前调用）。
        达到 max 即不可再执行：例如 max_actions=40 且已执行 40 步则返回 False。
        """
        u, L = self.usage, self.limits
        if u.actions >= L.max_actions:
            return False, f"动作步数已达上限 ({L.max_actions})"
        if u.tokens_est >= L.max_tokens_est:
            return False, f"估算 Token 已达上限 ({L.max_tokens_est})"
        if u.vision_calls >= L.max_vision_calls:
            return False, f"视觉调用已达上限 ({L.max_vision_calls})"
        if u.retries_same_step >= L.max_retries_same_step:
            return False, f"同一步重试已达上限 ({L.max_retries_same_step})"
        return True, "ok"

    def snapshot(self) -> dict:
        ok, reason = self.check()
        return {
            "ok": ok,
            "reason": reason,
            "limits": self.limits.__dict__,
            "usage": self.usage.__dict__,
        }
