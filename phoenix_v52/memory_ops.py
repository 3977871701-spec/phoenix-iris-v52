from __future__ import annotations

import json
import time
from pathlib import Path


def phoenix_v52_home() -> Path:
    p = Path.home() / ".hermes" / "phoenix_v52"
    p.mkdir(parents=True, exist_ok=True)
    (p / "memory").mkdir(exist_ok=True)
    (p / "workspace").mkdir(exist_ok=True)
    return p


def update_working_checkpoint(key_info: str, related_sop: str = "") -> dict:
    home = phoenix_v52_home()
    path = home / "memory" / "working_checkpoint.json"
    data = {
        "ts": time.time(),
        "key_info": key_info,
        "related_sop": related_sop,
    }
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return {"status": "success", "path": str(path)}


def read_working_checkpoint() -> dict:
    path = phoenix_v52_home() / "memory" / "working_checkpoint.json"
    if not path.is_file():
        return {"status": "empty"}
    return {"status": "success", "data": json.loads(path.read_text(encoding="utf-8"))}


def start_long_term_update(note: str = "") -> dict:
    """长期记忆结算钩子：写入待处理队列，由 Phoenix/Hermes 主流程或人工后续处理。"""
    home = phoenix_v52_home()
    q = home / "memory" / "long_term_queue.jsonl"
    line = json.dumps({"ts": time.time(), "note": note}, ensure_ascii=False)
    with q.open("a", encoding="utf-8") as f:
        f.write(line + "\n")
    return {"status": "success", "queued": str(q)}
