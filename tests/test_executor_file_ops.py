import json
from pathlib import Path

from phoenix_v52.executor.file_ops import expand_file_refs, file_patch, file_read, file_write


def test_file_roundtrip(tmp_path: Path):
    f = tmp_path / "a.txt"
    f.write_text("line1\nline2\nline3\n", encoding="utf-8")
    body = file_read(str(f), show_linenos=True)
    assert "line2" in body
    r = file_patch(str(f), "line2", "LINE2")
    assert r["status"] == "success"
    assert "LINE2" in f.read_text()


def test_expand_file_refs(tmp_path: Path):
    a = tmp_path / "x.txt"
    a.write_text("A\nB\nC\n", encoding="utf-8")
    s = expand_file_refs("{{file:x.txt:1:2}}", base_dir=str(tmp_path))
    assert "A\nB" in s


def test_file_write_json(tmp_path: Path):
    p = tmp_path / "j.json"
    r = file_write(str(p), json.dumps({"a": 1}), mode="overwrite")
    assert r["status"] == "success"
    assert json.loads(p.read_text()) == {"a": 1}
