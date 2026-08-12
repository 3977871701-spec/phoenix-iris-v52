from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import threading
import time
from typing import Any

from phoenix_v52.formatting import smart_format

_stop_flags: dict[str, bool] = {}
_current_proc: dict[str, subprocess.Popen | None] = {}


def interrupt_code_run(run_id: str = "default") -> None:
    _stop_flags[run_id] = True
    p = _current_proc.get(run_id)
    if p and p.poll() is None:
        try:
            p.kill()
        except Exception:
            pass


def code_run_sync(
    code: str,
    code_type: str = "python",
    timeout: int = 60,
    cwd: str | None = None,
    code_cwd: str | None = None,
    run_id: str = "default",
) -> dict[str, Any]:
    """同步代码执行（GenericAgent code_run 的非生成器版）。"""
    cwd = cwd or os.getcwd()
    tmp_path = None
    _stop_flags[run_id] = False

    if code_type in ("python", "py"):
        tmp = tempfile.NamedTemporaryFile(suffix=".ai.py", delete=False, mode="w", encoding="utf-8", dir=code_cwd)
        tmp.write(code)
        tmp_path = tmp.name
        tmp.close()
        cmd = [sys.executable, "-X", "utf8", "-u", tmp_path]
    elif code_type in ("powershell", "bash", "sh", "shell", "ps1", "pwsh"):
        if os.name == "nt":
            cmd = ["powershell", "-NoProfile", "-NonInteractive", "-Command", code]
        else:
            cmd = ["bash", "-c", code]
    else:
        return {"status": "error", "msg": f"不支持的类型: {code_type}"}

    full_stdout: list[str] = []
    startupinfo = None
    if os.name == "nt":
        startupinfo = subprocess.STARTUPINFO()
        startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
        startupinfo.wShowWindow = 0

    try:
        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            bufsize=0,
            cwd=cwd,
            startupinfo=startupinfo,
        )
        _current_proc[run_id] = process

        def reader():
            assert process.stdout
            for line_bytes in iter(process.stdout.readline, b""):
                try:
                    line = line_bytes.decode("utf-8")
                except UnicodeDecodeError:
                    line = line_bytes.decode("gbk", errors="ignore")
                full_stdout.append(line)

        t = threading.Thread(target=reader, daemon=True)
        t.start()
        start_t = time.time()
        while t.is_alive():
            if time.time() - start_t > timeout or _stop_flags.get(run_id):
                process.kill()
                full_stdout.append("\n[Timeout Error] 超时强制终止\n" if time.time() - start_t > timeout else "\n[Stopped]\n")
                break
            time.sleep(0.2)
        t.join(timeout=1)
        exit_code = process.poll()
        stdout_str = "".join(full_stdout)
        status = "success" if exit_code == 0 else "error"
        return {
            "status": status,
            "stdout": smart_format(stdout_str, max_str_len=10000, omit_str="\n\n[omitted long output]\n\n"),
            "exit_code": exit_code,
        }
    except Exception as e:
        if "process" in locals():
            process.kill()
        return {"status": "error", "msg": str(e)}
    finally:
        _current_proc[run_id] = None
        if code_type in ("python", "py") and tmp_path and os.path.exists(tmp_path):
            try:
                os.remove(tmp_path)
            except OSError:
                pass
