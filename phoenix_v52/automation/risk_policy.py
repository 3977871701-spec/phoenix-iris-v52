from __future__ import annotations

from enum import IntEnum


class RiskLevel(IntEnum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    CRITICAL = 4


# 与 README_先看这里.md §9.1 对齐的默认分级（可按业务扩展）
_ACTION_DEFAULT: dict[str, RiskLevel] = {
    "read_web": RiskLevel.LOW,
    "read_file": RiskLevel.LOW,
    "file_read": RiskLevel.LOW,
    "web_scan": RiskLevel.LOW,
    "web_execute_js": RiskLevel.MEDIUM,
    "terminal_read": RiskLevel.LOW,
    "write_file": RiskLevel.MEDIUM,
    "patch_file": RiskLevel.MEDIUM,
    "file_patch": RiskLevel.MEDIUM,
    "file_write": RiskLevel.MEDIUM,
    "code_run": RiskLevel.MEDIUM,
    "send_message": RiskLevel.HIGH,
    "submit_form": RiskLevel.HIGH,
    "payment": RiskLevel.CRITICAL,
    "delete_file": RiskLevel.HIGH,
    "mouse_keyboard": RiskLevel.MEDIUM,
    "vision_analyze": RiskLevel.MEDIUM,
    "adb_shell": RiskLevel.HIGH,
    "desktop_screenshot": RiskLevel.MEDIUM,
    "update_working_checkpoint": RiskLevel.LOW,
    "start_long_term_update": RiskLevel.LOW,
    "crystallize_skill": RiskLevel.LOW,
    "budget_reset": RiskLevel.LOW,
    "interrupt_code_run": RiskLevel.LOW,
}


def classify_action(action_type: str) -> RiskLevel:
    key = (action_type or "").strip().lower()
    if key.startswith("phoenix_v52_"):
        key = key[len("phoenix_v52_") :]
    return _ACTION_DEFAULT.get(key, RiskLevel.MEDIUM)


def requires_confirmation(level: RiskLevel) -> bool:
    return level >= RiskLevel.HIGH
