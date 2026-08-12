from __future__ import annotations

import platform
import shutil
import subprocess
from pathlib import Path

from phoenix_v52.memory_ops import phoenix_v52_home


def desktop_screenshot(filename: str = "capture.png") -> dict:
    """
    全屏截图到 ~/.hermes/phoenix_v52/workspace/
    - macOS: 系统 screencapture（需屏幕录制权限）
    - Windows / Linux: 优先 mss（可选依赖 phoenix-v52[desktop]）
    """
    out = phoenix_v52_home() / "workspace" / filename
    out.parent.mkdir(parents=True, exist_ok=True)
    system = platform.system()

    if system == "Darwin":
        cmd = shutil.which("screencapture")
        if not cmd:
            return {"status": "error", "msg": "未找到 screencapture"}
        r = subprocess.run([cmd, "-x", str(out)], capture_output=True, text=True, timeout=30)
        if r.returncode != 0:
            return {"status": "error", "msg": r.stderr or "screencapture failed"}
        return {"status": "success", "path": str(out), "backend": "screencapture"}

    try:
        import mss
        import mss.tools
    except ImportError:
        return {
            "status": "error",
            "msg": f"{system} 全屏截图需安装: pip install 'phoenix-v52[desktop]'（提供 mss）",
        }

    try:
        with mss.mss() as sct:
            # monitor 0 为虚拟全桌面；1 为主显示器
            mon = sct.monitors[1] if len(sct.monitors) > 1 else sct.monitors[0]
            shot = sct.grab(mon)
            mss.tools.to_png(shot.rgb, shot.size, output=str(out))
        return {"status": "success", "path": str(out), "backend": "mss"}
    except Exception as e:
        return {"status": "error", "msg": str(e)}
