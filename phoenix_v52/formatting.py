from __future__ import annotations

import sys
import traceback


def smart_format(data, max_str_len: int = 100, omit_str: str = " ... ") -> str:
    if not isinstance(data, str):
        data = str(data)
    if len(data) < max_str_len + len(omit_str) * 2:
        return data
    return f"{data[: max_str_len // 2]}{omit_str}{data[-max_str_len // 2 :]}"


def format_error(e: BaseException) -> str:
    exc_type, exc_value, exc_traceback = sys.exc_info()
    tb = traceback.extract_tb(exc_traceback)
    if tb:
        f = tb[-1]
        fname = f.filename.split("/")[-1]
        return f"{exc_type.__name__}: {e!s} @ {fname}:{f.lineno}, {f.name} -> `{f.line}`"
    return f"{type(e).__name__}: {e!s}"
