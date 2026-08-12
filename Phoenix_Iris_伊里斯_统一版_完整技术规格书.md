# 不死鸟 Phoenix · Iris（伊里斯）— 统一版完整技术规格书

> **浴火不灭，迭代永生。**  
> **Iris / 伊里斯**：统一交付代号（Delivery **r1**）。本文档把 **① Hermes 宿主**、**② Phoenix V5.1.3 大脑（`$PHOENIX_HOME`）**、**③ Phoenix V5.2.1 MCP 卫星（`phoenix-v52`）**、**④ Iris 桌面包（单 zip 编排）** 合订为 **一份** 可读总册：路径、职责、数据流、板块导图与安装路由。  
> **你只需以本文档为「当前架构总权威」**；若与零散 MD 冲突，以 **仓库内本文件 + `pyproject.toml` + `DELIVERY_MANIFEST.json`** 为准。

**与旧版规格书关系**：

| 文档 | 角色 |
|------|------|
| `Phoenix_V5.1.3_Technical_Specification.md`（你盘上的参考原件） | **大脑** 11 板块、路由铁律、Provider、记忆/自愈 **细则母本** |
| `Phoenix_V5.2_Technical_Specification.md`（本仓库） | **MCP 卫星** 模块与工具 **细则母本** |
| **本文档** | **Iris 统一视图**：三者如何拼在 **一个 zip** 里、谁先谁后、目录长什么样、**谁不负责什么** |

**路径约定**（全文通用）：

| 符号 | 含义 |
|------|------|
| `$HERMES_HOME` | 默认 `~/.hermes` |
| `$PHOENIX_HOME` | 大脑安装根，默认 `$HERMES_HOME/phoenix`（与 V5.1.3 规格一致） |
| **桌面包根** | Iris zip 解压后 **同时含** `bundled/` 与 `phoenix_v52/` 的那一层 |
| `$PHOENIX_V52_PKG` | 本仓库中 **`phoenix_v52` 项目根**（含 `pyproject.toml`） |
| `$PHOENIX_V52_DATA` | 卫星数据根，代码实现为 `~/.hermes/phoenix_v52`（见 `memory_ops.phoenix_v52_home`） |

**版本口径（Iris r1）**：

- **大脑**：V5.1.3 产品线，物理在 **`bundled/phoenix_v513/`**（zip 内；git 克隆常空）。  
- **MCP**：**5.2.1**（`pyproject.toml` / `phoenix_v52.__version__`）。  
- **Hermes**：独立安装，**不在** Iris zip 内。

---

## 目录

1. [一张图读懂 Iris](#1-一张图读懂-iris)
2. [Iris 桌面包物理结构](#2-iris-桌面包物理结构)
3. [安装与数据流路由](#3-安装与数据流路由)
4. [Phoenix V5.1.3 大脑 — 11 大板块与职责总表](#4-phoenix-v513-大脑--11-大板块与职责总表)
5. [路由系统（手动挡铁律）— 与 Iris 的关系](#5-路由系统手动挡铁律--与-iris-的关系)
6. [Phoenix V5.2.1 MCP 卫星 — 架构总览](#6-phoenix-v521-mcp-卫星--架构总览)
7. [MCP 进程内部结构](#7-mcp-进程内部结构)
8. [V5.2 模块详解（包内路径）](#8-v52-模块详解包内路径)
9. [预算 / 风险 / 审计](#9-预算--风险--审计)
10. [MCP 工具全表（15）](#10-mcp-工具全表15)
11. [GenericAgent 移植层（ga_port）](#11-genericagent-移植层ga_port)
12. [与 Hermes 的配置对接](#12-与-hermes-的配置对接)
13. [从用户输入到工具结果（端到端）](#13-从用户输入到工具结果端到端)
14. [落盘目录语义（大脑 vs 卫星）](#14-落盘目录语义大脑-vs-卫星)
15. [Iris 安装编排（脚本链与环境变量）](#15-iris-安装编排脚本链与环境变量)
16. [安装后融合体检（9 板块）](#16-安装后融合体检9-板块)
17. [跨平台与 Windows 专章摘要](#17-跨平台与-windows-专章摘要)
18. [安全审计要点](#18-安全审计要点)
19. [交付与质量门禁（防空 zip）](#19-交付与质量门禁防空-zip)
20. [文件结构双树](#20-文件结构双树)
21. [明确不包含（防误读）](#21-明确不包含防误读)
22. [附录：DELIVERY_MANIFEST 与文档索引](#22-附录delivery_manifest-与文档索引)
23. [脑内 Router 与子 Agent](#23-脑内-router-与子-agent)
24. [路由状态机详述（高档确认链）](#24-路由状态机详述高档确认链)
25. [五档模型如何配置（大模型绑定与 Key）](#25-五档模型如何配置大模型绑定与-key)
26. [安装向导双入口：单模型 vs 五档（代码与落盘）](#26-安装向导双入口单模型-vs-五档代码与落盘)
27. [记忆系统（大脑）：分层逻辑与落盘](#27-记忆系统大脑分层逻辑与落盘)
28. [自愈系统（大脑）：故障链与进化](#28-自愈系统大脑故障链与进化)
29. [「手」与「脑」：职责边界与协同时序](#29-手与脑职责边界与协同时序)
30. [MCP 落地验证、已知缺口与架构优化建议](#30-mcp-落地验证已知缺口与架构优化建议)

---

## 1. 一张图读懂 Iris

### 1.1 系统分层（ASCII）

```text
┌─────────────────────────────────────────────────────────────────────────────┐
│  用户（TUI / CLI / Gateway：飞书 / TG / …）                                     │
└───────────────────────────────┬─────────────────────────────────────────────┘
                                ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│  Hermes Agent（宿主）                                                         │
│  · 模型与工具策略                                                              │
│  · 可选：MCP 客户端 → 子进程 phoenix-v52-mcp                                   │
└───────────┬─────────────────────────────────────────────┬─────────────────┘
            │                                             │
            │  口令 / 确认 / switch_model                  │  tool_calls（MCP）
            ▼                                             ▼
┌───────────────────────────────┐         ┌───────────────────────────────────┐
│  Phoenix V5.1.3 大脑           │         │  Phoenix V5.2.1 MCP 卫星           │
│  $PHOENIX_HOME（插件等）        │         │  独立进程 · Budget/Risk/Ledger     │
│  11 板块：Core/Router/…       │         │  文件/终端/浏览器桥/截图/ADB/便签…    │
│  【路由：手动挡铁律】           │         │  【不参与路由】                     │
└───────────────────────────────┘         └───────────────────────────────────┘
            ▲                                             ▲
            │              Iris 单 zip 编排安装             │
            └──────────────────────┬──────────────────────┘
                                   │
                    ┌──────────────┴──────────────┐
                    │ 桌面包根                     │
                    │ bundled/phoenix_v513/       │
                    │ phoenix_v52/                │
                    └─────────────────────────────┘
```

### 1.2 Mermaid：Iris 交付与依赖

```mermaid
flowchart TB
  subgraph zip[Iris zip 内]
    root[桌面包根]
    bundled[bundled/phoenix_v513 大脑]
    v52[phoenix_v52 MCP 源码与脚本]
    launch[Iris_Install_* 英文入口]
    root --> bundled
    root --> v52
    root --> launch
  end
  subgraph user[学员机器]
    H[Hermes 已装]
    cfg[config.yaml MCP 段]
  end
  H --> cfg
  zip -->|解压 + 一键安装| user
  v52 -->|merge 脚本| cfg
```

---

## 2. Iris 桌面包物理结构

### 2.1 解压根必备（与 `bundled/README.txt` 一致）

```text
桌面包根/   （推荐名：不死鸟_Phoenix_Iris_r1 或 Phoenix_Iris_r1）
  不死鸟_Phoenix_Iris_r1_请先读.txt
  Iris_README.txt
  Iris_Install_Python_first.txt
  【START】新人只看这一页.md
  Iris_Install_Windows.bat
  Iris_Install_Windows_WSL.bat
  Iris_Install_macOS.command
  Iris_Install_Linux.sh
  bundled/
    phoenix_v513/          ← 完整 V5.1.3 释放树；含 install.sh|ps1|bat 之一
  phoenix_v52/             ← 本仓库；pyproject.toml version = 5.2.1
```

### 2.2 头尾对齐金线

| 检查项 | 失败＝禁止对外发 zip |
|--------|----------------------|
| `bundled/phoenix_v513` 存在且 **非空** | 空＝未执行 `prepare_iris_bundled_brain` |
| 含 `install.sh` / `install.ps1` / `install.bat` 之一 | `verify_iris_release_bundle.sh` 会验 |
| `phoenix_v52/pyproject.toml` 存在 | MCP 层完整 |

---

## 3. 安装与数据流路由

### 3.1 学员心智模型（三步）

1. **装 Hermes**（官方包，不在 Iris zip）。  
2. **解压 Iris zip**（7-Zip 推荐；入口文件名英文防乱码）。  
3. **按系统只点一条** `Iris_Install_*` → 内部调用 **`install_full_stack`**（先大脑后 V5.2）。

### 3.2 Mermaid：全栈安装编排

```mermaid
sequenceDiagram
  participant U as 用户
  participant L as Iris_Install_*
  participant F as install_full_stack
  participant B as bundled/phoenix_v513/install.*
  participant V as install_one_click / install.ps1
  participant M as merge_hermes_mcp_config
  U->>L: 双击/执行
  L->>F: 同目录 phoenix_v52
  F->>B: [1/3] 大脑安装
  B-->>F: ok
  F->>V: [2/3] V5.2 venv + pip + 向导 + 体检
  V->>M: 写入 mcp_servers.phoenix_v52
```

### 3.3 开发跳过大脑（仅本机）

环境变量 **`PHOENIX_IRIS_ALLOW_NO_BRAIN=1`** 时，`install_full_stack` 可跳过大脑步骤。**禁止**用于发给学员的 zip。

---

## 4. Phoenix V5.1.3 大脑 — 11 大板块与职责总表

> 下列路径以 **大脑发布包**（`$PHOENIX_HOME` 或 `bundled/phoenix_v513`）为根，与 **`Phoenix_V5.1.3_Technical_Specification.md`** 对齐。Iris **不负责**改写大脑源码，只负责 **把它放进 zip 并先执行安装脚本**。

| 板块 | 目录 | 职责一句话 |
|------|------|------------|
| ① Core | `core/` | 配置、状态、任务、`ProviderResolver`、`doctor` 校验绑定 |
| ② Router | `router/` | 意图/复杂度/子 Agent 等引擎；**高档可见行为以插件口令为准** |
| ③ Executor | `executor/` | 管道、压缩、熔断、技能加载、并行与子任务 |
| ④ Memory | `memory/` | 会话/抽取/结构化/图谱/日记/同步 |
| ⑤ Self-heal | `self_heal/` | 抗体、错误处理、故障卡、进化、统一维护 |
| ⑥ Integration | `integration/` | gateway、hermes_bridge、hooks、cron |
| ⑦ Security | `security/` | 审批、权限、token 追踪、护栏、加密 |
| ⑧ Adapt | `adapt/` | 版本适配扫描与报告 |
| ⑨ Sandbox | `sandbox/` | 沙箱执行 |
| ⑩ Workflow | `workflow/` | 工作流引擎 |
| ⑪ GitHub | `github/` | GitHub 集成客户端 |

### 4.1 大脑数据流（简图，与 V5.1.3 规格一致）

```text
用户文本 → Hermes → phoenix_full 拦截
    ├─ 日常 → 当前默认模型（不自动升档）
    └─ /深度 /大神 /真神 → 确认 → switch_model → Provider 链 → 回默认
         ↓
  Memory / Self-heal / Security …（按配置并行）
```

---

## 5. 路由系统（手动挡铁律）— 与 Iris 的关系

### 5.1 档位表（用户可见行为）

| 档位（逻辑名） | 用户触发 | 大脑侧行为（摘要） |
|----------------|----------|-------------------|
| **daily** | 普通消息（无精确前缀） | **不自动**升高档；用 Hermes **当前默认模型**跑完本轮 |
| **medium** | 预留 / 默认常关 | V5.1.3 产品口径：**避免旧版「误触发复活」**；以 `phoenix_open` 与插件为准 |
| **deep** | 用户发送 **`/深度`** + 正文 | 先 **确认 UI** → 用户确认后 **`switch_model`** → 该档 **primary→fallback→emergency** → 结束后 **切回默认模型** |
| **god** | **`/大神`** | 同上（档内模型链与 Key 绑定见 §25） |
| **super_god** | **`/真神`** | 同上；secondary 等是否启用以 **你装的大脑包内 `model_tiers` 与 INSTALL** 为准 |

**自然语言**（如「请深度分析」「帮我深度看看」）**不得**触发上述高档；必须是 **以斜杠开头的精确口令**（与 TUI 桥接说明见大脑包内 Hermes 相关文档）。**实现源**：`plugins/phoenix_full/`（安装后 `$HERMES_HOME/plugins/phoenix_full/`），**不在** `phoenix_v52` 本仓库。

### 5.2 路由「详细逻辑」—— 高档一条链（文字状态机）

```text
[Idle] 用户发来一行文本
   │
   ├─ 无待确认 且 文本以 /深度|/大神|/真神 精确开头？
   │       否 → 走日常：不调高档模型、不自动升档
   │       是 → [PendingConfirm] 返回确认框（此时还不调用高档模型）
   │
[PendingConfirm] 用户回复？
   ├─ 确认 → [Switching] 调用 Hermes switch_model + ProviderResolver 解析该档绑定
   │              → [Running] run_conversation 执行任务
   │              → 失败则档内 fallback / emergency（仍由大脑配置决定）
   │              → [RestoreDefault] 切回安装器/用户记录的默认模型
   ├─ 降级 / 取消 → 回到 [Idle]，不切换或按插件策略处理
   │
并行支路：Memory / Self-heal / Security 按配置介入（不改变「必须先确认再 switch」的铁律）
```

**与「子 Agent」关系**：子 Agent 路由（§23）解决的是 **任务分解、多角色并行** 等「执行结构」问题；**高档仍由前缀口令 + 确认 + switch_model 触发**，二者 **不能互相替代**。避免出现「子 Agent 自动帮你升档」的误读。

### 5.3 Provider 解析（防串 Key）— 与五档绑定的关系

大脑 **`core/provider_resolver.py`**（路径以 `$PHOENIX_HOME` 为准）根据 **`phoenix_open.providers`** 与 **`phoenix_open.model_tiers`** 建 **绑定表**：每一档的 **模型 id → base_url → api_key_env（或合规 key 字段）**。`doctor` 调用 **`validate_all()`** 并检查 `.env` 中引用变量非空。**五档要稳**：每一档的 **渠道 / Base URL / 模型 id** 必须 **成套对齐**；混挂（例如 MiniMax 渠道指到 DeepSeek URL）会表现为 **轮空、超时**（见 `docs/README_安装顺序_两种用户必看.md` 〇点六）。

### 5.4 Iris / V5.2 与路由的边界（再强调）

| 组件 | 是否参与「五档 / 口令 / switch_model」 |
|------|----------------------------------------|
| **V5.1.3 大脑 + phoenix_full** | **是**（唯一权威） |
| **Hermes 宿主** | **是**（执行 switch、加载插件、发起 MCP） |
| **V5.2 MCP** | **否**；仅在模型 **tool call** 时作为工具进程被调用 |

---

## 6. Phoenix V5.2.1 MCP 卫星 — 架构总览

```text
用户输入 → Hermes →（可选）MCP 客户端
              → phoenix-v52-mcp（stdio）
                    → Session：Budget + Ledger + default_cwd
                    → 各工具：_gate → 实现 → _ledger
                    → 本机资源 / GA 浏览器桥
              → 结果回 Hermes → 模型继续对话
```

**读图要点**：用户文本 **没有** 直达 MCP 的旁路；**必须经过 Hermes 的 MCP 调用链**。

---

## 7. MCP 进程内部结构

```text
phoenix_v52/mcp_server.py
    ├─ PhoenixV52MCPSession（session_state.py）
    │     ├─ BudgetGuard
    │     ├─ ActionLedger → $PHOENIX_V52_DATA/memory/action_ledger.jsonl
    │     └─ default_cwd → $PHOENIX_V52_DATA/workspace
    ├─ _gate(tool_name, vision, user_confirmed_high_risk)
    ├─ _ledger(...)
    └─ @mcp.tool() × 15
```

---

## 8. V5.2 模块详解（包内路径）

根：`$PHOENIX_V52_PKG/phoenix_v52/`（Python 包）。

| 路径 | 职责 |
|------|------|
| `automation/budget_guard.py` | 会话预算上限与 `check()` / `record_action()` |
| `automation/risk_policy.py` | `classify_action` / `requires_confirmation` |
| `automation/action_ledger.py` | JSONL 审计与脱敏 |
| `automation/auto_exec_loop.py` | Python 侧编排（非 MCP 主路径） |
| `automation/planner.py` | 短规划字典雏形 |
| `executor/file_ops.py` | 读/补丁/写、`expand_file_refs` |
| `executor/terminal_ops.py` | `code_run` / interrupt |
| `browser_bridge.py` | 懒加载 TMWebDriver；web_scan / web_execute_js |
| `desktop_ops.py` | 截图（Darwin screencapture / mss） |
| `adb_ops.py` | adb shell（高风险） |
| `memory_ops.py` | `phoenix_v52_home`、checkpoint、long_term 队列 |
| `skill_snapshot.py` | `crystallize_skill` → skills_journal |
| `formatting.py` | 输出格式化 |
| `agent_loop.py` | 预留子循环 |
| `session_state.py` | `PhoenixV52MCPSession` |
| `mcp_server.py` | FastMCP 与全部工具 |
| `ga_port/` | TMWebDriver、simphtml（MIT 移植） |

---

## 9. 预算 / 风险 / 审计

- **预算**：`max_actions`、`max_tokens_est`、`max_vision_calls`、`max_retries_same_step`；到顶后 **拒绝新工具**。  
- **风险**：HIGH+ 需 **`user_confirmed_high_risk=true`**（显式确认参数）。  
- **审计**：每条工具 JSONL；目标与摘要 **脱敏**。

**单工具通用逻辑**：

```text
请求 → _gate →（失败则 error JSON）→ record_action → 业务 → _ledger → 返回字符串
```

---

## 10. MCP 工具全表（15）

| 工具名 | 作用 | 风险要点 |
|--------|------|----------|
| `phoenix_v52_version` | 版本 | 低 |
| `phoenix_v52_budget_reset` | 重置预算 | 低 |
| `phoenix_v52_budget_snapshot` | 预算 JSON | 低 |
| `phoenix_v52_file_read` | 读文件 | 低 |
| `phoenix_v52_file_patch` | 块替换 | 中 |
| `phoenix_v52_file_write` | 写/追加 | 中 |
| `phoenix_v52_code_run` | 执行代码 | 中 |
| `phoenix_v52_interrupt_code_run` | 中断 | 低 |
| `phoenix_v52_web_scan` | 页扫描 | 中 |
| `phoenix_v52_web_execute_js` | 执行 JS | 中 |
| `phoenix_v52_update_working_checkpoint` | 短期便签 | 低 |
| `phoenix_v52_start_long_term_update` | 长期队列 | 低 |
| `phoenix_v52_crystallize_skill` | 技能流水 | 低 |
| `phoenix_v52_desktop_screenshot` | 截图（计 vision） | 中 |
| `phoenix_v52_adb_shell` | ADB | **高**（须确认参数） |

*Hermes 展示名可能带 `mcp_phoenix_v52_` 前缀；以函数名为准。*

---

## 11. GenericAgent 移植层（ga_port）

| 文件 | 说明 |
|------|------|
| `tm_webdriver.py` | 与 Chrome 扩展 WebSocket/HTTP 通信 |
| `simphtml.py` | 简化 DOM 与页内 JS |
| `THIRD_PARTY_NOTICES.md` | MIT 归属 |

依赖：`pip install -e ".[full]"`（见 `pyproject.toml` optional-dependencies）。

---

## 12. 与 Hermes 的配置对接

安装脚本 `scripts/merge_hermes_mcp_config.py` 合并：

```yaml
mcp_servers:
  phoenix_v52:
    command: "<venv 绝对路径>/phoenix-v52-mcp"
    args: []
```

Windows 使用 `Scripts\phoenix-v52-mcp.exe`。**改后必须重启 Hermes**。

---

## 13. 从用户输入到工具结果（端到端）

1. 用户消息进入 Hermes。  
2. 若使用高档口令：**先**经 V5.1.3 插件完成确认与 `switch_model`（与 MCP 无重复切模）。  
3. 模型决定调用 MCP → JSON-RPC 进 `phoenix-v52-mcp`。  
4. `_gate` → 业务 → `_ledger` → 返回字符串。  
5. Hermes 注入 tool 结果，模型继续生成自然语言。

---

## 14. 落盘目录语义（大脑 vs 卫星）

| 根 | 用途 |
|----|------|
| `$PHOENIX_HOME` | 大脑配置、记忆树、插件等（以大脑 `config.json` 为准） |
| `$PHOENIX_V52_DATA` = `~/.hermes/phoenix_v52` | **仅卫星**：`workspace/`、`memory/working_checkpoint.json`、`long_term_queue.jsonl`、`skills_journal.jsonl`、`action_ledger.jsonl` |

**原则**：卫星 **不写入** `$PHOENIX_HOME/config.json`，避免与大脑版本混淆。

---

## 15. Iris 安装编排（脚本链与环境变量）

| 脚本 | 作用 |
|------|------|
| `scripts/prepare_iris_bundled_brain.sh` / `.ps1` | 把已解压大脑同步到 `bundled/phoenix_v513` |
| `scripts/verify_iris_release_bundle.sh` | 打 zip 前校验 |
| `scripts/install_full_stack.sh` | Mac/Linux 全栈 |
| `scripts/install_full_stack.ps1` | Windows 全栈（**UTF-8 BOM**） |
| `scripts/install_one_click.sh` / `install.ps1` | 仅 V5.2 |
| `packaging/Iris_Install_*` | 学员一键入口 |

| 环境变量 | 含义 |
|----------|------|
| `PHOENIX_IRIS_ALLOW_NO_BRAIN=1` | 开发跳过大脑 |
| `PHOENIX_SKIP_KEY_WIZARD=1` | 跳过路由/Key 向导 |
| `PHOENIX_SKIP_POST_INSTALL=1` | 跳过融合体检 |
| `PHOENIX_INSTALL_NONINTERACTIVE=1` | Windows 非交互 |
| `PHOENIX_V52_PKG` | 指向项目根（体检用） |

---

## 16. 安装后融合体检（9 板块）

脚本：`scripts/post_install_status.py`。板块：① `~/.hermes` ② `config.yaml` ③ `mcp_servers.phoenix_v52` ④ `phoenix-v52-mcp` 路径存在 ⑤ `.venv` ⑥ `.env` Key ⑦ `phoenix_install_profile.json` ⑧ 大脑目录启发式 ⑨ GA 配置关键字。  
报告末尾强调 **MCP 工具 15 个** 需 **重启 Hermes** 后生效。

---

## 17. 跨平台与 Windows 专章摘要

- **macOS / Linux**：`install_full_stack.sh`；大脑 `install.sh`。  
- **Windows**：`install_full_stack.ps1`；大脑优先 `install.ps1` / `install.bat`；**若仅有 `install.sh`**，原生 Windows 全栈会失败 → 用 WSL 或补齐大脑 Windows 安装入口。  
- **编码**：`Iris_Install_*.bat` **无 BOM ASCII**；`*.ps1` **UTF-8 BOM**；解压 **7-Zip**。  
- **完整条款**：见 `docs/DELIVERY_Iris_伊里斯_统一交付包_完整安装说明.md` 第六节。

---

## 18. 安全审计要点

- 卫星 **不读取** 大脑 `api_key_env` 做自主切模。  
- 高风险工具 **必须**显式确认参数。  
- 审计日志脱敏；浏览器桥等同用户本机权限。

---

## 19. 交付与质量门禁（防空 zip）

- [ ] `prepare_iris_bundled_brain` 已执行  
- [ ] `verify_iris_release_bundle.sh` **通过**  
- [ ] zip 根已复制全部 `packaging/` 英文入口与 `请先读` / START  
- [ ] 排除 `__MACOSX`（Mac 默认压缩常带入）  
- [ ] 大脑 `install.ps1`（若有）为 **UTF-8 BOM**

---

## 20. 文件结构双树

### 20.1 Iris 桌面包（解压根）

见 **§2.1**。

### 20.2 `phoenix_v52` 仓库（MCP 项目根）

```text
phoenix_v52/
├── pyproject.toml              # version 5.2.1
├── DELIVERY_MANIFEST.json
├── Phoenix_V5.2_Technical_Specification.md
├── Phoenix_Iris_伊里斯_统一版_完整技术规格书.md   ← 本文档
├── README.md
├── install_windows.bat
├── packaging/                   # Iris 英文入口源文件
├── scripts/                     # 全栈 / 一键 / prepare / verify / merge / 向导 / 体检
├── docs/                        # DELIVERY / START / iris_atlas 等
├── bundled/README.txt
├── phoenix_v52/                 # Python 包
└── tests/
```

---

## 21. 明确不包含（防误读）

- Iris zip **不含** Hermes 安装包。  
- V5.2 **不实现** V5.1.3 级自动五档路由。  
- **不整包合并** Goose 等第三方 Agent 仓库（仅有 GA 浏览器栈 MIT 文件）。

---

## 22. 附录：DELIVERY_MANIFEST 与文档索引

- **`DELIVERY_MANIFEST.json`**：`delivery_id`、`components`、`primary_entrypoints`、`release_preflight`。  
- **图册分册**（更细的路由表）：`docs/iris_atlas/IRIS_ATLAS_00` … `09`。  
- **安装长文**：`docs/DELIVERY_Iris_伊里斯_统一交付包_完整安装说明.md`。  
- **大脑母本**：`Phoenix_V5.1.3_Technical_Specification.md`（逐文件级 Router/Core 等以大脑 release 或盘上原件为准）。

---

## 23. 脑内 Router 与子 Agent

> **源码位置**：下列文件在 **大脑包** `$PHOENIX_HOME`（或 zip 内 `bundled/phoenix_v513/`）下，**不在** `phoenix_v52` MCP 仓库。下表与 `Phoenix_V5.1.3_Technical_Specification.md` §3 ② Router 一致，便于你对照打开真代码。

### 23.1 Router 目录职责（文件级）

| 路径（相对大脑根） | 职责摘要 |
|--------------------|----------|
| `router/engine.py` | 路由引擎主逻辑：意图、复杂度、与执行链衔接 |
| `router/router.py` | 路由入口封装 |
| `router/intent_classifier.py` / `llm_classifier.py` | 意图 / LLM 分类 |
| `router/query_complexity.py` / `complexity_assessor.py` | 查询复杂度评估 |
| `router/gatekeeper.py` | 准入与门控 |
| `router/model_registry.py` | 模型注册表（与全局 `phoenix_open` 协同） |
| `router/specialized_agents.py` / `unified_search.py` | 专用 Agent、统一搜索 |

**V5.1.3 产品说明（防误读）**：用户可见的 **「高档切换」** 以 **`plugins/phoenix_full` 的精确口令 + `phoenix_open` + `switch_model`** 为准；Router 子系统用于 **复杂任务分解、兼容与扩展**，**不替代**「无口令就自动升档」——**daily 不自动升高档**仍是铁律。

### 23.2 子 Agent（Subagent）在体系里干什么？

| 路径（相对大脑根） | 职责摘要 |
|--------------------|----------|
| `router/subagent_router.py` | 子任务 / 子 Agent 路由：把大任务拆给子通道或子角色 |
| `router/subagent_model_router.py` | 子 Agent **用哪类模型** 的绑定与切换（与主会话模型策略配合） |
| `router/unified_subagent.py` | 统一子 Agent 封装 |

**与「五档」区别**：

- **五档**：用户显式 **`/深度`** 等 → **主会话** 换到 deep/god/super_god 对应模型链。  
- **子 Agent**：大脑内部 **把任务拆给并行或从属执行体**（可能仍是同一 Hermes 进程内逻辑，依实现版本而定），用于 **复杂流水线**，不是给用户多一条「免口令升档」的捷径。

**你在本仓库看不到子 Agent 实现**：排查子 Agent 行为请 **直接打开 `$PHOENIX_HOME/router/*.py`** 或你 `bundled/phoenix_v513` 里同名文件。

---

## 24. 路由状态机详述（高档确认链）

本节把 §5.2 再落到 **可对照代码的模块分工**（仍以大脑为准）：

| 步骤 | 谁负责 | 读者在代码里看什么 |
|------|--------|-------------------|
| 1. 拦截用户原文 | `phoenix_full` | Monkey-patch / pre_gateway 一类入口（以大脑包为准） |
| 2. 匹配前缀、生成确认态 | 插件 + Router 辅助 | 确认文案与状态机变量 |
| 3. 用户点确认 | Hermes UI / Gateway | 事件回到插件 |
| 4. `switch_model` | Hermes + 大脑配置 | 模型 id 必须变成该档 **primary** |
| 5. Provider 解析 | `core/provider_resolver.py` | `base_url` + `api_key_env` 必须成套 |
| 6. 执行 | `executor/` 管道 | 高档任务仍走执行器 |
| 7. 失败降级 | `model_tiers` 内 fallback / emergency | 与信用/成本监控可联动 |
| 8. 回切默认 | 插件保存的默认模型快照 | 避免「卡在高档模型」 |

**TUI 注意**：斜杠指令在部分通道需 **`tui_gateway` 桥接**（见大脑包内 `HERMES_TUI_与不死鸟斜杠指令.md` 一类文档）；否则用户以为发了 `/深度` 实际未进插件。

---

## 25. 五档模型如何配置（大模型绑定与 Key）

### 25.1 配置权威在哪？

| 层级 | 路径 | 内容 |
|------|------|------|
| Phoenix 权威 JSON | `$PHOENIX_HOME/config.json` | **`phoenix_open.model_tiers`**：每档 **primary / fallback / emergency** 模型 id 与 provider 引用；**`phoenix_open.providers`**：各 provider 的 **`base_url`、`api_key_env`** 等 |
| Hermes 全局 | `$HERMES_HOME/config.yaml` | `model.*`、压缩、检查点、**`phoenix.fallback`** 等（以安装器写入为准） |
| 密钥 | `$HERMES_HOME/.env` | 各 `*_API_KEY`；向导可把常用 Key 追加进来（见 §26） |

### 25.2 「大模型怎么设定」— 操作层面清单

1. **选定每个 logical tier**（daily / medium / deep / god / super_god）在 `model_tiers` 里对应的 **模型 id 字符串**（与渠道控制台里一致）。  
2. **每个用到的 provider** 在 `providers` 里配置 **唯一 base_url** 与 **api_key_env 名**。  
3. 在 `.env` 里为每个 `api_key_env` **填真实值**（权限建议 600）。  
4. 跑 **`python3 $PHOENIX_HOME/doctor.py --verify`**（或你包内等价命令）确认 **无空变量、无错配**。  
5. **Hermes 里设「默认模型」**：对应 **daily** 主对话；与向导 **单模型** 路径强相关（§26）。  
6. **五档口令** 切的是 **非默认档**；切完 **必须能回到默认**（插件回切逻辑）。

### 25.3 单模型 vs 五档 — 和 Key 数量的关系

| 模式 | Key / 配置量 | 路由体验 |
|------|----------------|----------|
| **单模型** | **至少 1 把** 与 Hermes 默认模型 **同渠道** 的 Key | 无口令折腾；**不关闭**大脑其它能力；只是不依赖五档切来切去 |
| **五档全路由** | 通常 **多把 Key** + 可能 **第三方/中转 Base URL** | 必须 **逐档** 在 `model_tiers` + `providers` 对齐；否则超时（见 README 〇点六） |

---

## 26. 安装向导双入口：单模型 vs 五档（代码与落盘）

### 26.1 这是不是「两个入口」？

**是。** 安装 **V5.2 / Iris 全栈** 末尾会交互运行 **`scripts/setup_keys_optional.py`**（除非 `PHOENIX_SKIP_KEY_WIZARD=1`）。用户在终端 **按键 1 或 2**：

| 选择 | 写入 `phoenix_install_profile.json` 的 `mode` | 含义 |
|------|-----------------------------------------------|------|
| **1（默认）** | `single_model` | 单路由：Hermes **固定一个默认模型**；向导收集 **至少一把** 匹配渠道的 Key |
| **2** | `full_route` | 五档手动挡：提示用户按 **V5.1.3 INSTALL** 配齐各档；仍可把多 Key 追加进 `.env` |

**代码位置（本仓库可审计）**：

```62:74:scripts/setup_keys_optional.py
def _write_profile(hermes: Path, mode: str, has_key: bool) -> None:
    p = hermes / "phoenix_install_profile.json"
    data = {
        "wizard_version": 1,
        "brand_zh": "小爷的不死鸟",
        "codename_en": "Iris",
        "codename_zh": "伊里斯",
        "mode": mode,
        "has_any_api_key": has_key,
        "written_at": datetime.now(timezone.utc).isoformat(),
        "note_zh": "single_model=单默认模型路由，其它不死鸟能力不变；full_route=五档手动路由，多 Key/第三方 API",
    }
```

（路径相对 **`phoenix_v52` 项目根**；与磁盘上 `scripts/setup_keys_optional.py` 行号一致，若脚本有改动请以文件为准。）

**`.env` 追加**：`_append_env` 在 `~/.hermes/.env` 末尾写入 `# phoenix_v52 setup_keys_optional` 及 `KEY=value` 行（见同文件 `_append_env`）。

### 26.2 `phoenix_install_profile.json` 会不会被大脑读？

**本仓库（MCP 层）不消费该 JSON**；它用于 **安装记录 + 体检展示 + 人工/运维排查**（`post_install_status.py` 若存在则打印 `mode`）。若要让 **大脑插件根据 mode 自动改行为**，需要 **大脑侧**显式读取该路径——**属可增强点**，见 §30。

### 26.3 与 `merge_hermes_mcp_config.py` 的关系

**无直接耦合**。向导只管 **Key + 模式档案**；MCP 合并是 **`merge_hermes_mcp_config.py`** 写 `mcp_servers.phoenix_v52`（`command` 指向 `phoenix-v52-mcp`）。两者都写 `~/.hermes/`，安装顺序上 **先合并 MCP 配置再跑向导**（由 `install_one_click.sh` 顺序保证）。

### 26.4 「单模型」是不是在架构里多了一条路？五档会不会被关掉？

- **多了一条「运营/安装策略」路径**：向导 **[1] 单默认模型** 把 `mode=single_model` 写入 `phoenix_install_profile.json`，并引导用户 **Hermes 固定默认模型 + 至少一把对渠道 Key**——**减少**新人去碰五档错配。  
- **不等于在二进制里「关闭五档引擎」**：**高档口令与 `switch_model` 仍在大脑 `phoenix_full` + `phoenix_open`** 里；若用户**主动**发 `/深度` 等且大脑已配齐五档，**仍可能**走高档链（直到大脑侧实现「读 profile 后禁用或弱化口令」为止）。  
- **产品话术**：对新人可以说「你选了单模型，就**一直用默认档聊**就好」；技术真话是 **默认对话不升档**，不是「五档代码被卸载」。

---

## 27. 记忆系统（大脑）：分层逻辑与落盘

> **实现根**：`$PHOENIX_HOME/memory/`（及 `memory_system` 等入口）。下列为 **逻辑分层** + **典型文件职责**（与 V5.1.3 规格书 §7 及 §3 ④ 对齐）。

### 27.1 分层数据流（细）

```text
对话进行（Hermes 会话上下文）
    → auto_extract / memory_system / unified_memory（入口封装）
        → structured_memory / memory_refiner / profile_enricher（抽取与精炼）
            → sync（会话与长期同步）
                → diary / knowledge_graph / 长期文件（路径由 config.json 内 memory.persistence 等决定）
```

**原则**：**记忆不参与自动升档**；记忆写入 **不改变** `switch_model` 决策链。

### 27.2 典型模块与文件（大脑包内）

| 路径（相对 `$PHOENIX_HOME`） | 职责 |
|------------------------------|------|
| `memory/memory_system.py` / `unified_memory.py` | 记忆主入口 / 统一封装 |
| `memory/structured_memory.py` | 结构化记忆 |
| `memory/auto_extract.py` / `memory_refiner.py` / `profile_enricher.py` | 抽取、精炼、画像增强 |
| `memory/sync.py` | 会话与长期同步 |
| `memory/diary.py` / `knowledge_graph.py` | 日记、图谱 |

**落盘权威**：以 **`$PHOENIX_HOME/config.json`** 内 **memory.persistence** 等字段为准；安装器 **不应静默覆盖**用户已有记忆文件（以大脑 INSTALL 为准）。

### 27.3 与 MCP「记忆类工具」的区分

| 位置 | 内容 |
|------|------|
| **大脑** | 主对话记忆树、长期知识、与 Hermes 会话绑定 |
| **V5.2 MCP** | `memory_ops.py`：`working_checkpoint.json`、`long_term_queue.jsonl` 等，在 **`$PHOENIX_V52_DATA`**，**物理隔离**；供「便签 / 队列 / 技能流水」类卫星能力，**不是**大脑 `memory/` 的替代品 |

---

## 28. 自愈系统（大脑）：故障链与进化

> **实现根**：`$PHOENIX_HOME/self_heal/`。

### 28.1 逻辑链（细）

```text
运行中异常 / 重复失败
    → error_processor（错误处理流水线）
        → antibody（抗体库匹配）
        → fault_playbook（故障处理卡）
            → evolution / improvement_patterns（进化与改进模式）
                → failure_tracker（失败追踪）
                    → unified_maintenance（统一维护入口；与 doctor 健康检查衔接）
```

**与「档内 fallback」互补**：**档内 fallback** 管 **单次请求** 的模型链切换；**自愈**偏 **系统级健康、重复故障模式、维护动作**。

### 28.2 典型文件（大脑包内）

| 路径 | 职责 |
|------|------|
| `self_heal/antibody.py` | 抗体库 |
| `self_heal/error_processor.py` | 错误处理流水线 |
| `self_heal/fault_playbook.py` | 故障卡 |
| `self_heal/evolution.py` / `improvement_patterns.py` | 进化与模式 |
| `self_heal/failure_tracker.py` | 失败追踪 |
| `self_heal/skill_crystallizer.py` | 技能结晶（与 MCP `crystallize_skill` 不同层；勿混） |
| `self_heal/unified_maintenance.py` | 统一维护 |

---

## 29. 「手」与「脑」：职责边界与协同时序

### 29.1 定义

| 隐喻 | 指什么 | 进程形态 | 配置根 |
|------|--------|-----------|--------|
| **脑** | Phoenix **V5.1.3** 大脑：路由、确认、切模、记忆、自愈、Provider、执行管道主体 | Hermes **进程内** 插件 + `$PHOENIX_HOME` | `config.json` + `plugins/phoenix_full` |
| **手** | Phoenix **V5.2.1** MCP：**工具执行面**（文件/终端/浏览器桥/截图/ADB/便签…） | **独立子进程** `phoenix-v52-mcp` | `config.yaml` 的 `mcp_servers.phoenix_v52` + `$PHOENIX_V52_DATA` |
| **宿主** | Hermes | 主进程 | `~/.hermes` |

**主体**：对话「**由谁想、用哪把模型**」——**脑**；「**帮模型摸本机文件、跑命令、开网页**」——**手**。

### 29.2 协同时序（Mermaid）

```mermaid
sequenceDiagram
  participant U as 用户
  participant H as Hermes
  participant B as 脑 phoenix_full+5.1.3
  participant M as 手 phoenix-v52-mcp
  U->>H: 用户消息
  H->>B: 插件拦截/路由
  alt 高档口令
    B->>H: 确认框
    U->>H: 确认
    B->>H: switch_model
  end
  H->>H: 模型推理
  opt 模型决定调用 MCP
    H->>M: tool_call JSON-RPC
    M->>M: _gate 预算/风险
    M-->>H: tool 结果字符串
  end
  H-->>U: 自然语言回复
```

### 29.3 常见误解澄清

| 误解 | 事实 |
|------|------|
| 「MCP 会帮我自动升档」 | **否**；升档只走 **脑 + 口令 + switch_model** |
| 「装了 MCP 就不用装脑」 | **否**；完整 Iris **zip 内仍带脑**；仅装 MCP 是「只要手」模式 |
| 「手和脑共用一份记忆 JSON」 | **否**；脑在 `$PHOENIX_HOME` 记忆树；手在 `$PHOENIX_V52_DATA`（§27.3） |

---

## 30. MCP 落地验证、已知缺口与架构优化建议

### 30.1 当前测了什么、没测什么

| 类型 | 现状（本仓库） | 说明 |
|------|----------------|------|
| **单元测试** | `tests/` 下 pytest：budget、risk、ledger、file_ops、terminal、memory、desktop 等 | **不启动 Hermes**；不验证真实对话里模型会不会乱调工具 |
| **MCP 端到端** | **未**作为 CI 默认门禁 | 需在 **本机 Hermes** 启用 `phoenix_v52` 后，人工或脚本发对话触发 tool |
| **浏览器桥** | 依赖 Chrome **扩展 + TMWebDriver** 环境 | 真页面路径 **强依赖用户环境**；CI 通常不跑 |
| **Windows 原生 Hermes** | 官方体验以 WSL 为主 | **真实落地**需在目标环境自测 |

**结论**：你反馈「一直没测 MCP 真实落地」是准确的：**单测通过 ≠ 课堂环境不翻车**；必须加 **Hermes 集成冒烟**（见下条建议）。

### 30.2 建议的验证清单（可做成发版前脚本）

1. 装完 Iris → **重启 Hermes** → 在对话里让模型 **显式调用** `phoenix_v52_version`（若 UI 支持选工具）。  
2. 再测 `phoenix_v52_file_read` 读一个小文件（验证 cwd 与权限）。  
3. 若开 `[full]`：测 `web_scan`（确认扩展已装）。  
4. 测 **高风险**：`phoenix_v52_adb_shell` **不传** `user_confirmed_high_risk` 时应 **拒绝**。  
5. 压测 **Budget**：连续调用至 `phoenix_v52_budget_snapshot` 显示触顶后下一调用应失败。

### 30.3 架构与产品层建议（不限于 MCP）

1. **让大脑读 `phoenix_install_profile.json`**：若 `mode==single_model`，插件可 **抑制** 对纯新手的五档误触提示；若 `full_route` 则 **强化** doctor 对五档缺 Key 的报错——**减少「装完仍轮空」**。
2. **Hermes 侧 MCP 冒烟用例**：在内部文档固定 3 条「必跑对话模板」，发版前人工勾选。  
3. **MCP 工具暴露面**：给「仅要文件手」的用户提供 **环境变量或配置** 关闭 `adb` / `code_run` 等高危工具（当前靠风险门控 + Hermes 工具策略）。  
4. **观测性**：可选在 MCP 侧写 **轻量 metrics**（工具次数、失败率）到 `$PHOENIX_V52_DATA`，便于你判断「真实落地好不好」。  
5. **文档单一真源**：继续以 **本文档 + V5.1.3 原件** 为纲；其它 MD 只作分册，避免再碎片化。  
6. **429 / 轮空新人指引**：已在 **`docs/TROUBLESHOOTING_429_轮空与恢复路径.md`** 与 zip 可选副本 **`packaging/Iris_TROUBLESHOOTING_API_429_zh.txt`** 落地；**大脑侧**若要在日志后自动打印该段，需在 `$PHOENIX_HOME` 的 API/错误处理链接入（本仓库仅提供文案母本）。

---

*不死鸟 Phoenix · **Iris（伊里斯）** · Delivery **r1** · 大脑以 `bundled/phoenix_v513` 为准 · MCP 以 **5.2.1** 为准 · 修订随版本迭代。*
