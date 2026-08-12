from __future__ import annotations

import json
import time
from pathlib import Path

from phoenix_v52.memory_ops import phoenix_v52_home


def crystallize_skill(
    name: str,
    trigger: str,
    steps: list[str],
    verification: str = "",
    risk_notes: str = "",
) -> dict:
    """将成功路径记入本地技能流水（GenericAgent 技能沉淀的轻量版）。"""
    home = phoenix_v52_home()
    path = home / "memory" / "skills_journal.jsonl"
    rec = {
        "ts": time.time(),
        "name": name,
        "trigger": trigger,
        "steps": steps,
        "verification": verification,
        "risk_notes": risk_notes,
    }
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return {"status": "success", "path": str(path)}
