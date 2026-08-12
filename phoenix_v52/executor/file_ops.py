from __future__ import annotations

import collections
import difflib
import itertools
import os
import re
from pathlib import Path

_read_dirs: set[str] = set()


def _scan_files(base: str, depth: int = 2):
    try:
        for e in os.scandir(base):
            if e.is_file():
                yield (e.name, e.path)
            elif depth > 0 and e.is_dir(follow_symlinks=False):
                yield from _scan_files(e.path, depth - 1)
    except (PermissionError, OSError):
        pass


def expand_file_refs(text: str, base_dir: str | None = None) -> str:
    pattern = r"\{\{file:(.+?):(\d+):(\d+)\}\}"

    def replacer(match: re.Match) -> str:
        path, start, end = match.group(1), int(match.group(2)), int(match.group(3))
        path = os.path.abspath(os.path.join(base_dir or ".", path))
        if not os.path.isfile(path):
            raise ValueError(f"引用文件不存在: {path}")
        with open(path, encoding="utf-8") as f:
            lines = f.readlines()
        if start < 1 or end > len(lines) or start > end:
            raise ValueError(f"行号越界: {path} 共{len(lines)}行, 请求{start}-{end}")
        return "".join(lines[start - 1 : end])

    return re.sub(pattern, replacer, text)


def file_read(
    path: str,
    start: int = 1,
    keyword: str | None = None,
    count: int = 200,
    show_linenos: bool = True,
) -> str:
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            stream = ((i, l.rstrip("\r\n")) for i, l in enumerate(f, 1))
            stream = itertools.dropwhile(lambda x: x[0] < start, stream)
            if keyword:
                before = collections.deque(maxlen=max(count // 3, 1))
                res = None
                for i, l in stream:
                    if keyword.lower() in l.lower():
                        res = list(before) + [(i, l)] + list(itertools.islice(stream, count - len(before) - 1))
                        break
                    before.append((i, l))
                else:
                    return (
                        f"Keyword '{keyword}' not found after line {start}. Falling back to content from line {start}:\n\n"
                        + file_read(path, start, None, count, show_linenos)
                    )
            else:
                res = list(itertools.islice(stream, count))
            realcnt = len(res)
            L_MAX = min(max(100, 256000 // max(realcnt, 1)), 8000)
            TAG = " ... [TRUNCATED]"
            remaining = sum(1 for _ in itertools.islice(stream, 5000))
            total_lines = (res[0][0] - 1 if res else start - 1) + realcnt + remaining
            tl_str = f"{total_lines}+" if remaining >= 5000 else str(total_lines)
            partial = total_lines > realcnt
            total_tag = f"[FILE] {tl_str} lines" + (f" | PARTIAL showing {realcnt}; assess need for more" if partial else "") + "\n"
            res = [(i, l if len(l) <= L_MAX else l[:L_MAX] + TAG) for i, l in res]
            result = "\n".join(f"{i}|{l}" if show_linenos else l for i, l in res)
            if show_linenos:
                result = total_tag + result
            elif partial:
                result += f"\n\n[FILE PARTIAL: showing {realcnt}/{tl_str} lines; assess need for more]"
            _read_dirs.add(os.path.dirname(os.path.abspath(path)))
            return result
    except FileNotFoundError:
        msg = f"Error: File not found: {path}"
        try:
            tgt = os.path.basename(path)
            scan = os.path.dirname(os.path.dirname(os.path.abspath(path)))
            roots = [scan] + [d for d in _read_dirs if not d.startswith(scan)]
            cands = list(itertools.islice((c for base in roots for c in _scan_files(base)), 2000))
            top = sorted(
                [(difflib.SequenceMatcher(None, tgt.lower(), c[0].lower()).ratio(), c) for c in cands[:2000]],
                key=lambda x: -x[0],
            )[:5]
            top = [(s, c) for s, c in top if s > 0.3]
            if top:
                msg += "\n\nDid you mean:\n" + "\n".join(f"  {c[1]}  ({s:.0%})" for s, c in top)
        except Exception:
            pass
        return msg
    except Exception as e:
        return f"Error: {e!s}"


def file_patch(path: str, old_content: str, new_content: str) -> dict:
    path = str(Path(path).resolve())
    try:
        if not os.path.exists(path):
            return {"status": "error", "msg": "文件不存在"}
        with open(path, encoding="utf-8") as f:
            full_text = f.read()
        if not old_content:
            return {"status": "error", "msg": "old_content 为空"}
        count = full_text.count(old_content)
        if count == 0:
            return {
                "status": "error",
                "msg": "未找到匹配的旧文本块，建议先用 file_read 确认内容后再 patch。",
            }
        if count > 1:
            return {"status": "error", "msg": f"找到 {count} 处匹配，无法唯一替换。"}
        updated_text = full_text.replace(old_content, new_content)
        with open(path, "w", encoding="utf-8") as f:
            f.write(updated_text)
        return {"status": "success", "msg": "文件局部修改成功"}
    except Exception as e:
        return {"status": "error", "msg": str(e)}


def file_write(path: str, content: str, mode: str = "overwrite", base_dir: str | None = None) -> dict:
    try:
        new_content = expand_file_refs(content, base_dir=base_dir)
        if mode == "prepend":
            old = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
            with open(path, "w", encoding="utf-8") as f:
                f.write(new_content + old)
        else:
            with open(path, "a" if mode == "append" else "w", encoding="utf-8") as f:
                f.write(new_content)
        return {"status": "success", "writed_bytes": len(new_content)}
    except Exception as e:
        return {"status": "error", "msg": str(e)}
