# Hermes × 不死鸟 — **纯使用说明**（macOS · Iris）

> 你已按 **`README_安装_Mac专用.md`** 装完 **大脑 V5.1.3 + V5.2 MCP**，并已 **重启 Hermes**。本文只讲 **怎么用**，不讲解压命令。

## 1. 三个东西各管什么

| 名字 | 干什么 |
|------|--------|
| **Hermes Agent** | 宿主：对话、默认模型、通道（TUI 等）、是否启用 MCP。 |
| **不死鸟大脑 V5.1.3** | **脑**：五档手动路由、口令、确认、`switch_model`、记忆、自愈（在 `$PHOENIX_HOME`，通常 `~/.hermes/phoenix`）。 |
| **Phoenix V5.2（Iris MCP）** | **手**：文件 / 终端 / 浏览器桥等工具；模型在对话里 **决定调用** 才会走 MCP。 |

## 2. 安装向导里你选的路由

| 选择 | 日常怎么用 |
|------|------------|
| **[1] 单默认模型** | Hermes 里 **固定一个默认模型**；日常直接聊，**不必**发 `/深度`。至少一把 **与该渠道一致** 的 Key。 |
| **[2] 五档全路由** | 日常仍用默认模型；需要高档时发 **精确口令**（见下节）。多档多 Key 必须与 V5.1.3 INSTALL **逐档对齐**。 |

向导记录见 **`~/.hermes/phoenix_install_profile.json`**；更细说明见 **`~/.hermes/Iris_路由使用提示.txt`**（装完自动生成）。

### 2.1 单模型装好后要测「五档」

1. **登记改五档**：在 `phoenix_v52` 目录下执行  
   `python3 scripts/setup_keys_optional.py`  
   提示时选 **`2` 五档路由**（会更新 `phoenix_install_profile.json` 与终端说明）。  
2. **大脑侧对齐**：高档口令（如 **`/深度`**）用的 **模型 id / Base URL / Key** 必须与 **V5.1.3 安装问卷**（或 `~/.hermes/phoenix` 里已生成的档配置）一致；若当时走的是「简化问卷」，高档可能已是内置默认 id，可直接在 Hermes 里试 **`/深度`** + 正文，看是否弹出确认并切模。  
3. **验收**：行首精确口令（见下节）、点确认、看回复是否来自高档模型。

## 3. 五档口令 — 每一档怎么用（与 Hermes 融合）

**铁律**：口令必须出现在消息 **行首**（前面不要加别的字）；自然语言「请深度分析」**不会**自动升档。

| 口令 | 含义（产品档） | 在 Hermes 里你怎么用 |
|------|----------------|----------------------|
| **`/深度`** + 正文 | 深度档 | 输入后一般先 **确认框** → 确认 → 才切到该档模型执行 → 结束后 **回默认模型**。 |
| **`/大神`** + 正文 | 大神档 | 同上。 |
| **`/真神`** + 正文 | 真神档 | 同上。 |

**日常档（daily）**：不发上述口令 → 使用 Hermes **当前默认模型**。

**medium 档**：以你装的大脑包与 `phoenix_open` 为准；多数新人场景 **只碰 daily + 三口令** 即可。

### 3.1 与 Hermes 的「融合」指什么？

1. 你在 **Hermes** 里说话、选模型、看回复。  
2. **大脑插件**拦截文本，识别是否 **精确口令**，走确认与 **`switch_model`**（Hermes API）。  
3. 若对话里模型要调 **不死鸟 MCP 工具**，Hermes 会拉起 **`phoenix-v52-mcp`**（已在 `~/.hermes/config.yaml` 里合并）。

## 4. MCP 工具什么时候会出现？

装完且 **重启 Hermes** 后，由 **当前模型与工具策略** 决定是否调用 **`phoenix_v52_*`** 工具。你可以在说明里要求模型：「先调用 phoenix_v52_version」做自检（若客户端支持）。

## 5. 皮肤展示（无日期）

- **顶栏**：`Hermes × Phoenix🔥Iris`  
- **会话区短标**：`Phoenix🔥Iris`  

定稿见 **`~/.hermes/hermes_skin_branding_SPEC.txt`**；填入 Hermes 皮肤 YAML 的字段名以你本机 Hermes 版本为准（白话说明见 `phoenix_v52/docs/白话_Hermes皮肤YAML与apply脚本第二棒.md`）。

## 6. 出问题先看什么

| 现象 | 先看 |
|------|------|
| 一直转、HTTP 429 | `phoenix_v52/docs/TROUBLESHOOTING_429_轮空与恢复路径.md` 或 zip 内短提示 `Iris_TROUBLESHOOTING_API_429_zh.txt` |
| MCP 没反应 | 融合体检、`config.yaml` 里 `mcp_servers.phoenix_v52`、是否重启 Hermes |
| 五档不生效 | 是否 **行首精确口令**、是否已确认、INSTALL 里 Key/BaseURL/模型 id 是否成套 |
| 主模型挂了却**从不**切备用渠道 | `config.yaml` 顶层 **`fallback_providers`**：勿写字符串列表；须 `{provider, model}` 字典链。见 **`phoenix_v52/docs/HERMES_fallback_providers_格式约定.md`**；装完体检 **⑩** 会提示 |

---

*PHOENIX · Iris（伊里斯）— 仅 macOS 使用说明。*
