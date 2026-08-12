import platform
from pathlib import Path

import pytest

from phoenix_v52.desktop_ops import desktop_screenshot


@pytest.fixture
def isolated_home(tmp_path: Path, monkeypatch):
    def _home(cls):
        return tmp_path

    monkeypatch.setattr(Path, "home", classmethod(_home))
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("USERPROFILE", str(tmp_path))
    return tmp_path


def test_linux_without_mss_gives_clear_error(monkeypatch, isolated_home):
    monkeypatch.setattr(platform, "system", lambda: "Linux")
    r = desktop_screenshot("t.png")
    assert r["status"] == "error"
    msg_l = r["msg"].lower()
    assert "mss" in msg_l or "desktop" in msg_l or "display" in msg_l


@pytest.mark.skipif(platform.system() != "Darwin", reason="macOS only")
def test_macos_screenshot_structural(isolated_home):
    r = desktop_screenshot("_pytest_cap.png")
    assert "status" in r
    assert r["status"] in ("success", "error")
