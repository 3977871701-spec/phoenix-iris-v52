"""
GenericAgent 浏览器栈移植（MIT License）。
原始项目: https://github.com/lsdefine/GenericAgent
详见本目录 THIRD_PARTY_NOTICES.md。
"""

from typing import Any

__all__ = ["TMWebDriver"]


def __getattr__(name: str) -> Any:
    if name == "TMWebDriver":
        from phoenix_v52.ga_port.tm_webdriver import TMWebDriver as _TM

        return _TM
    raise AttributeError(name)
