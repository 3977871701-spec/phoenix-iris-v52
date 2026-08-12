# 不死鸟 Phoenix V5.2 — 完整技术规格书（AutoExec / MCP 卫星）

> **浴火不灭，迭代永生。**  
> **V5.2 定位**：在 **不替代 Hermes 本体、不替代 Phoenix V5.1.3 大脑（`$PHOENIX_HOME`）** 的前提下，以 **独立 Python 包 + MCP 进程** 形式，提供 **GenericAgent 风格的本地执行能力**（文件 / 终端 / 真浏览器桥 / 截图 / ADB / 便签与技能流水），并内置 **BudgetGuard（预算） / RiskPolicy（风险） / ActionLedger（审计）**。

本文档与 **`Phoenix_V5.1.3_Technical_Specification.md`** **同级**：按 **路径、职责、数据流、线路图** 写清；读者应 **先读 V5.1.3 规格书中「路由 / Hermes 融合」章节**，再读本文 **增量部分**，避免把 V5.2 误读为「第二个大脑」或「自动路由升级版」。

---

## 目录

1. [路径约定与符号](#1-路径约定与符号)
2. [版本定位：V5.1.3 与 V5.2 的边界](#2-版本定位v513-与-v52-的边界)
3. [架构总览（线路图）](#3-架构总览线路图)
4. [数据流（简图 + 双路径）](#4-数据流简图--双路径)
5. [MCP 卫星进程内部结构](#5-mcp-卫星进程内部结构)
6. [模块详解（包内源码路径）](#6-模块详解包内源码路径)
7. [预算 / 风险 / 审计 — 工作逻辑](#7-预算--风险--审计--工作逻辑)
8. [MCP 工具全表与工作逻辑](#8-mcp-工具全表与工作逻辑)
9. [GenericAgent 移植层（ga_port）](#9-genericagent-移植层ga_port)
10. [与 Hermes 的对接（config.yaml）](#10-与-hermes-的对接configyaml)
11. [完整执行流程（从用户输入到工具结果）](#11-完整执行流程从用户输入到工具结果)
12. [落盘目录与文件语义](#12-落盘目录与文件语义)
13. [跨平台说明（macOS / Linux / Windows / WSL）](#13-跨平台说明macos--linux--windows--wsl)
14. [测试与质量门禁](#14-测试与质量门禁)
15. [安全审计要点](#15-安全审计要点)
16. [明确不包含（防范围蔓延）](#16-明确不包含防范围蔓延)
17. [文件结构（包内树）](#17-文件结构包内树)
18. [文档与宣传产出顺序](#18-文档与宣传产出顺序)

---

## 1. 路径约定与符号

| 符号 | 含义 | 典型值 |
|------|------|--------|
| `$HERMES_HOME` | Hermes 用户数据根目录 | `~/.hermes` |
| `$PHOENIX_HOME` | 不死鸟 V5.1.x 大脑安装根（与 V5.1.3 规格书一致） | `$HERMES_HOME/phoenix` |
| `$PHOENIX_V52_PKG` | **本包（phoenix-v52）源码或安装检出根目录** | 例如 `~/Desktop/不死鸟_Phoenix_V5.2/phoenix_v52` 或开发机 `.../codex/phoenix_v52` |
| `$PHOENIX_V52_DATA` | **V5.2 运行时数据根（仅本卫星使用）** | `$HERMES_HOME/phoenix_v52` |
| `venv` | 本包虚拟环境 | `$PHOENIX_V52_PKG/.venv` |

**可执行入口**：`phoenix-v52-mcp`（由 `pyproject.toml` 的 `[project.scripts]` 注册；实际路径为 `$PHOENIX_V52_PKG/.venv/bin/phoenix-v52-mcp` 或 Windows 下 `Scripts\phoenix-v52-mcp.exe`）。

---

## 2. 版本定位：V5.1.3 与 V5.2 的边界

| 维度 | V5.1.3（`$PHOENIX_HOME`） | V5.2（本包 + `$PHOENIX_V52_DATA`） |
|------|---------------------------|-------------------------------------|
| **角色** | 大脑：路由口令、确认、`switch_model`、记忆、自愈、Provider 等 | **手脚卫星**：工具执行、浏览器桥、本地脚本、审计 |
| **路由** | **手动挡铁律**（`/深度` `/大神` `/真神`） | **不参与路由**；是否调用 MCP 工具由 **Hermes 内模型与工具策略** 决定 |
| **进程** | Hermes 主进程 + Phoenix 插件 | **独立子进程**：MCP stdio server |
| **配置权威** | `config.json` / `phoenix_open` / `plugins` | **仅** `config.yaml` 的 `mcp_servers.phoenix_v52` + 本包可选环境变量（当前极简） |
| **第三方 Agent** | 无（不整包合并 Goose 等） | **不合并** Goose / 其它完整 Agent；仅 **MIT 移植 GA 浏览器栈文件** |

**结论**：V5.2 **增强「能做什么」**，**不改写** V5.1.3 **「由谁决策、用哪档模型」**。

---

## 3. 架构总览（线路图）

```text
┌─────────────────────────────────────────────────────────────────────────────┐
│  用户输入 — Hermes 通道（TUI / CLI / Gateway：飞书 / TG / …）                  │
└───────────────────────────────┬─────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│  Hermes 会话层 + 内置工具集 +（可选）已启用之 MCP 客户端                        │
│  · 模型：仍由 V5.1.3 插件与 Hermes 配置决定（手动档 / switch_model）              │
│  · 若 config.yaml 已注册 mcp_servers.phoenix_v52：                             │
│      Hermes 启动时拉起子进程：phoenix-v52-mcp（stdio）                           │
└───────────────────────────────┬─────────────────────────────────────────────┘
                                │
          ┌─────────────────────┴─────────────────────┐
          │ 常规对话 / Hermes 原生工具                  │ 模型选择调用 MCP 工具
          │（read_file / terminal / browser_* …）        │（mcp_phoenix_v52_* 前缀以 Hermes 为准）
          ▼                                           ▼
┌──────────────────────┐              ┌──────────────────────────────────────────┐
│ 原 Hermes 执行链       │              │  Phoenix V5.2 MCP 进程                    │
│ 与 V5.1.3 规格一致     │              │  · SessionState：BudgetGuard + Ledger     │
└──────────────────────┘              │  · 每工具：_gate → 执行 → _ledger          │
                                      │  · executor / browser_bridge / memory_ops │
                                      └───────────────────────┬──────────────────┘
                                                              │
                                      ┌───────────────────────┴───────────────────────┐
                                      ▼                                               ▼
                            ┌──────────────────┐                        ┌──────────────────────┐
                            │ 本机资源          │                        │ 可选：Chrome + GA 扩展 │
                            │ 文件 / shell /    │                        │ TMWebDriver 桥        │
                            │ 截图 / adb        │                        │ simphtml 简化页       │
                            └──────────────────┘                        └──────────────────────┘
                                                              │
                                                              ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│  工具结果 → MCP → Hermes → 模型上下文 → 继续对话或结束                            │
└─────────────────────────────────────────────────────────────────────────────┘
```

**读图要点**：

- **没有**从用户文本 **直达** V5.2 的旁路；**必须经过 Hermes 的 MCP 客户端**。  
- V5.1.3 的 **phoenix_full 拦截 / 确认 / 切模型** 仍在 **左侧世界**；V5.2 在 **右侧世界** 扩展 **可被模型调用的工具面**。

---

## 4. 数据流（简图 + 双路径）

### 4.1 路径 A — 用户不触达 V5.2

```text
用户文本 → Hermes →（V5.1.3 插件处理口令/确认/切模）→ 模型回复
    └─ 可使用 Hermes 原生工具，与 V5.1.3 规格书 §10 一致
```

### 4.2 路径 B — 模型调用 Phoenix V5.2 MCP 工具

```text
用户文本 → Hermes → 模型发起 tool_calls（MCP）
    → phoenix-v52-mcp 接收 JSON 参数
    → _gate（预算 + 高风险确认参数）
    → 具体实现（file_ops / terminal_ops / browser_bridge / …）
    → _ledger 写审计 JSONL（脱敏）
    → 返回 JSON 字符串给 Hermes → 模型继续推理
```

---

## 5. MCP 卫星进程内部结构

```text
phoenix_v52/mcp_server.py
    │
    ├─ PhoenixV52MCPSession（session_state.py）
    │     ├─ BudgetGuard（automation/budget_guard.py）
    │     ├─ ActionLedger → $PHOENIX_V52_DATA/memory/action_ledger.jsonl
    │     └─ default_cwd → $PHOENIX_V52_DATA/workspace
    │
    ├─ _gate(tool_name, vision, user_confirmed_high_risk)
    │     ├─ check() 当前用量是否已触顶
    │     ├─ classify_action() → RiskLevel
    │     └─ HIGH+ 且未确认 → 拒绝（不把贵操作静默放行）
    │
    ├─ _ledger(...) 每条工具调用一条 JSONL（时长、风险等级、摘要）
    │
    └─ @mcp.tool() 注册的若干工具（见 §8）
```

**进程生命周期**：与 Hermes 会话进程绑定（由 Hermes MCP 实现决定）；**会话内** `BudgetGuard` 用量在 **该 MCP 进程内存** 中累计，可用 `phoenix_v52_budget_reset` 重置。

---

## 6. 模块详解（包内源码路径）

根目录：`$PHOENIX_V52_PKG/phoenix_v52/`（Python 包名 `phoenix_v52`）。

### 6.1 自动化内核 — `automation/`

| 文件 | 职责 |
|------|------|
| `budget_guard.py` | `BudgetLimits` / `BudgetUsage` / `check()` / `record_action()`；**达到上限后拒绝新动作** |
| `risk_policy.py` | `RiskLevel` / `classify_action()` / `requires_confirmation()`；工具名可带 `phoenix_v52_` 前缀并剥离 |
| `action_ledger.py` | `LedgerEntry` / `redact_text()` / 追加 JSONL |
| `auto_exec_loop.py` | `StepOutcome` / `run_auto_exec_turn()`：**供 Python 侧编排**（非 MCP 主路径） |
| `planner.py` | `AutoExecPlan` / `plan_to_state_summary()`：短规划字典雏形 |

### 6.2 执行器 — `executor/`

| 文件 | 职责 |
|------|------|
| `file_ops.py` | `file_read` / `file_patch` / `file_write` / `expand_file_refs`（`{{file:path:a:b}}`） |
| `terminal_ops.py` | `code_run_sync` / `interrupt_code_run`；Python 临时文件执行或 shell |

### 6.3 浏览器桥 — `browser_bridge.py`

| 职责 | 说明 |
|------|------|
| 懒初始化 `TMWebDriver` | 来自 `ga_port` |
| `web_scan` | 标签列表 / 简化 HTML 或纯文本 |
| `web_execute_js` | `simphtml.execute_js_rich` |

### 6.4 桌面与设备 — `desktop_ops.py` / `adb_ops.py`

| 文件 | 职责 |
|------|------|
| `desktop_ops.py` | Darwin：`screencapture`；其它：`mss`（可选依赖 `[desktop]`） |
| `adb_ops.py` | `adb shell`（高风险 MCP 参数控制） |

### 6.5 记忆与技能流水 — `memory_ops.py` / `skill_snapshot.py`

| 文件 | 职责 |
|------|------|
| `memory_ops.py` | `phoenix_v52_home()` / `update_working_checkpoint` / `read_working_checkpoint` / `start_long_term_update` |
| `skill_snapshot.py` | `crystallize_skill` → `skills_journal.jsonl` |

### 6.6 其它

| 文件 | 职责 |
|------|------|
| `formatting.py` | `smart_format` / `format_error` |
| `agent_loop.py` | 自 GenericAgent（MIT）精简保留的 `agent_runner_loop` 等，**供未来子循环引用** |
| `session_state.py` | `PhoenixV52MCPSession` |
| `mcp_server.py` | FastMCP 入口与全部 `@mcp.tool()` |

### 6.7 第三方移植 — `ga_port/`

见 §9。

---

## 7. 预算 / 风险 / 审计 — 工作逻辑

### 7.1 预算（BudgetGuard）

- **维度**：`max_actions`、`max_tokens_est`（占位累计）、`max_vision_calls`、`max_retries_same_step`。  
- **语义**：`check()` 在 **执行下一步之前** 调用；若当前用量 **已达** 上限，返回失败（**不允许再消费**）。  
- **视觉类**：`phoenix_v52_desktop_screenshot` 在 MCP 层 `record_action(vision=True)`，占用 `vision` 配额。

### 7.2 风险（RiskPolicy）

- **LOW / MEDIUM**：一般 **不需** `user_confirmed_high_risk`。  
- **HIGH 及以上**（如 `adb_shell`）：MCP 工具参数 **`user_confirmed_high_risk=true`** 才放行（与 Phoenix 「确认门」产品口径对齐，由 **调用方显式传参** 表达确认）。

### 7.3 审计（ActionLedger）

- 每条记录：`action_id`、`ts`、`action_type`、`target`（脱敏）、`result_summary`（截断+脱敏）、`risk_level`、`duration_ms`。  
- **默认落盘**：`$PHOENIX_V52_DATA/memory/action_ledger.jsonl`。

---

## 8. MCP 工具全表与工作逻辑

> **注**：Hermes 侧展示名可能带 `mcp_phoenix_v52_` 前缀，以下以 **函数名为准**。

| 工具名 | 作用 | 主要依赖 | 风险要点 |
|--------|------|----------|----------|
| `phoenix_v52_version` | 返回包版本 | 无 | 低 |
| `phoenix_v52_budget_reset` | 重置会话预算 | 无 | 低 |
| `phoenix_v52_budget_snapshot` | JSON 快照 | 无 | 低 |
| `phoenix_v52_file_read` | 读文件 | executor | 低 |
| `phoenix_v52_file_patch` | 唯一块替换 | executor | 中 |
| `phoenix_v52_file_write` | 写/追加 | executor | 中 |
| `phoenix_v52_code_run` | 执行 Python/shell | executor | 中 |
| `phoenix_v52_interrupt_code_run` | 中断子进程 | executor | 低 |
| `phoenix_v52_web_scan` | 浏览器扫描 | ga_port + 扩展 | 中 |
| `phoenix_v52_web_execute_js` | 执行 JS | ga_port + 扩展 | 中 |
| `phoenix_v52_update_working_checkpoint` | 短期便签 JSON | memory_ops | 低 |
| `phoenix_v52_start_long_term_update` | 长期队列 JSONL | memory_ops | 低 |
| `phoenix_v52_crystallize_skill` | 技能流水 JSONL | skill_snapshot | 低 |
| `phoenix_v52_desktop_screenshot` | 全屏截图 | screencapture 或 mss | 中（计 vision） |
| `phoenix_v52_adb_shell` | ADB | 系统 adb | **高**（需确认参数） |

**单工具通用逻辑**：

```text
请求进入 → _gate
    ├─ 预算失败 → 返回 error（不执行）
    ├─ 高风险未确认 → 返回 error（不执行）
    └─ 通过 → record_action → 业务函数 → _ledger → 返回 JSON 字符串
```

---

## 9. GenericAgent 移植层（ga_port）

| 文件 | 来源 | 许可证 |
|------|------|--------|
| `tm_webdriver.py` | GenericAgent `TMWebDriver.py` | MIT（见 `THIRD_PARTY_NOTICES.md`） |
| `simphtml.py` | GenericAgent 同源 | MIT |

**工作逻辑**：扩展与 Chrome 页签通过 **WebSocket/HTTP** 与 `TMWebDriver` 通信；`simphtml` 在页内执行 **简化 DOM** 与 **JS**，以降低 Token 消耗。

**依赖 extra**：`[full]` → `beautifulsoup4`、`bottle`、`requests`、`simple-websocket-server`。

---

## 10. 与 Hermes 的对接（config.yaml）

在 `$HERMES_HOME/config.yaml` 增加（**command 用绝对路径**）：

```yaml
mcp_servers:
  phoenix_v52:
    command: "/绝对路径/.../phoenix_v52/.venv/bin/phoenix-v52-mcp"
    args: []
```

**Windows**：

```yaml
mcp_servers:
  phoenix_v52:
    command: "C:\\绝对路径\\...\\phoenix_v52\\.venv\\Scripts\\phoenix-v52-mcp.exe"
    args: []
```

**重启**：`hermes` 进程 / gateway **重启**后加载 MCP。

---

## 11. 完整执行流程（从用户输入到工具结果）

1. 用户在某通道发送消息。  
2. Hermes 组装上下文，模型生成回复；若模型决定调用工具且选中 **Phoenix V5.2** 某一工具。  
3. Hermes MCP 客户端向 `phoenix-v52-mcp` 发起 **stdio JSON-RPC**（由 MCP SDK 处理）。  
4. `mcp_server.py` 对应函数执行：**_gate → 业务逻辑 → _ledger**。  
5. 返回 **字符串**（通常为 JSON）给 Hermes。  
6. Hermes 将 tool 结果注入对话，模型继续生成 **自然语言** 给用户。  

**与 V5.1.3 的交汇点**：若用户同时使用 **`/深度`** 等口令，**先**经 `phoenix_full` 完成 **确认与 switch_model**（见 V5.1.3 规格书 §10），**再**在同一 Hermes 会话里调用 MCP；**V5.2 不重复做切模**。

---

## 12. 落盘目录与文件语义

**根路径**：`$PHOENIX_V52_DATA` = `~/.hermes/phoenix_v52/`

```text
~/.hermes/phoenix_v52/
├── workspace/                    # MCP 默认 cwd 解析的相对路径基准
├── memory/
│   ├── working_checkpoint.json   # 短期便签
│   ├── long_term_queue.jsonl     # 长期记忆「待处理」队列
│   ├── skills_journal.jsonl      # 技能流水
│   └── action_ledger.jsonl       # 工具审计（脱敏）
```

**原则**：**不写入** `$PHOENIX_HOME` 的 `config.json`；与 V5.1.3 记忆树 **物理隔离**，避免版本混淆。

---

## 13. 跨平台说明（macOS / Linux / Windows / WSL）

| 平台 | 推荐用法 | 截图 | 浏览器桥 |
|------|----------|------|----------|
| **macOS** | 原生 Python venv + Hermes | `screencapture` | Chrome + GA 扩展 |
| **Linux** | 原生 / 云主机 | `mss`（`[desktop]`） | 同左 |
| **Windows 本机** | **不推荐单独跑 Hermes**（官方以 WSL 为主） | `mss` | 需自测扩展 |
| **WSL2** | **推荐**：Linux 侧安装 Hermes + 本包 | `mss`（需 WSLg 或远端显示策略） | 浏览器多在 Windows 侧，需网络/扩展策略单独说明 |

**安装脚本**：

- macOS/Linux：`$PHOENIX_V52_PKG/scripts/install_macos.sh` 或桌面包 `install_macos.sh`  
- Windows：`$PHOENIX_V52_PKG/install_windows.bat`

**依赖安装建议**：

```bash
pip install -e ".[mcp,full,desktop,dev]"
```

---

## 14. 测试与质量门禁

**命令**（于 `$PHOENIX_V52_PKG`）：

```bash
pip install -e ".[dev]"
pytest -q
```

**当前门禁**：**全绿通过**（`tests/` 覆盖 budget、risk、ledger、auto_exec 单步、file_ops、terminal、memory、desktop 隔离 HOME 等）。

**不替代**：V5.1.3 的 `doctor.py` / `sim_verify_v513.py`；V5.2 **独立**维护本包测试。

---

## 15. 安全审计要点

- **API Key**：本包 **不读取** Phoenix `api_key_env`；**不**实现「执行器自切模型」。  
- **高风险**：ADB 等 **必须** `user_confirmed_high_risk=true`（由 Hermes 侧模型/策略传参，**禁止**默认 true）。  
- **审计**：`action_ledger` 对 `password`/`token` 等模式 **脱敏**（正则替换）。  
- **浏览器**：真页面操作等同 **用户本机权限**；仅向 **可信用户** 开放 MCP 配置。  

---

## 16. 明确不包含（防范围蔓延）

- **不融合** Goose / Hermes 源码 / 其它完整 Agent 仓库。  
- **不实现** V5.1.3 级 **自动五档路由**（路由仍以 V5.1.3 规格书为准）。  
- **不保证** Hermes 原生 `browser_*` 与 V5.2 `web_*` **无重叠**；由用户 **工具启用策略** 裁剪 MCP 暴露面。  

---

## 17. 文件结构（包内树）

```text
phoenix_v52/                              # $PHOENIX_V52_PKG — Python 项目根
├── pyproject.toml
├── README.md
├── CHANGELOG.md
├── Phoenix_V5.2_Technical_Specification.md   ← 本文档
├── install_windows.bat
├── scripts/
│   └── install_macos.sh
├── content/
│   └── 宣传_Phoenix_V5.2_要点.md
├── docs/
│   └── 参考_Goose_Agent_拆解.md
├── tests/
│   ├── test_budget_guard.py
│   ├── test_risk_policy.py
│   ├── test_action_ledger.py
│   ├── test_auto_exec_loop.py
│   ├── test_executor_file_ops.py
│   ├── test_terminal_ops.py
│   ├── test_memory_ops.py
│   └── test_desktop_ops.py
└── phoenix_v52/                          # 包目录
    ├── __init__.py
    ├── mcp_server.py
    ├── session_state.py
    ├── formatting.py
    ├── memory_ops.py
    ├── skill_snapshot.py
    ├── desktop_ops.py
    ├── adb_ops.py
    ├── browser_bridge.py
    ├── agent_loop.py
    ├── automation/
    ├── executor/
    └── ga_port/
        ├── THIRD_PARTY_NOTICES.md
        ├── tm_webdriver.py
        └── simphtml.py
```

---

## 18. 文档与宣传产出顺序

1. **本文档**（`Phoenix_V5.2_Technical_Specification.md`）— **V5.2 路径与逻辑总权威**。  
2. **`README.md` + `CHANGELOG.md`** — 安装与版本变更。  
3. **`content/宣传_Phoenix_V5.2_要点.md`** — 提炼卖点（手动路由不变、MCP 增量）。  
4. **公众号 / 长文** — 从 §2、§3、§11 提炼「线路图故事」，避免只堆工具名。  

---

*Phoenix V5.2 · 包版本以 `phoenix_v52.__version__` 与 `pyproject.toml` 为准 · 修订随版本迭代。*
