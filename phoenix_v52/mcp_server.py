"""Phoenix V5.2 MCP 卫星：GenericAgent 风格工具全集 + Budget/Risk/Ledger。"""

from __future__ import annotations

import json
import time
from typing import Any

from phoenix_v52 import __version__
from phoenix_v52.automation.risk_policy import classify_action, requires_confirmation
from phoenix_v52.session_state import PhoenixV52MCPSession

_SESSION: PhoenixV52MCPSession | None = None


def _sess() -> PhoenixV52MCPSession:
    global _SESSION
    if _SESSION is None:
        _SESSION = PhoenixV52MCPSession()
    return _SESSION


def _gate(
    tool_name: str,
    *,
    vision: bool = False,
    user_confirmed_high_risk: bool = False,
) -> dict[str, Any] | None:
    s = _sess()
    ok, reason = s.guard.check()
    if not ok:
        return {"status": "error", "gate": "budget", "msg": reason}
    lvl = classify_action(tool_name)
    if requires_confirmation(lvl) and not user_confirmed_high_risk:
        return {
            "status": "error",
            "gate": "confirmation",
            "risk_level": int(lvl),
            "msg": "高风险操作需用户在调用参数中设置 user_confirmed_high_risk=true（与 Phoenix 确认门对齐）",
        }
    s.guard.record_action(vision=vision)
    return None


def _ledger(tool_name: str, target: str, result_summary: str, t0: float) -> None:
    s = _sess()
    lvl = classify_action(tool_name)
    s.ledger.append(
        action_type=tool_name,
        target=target[:2000],
        result_summary=result_summary[:4000],
        risk_level=int(lvl),
        duration_ms=int((time.time() - t0) * 1000),
    )


def main() -> None:
    try:
        from mcp.server.fastmcp import FastMCP
    except ImportError as e:
        raise SystemExit(
            "需要 MCP：pip install 'phoenix-v52[mcp]' 或 uv pip install -e '.[mcp]'"
        ) from e

    mcp = FastMCP(
        "phoenix-v52",
        instructions="不死鸟 Phoenix V5.2 AutoExec（GenericAgent 能力融合）— 依托 Hermes；"
        "高风险工具需 user_confirmed_high_risk=true。",
    )

    @mcp.tool()
    def phoenix_v52_version() -> str:
        """当前包版本。"""
        return __version__

    @mcp.tool()
    def phoenix_v52_budget_reset(
        max_actions: int = 40,
        max_tokens_est: int = 100_000,
        max_vision_calls: int = 5,
        max_retries_same_step: int = 3,
    ) -> str:
        """重置本会话预算计数（不改变已写入的审计日志）。"""
        s = _sess()
        s.reset_budget(
            max_actions=max_actions,
            max_tokens_est=max_tokens_est,
            max_vision_calls=max_vision_calls,
            max_retries_same_step=max_retries_same_step,
        )
        return json.dumps({"status": "ok", "limits": s.guard.limits.__dict__}, ensure_ascii=False)

    @mcp.tool()
    def phoenix_v52_budget_snapshot() -> str:
        """当前会话预算快照。"""
        return json.dumps(_sess().guard.snapshot(), ensure_ascii=False, indent=2)

    @mcp.tool()
    def phoenix_v52_file_read(
        path: str,
        start: int = 1,
        count: int = 200,
        keyword: str = "",
        show_linenos: bool = True,
        user_confirmed_high_risk: bool = False,
    ) -> str:
        """读取文件（行号/关键字/截断逻辑对齐 GenericAgent）。"""
        t0 = time.time()
        err = _gate("phoenix_v52_file_read", user_confirmed_high_risk=user_confirmed_high_risk)
        if err:
            return json.dumps(err, ensure_ascii=False)
        from phoenix_v52.executor.file_ops import file_read

        p = _sess().abs_path(path)
        kw = keyword or None
        out = file_read(p, start=start, keyword=kw, count=count, show_linenos=show_linenos)
        _ledger("phoenix_v52_file_read", p, out[:500], t0)
        return out if isinstance(out, str) else json.dumps(out, ensure_ascii=False)

    @mcp.tool()
    def phoenix_v52_file_patch(
        path: str,
        old_content: str,
        new_content: str,
        user_confirmed_high_risk: bool = False,
    ) -> str:
        """唯一匹配块替换（file_patch）。"""
        t0 = time.time()
        err = _gate("phoenix_v52_file_patch", user_confirmed_high_risk=user_confirmed_high_risk)
        if err:
            return json.dumps(err, ensure_ascii=False)
        from phoenix_v52.executor.file_ops import expand_file_refs, file_patch

        p = _sess().abs_path(path)
        try:
            nc = expand_file_refs(new_content, base_dir=_sess().default_cwd)
        except ValueError as e:
            return json.dumps({"status": "error", "msg": str(e)}, ensure_ascii=False)
        r = file_patch(p, old_content, nc)
        _ledger("phoenix_v52_file_patch", p, str(r), t0)
        return json.dumps(r, ensure_ascii=False)

    @mcp.tool()
    def phoenix_v52_file_write(
        path: str,
        content: str,
        mode: str = "overwrite",
        user_confirmed_high_risk: bool = False,
    ) -> str:
        """写入/追加文件。"""
        t0 = time.time()
        err = _gate("phoenix_v52_file_write", user_confirmed_high_risk=user_confirmed_high_risk)
        if err:
            return json.dumps(err, ensure_ascii=False)
        from phoenix_v52.executor.file_ops import expand_file_refs, file_write

        p = _sess().abs_path(path)
        try:
            c = expand_file_refs(content, base_dir=_sess().default_cwd)
        except ValueError as e:
            return json.dumps({"status": "error", "msg": str(e)}, ensure_ascii=False)
        r = file_write(p, c, mode=mode)
        _ledger("phoenix_v52_file_write", p, str(r), t0)
        return json.dumps(r, ensure_ascii=False)

    @mcp.tool()
    def phoenix_v52_code_run(
        code: str,
        code_type: str = "python",
        timeout: int = 60,
        cwd: str = "",
        user_confirmed_high_risk: bool = False,
    ) -> str:
        """执行 Python 或 shell（对齐 GenericAgent code_run，同步版）。"""
        t0 = time.time()
        err = _gate("phoenix_v52_code_run", user_confirmed_high_risk=user_confirmed_high_risk)
        if err:
            return json.dumps(err, ensure_ascii=False)
        from phoenix_v52.executor.terminal_ops import code_run_sync

        work = cwd.strip() or _sess().default_cwd
        r = code_run_sync(code, code_type=code_type, timeout=timeout, cwd=work, code_cwd=work)
        _ledger("phoenix_v52_code_run", code[:200], str(r)[:500], t0)
        return json.dumps(r, ensure_ascii=False)

    @mcp.tool()
    def phoenix_v52_interrupt_code_run() -> str:
        """中断正在运行的 code_run 子进程。"""
        err = _gate("phoenix_v52_interrupt_code_run")
        if err:
            return json.dumps(err, ensure_ascii=False)
        from phoenix_v52.executor.terminal_ops import interrupt_code_run

        interrupt_code_run()
        return json.dumps({"status": "ok", "msg": "interrupt sent"}, ensure_ascii=False)

    @mcp.tool()
    def phoenix_v52_web_scan(
        tabs_only: bool = False,
        switch_tab_id: str = "",
        text_only: bool = False,
        user_confirmed_high_risk: bool = False,
    ) -> str:
        """浏览器：标签列表 / 简化 HTML 或纯文本（需 [full] + Chrome 扩展）。"""
        t0 = time.time()
        err = _gate("phoenix_v52_web_scan", user_confirmed_high_risk=user_confirmed_high_risk)
        if err:
            return json.dumps(err, ensure_ascii=False)
        from phoenix_v52.browser_bridge import web_scan

        r = web_scan(
            tabs_only=tabs_only,
            switch_tab_id=switch_tab_id or None,
            text_only=text_only,
        )
        content = r.pop("content", None)
        _ledger("phoenix_v52_web_scan", str(r.get("metadata", ""))[:500], str(r)[:500], t0)
        if content:
            r["content_preview"] = content[:8000] + ("..." if len(content) > 8000 else "")
        return json.dumps(r, ensure_ascii=False)

    @mcp.tool()
    def phoenix_v52_web_execute_js(
        script: str,
        switch_tab_id: str = "",
        no_monitor: bool = False,
        user_confirmed_high_risk: bool = False,
    ) -> str:
        """浏览器：执行 JS（GenericAgent web_execute_js）。"""
        t0 = time.time()
        err = _gate("phoenix_v52_web_execute_js", user_confirmed_high_risk=user_confirmed_high_risk)
        if err:
            return json.dumps(err, ensure_ascii=False)
        from phoenix_v52.browser_bridge import web_execute_js

        r = web_execute_js(script, switch_tab_id=switch_tab_id or None, no_monitor=no_monitor)
        _ledger("phoenix_v52_web_execute_js", script[:300], str(r)[:500], t0)
        return json.dumps(r, ensure_ascii=False, default=str)

    @mcp.tool()
    def phoenix_v52_update_working_checkpoint(
        key_info: str,
        related_sop: str = "",
        user_confirmed_high_risk: bool = False,
    ) -> str:
        """短期工作便签（对齐 update_working_checkpoint）。"""
        t0 = time.time()
        err = _gate("phoenix_v52_update_working_checkpoint", user_confirmed_high_risk=user_confirmed_high_risk)
        if err:
            return json.dumps(err, ensure_ascii=False)
        from phoenix_v52.memory_ops import update_working_checkpoint

        r = update_working_checkpoint(key_info, related_sop)
        _ledger("phoenix_v52_update_working_checkpoint", key_info[:200], str(r), t0)
        return json.dumps(r, ensure_ascii=False)

    @mcp.tool()
    def phoenix_v52_start_long_term_update(note: str = "", user_confirmed_high_risk: bool = False) -> str:
        """长期记忆结算队列（对齐 start_long_term_update 语义）。"""
        t0 = time.time()
        err = _gate("phoenix_v52_start_long_term_update", user_confirmed_high_risk=user_confirmed_high_risk)
        if err:
            return json.dumps(err, ensure_ascii=False)
        from phoenix_v52.memory_ops import start_long_term_update

        r = start_long_term_update(note)
        _ledger("phoenix_v52_start_long_term_update", note[:200], str(r), t0)
        return json.dumps(r, ensure_ascii=False)

    @mcp.tool()
    def phoenix_v52_crystallize_skill(
        name: str,
        trigger: str,
        steps_json: str = "[]",
        verification: str = "",
        risk_notes: str = "",
        user_confirmed_high_risk: bool = False,
    ) -> str:
        """技能沉淀流水（steps_json 为 JSON 数组字符串）。"""
        t0 = time.time()
        err = _gate("phoenix_v52_crystallize_skill", user_confirmed_high_risk=user_confirmed_high_risk)
        if err:
            return json.dumps(err, ensure_ascii=False)
        try:
            steps = json.loads(steps_json)
            if not isinstance(steps, list):
                raise ValueError("steps_json 必须是 JSON 数组")
        except Exception as e:
            return json.dumps({"status": "error", "msg": str(e)}, ensure_ascii=False)
        from phoenix_v52.skill_snapshot import crystallize_skill

        r = crystallize_skill(name, trigger, steps, verification, risk_notes)
        _ledger("phoenix_v52_crystallize_skill", name, str(r), t0)
        return json.dumps(r, ensure_ascii=False)

    @mcp.tool()
    def phoenix_v52_desktop_screenshot(
        filename: str = "capture.png",
        user_confirmed_high_risk: bool = False,
    ) -> str:
        """macOS 全屏截图到 workspace（中等风险：屏幕内容）。"""
        t0 = time.time()
        err = _gate(
            "phoenix_v52_desktop_screenshot",
            vision=True,
            user_confirmed_high_risk=user_confirmed_high_risk,
        )
        if err:
            return json.dumps(err, ensure_ascii=False)
        from phoenix_v52.desktop_ops import desktop_screenshot

        r = desktop_screenshot(filename)
        _ledger("phoenix_v52_desktop_screenshot", filename, str(r), t0)
        return json.dumps(r, ensure_ascii=False)

    @mcp.tool()
    def phoenix_v52_adb_shell(
        command: str,
        timeout: int = 60,
        user_confirmed_high_risk: bool = False,
    ) -> str:
        """ADB shell（高风险，需确认参数）。"""
        t0 = time.time()
        err = _gate("phoenix_v52_adb_shell", user_confirmed_high_risk=user_confirmed_high_risk)
        if err:
            return json.dumps(err, ensure_ascii=False)
        from phoenix_v52.adb_ops import adb_shell

        r = adb_shell(command, timeout=timeout)
        _ledger("phoenix_v52_adb_shell", command[:200], str(r)[:500], t0)
        return json.dumps(r, ensure_ascii=False)

    mcp.run()


if __name__ == "__main__":
    main()
