"""merge_hermes_mcp_config: 合并 MCP 且不删其它键。"""
from __future__ import annotations

import importlib.util
import tempfile
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parent.parent
_MERGE_SCRIPT = REPO / "scripts" / "merge_hermes_mcp_config.py"


def _load_merge():
    spec = importlib.util.spec_from_file_location("merge_hermes_mcp_config", _MERGE_SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


m = _load_merge()


def test_merge_preserves_other_mcp_and_adds_phoenix_v52():
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "config.yaml"
        before = {
            "mcp_servers": {
                "other": {"command": "/bin/other", "args": []},
            },
            "plugins": {"x": 1},
        }
        p.write_text(yaml.safe_dump(before), encoding="utf-8")
        assert m.merge(p, "/abs/phoenix-v52-mcp", dry_run=False) == 0
        after = yaml.safe_load(p.read_text(encoding="utf-8"))
        assert after["plugins"] == {"x": 1}
        assert after["mcp_servers"]["other"]["command"] == "/bin/other"
        assert after["mcp_servers"]["phoenix_v52"]["command"] == "/abs/phoenix-v52-mcp"
        assert after["mcp_servers"]["phoenix_v52"]["args"] == []


def test_merge_updates_existing_phoenix_v52():
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "config.yaml"
        p.write_text(
            yaml.safe_dump(
                {"mcp_servers": {"phoenix_v52": {"command": "/old", "args": ["a"]}}}
            ),
            encoding="utf-8",
        )
        assert m.merge(p, "/new/mcp", dry_run=False) == 0
        after = yaml.safe_load(p.read_text(encoding="utf-8"))
        assert after["mcp_servers"]["phoenix_v52"]["command"] == "/new/mcp"
        assert after["mcp_servers"]["phoenix_v52"]["args"] == []
