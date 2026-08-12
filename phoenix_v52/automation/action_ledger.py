from __future__ import annotations

import json
import re
import time
import uuid
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Iterator, Optional

_SENSITIVE = re.compile(
    r"(api[_-]?key|password|secret|token|cookie|authorization)\s*[:=]\s*[^\s,}]+",
    re.I,
)


def redact_text(s: str, max_len: int = 2000) -> str:
    if not s:
        return ""
    t = _SENSITIVE.sub(r"\1=<redacted>", s)
    if len(t) > max_len:
        t = t[: max_len - 3] + "..."
    return t


@dataclass
class LedgerEntry:
    action_id: str
    ts: float
    action_type: str
    target: str
    result_summary: str
    risk_level: int
    duration_ms: Optional[int] = None
    tokens_est: Optional[int] = None
    screenshot_hash: Optional[str] = None
    extra: dict[str, Any] = field(default_factory=dict)


class ActionLedger:
    """动作审计（脱敏）；可选落盘 JSONL。"""

    def __init__(self, path: Optional[Path] = None):
        self.path = path
        self._entries: list[LedgerEntry] = []

    def append(
        self,
        *,
        action_type: str,
        target: str,
        result_summary: str,
        risk_level: int,
        duration_ms: Optional[int] = None,
        tokens_est: Optional[int] = None,
        screenshot_hash: Optional[str] = None,
        extra: Optional[dict[str, Any]] = None,
    ) -> LedgerEntry:
        entry = LedgerEntry(
            action_id=str(uuid.uuid4())[:12],
            ts=time.time(),
            action_type=action_type,
            target=redact_text(target),
            result_summary=redact_text(result_summary, max_len=4000),
            risk_level=risk_level,
            duration_ms=duration_ms,
            tokens_est=tokens_est,
            screenshot_hash=screenshot_hash,
            extra=extra or {},
        )
        self._entries.append(entry)
        if self.path:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with self.path.open("a", encoding="utf-8") as f:
                f.write(json.dumps(asdict(entry), ensure_ascii=False) + "\n")
        return entry

    def __iter__(self) -> Iterator[LedgerEntry]:
        return iter(self._entries)

    def last_n(self, n: int) -> list[dict[str, Any]]:
        return [asdict(e) for e in self._entries[-n:]]
