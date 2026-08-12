"""
真浏览器桥接（依赖 GenericAgent 移植栈 + Chrome 扩展）。
未安装 [full] 或未连接扩展时返回明确错误信息。
"""

from __future__ import annotations

import importlib
import time
from typing import Any

_driver = None


def _get_driver():
    global _driver
    if _driver is None:
        try:
            from phoenix_v52.ga_port.tm_webdriver import TMWebDriver
        except ImportError as e:
            raise RuntimeError(
                "浏览器栈未就绪：pip install 'phoenix-v52[full]'，并加载 GenericAgent CDP 扩展。"
            ) from e
        _driver = TMWebDriver()
        for _ in range(20):
            time.sleep(1)
            sess = _driver.get_all_sessions()
            if len(sess) > 0:
                break
    return _driver


def web_scan(
    *,
    tabs_only: bool = False,
    switch_tab_id: str | None = None,
    text_only: bool = False,
) -> dict[str, Any]:
    try:
        from phoenix_v52.formatting import format_error, smart_format
        from phoenix_v52.ga_port import simphtml
    except ImportError as e:
        return {"status": "error", "msg": str(e)}

    try:
        driver = _get_driver()
        if len(driver.get_all_sessions()) == 0:
            return {"status": "error", "msg": "没有可用的浏览器标签页；请先打开 Chrome 并连接扩展。"}
        tabs = []
        for sess in driver.get_all_sessions():
            sess = dict(sess)
            sess.pop("connected_at", None)
            sess.pop("type", None)
            u = sess.get("url", "")
            sess["url"] = u[:50] + ("..." if len(u) > 50 else "")
            tabs.append(sess)
        if switch_tab_id:
            driver.default_session_id = switch_tab_id
        result: dict[str, Any] = {
            "status": "success",
            "metadata": {"tabs_count": len(tabs), "tabs": tabs, "active_tab": driver.default_session_id},
        }
        if not tabs_only:
            importlib.reload(simphtml)
            content = simphtml.get_html(driver, cutlist=True, maxchars=35000, text_only=text_only)
            if text_only:
                content = smart_format(content, max_str_len=10000, omit_str="\n\n[omitted long content]\n\n")
            result["content"] = content
        return result
    except Exception as e:
        from phoenix_v52.formatting import format_error

        return {"status": "error", "msg": format_error(e)}


def web_execute_js(
    script: str,
    *,
    switch_tab_id: str | None = None,
    no_monitor: bool = False,
) -> dict[str, Any]:
    try:
        from phoenix_v52.ga_port import simphtml
    except ImportError as e:
        return {"status": "error", "msg": str(e)}

    try:
        driver = _get_driver()
        if len(driver.get_all_sessions()) == 0:
            return {"status": "error", "msg": "没有可用的浏览器标签页。"}
        if switch_tab_id:
            driver.default_session_id = switch_tab_id
        return simphtml.execute_js_rich(script, driver, no_monitor=no_monitor)
    except Exception as e:
        from phoenix_v52.formatting import format_error

        return {"status": "error", "msg": format_error(e)}


def reset_browser_driver() -> None:
    """测试或异常后释放连接。"""
    global _driver
    _driver = None
