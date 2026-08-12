# 03 — 不死鸟 Phoenix V5.2 完整介绍：路径 · 原理 · 导图全册

> **文档用途**：**最细**的 V5.2 说明书 — 含 **思维导图式 ASCII**、**全路径表**、**每一板块怎么转**。  
> **读者**：你自己梳理、给核心学员、或将来写公众号时从本文「裁剪」。  
> **配套**：`01_对比_V5.1.3`、`02_Hermes_三态对比`、**法条级** `Phoenix_V5.2_Technical_Specification.md`。

---

## 〇、本文件在桌面包里的位置

```text
~/Desktop/不死鸟_Phoenix_V5.2/03_不死鸟_Phoenix_V5.2_完整介绍_路径原理导图全册.md
```

**代码包根目录**（安装用）：

```text
~/Desktop/不死鸟_Phoenix_V5.2/phoenix_v52/
```

---

## 一、一句话 + 思维导图（总脑图）

### 1.1 一句话

**Phoenix V5.2 = 挂在 Hermes 上的 MCP 子进程（`phoenix-v52-mcp`），提供 GenericAgent 风格的「本机手脚」+ 预算/风险/审计；不改 V5.1.3 手动路由。**

### 1.2 总脑图（把「谁管什么」一次看清）

```text
                         ┌─────────────────────┐
                         │      用户 / 学员     │
                         └──────────┬──────────┘
                                    │
                                    ▼
┌───────────────────────────────────────────────────────────┐
│                    Hermes Agent（主进程）                    │
│  · 通道：TUI / CLI / Gateway（飞书、TG…）                    │
│  · 模型：由配置 +（若已装）不死鸟 V5.1.3 口令/确认/切模       │
│  · 工具：Hermes 原生 + 其它 MCP                              │
└───────────────┬─────────────────────────┬─────────────────┘
                │                         │
                │ 不调 V5.2               │ 调 MCP
                ▼                         ▼
     ┌──────────────────┐    ┌──────────────────────────────┐
     │ 仅 Hermes 内置链路 │    │  phoenix-v52-mcp（子进程）     │
     └──────────────────┘    │  ┌────────────────────────┐  │
                               │  │ SessionState           │  │
                               │  │ · BudgetGuard          │  │
                               │  │ · ActionLedger         │  │
                               │  │ · default_cwd          │  │
                               │  └──────────┬─────────────┘  │
                               │             ▼                 │
                               │  ┌────────────────────────┐  │
                               │  │ 执行层                  │  │
                               │  │ executor / browser /    │  │
                               │  │ memory / desktop / adb  │  │
                               │  └──────────┬─────────────┘  │
                               │             ▼                 │
                               │  本机：磁盘 / Shell / Chrome   │
                               └──────────────────────────────┘
```

---

## 二、符号与路径（全表，背不下来就收藏本表）

| 符号 | 含义 | 典型展开 |
|------|------|----------|
| `$HERMES_HOME` | Hermes 用户目录 | `/Users/你/.hermes` |
| `$PHOENIX_HOME` | 不死鸟 V5.1.x 大脑 | `$HERMES_HOME/phoenix` |
| `$PHOENIX_V52_PKG` | **本交付包** Python 项目根 | `~/Desktop/不死鸟_Phoenix_V5.2/phoenix_v52` |
| `$PHOENIX_V52_DATA` | **V5.2 运行时数据** | `$HERMES_HOME/phoenix_v52` |
| `venv` | 本包虚拟环境 | `$PHOENIX_V52_PKG/.venv` |
| **`phoenix-v52-mcp`** | MCP 可执行入口 | `$PHOENIX_V52_PKG/.venv/bin/phoenix-v52-mcp` |

**Windows 可执行文件**：`$PHOENIX_V52_PKG\.venv\Scripts\phoenix-v52-mcp.exe`

---

## 三、分层架构（从「规范」到「代码」）

```text
┌─────────────────────────────────────────────────────────────┐
│ L0  产品层：手动路由仍归 V5.1.3；V5.2 不抢「档位决策权」          │
└───────────────────────────────┬─────────────────────────────┘
                                ▼
┌─────────────────────────────────────────────────────────────┐
│ L1  集成层：Hermes config.yaml → mcp_servers.phoenix_v52      │
└───────────────────────────────┬─────────────────────────────┘
                                ▼
┌─────────────────────────────────────────────────────────────┐
│ L2  协议层：MCP（stdio JSON-RPC，由 Hermes 与 mcp 库对接）      │
└───────────────────────────────┬─────────────────────────────┘
                                ▼
┌─────────────────────────────────────────────────────────────┐
│ L3  卫星进程：phoenix_v52/mcp_server.py（FastMCP 注册工具）     │
└───────────────────────────────┬─────────────────────────────┘
                                ▼
┌─────────────────────────────────────────────────────────────┐
│ L4  治理层：_gate（BudgetGuard + RiskPolicy）→ _ledger        │
└───────────────────────────────┬─────────────────────────────┘
                                ▼
┌─────────────────────────────────────────────────────────────┐
│ L5  能力层：executor / browser_bridge / memory_ops / …        │
└───────────────────────────────┬─────────────────────────────┘
                                ▼
┌─────────────────────────────────────────────────────────────┐
│ L6  第三方移植：ga_port（TMWebDriver + simphtml，MIT）         │
└─────────────────────────────────────────────────────────────┘
```

---

## 四、包内目录树 + 每个板块「运作原理」

**根**：`$PHOENIX_V52_PKG/phoenix_v52/`（注意：外层 `phoenix_v52` 是项目根，内层 `phoenix_v52/` 是 Python 包）。

### 4.1 外层（项目根）— 交付与文档

| 路径 | 运作原理（它怎么被用到） |
|------|--------------------------|
| `pyproject.toml` | 定义包名 `phoenix-v52`、版本、可选依赖 `[mcp][full][desktop][dev][all]`、`phoenix-v52-mcp` 入口。 |
| `README.md` | 人类安装说明；指向规格书。 |
| `CHANGELOG.md` | 版本差异记录。 |
| `Phoenix_V5.2_Technical_Specification.md` | **法条级**规格（与本文互补：本文偏「讲透」，规格偏「条款」）。 |
| `install_windows.bat` | Windows：创建 venv、`pip install -e ".[...]"`。 |
| `scripts/install_macos.sh` | macOS/Linux：同上。 |
| `tests/*.py` | `pytest` 验证预算、风险、文件、终端、内存、桌面隔离等。 |

### 4.2 内层 Python 包 — `phoenix_v52/`

#### A. `mcp_server.py`（卫星心脏）

**原理**：

1. Hermes 决定调用某个工具名（展示名常带 `mcp_phoenix_v52_` 前缀，**以 Hermes 为准**）。  
2. FastMCP 把参数反序列化进 Python 函数。  
3. 每个函数 **统一**走：  
   - `_gate(...)`：预算够不够？高风险有没有 `user_confirmed_high_risk=true`？  
   - 通过则 `record_action`（视觉类工具会吃 vision 配额）。  
   - 执行业务。  
   - `_ledger(...)`：写一条脱敏审计。  
   - `return` **字符串**（多为 JSON）回到 Hermes。

**导图**：

```text
          tool 请求
              │
              ▼
        ┌───────────┐
        │  _gate    │──否──► JSON error（不执行）
        └─────┬─────┘
              │是
              ▼
        ┌───────────┐
        │ record_*  │  （计入 BudgetGuard）
        └─────┬─────┘
              ▼
        ┌───────────┐
        │ 业务函数   │  file_ops / code_run / web_* …
        └─────┬─────┘
              ▼
        ┌───────────┐
        │ _ledger    │  → action_ledger.jsonl
        └─────┬─────┘
              ▼
          返回 JSON 字符串
```

#### B. `session_state.py` — `PhoenixV52MCPSession`

**原理**：在 **MCP 进程生命周期**内保持：

- 一个 `BudgetGuard` 实例（累计用量）。  
- 一个 `ActionLedger`（默认带 jsonl 路径）。  
- `default_cwd` → `$PHOENIX_V52_DATA/workspace`（相对路径解析基准）。

**注意**：Hermes 重启或 MCP 重连会 **重置** 会话内预算，除非模型调用 `phoenix_v52_budget_reset` 或你实现持久化（当前未做复杂持久化）。

#### C. `automation/` — 治理内核

| 文件 | 运作原理 |
|------|----------|
| `budget_guard.py` | 维护 `usage` 四维计数；**在执行前** `check()`：任一维 **已达** `max_*` 则 **拒绝下一步**。视觉截图会走 `vision` 计数。 |
| `risk_policy.py` | 字符串工具名 → `RiskLevel`；`requires_confirmation`：**HIGH 及以上**须显式确认参数（由 MCP 的 `user_confirmed_high_risk` 表达）。 |
| `action_ledger.py` | 每条工具一条记录；`redact_text` 用正则盖住 `password=`、`token:` 等形态。 |
| `auto_exec_loop.py` | `run_auto_exec_turn`：给 **Python 侧**编排用的「单步外壳」；**主路径仍是 MCP**。 |
| `planner.py` | 短规划字典结构，供未来与大脑侧计划对齐。 |

**Budget 决策微导图**：

```text
usage.actions >= max_actions ?  ──是──► 拒绝「再执行动作」
usage.vision_calls >= max_vision_calls ? ──是──► 拒绝再截图等
… tokens_est / retries 同理
```

#### D. `executor/` — 本机执行

| 文件 | 运作原理 |
|------|----------|
| `file_ops.py` | `file_read`：流式读 + 关键字环绕 + 行长截断；`file_patch`：**唯一** `old_content`；`expand_file_refs`：把 `{{file:path:a:b}}` 展开成文本再写入。 |
| `terminal_ops.py` | `code_run_sync`：Python 写临时 `.ai.py` 子进程跑；或 bash/powershell；线程读 stdout；超时 kill；`interrupt_code_run` 杀当前。 |

#### E. `browser_bridge.py` + `ga_port/` — 真浏览器

**原理链**：

```text
Chrome 页签
  ↔（扩展）↔  TMWebDriver（本地 HTTP/WS）
        │
        ▼
  simphtml.get_html / execute_js_rich
        │
        ▼
  返回简化 DOM 或 JS 结果 → MCP → Hermes
```

**依赖**：`[full]` + 用户按 GenericAgent 文档加载 **CDP 扩展**。无扩展 → `web_scan` 报「无可用标签页」类错误。

**许可证**：`ga_port/THIRD_PARTY_NOTICES.md`（GenericAgent MIT）。

#### F. `memory_ops.py` / `skill_snapshot.py`

| 函数/文件 | 落盘 | 原理 |
|-----------|------|------|
| `update_working_checkpoint` | `memory/working_checkpoint.json` | 短期便签，模型可反复覆盖。 |
| `read_working_checkpoint` | 读同上 | 给后续工具或人看。 |
| `start_long_term_update` | `memory/long_term_queue.jsonl` | **只排队**，不代替大脑做「真正的长期记忆融合」。 |
| `crystallize_skill` | `memory/skills_journal.jsonl` | 成功路径流水，供日后整理成技能库。 |

#### G. `desktop_ops.py` / `adb_ops.py`

| 文件 | 原理 |
|------|------|
| `desktop_ops.py` | Darwin：`screencapture -x`；其它系统：**mss** 抓主屏（`[desktop]`）。 |
| `adb_ops.py` | `adb shell`；**高风险**，MCP 层要求确认参数。 |

#### H. `formatting.py` / `agent_loop.py`

| 文件 | 原理 |
|------|------|
| `formatting.py` | 长字符串缩略、异常栈简短格式化。 |
| `agent_loop.py` | 自 GenericAgent 保留的循环骨架；**未来**若要做「本地子循环」可用，**当前主入口是 MCP**。 |

---

## 五、MCP 工具「全名单 + 各自干什么」（细表）

> Hermes 里可能显示为 `mcp_phoenix_v52_工具名`，下表以 **函数级工具名** 为核心。

| 工具 | 输入要点 | 输出 | 特别逻辑 |
|------|----------|------|----------|
| `phoenix_v52_version` | 无 | 版本字符串 | 无 gate 消耗特殊 |
| `phoenix_v52_budget_reset` | 可选上限参数 | limits JSON | 重置 usage |
| `phoenix_v52_budget_snapshot` | 无 | 当前快照 JSON | 只读 |
| `phoenix_v52_file_read` | path,start,count,keyword… | 文本 | 相对路径相对 workspace |
| `phoenix_v52_file_patch` | path,old,new | JSON 结果 | 展开 `{{file:}}` |
| `phoenix_v52_file_write` | path,content,mode | JSON 结果 | 中风险 |
| `phoenix_v52_code_run` | code,type,timeout,cwd | JSON stdout/exit | 中风险 |
| `phoenix_v52_interrupt_code_run` | 无 | ok | 低 |
| `phoenix_v52_web_scan` | tabs_only,text_only,… | JSON+content_preview | 依赖扩展 |
| `phoenix_v52_web_execute_js` | script,… | JSON | 依赖扩展 |
| `phoenix_v52_update_working_checkpoint` | key_info,sop | JSON path | 写便签 |
| `phoenix_v52_start_long_term_update` | note | JSON path | 排队 |
| `phoenix_v52_crystallize_skill` | name,trigger,steps_json | JSON path | 流水 |
| `phoenix_v52_desktop_screenshot` | filename | JSON path | **计 vision 配额** |
| `phoenix_v52_adb_shell` | command | JSON | **高风险须确认参数** |

---

## 六、磁盘上的「数据宇宙」（V5.2 独占）

```text
~/.hermes/phoenix_v52/
├── workspace/                 # 相对路径 cwd；模型写文件默认落这里更安全
└── memory/
    ├── working_checkpoint.json
    ├── long_term_queue.jsonl
    ├── skills_journal.jsonl
    └── action_ledger.jsonl    # 审计（勿当唯一安全手段）
```

**与 `$PHOENIX_HOME` 关系**：**物理隔离** —— 避免学员把「大脑记忆」和「卫星流水」混在一个目录里找不到。

---

## 七、与 Hermes 的接线图（配置即原理）

**文件**：`$HERMES_HOME/config.yaml`

**最小片段**：

```yaml
mcp_servers:
  phoenix_v52:
    command: "/你的绝对路径/.../phoenix_v52/.venv/bin/phoenix-v52-mcp"
    args: []
```

**原理**：Hermes 启动 MCP 客户端 → `spawn` 上述命令 → **stdin/stdout** 与子进程对话 → 工具列表注册进会话 → 模型可见。

---

## 八、安装时序（从解压到能用）

```text
解压桌面包「不死鸟_Phoenix_V5.2」
        │
        ▼
运行 install_macos.sh（或 install_windows.bat）
        │
        ▼
生成 .venv + pip install -e ".[mcp,full,desktop,dev]"
        │
        ▼
复制脚本打印的 phoenix-v52-mcp 绝对路径
        │
        ▼
写入 config.yaml → 重启 Hermes / gateway
        │
        ▼
对话里让模型调用 budget_snapshot / file_read 做烟测
        │
        ▼
（可选）配置 Chrome 扩展 → 再测 web_scan
```

---

## 九、测试与质量（你怎么证明「没烂」）

在 `$PHOENIX_V52_PKG`：

```bash
pip install -e ".[dev]"
pytest -q
```

**预期**：全绿（交付时版本已验证）。**这不替代** V5.1.3 的 `doctor.py`。

---

## 十、安全原理（必须会讲）

1. **卫星不持有 Phoenix API Key 解析链** —— Key 仍在 Hermes / 5.1.3 体系。  
2. **高风险工具** 必须 **`user_confirmed_high_risk=true`** —— 防止模型静默执行 ADB。  
3. **审计** 只防「明文不小心进日志」，**不防**恶意模型乱写盘 —— 需 Hermes 侧工具策略与系统权限配合。  
4. **浏览器扩展** 等同用户本机浏览器权限 —— 只给可信环境。

---

## 十一、故障排查思维导图

```text
MCP 工具调不动
  ├─ config.yaml 路径是否绝对路径？
  ├─ Hermes 是否重启？
  ├─ venv 里能否手动运行 phoenix-v52-mcp？
  └─ Hermes 日志里 MCP 连接错误？

web_scan 永远失败
  ├─ 是否 pip install [full]？
  ├─ Chrome 扩展是否加载？有无连接标签？
  └─ 本机防火墙/端口？

截图失败
  ├─ macOS：屏幕录制权限
  └─ Win/Linux：是否 [desktop]（mss）
```

---

## 十二、与另外三份文档怎么配合

| 文档 | 什么时候读 |
|------|------------|
| `01_…提升了什么` | 讲「比 5.1.3 多啥」 |
| `02_…三态对比` | 讲「纯 Hermes / 装不死鸟 / 再加 5.2」 |
| **`Phoenix_V5.2_Technical_Specification.md`** | 写法条、对接实施 |
| **本文 `03`）** | **讲课、培训、写长文前的「母稿」** |

---

*文件名：`03_不死鸟_Phoenix_V5.2_完整介绍_路径原理导图全册.md` · 桌面包 `不死鸟_Phoenix_V5.2` 根目录。*
