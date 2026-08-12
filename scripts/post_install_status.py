#!/usr/bin/env python3
"""安装后自检：扫描 Hermes 与 Phoenix V5.2 是否「融合」到位（本地启发式）。

- 不发起网络请求；不能替代 5.1.3 doctor / 官方诊断。
- 环境变量 PHOENIX_SKIP_POST_INSTALL=1 时跳过（CI）。

板块数量与下列 **12** 项检查一致；任一项未通过都会在报告中标出。
安装器（一键 / 全栈编排）末尾会 **自动** 运行本脚本，**不要求学员**再开终端跑其它检测命令。

退出码（供 install_one_click 判断「是否算装完」）：
- 默认：「融合关口」②③④⑤ 任一为 ✗ → 退出 1（避免学员误以为已接上 MCP）。
- PHOENIX_LOOSE_POST_INSTALL=1：不因关口失败退出（排障/旧 CI）；可与 PHOENIX_STRICT_POST_INSTALL 联用。
- PHOENIX_STRICT_POST_INSTALL=1：任一 ✗（含建议项）即退出 1。
"""
from __future__ import annotations

import json
import os
import re
from pathlib import Path


def _skip() -> bool:
    return os.environ.get("PHOENIX_SKIP_POST_INSTALL", "").strip() in ("1", "true", "yes", "YES")


def _pkg_root() -> Path:
    env = os.environ.get("PHOENIX_V52_PKG")
    if env:
        return Path(env).expanduser().resolve()
    return Path(__file__).resolve().parent.parent


def _hermes_dir() -> Path:
    hh = os.environ.get("HERMES_HOME", "").strip()
    if hh:
        return Path(hh).expanduser().resolve()
    return Path.home() / ".hermes"


def _load_yaml_map(path: Path) -> dict | None:
    if not path.is_file():
        return None
    raw = path.read_text(encoding="utf-8")
    try:
        import yaml  # type: ignore

        data = yaml.safe_load(raw)
        return data if isinstance(data, dict) else None
    except Exception:
        return None


def _mcp_block(data: dict | None, raw_text: str) -> tuple[dict | None, str | None]:
    if data and isinstance(data.get("mcp_servers"), dict):
        block = data["mcp_servers"].get("phoenix_v52")
        if isinstance(block, dict):
            cmd = block.get("command")
            if isinstance(cmd, str) and cmd.strip():
                return block, cmd.strip()
    if "phoenix_v52" not in raw_text:
        return None, None
    idx = raw_text.find("phoenix_v52")
    chunk = raw_text[idx : idx + 4000]
    m = re.search(r"^\s*command:\s*(.+?)\s*$", chunk, re.M)
    if m:
        return None, m.group(1).strip().strip("\"'")
    return None, None


def _env_has_any_key(env_path: Path) -> bool:
    if not env_path.is_file():
        return False
    for line in env_path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            continue
        k, _, v = line.partition("=")
        if "KEY" in k.upper() and v.strip():
            return True
    return False


def _brain_heuristic() -> tuple[str, bool, str]:
    """返回 (板块名, 是否疑似已装大脑, 说明)。"""
    candidates = [
        _hermes_dir() / "phoenix",
        _hermes_dir() / "plugins" / "phoenix_full",
    ]
    la = os.environ.get("LOCALAPPDATA")
    if la:
        candidates.append(Path(la) / "hermes" / "phoenix")
        candidates.append(Path(la) / "hermes" / "plugins" / "phoenix_full")
    for p in candidates:
        if p.is_dir():
            return ("不死鸟大脑目录（phoenix / phoenix_full）", True, f"已发现: {p}")
    return ("不死鸟大脑目录（phoenix / phoenix_full）", False, "未发现常见路径；若未装 V5.1.3 可忽略，否则请按底座 INSTALL 核对安装位置")


def _ga_hint_in_config(raw: str) -> tuple[str, bool, str]:
    if re.search(r"\bga_port\b|\btmwd\b|genericagent|cdp_bridge", raw, re.I):
        return ("浏览器桥 / GA（配置里出现相关字段）", True, "配置中似乎有 GA / 浏览器桥相关项；扩展是否装好请自行在浏览器确认")
    return ("浏览器桥 / GA（可选）", False, "未在 config.yaml 里看到 ga_port 等关键字；若不用 web_scan 可忽略")


def _fallback_providers_panel(data: dict | None) -> tuple[bool, bool, str, str]:
    """徐光杰 2026-05-12：字符串列表被旧 Hermes 静默跳过 → 降级链为空。

    返回 (ok, warn, title, detail) 供 add() 使用：warn=True 时显示为「!」建议项。
    """
    title = "⑩ Hermes fallback_providers（全局跨渠道降级）"
    if not data:
        return True, False, title, "未能解析 config.yaml；跳过本项"
    raw = data.get("fallback_providers")
    if raw is None:
        return True, False, title, "未配置（可选）；主渠道异常时才需要备份链，写法见 docs/HERMES_fallback_providers_格式约定.md"
    if isinstance(raw, str):
        return (
            False,
            True,
            title,
            "该项在 YAML 里是「标量字符串」而非列表，降级链无法按列表解析。请改为列表或删除后重配。",
        )
    if not isinstance(raw, list):
        return False, True, title, f"类型为 {type(raw).__name__}，应为 YAML 列表"

    bad_str: list[str] = []
    bad_other: list[str] = []
    ok_entries = 0
    for i, entry in enumerate(raw):
        if isinstance(entry, str) and entry.strip():
            bad_str.append(f"[{i}]={entry!r}")
        elif isinstance(entry, dict):
            pr = (entry.get("provider") or "").strip()
            md = (entry.get("model") or entry.get("default") or "").strip()
            if not pr:
                bad_other.append(f"[{i}]缺 provider")
            elif not md:
                bad_other.append(
                    f"[{i}]缺 model（请写真实模型 id；勿依赖 {pr}/default 类启发式上生产）"
                )
            else:
                ok_entries += 1
        elif entry is None or (isinstance(entry, str) and not entry.strip()):
            continue
        else:
            bad_other.append(f"[{i}]类型为{type(entry).__name__}")

    if bad_str:
        return (
            False,
            True,
            title,
            "含纯字符串项（旧版 Hermes 会静默跳过，整链为空、永不降级）: "
            + ", ".join(bad_str)
            + " → 每项改为 {provider: ..., model: ...}。见 phoenix_v52/docs/HERMES_fallback_providers_格式约定.md",
        )
    if bad_other and ok_entries == 0:
        return False, True, title, "；".join(bad_other)
    if bad_other:
        return (
            False,
            True,
            title,
            f"另有 {ok_entries} 条格式正确；但 " + "；".join(bad_other),
        )
    if len(raw) == 0:
        return True, False, title, "空列表（等价未配置）"
    return True, False, title, f"共 {len(raw)} 条 dict，均含 provider+model（格式正确；改后请重启 gateway）"


def _display_skin_panel(data: dict | None, raw_cfg: str) -> tuple[bool, bool, str, str]:
    """Hermes 是否绑定 phoenix 皮肤（与大脑 install [4/7] 一致）。"""
    title = "⑪ Hermes 当前皮肤（display.skin）"
    if isinstance(data, dict):
        disp = data.get("display")
        if isinstance(disp, dict) and disp.get("skin") == "phoenix":
            return (
                True,
                False,
                title,
                "display.skin = phoenix（将加载 ~/.hermes/skins/phoenix.yaml）",
            )
    if re.search(r"(?m)^\s*skin:\s*phoenix\b", raw_cfg):
        return True, False, title, "已在 config 中检测到 skin: phoenix"
    return (
        False,
        False,
        title,
        "未设为 phoenix：顶栏可能仍为默认皮肤；请重装 bundled 大脑 install 或手动改 config",
    )


def _phoenix_skin_yaml_panel(hermes: Path) -> tuple[bool, bool, str, str]:
    """皮肤文件是否存在且含 Iris 定稿品牌（与 packaging/hermes_skin_branding_SPEC 对齐）。"""
    title = "⑫ phoenix 皮肤文件（skins/phoenix.yaml）"
    skin = hermes / "skins" / "phoenix.yaml"
    if not skin.is_file():
        return (
            False,
            False,
            title,
            "缺失：大脑 install 未写皮肤或 HERMES_HOME 与 Hermes 实际使用目录不一致",
        )
    txt = skin.read_text(encoding="utf-8", errors="replace")
    has_brand = bool(
        re.search(r"Hermes\s*[×x]\s*Phoenix", txt, re.I)
        or ("Phoenix" in txt and ("Iris" in txt or "🔥" in txt))
    )
    if has_brand:
        return True, False, title, "已写入且含 Iris / Phoenix 定稿品牌文案"
    return (
        False,
        True,
        title,
        "文件在但未匹配到定稿品牌；可能被旧版覆盖，可重装大脑或对照 ~/.hermes/hermes_skin_branding_SPEC.txt",
    )


def main() -> int:
    if _skip():
        print("已设置 PHOENIX_SKIP_POST_INSTALL，跳过安装后自检。")
        return 0

    pkg = _pkg_root()
    hermes = _hermes_dir()
    cfg = hermes / "config.yaml"
    env_f = hermes / ".env"
    profile = hermes / "phoenix_install_profile.json"
    venv_bin = pkg / ".venv" / "bin" / "phoenix-v52-mcp"
    venv_scripts = pkg / ".venv" / "Scripts" / "phoenix-v52-mcp.exe"

    raw_cfg = cfg.read_text(encoding="utf-8", errors="replace") if cfg.is_file() else ""
    data = _load_yaml_map(cfg) if cfg.is_file() else None
    _, mcp_cmd = _mcp_block(data, raw_cfg)
    mcp_path = Path(mcp_cmd).expanduser() if mcp_cmd else None
    mcp_exists = mcp_path.is_file() if mcp_path else False

    venv_ok = venv_bin.is_file() or venv_scripts.is_file()

    # 第四元：是否纳入「融合关口」（失败则一键安装应整体失败，避免学员以为装好了）
    results: list[tuple[str, str, str, bool]] = []  # icon, title, detail, gate_core

    def add(ok: bool, warn: bool, title: str, detail: str, *, gate_core: bool = False) -> None:
        if ok:
            results.append(("✓", title, detail, gate_core))
        elif warn:
            results.append(("!", title, detail, gate_core))
        else:
            results.append(("✗", title, detail, gate_core))

    add(hermes.is_dir(), False, "① Hermes 用户目录 (~/.hermes)", "存在" if hermes.is_dir() else "不存在：请先安装并启动过一次 Hermes")
    add(
        cfg.is_file(),
        False,
        "② Hermes 配置文件 (config.yaml)",
        "存在" if cfg.is_file() else "不存在：无法合并 MCP",
        gate_core=True,
    )
    add(
        mcp_cmd is not None,
        False,
        "③ MCP 段 (mcp_servers.phoenix_v52)",
        "已写入" if mcp_cmd else "未检测到 phoenix_v52：请运行 merge 脚本或手动写入",
        gate_core=True,
    )
    add(
        mcp_exists,
        False,
        "④ phoenix-v52-mcp 可执行路径",
        f"文件存在: {mcp_path}" if mcp_exists else (f"路径无效或缺失: {mcp_cmd}" if mcp_cmd else "无 command 可校验"),
        gate_core=True,
    )
    add(
        venv_ok,
        False,
        "⑤ Phoenix V5.2 虚拟环境",
        f"项目: {pkg}" if venv_ok else f"未找到 .venv 下 phoenix-v52-mcp：{pkg}",
        gate_core=True,
    )
    add(_env_has_any_key(env_f), True, "⑥ API Key（~/.hermes/.env）", "检测到至少一个 Key 项" if _env_has_any_key(env_f) else "无或未识别到 *_API_KEY：易轮空，请走安装向导或手填")
    add(profile.is_file(), True, "⑦ 安装向导档案 (phoenix_install_profile.json)", "存在" if profile.is_file() else "未运行向导：不影响 MCP，但无单模型/五档记录")

    b_title, b_ok, b_detail = _brain_heuristic()
    add(b_ok, True, f"⑧ {b_title}", b_detail)

    g_title, g_ok, g_detail = _ga_hint_in_config(raw_cfg)
    add(g_ok, True, f"⑨ {g_title}", g_detail)

    fp_ok, fp_warn, fp_title, fp_detail = _fallback_providers_panel(data)
    add(fp_ok, fp_warn, fp_title, fp_detail)

    sk_ok, sk_warn, sk_title, sk_detail = _display_skin_panel(data, raw_cfg)
    add(sk_ok, sk_warn, sk_title, sk_detail)

    sy_ok, sy_warn, sy_title, sy_detail = _phoenix_skin_yaml_panel(hermes)
    add(sy_ok, sy_warn, sy_title, sy_detail)

    MCP_TOOL_COUNT = 15  # 与 phoenix_v52/mcp_server.py 中 @mcp.tool 数量一致；改代码时请同步

    gate_core_fail = sum(
        1 for icon, _, _, is_core in results if is_core and icon == "✗"
    )

    n = len(results)
    ok_n = sum(1 for icon, _, _, _ in results if icon == "✓")

    print("")
    print("╔══════════════════════════════════════════════════════════╗")
    print("║     小爷的不死鸟 · Iris（伊里斯）· 安装融合体检            ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print("")
    print("【本次体检基准路径】（合并 MCP / 看 config 都以这里为准；与 Hermes 实际目录不一致会导致「装上了但对话里没有」）")
    print(f"  HERMES_HOME = {hermes}")
    print(f"  config.yaml = {cfg}")
    print(f"  phoenix_v52 项目 = {pkg}")
    print("")
    print(f"本体检共 {n} 个板块；当前「✓」通过 {ok_n} 项。（✓=已就绪；!=建议处理；✗=需尽快处理）")
    print("")
    print("【说明】上表由 **一键安装 / 全栈编排** 自动打印，**不需要**您再去终端执行其它检测脚本。")
    print("")
    print(f"MCP 卫星侧共 {MCP_TOOL_COUNT} 个工具能力点（以本包为准）；Hermes 重启后才会出现在对话里。")
    print("")
    for icon, title, detail, is_core in results:
        tag = " 〈融合关口〉" if is_core else ""
        print(f"  [{icon}] {title}{tag}")
        print(f"      → {detail}")
        print("")

    if profile.is_file():
        try:
            meta = json.loads(profile.read_text(encoding="utf-8"))
            mode = meta.get("mode", "?")
            print(f"  向导记录模式: {mode}（见 {profile}）")
            print("")
        except json.JSONDecodeError:
            pass

    bad_n = sum(1 for icon, _, _, _ in results if icon == "✗")

    print("┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓")
    if gate_core_fail == 0:
        print("┃  【融合关口】②③④⑤ 全部通过：MCP 配置 + 二进制 + venv 已对齐本机。          ┃")
    else:
        print(f"┃  【融合关口】失败：有 {gate_core_fail} 项核心未通过（见上表 〈融合关口〉）。              ┃")
        print("┃  常见原因：Hermes 从源码/工作区启动，配置根不是 ~/.hermes。请先确认 Hermes 实际   ┃")
        print("┃  使用的目录，再执行： export HERMES_HOME='该目录' 后重新跑一键或 repair 脚本。     ┃")
    print("┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛")
    print("")

    if bad_n == 0 and ok_n == n:
        print("—— 小结：融合情况良好。请 **重启 Hermes / gateway**，再在对话里试一句「你好」验收。")
    elif bad_n == 0:
        print(
            "—— 小结：**安装主链路已完成**（无 ✗）。上表「!」为**建议项**（如可选 GA、"
            "`fallback_providers` 格式等），可按需改配置；**重启 Hermes** 后即可正常试聊，改完再跑本脚本复查。"
        )
    elif ok_n >= n // 2:
        print("—— 小结：存在 **✗** 需尽快处理。请按上表逐项修完后 **重启 Hermes**；编排脚本可再跑一遍以复查。")
    else:
        print("—— 小结：多项未就绪，**尚未算安装完成**。请先补齐 ✗ 项，避免学员以为装好了其实 MCP/Key 未接上。")

    print("")
    print("（售后 / 讲师如需本机复查：python3 " + str(Path(__file__).resolve()) + "）")
    print("")
    loose = os.environ.get("PHOENIX_LOOSE_POST_INSTALL", "").strip().lower() in (
        "1",
        "true",
        "yes",
    )
    strict = os.environ.get("PHOENIX_STRICT_POST_INSTALL", "").strip().lower() in (
        "1",
        "true",
        "yes",
    )
    # 默认：融合关口（②③④⑤）任一 ✗ → 返回 1，让 install_one_click 整体失败，避免学员误以为已接上卫星。
    # PHOENIX_LOOSE_POST_INSTALL=1：恢复旧行为（不因关口失败退出；仅 CI/排障时用）。
    # PHOENIX_STRICT_POST_INSTALL=1：任一 ✗ 即失败（比关口更严）。
    if loose:
        if strict and bad_n > 0:
            return 1
        return 0
    if strict and bad_n > 0:
        return 1
    if gate_core_fail > 0:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
