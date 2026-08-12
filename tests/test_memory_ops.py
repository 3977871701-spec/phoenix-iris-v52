import json
from pathlib import Path

import pytest

from phoenix_v52 import memory_ops


@pytest.fixture
def fake_home(tmp_path: Path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("USERPROFILE", str(tmp_path))

    def _home(cls):
        return tmp_path

    monkeypatch.setattr(Path, "home", classmethod(_home))
    return tmp_path


def test_checkpoint_roundtrip(fake_home):
    r = memory_ops.update_working_checkpoint("goal A", "sop1")
    assert r["status"] == "success"
    r2 = memory_ops.read_working_checkpoint()
    assert r2["status"] == "success"
    assert r2["data"]["key_info"] == "goal A"


def test_long_term_queue(fake_home, monkeypatch):
    memory_ops.start_long_term_update("note1")
    q = fake_home / ".hermes" / "phoenix_v52" / "memory" / "long_term_queue.jsonl"
    assert q.is_file()
    lines = q.read_text(encoding="utf-8").strip().splitlines()
    assert len(lines) == 1
    assert json.loads(lines[0])["note"] == "note1"
