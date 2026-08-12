from phoenix_v52.executor.terminal_ops import code_run_sync


def test_code_run_python_print():
    r = code_run_sync('print("phoenix_v52_ok")', code_type="python", timeout=15)
    assert r["status"] == "success"
    assert "phoenix_v52_ok" in r.get("stdout", "")


def test_code_run_powershell_on_windows_or_skip():
    import os
    if os.name != "nt":
        return
    r = code_run_sync('Write-Output "win_ok"', code_type="powershell", timeout=15)
    assert r["status"] == "success"
    assert "win_ok" in r.get("stdout", "")
