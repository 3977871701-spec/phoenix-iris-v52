# Iris 学员版 · 安装验收对照表

> **给讲师 / 售后用。** 学员正常路径是：**双击安装 → 等终端跑完 → 打开 Hermes**。  
> 安装器已在 **`install_one_click.sh` 末尾自动运行 `post_install_status.py`**（融合体检 ①～⑫），**不要求学员**再执行下文中的 bash 命令。  
> 下文供人工排查「装完仍不对」时逐项对照；可选脚本仅供你方复现环境。

**默认前提**：Hermes 配置根为 `~/.hermes`。若学员从源码树启动且 `HERMES_HOME` 不同，所有路径改成 **`$HERMES_HOME/...`**。

---

## 一、学员路径（零额外命令）

安装窗口里会自动出现 **「小爷的不死鸟 · Iris · 安装融合体检」** 大表（`post_install_status.py`），看 **有无 ✗** 即可。  
**⑪⑫** 为 **display.skin** 与 **`skins/phoenix.yaml`**，与「皮肤有没有换成不死鸟」直接相关。

---

## 二、一条命令（仅讲师 / 售后 / CI）

在 **解压出的 `phoenix_v52` 的上级** 或 `phoenix_v52` 内执行（路径按你解压位置改）：

```bash
export PHOENIX_V52_PKG="/你的路径/phoenix_v52"
bash "$PHOENIX_V52_PKG/scripts/verify_student_iris_install.sh"
```

未设 `PHOENIX_V52_PKG` 时，脚本假定 **`verify_student_iris_install.sh` 的上一级目录就是 `phoenix_v52` 根**（与仓库布局一致）。

若 Hermes 配置不在默认目录：

```bash
export HERMES_HOME="/你的/hermes配置根"
export PHOENIX_V52_PKG="/你的路径/phoenix_v52"
bash "$PHOENIX_V52_PKG/scripts/verify_student_iris_install.sh"
```

终端里 **`[FAIL]` 为 0** 表示「文件与配置链路」对齐；**`[!!]`** 为建议项（可选文件或需人工看一眼 YAML）。

---

## 三、与安装器写入项一一对照（讲师打勾用）

| # | 验收点 | 怎么在本机确认 | 期望 |
|---|--------|----------------|------|
| A | Hermes 用户目录 | 访达或 `ls -la ~/.hermes` | 目录存在 |
| B | 全局配置 | `test -f ~/.hermes/config.yaml` | 存在 |
| C | 当前皮肤 | `grep -E 'skin:\\s*phoenix' ~/.hermes/config.yaml` | 能匹配到 `skin: phoenix` |
| D | Phoenix 皮肤文件 | `head -20 ~/.hermes/skins/phoenix.yaml` | 含 `branding.agent_name`，文案为定稿 **Hermes × Phoenix🔥Iris**（或你们允许的 `x` / `\|` 变体） |
| E | 皮肤定稿（给人看） | `test -f ~/.hermes/hermes_skin_branding_SPEC.txt` | 一键向导跑过后通常有；仅大脑 install 可能没有 |
| F | 路由提示 | `test -f ~/.hermes/Iris_路由使用提示.txt` | 五档向导后常见 |
| G | MCP 卫星 | `grep phoenix_v52 ~/.hermes/config.yaml` | 出现 `phoenix_v52:` 段 |
| H | MCP 可执行路径 | 打开 `config.yaml` 里 `command:` 指向的文件 | 指向解压目录下 `.venv/bin/phoenix-v52-mcp` 且文件存在 |
| I | 不死鸟大脑 | `test -f ~/.hermes/phoenix/doctor.py` | 大脑 `install.sh` 已执行 |
| J | 项目虚拟环境 | `test -x phoenix_v52/.venv/bin/phoenix-v52-mcp` | 一键里已创建 MCP 入口 |

**Hermes 界面（与 A～D 对应）**：

| # | 验收点 | 期望 |
|---|--------|------|
| UI-1 | 顶栏 / 欢迎区品牌 | 与 **`~/.hermes/skins/phoenix.yaml`** 里 `branding` 一致（定稿见 **`hermes_skin_branding_SPEC.txt`**） |
| UI-2 | 界面里的 `v0.12.x` 一类 | 多为 **Hermes 客户端自身版本**，**不必**与 Iris zip 版本同号；以文件 D 为准判断是否换皮成功 |
| UI-3 | 对话里 MCP 工具 | 重启 Hermes 后，应能看到 **phoenix_v52** 相关工具（与 G、H 一致） |

---

## 四、与 `post_install_status.py` 板块对应

一键结束时会自动跑 **`python3 phoenix_v52/scripts/post_install_status.py`**（融合体检）。其 **①～⑫** 与上表对应关系大致为：

- ①② → 表 A、B  
- ③④ → 表 G、H  
- ⑤ → 表 J（脚本里 `PHOENIX_V52_PKG` 指向的 `phoenix_v52`）  
- ⑥⑦⑧⑨⑩ → Key、安装档案、大脑目录、GA、`fallback_providers` 等（详见该脚本终端输出）  
- **⑪⑫** → 表 C、D（**display.skin** 与 **`skins/phoenix.yaml`**，皮肤是否落地）

讲师 / 售后若需在无「一键」环境下复跑融合体检：

```bash
export PHOENIX_V52_PKG="/你的路径/phoenix_v52"
python3 "$PHOENIX_V52_PKG/scripts/post_install_status.py"
```

---

## 五、仍不对时优先查的三件事

1. **`HERMES_HOME` 是否就是 Hermes 正在读的那套**（开发目录启动时常不一致）。  
2. **是否完全退出 Hermes 再打开**（否则仍缓存旧皮肤）。  
3. **zip 是否为本轮打包**（旧 zip 里皮肤 YAML 可能仍是旧文案）。
