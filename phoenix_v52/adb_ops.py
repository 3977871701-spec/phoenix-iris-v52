from __future__ import annotations

import shutil
import subprocess


def adb_shell(command: str, timeout: int = 60) -> dict:
    adb = shutil.which("adb")
    if not adb:
        return {"status": "error", "msg": "未安装 adb 或不在 PATH"}
    try:
        r = subprocess.run(
            [adb, "shell", command],
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        return {
            "status": "success" if r.returncode == 0 else "error",
            "stdout": r.stdout,
            "stderr": r.stderr,
            "exit_code": r.returncode,
        }
    except subprocess.TimeoutExpired:
        return {"status": "error", "msg": "adb shell 超时"}
    except Exception as e:
        return {"status": "error", "msg": str(e)}
