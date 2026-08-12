#!/usr/bin/env python3
"""安装期引导：Key +「单模型兜底 vs 五档全路由」二选一（小爷的不死鸟话术）。

- 写入 ~/.hermes/.env（追加）
- 写入 ~/.hermes/phoenix_install_profile.json

若环境变量 PHOENIX_SKIP_KEY_WIZARD=1 则直接退出（CI / 无人值守）。
"""
from __future__ import annotations

import json
import os
import platform
import subprocess
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_KEYS = [
    ("OPENAI_API_KEY", "OpenAI"),
    ("ANTHROPIC_API_KEY", "Anthropic"),
    ("GOOGLE_API_KEY", "Google AI"),
    ("DEEPSEEK_API_KEY", "DeepSeek"),
    ("MOONSHOT_API_KEY", "Moonshot"),
    ("MINIMAX_API_KEY", "MiniMax"),
]

PHOENIX_ENV_KEYS = ("PHOENIX_DAILY_API_KEY", "PHOENIX_PREMIUM_API_KEY", "PHOENIX_FALLBACK_API_KEY")


def _skip_wizard() -> bool:
    return os.environ.get("PHOENIX_SKIP_KEY_WIZARD", "").strip() in ("1", "true", "yes", "YES")


def _parse_dotenv_keys(path: Path) -> dict[str, str]:
    """读 ~/.hermes/.env 的简单 KEY=value（不处理续行，够安装向导用）。"""
    out: dict[str, str] = {}
    if not path.is_file():
        return out
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#") or "=" not in s:
            continue
        k, _, v = s.partition("=")
        k = k.strip()
        v = v.strip().strip('"').strip("'")
        if k:
            out[k] = v
    return out


def _env_nonempty(ev: dict[str, str], key: str) -> bool:
    return bool((ev.get(key) or "").strip())


def _menu_key_entries() -> list[tuple[str, str]]:
    """按需选厂商或自填变量名；可多次添加，输入 0 结束。"""
    import getpass
    import re

    try:
        import readline  # noqa: F401
    except ImportError:
        pass

    pairs: list[tuple[str, str]] = []
    custom_no = len(DEFAULT_KEYS) + 1
    while True:
        print("")
        print("── 写入 ~/.hermes/.env（可选，按需添加；输入 0 结束）──")
        for i, (ek, lab) in enumerate(DEFAULT_KEYS, 1):
            print(f"  {i}  {lab}  [{ek}]")
        print(f"  {custom_no}  其它 / 三方聚合（自填环境变量名 + Key）")
        print("  0  结束，不再添加")
        print(
            "  ⚠ 选「其它」时：**这一行只填变量名**（如 MY_PROXY_API_KEY），"
            "下一行才是密钥；不要把 sk-… 粘在变量名上。"
        )
        try:
            sel = input("编号: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n已取消。")
            raise SystemExit(1) from None
        if sel == "0":
            break
        if sel and not sel.isdigit() and "sk-" in sel.lower():
            print(
                "  ⚠ 这串看起来像 **API Key**。本行只接受 **编号**（1–6、7、0）；"
                "要加三方 Key 请先键入 **7**，下一屏第一行填变量名、第二行再粘贴密钥。"
            )
            continue
        if sel == str(custom_no):
            try:
                name = input("  环境变量名（建议全大写+下划线，如 MY_PROXY_API_KEY）: ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\n已取消。")
                raise SystemExit(1) from None
            if not re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", name):
                if "sk-" in name.lower():
                    print(
                        "  ⚠ 你把 **Key 本体**填进「环境变量名」了。变量名只能是英文字母/数字/下划线，"
                        "例如 MY_PROXY_API_KEY；请重选 7 再试。"
                    )
                else:
                    print("  ⚠️ 变量名格式不对（须英文字母/数字/下划线），本条忽略。")
                continue
            try:
                raw = getpass.getpass("  Key（不回显，回车跳过本条）: ")
            except (EOFError, KeyboardInterrupt):
                print("\n已取消。")
                raise SystemExit(1) from None
            raw = (raw or "").strip()
            if raw:
                pairs.append((name, raw))
            continue
        if sel.isdigit() and 1 <= int(sel) <= len(DEFAULT_KEYS):
            ek, lab = DEFAULT_KEYS[int(sel) - 1]
            try:
                raw = getpass.getpass(f"  {lab}  [{ek}]（不回显，回车跳过本条）: ")
            except (EOFError, KeyboardInterrupt):
                print("\n已取消。")
                raise SystemExit(1) from None
            raw = (raw or "").strip()
            if raw:
                pairs.append((ek, raw))
            continue
        print("  ⚠️ 无效编号，请重输。")
    return pairs


def _collect_optional_hermes_keys(env_path: Path) -> list[tuple[str, str]]:
    """大脑已写 PHOENIX_* 时默认不刷厂商清单；否则用菜单选填或明确跳过。"""
    ev = _parse_dotenv_keys(env_path)
    has_phoenix = any(_env_nonempty(ev, k) for k in PHOENIX_ENV_KEYS)

    if has_phoenix:
        print("")
        print("── Hermes 侧「标准厂商变量名」（可选）──")
        print("已检测到 ~/.hermes/.env 里已有 **大脑写入的 PHOENIX_* Key**。")
        print("Phoenix 日常路由用 PHOENIX_*，**不必**再填一遍 OpenAI/MiMo 的 Key；下面只给 **还要** 让 Hermes/其它工具读 OPENAI_API_KEY 等标准名的人用。")
        try:
            add = input("是否仍要 **按需追加** 厂商或其它变量？(N/回车=跳过)  (y=打开菜单): ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\n已取消。")
            raise SystemExit(1) from None
        if add != "y":
            print("  ⏭ 已跳过，不再逐项问 OpenAI/Anthropic…")
            return []
        return _menu_key_entries()

    print("")
    print("── 未检测到 PHOENIX_*（可能跳过了大脑 Key 或 .env 未写入）──")
    print("请选：a=用菜单 **按需** 填常见厂商或三方变量名；b=全部跳过，装完再手改 ~/.hermes/.env（易轮空）。")
    try:
        ch = input("请选择 a / b（直接回车=a）: ").strip().lower()
    except (EOFError, KeyboardInterrupt):
        print("\n已取消。")
        raise SystemExit(1) from None
    if ch == "b":
        print("  已跳过；请务必稍后自行补全 Key。")
        return []
    return _menu_key_entries()


def _append_env(path: Path, lines: list[str]) -> None:
    if not lines:
        return
    prev = path.read_text(encoding="utf-8") if path.exists() else ""
    sep = "" if prev.endswith("\n") or prev == "" else "\n"
    block = "".join(lines)
    path.write_text(prev + sep + "# phoenix_v52 setup_keys_optional\n" + block, encoding="utf-8")


def _pkg_root() -> Path:
    return Path(__file__).resolve().parent.parent


def _full_route_aggregator_notice() -> None:
    """五档路由：提醒三方/聚合「一钥多模型」；可选 macOS 弹窗；再问是否已有聚合 Key 以切换话术。"""
    lines = (
        "【五档路由 · 配 Key 建议】",
        "  五档会用到多路模型，最容易配晕的是「一把 Key 一个厂商」来回切。",
        "  强烈建议：优先用 第三方聚合 / 中转（OpenAI 兼容），一把 API Key + 同一 Base URL 调度多模型。",
        "  大脑安装 [6/7] 若选「简化配置」(y)，只答 5 问；高档模型 id 与兜底 URL/Key 走安装器内置默认。",
        "",
    )
    print("")
    print("=" * 58)
    for ln in lines:
        print(ln)
    print("=" * 58)

    if platform.system() == "Darwin":
        title = "不死鸟 · Iris"
        msg = (
            "五档路由建议用第三方聚合 API：一把 Key 可调多模型；"
            "大脑安装选「简化配置」更省事。"
        )
        esc = msg.replace("\\", "\\\\").replace('"', '\\"')
        esc_t = title.replace("\\", "\\\\").replace('"', '\\"')
        try:
            subprocess.run(
                [
                    "osascript",
                    "-e",
                    f'display alert "{esc_t}" message "{esc}" as informational',
                ],
                check=False,
                capture_output=True,
                timeout=30,
            )
        except (OSError, subprocess.TimeoutExpired):
            pass

    try:
        agg = input(
            "你是否已有「一把可调多模型」的聚合/中转 Key？(y=是；N/回车=否): "
        ).strip()
    except (EOFError, KeyboardInterrupt):
        agg = ""

    if agg.lower().startswith("y"):
        print("")
        print("  → 有聚合：日常与高档 Base URL 填同一个根；DAILY / PREMIUM 两把 env 可同一把 Key。")
        print("    大脑 [6/7] 选「简化配置」时会自动把 PREMIUM 写成与日常相同 Key。")
        print("    模型 id 必须与控制台展示的名称 **逐字一致**。")
    else:
        print("")
        print("  → 没有聚合：先按 INSTALL **逐项** 配「日常」能聊，再补高档；本向导若已检测到 PHOENIX_* 则不会强制刷厂商清单。")


def _sync_skin_spec(hermes: Path) -> None:
    src = _pkg_root() / "packaging" / "hermes_skin_branding_SPEC.txt"
    if not src.is_file():
        return
    dst = hermes / "hermes_skin_branding_SPEC.txt"
    dst.write_text(src.read_text(encoding="utf-8"), encoding="utf-8")
    print(f"\n已复制 Hermes 皮肤文案定稿（无日期）→ {dst}")
    print("  顶栏定稿：Hermes × Phoenix🔥Iris   会话区定稿：Phoenix🔥Iris")
    print("  请按该文件交给皮肤/Hermes 配置同事填入实际皮肤字段。")


def _route_hint_body(mode: str) -> str:
    if mode == "full_route":
        return (
            "不死鸟 · Iris — 五档手动路由怎么用（装完请读）\n"
            "\n"
            "【皮肤两行定稿 · 不要写日期】\n"
            "  顶栏 / 最上面：Hermes × Phoenix🔥Iris\n"
            "  聊天区 / 输入框附近：Phoenix🔥Iris\n"
            "\n"
            "【五档口令 — 必须精确前缀】\n"
            "  · /深度 ……  → 高档「深度」档（先弹出确认，确认后才切换模型）\n"
            "  · /大神 ……  → 高档「大神」档\n"
            "  · /真神 ……  → 高档「真神」档\n"
            "  不要说「请深度分析」指望自动升档 —— 不会；必须打出 /深度 这种格式。\n"
            "\n"
            "【用完高档怎么回到日常】\n"
            "  一轮任务跑完后，插件会把模型切回你在 Hermes 里设的「默认模型」。\n"
            "  若仍卡住：重启 Hermes；并检查 V5.1.3 INSTALL 里每一档的 Key / Base URL / 模型 id 是否成套。\n"
            "\n"
            "【429 / 一直转】\n"
            "  见 phoenix_v52/docs/TROUBLESHOOTING_429_轮空与恢复路径.md\n"
            "  或 zip 根 Iris_TROUBLESHOOTING_API_429_zh.txt\n"
        )
    return (
        "不死鸟 · Iris — 单默认模型路由（您当前选择）\n"
        "\n"
        "【皮肤两行定稿 · 不要写日期】\n"
        "  顶栏：Hermes × Phoenix🔥Iris   会话区：Phoenix🔥Iris\n"
        "\n"
        "【怎么用】\n"
        "  在 Hermes 里固定好「默认模型」，日常对话都用它；不必发 /深度 等口令。\n"
        "  若仍超时：检查默认模型与 ~/.hermes/.env 里 Key 是否同一渠道。\n"
        "\n"
        "【以后想玩五档】\n"
        "  按 V5.1.3 INSTALL 配齐 model_tiers 与多 Key 后，可再运行安装向导选 [2]，或自行改配置。\n"
    )


def _write_route_hint(hermes: Path, mode: str) -> None:
    p = hermes / "Iris_路由使用提示.txt"
    p.write_text(_route_hint_body(mode), encoding="utf-8")
    print(f"\n已写入可随时打开的说明: {p}")


def _write_profile(hermes: Path, mode: str, has_key: bool) -> None:
    p = hermes / "phoenix_install_profile.json"
    data = {
        "wizard_version": 2,
        "brand_zh": "小爷的不死鸟",
        "codename_en": "Iris",
        "codename_zh": "伊里斯",
        "mode": mode,
        "has_any_api_key": has_key,
        "written_at": datetime.now(timezone.utc).isoformat(),
        "note_zh": "single_model=单默认模型路由，其它不死鸟能力不变；full_route=五档手动路由，多 Key/第三方 API",
        "skin_header_zh": "Hermes × Phoenix🔥Iris",
        "skin_chat_tag_zh": "Phoenix🔥Iris",
    }
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"\n已写入安装档案（大脑可读可忽略）: {p}")


def _has_any_known_key(ev: dict[str, str]) -> bool:
    if any(_env_nonempty(ev, k) for k in PHOENIX_ENV_KEYS):
        return True
    for k, _ in DEFAULT_KEYS:
        if _env_nonempty(ev, k):
            return True
    return False


def main() -> int:
    if _skip_wizard():
        print("已设置 PHOENIX_SKIP_KEY_WIZARD，跳过 Key / 路由向导。")
        return 0

    hermes = Path.home() / ".hermes"
    hermes.mkdir(parents=True, exist_ok=True)
    env_path = hermes / ".env"

    print("")
    print("╔══════════════════════════════════════════════════════════╗")
    print("║      小爷的不死鸟 · Iris（伊里斯）· 安装引导（路由二选一） ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print("")
    print("您好，这里是不死鸟的安装向导。")
    print("")
    print("先说一句实在的：很多人装完以为结束了，其实 MCP 没并进 Hermes、或 Key 没接上，就会「轮空」、一直超时。")
    print("装完本向导后，还会自动跑一次「融合体检」，逐项告诉您哪些接口没接好。")
    print("")
    print("【两段分工 — 不是「对接两遍」】")
    print("  · **[6/7]**：配 **Phoenix 大脑**（config + 多为 PHOENIX_*）；不死鸟路由、插件主要认这套。")
    print("  · **本向导**：① 选 **[1] 单路由 / [2] 五档** 做登记（写档案与说明）；② **可选** 给 Hermes 补 OPENAI_* 等「标准变量名」。")
    print("  · 若 .env 里 **已有** 大脑写入的 PHOENIX_* Key：默认 **不再** 逐项刷 OpenAI/Anthropic…；只有当你还要 Hermes **直连**某厂商或自填三方变量名时，才用 **数字菜单** 按需加。")
    print("")
    print("── 请您只选一种「路由」用法（其它功能：手脚 MCP、预算审计等，都不变；差别主要在模型怎么接、接几把 Key）──")
    print("")
    print("  [1] 单路由 · 单一默认模型（推荐给新人）")
    print("      · 含义：您在 Hermes 里 **固定一个默认模型**，整段对话主要就用它，相当于「单条车道」。")
    print("      · Key：若大脑 [6/7] 已写入 PHOENIX_*，本步 **默认不再** 逼你填厂商清单；无 PHOENIX_* 时用菜单 **至少** 补一把或与默认模型同渠道的 Key。")
    print("      · 说明：**不是**关掉不死鸟，只是不折腾五档口令切档；先稳定能聊，再玩高级。")
    print("")
    print("  [2] 五档路由模式（完整不死鸟手动挡）")
    print("      · 含义：开启不死鸟 **五档手动路由**（如 /深度 等口令切档，以 V5.1.3 文档为准）。")
    print("      · 温馨提示：通常要准备 **多把 Key**（各档可能不同厂商），以及可能的 **第三方 / 中转 API**；")
    print("        请一定按 **V5.1.3 安装说明** 把每一档的 Key、Base URL、模型名 **对齐**，混挂会超时。")
    print("")
    print("（安装结束后仍可在 Hermes / 大脑配置里改模式。）")
    print("")

    while True:
        try:
            choice = input("请按键：1 = 单默认模型   2 = 五档路由（直接回车默认 1）: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n已取消。")
            return 1
        if choice in ("", "1"):
            mode = "single_model"
            break
        if choice == "2":
            mode = "full_route"
            break
        print("请输入 1 或 2。")

    if mode == "single_model":
        print("")
        print("── 您选择了 [1] 单路由 · 单一默认模型 ──")
        print("  ① Hermes 里设好 **默认模型**；② 若出现 Key 菜单，只在你 **还要** 补 Hermes 标准变量名时才选；③ 重启 Hermes 试「你好」。")
        print("")
        pairs: list[tuple[str, str]] = []
        while True:
            pairs = _collect_optional_hermes_keys(env_path)
            ev = _parse_dotenv_keys(env_path)
            if pairs or _has_any_known_key(ev):
                break
            print("")
            print("⚠️  当前 ~/.hermes/.env 里还没有 PHOENIX_* 或任一常见厂商 Key，极易轮空。")
            try:
                cont = input("仍跳过？请输入大写 YES；其它键重新选填: ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\n已取消。")
                return 1
            if cont == "YES":
                pairs = []
                break
    else:
        _full_route_aggregator_notice()
        print("")
        print("── 您选择了 [2] 五档路由模式 ──")
        print(
            "  ℹ **本向导为什么没再要 URL / 三方 Key：** 前面大脑 **[6/7]** 已走 Hermes 对齐，"
            "日常 **Base URL** 与 **PHOENIX_*** 写在 `~/.hermes/.env`；高档默认模型 id 用安装器内置值。"
            "若你的三方与当前 Hermes 默认**不是同一条线**，请手改 `.env` + `~/.hermes/phoenix` 下大脑配置，或重装大脑 [6/7] 选**完整问卷**逐项填。"
        )
        print("请把 V5.1.3 自带的 INSTALL 打开放在手边，按表格 **逐档** 配齐 Key 与 Base URL。")
        print("小爷再叮嘱一句：**渠道名、API 地址、模型 id** 必须是一套里对齐的，不要张冠李戴。")
        print("")
        print("【五档怎么用 — 装完前先看这几句】")
        print("  ① 日常聊天：不用口令，走 Hermes 里设的「默认模型」。")
        print("  ② 要升档：在消息里 **行首** 打精确前缀（空格算数，别在前面加字）：")
        print("       /深度   或   /大神   或   /真神   后面跟你的任务正文。")
        print("  ③ 会先弹出 **确认框**，点确认后才会真的切换高档模型；取消则不切。")
        print("  ④ 高档跑完会 **切回默认模型**；若卡住先重启 Hermes。")
        print("  ⑤ 自然语言「请深度分析」**不会**自动升档 —— 必须 /深度 这种格式。")
        print("")
        print("── 可选：给 Hermes 补「标准厂商变量名」──")
        print("大脑若已写入 PHOENIX_*，下面默认跳过；需要 OPENAI_* 等再按菜单追加。")
        print("")
        pairs = _collect_optional_hermes_keys(env_path)
        ev = _parse_dotenv_keys(env_path)
        if not pairs and not _has_any_known_key(ev):
            print("")
            print("⚠️  未检测到 PHOENIX_*，且本步也未写入任何 Key：请按 V5.1.3 INSTALL 或重新运行向导菜单补全，否则易轮空。")

    env_lines = [f"{k}={v}\n" for k, v in pairs]
    if env_lines:
        _append_env(env_path, env_lines)
        print(f"\n已追加到 {env_path}（请重启 Hermes / gateway）。")
    elif mode == "full_route":
        print("\n未修改 ~/.hermes/.env（本步未追加新行）；若大脑侧已配全亦可。")

    ev_final = _parse_dotenv_keys(env_path)
    has_any_key = _has_any_known_key(ev_final)

    _write_profile(hermes, mode, has_any_key)
    _sync_skin_spec(hermes)
    _write_route_hint(hermes, mode)

    if mode == "single_model" and has_any_key:
        print("")
        print("✓ 已检测到至少一把可用 Key（PHOENIX_* 或菜单写入）。若仍超时，请核对：Hermes 默认模型 ↔ 渠道是否一致。")

    print("")
    print("── 接下来：小爷的不死鸟 · 安装融合体检（自动扫描）──")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
