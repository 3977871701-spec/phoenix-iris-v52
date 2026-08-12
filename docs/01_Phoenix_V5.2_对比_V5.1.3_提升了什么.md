# 01 — Phoenix V5.2 对比 V5.1.3：提升了什么？

> **文档用途**：回答「5.2 比 5.1.3 多什么、少什么、不能替代什么」。  
> **配套阅读**：`02_爱马仕_Hermes_未装不死鸟_vs_已装不死鸟_vs_再加5.2_三态对比.md`、`03_不死鸟_Phoenix_V5.2_完整介绍_路径原理导图全册.md`。

---

## 一、先立规矩：二者不是「升级覆盖关系」

| 说法 | 对错 |
|------|------|
| 「5.2 是 5.1.3 的升级版，装 5.2 就可以删 5.1.3」 | **错**。5.2 是 **增量包**（MCP 卫星），5.1.3 是 **大脑插件**（`$PHOENIX_HOME`）。 |
| 「5.2 会改我的手动路由」 | **错**。路由仍以 **5.1.3 铁律**为准（`/深度` `/大神` `/真神`）。 |
| 「5.2 让我多了一批可被模型调用的本机工具」 | **对**。 |

**一句话**：**5.1.3 决定「用哪档模型、要不要确认」；5.2 决定「在本机上多能干多少脏活累活（文件/终端/浏览器桥等）」。**

---

## 二、总对比表（一眼看懂）

| 维度 | V5.1.3（不死鸟大脑） | V5.2（AutoExec / MCP 卫星） |
|------|----------------------|-----------------------------|
| **安装位置** | `$HERMES_HOME/phoenix/` + `plugins/phoenix_full/` | 独立目录 `phoenix_v52/` + venv + `phoenix-v52-mcp` |
| **进程** | 跑在 Hermes 进程内（插件 patch） | **独立子进程**（MCP stdio） |
| **核心能力** | 路由口令、确认框、真 `switch_model`、Provider 防串 Key、记忆、自愈、Doctor… | **工具执行面**：GA 风格 file/patch/write、code_run、web_scan/js、便签、技能流水、截图、ADB；**预算/风险/审计** |
| **配置入口** | `phoenix_open` / `config.json` / `.env` / `config.yaml` 中 phoenix 段 | **`config.yaml` → `mcp_servers.phoenix_v52`** |
| **数据落盘** | `$PHOENIX_HOME` 下 state、memory、evolution… | **`~/.hermes/phoenix_v52/`**（与大脑目录隔离） |
| **路由** | **手动挡**（精确前缀） | **不参与** |
| **与 GenericAgent** | 无整包合并 | **MIT 移植**浏览器栈（`ga_port`）+ 工具语义对齐 |
| **适合学员认知** | 「不死鸟怎么切档、怎么不串 Key」 | 「多了一组 MCP 工具，别和 Hermes 自带工具搞混」 |

---

## 三、5.2 相对 5.1.3「提升了什么」（能力向）

以下每一项，都是 **5.1.3 规格书未作为「独立 MCP 包」交付** 的增量（Hermes 本体可能已有部分重叠工具，见 §五）。

### 1. 本机执行工具面（对齐 GenericAgent 思路）

| 能力 | 5.1.3 | 5.2 |
|------|--------|-----|
| 结构化读文件（行号/关键字/截断） | 依赖 Hermes 自带 `read_file` 等 | **`phoenix_v52_file_read`**（GA 风格输出习惯） |
| 唯一块替换 `file_patch` | 依赖 Hermes `patch` | **`phoenix_v52_file_patch`** + `{{file:...}}` 展开 |
| 写文件 | 依赖 Hermes `write_file` | **`phoenix_v52_file_write`** |
| 跑 Python / Shell | 依赖 Hermes `execute_code` / `terminal` | **`phoenix_v52_code_run`**（同步、可中断） |
| 真浏览器 + 简化 DOM（保登录态） | Hermes 有 `browser_*`；**CDP 扩展桥**由 GA 栈实现 | **`phoenix_v52_web_scan` / `web_execute_js`**（**需 Chrome + GA 扩展**） |
| 全屏截图 | 视 Hermes/工具而定 | **`phoenix_v52_desktop_screenshot`**（macOS screencapture / Win&Linux `mss`） |
| ADB | 无默认 | **`phoenix_v52_adb_shell`**（高风险，需确认参数） |

### 2. 任务记忆与沉淀（轻量、与大脑记忆物理隔离）

| 能力 | 5.1.3 | 5.2 |
|------|--------|-----|
| 长期记忆 / 图谱 / 自愈 | **强**（`memory/`、`self_heal/`） | **不做替代** |
| 短期工作便签 | 可走大脑与对话上下文 | **`update_working_checkpoint` → JSON 文件** |
| 长期结算队列 | 大脑侧策略 | **`start_long_term_update` → jsonl 队列**（给后续人工/大脑消费） |
| 技能流水 | `skill_crystallizer` 等在大脑 | **`crystallize_skill` → skills_journal.jsonl**（卫星侧流水） |

### 3. 治理与风控（卫星内建）

| 能力 | 5.1.3 | 5.2 |
|------|--------|-----|
| 高档确认 | **phoenix_full** | **不参与** |
| 工具侧预算（步数/视觉次数等） | 偏 Hermes 全局 | **`BudgetGuard` 每 MCP 会话** |
| 高风险工具静默执行 | 应用层禁止 | **ADB 等需 `user_confirmed_high_risk=true`** |
| 审计 JSONL | TokenLedger 等（插件） | **`action_ledger.jsonl` + 脱敏** |

### 4. 工程与交付

| 项 | 5.1.3 | 5.2 |
|----|--------|-----|
| 单元测试 | 随大脑包 | **`pytest` 全绿（安装见包内）** |
| 跨平台安装脚本 | `install.sh` / `install.ps1`（大脑；Windows 上 **须 UTF-8-BOM** 否则乱码） | **`install_macos.sh` + `install_windows.bat` + `scripts/install.ps1`（UTF-8-BOM）+ venv** |
| 技术规格书 | `Phoenix_V5.1.3_Technical_Specification.md` | `Phoenix_V5.2_Technical_Specification.md` + **本文档系** |

---

## 四、5.2 **没有**提升、也**不该**抢的活

以下内容 **5.2 不宣称比 5.1.3 更强**，否则属于 **范围错误**：

1. **五档路由与口令拦截** — 仍在 **5.1.3 + phoenix_full**。  
2. **ProviderResolver / 防串 Key / doctor** — 仍在 **5.1.3**。  
3. **自动路由** — 当前产品策略 **手动**；5.2 **不解决**路由智能化。  
4. **替代 Hermes 内置 browser/terminal** — 可能 **并存**；由你在 Hermes 工具策略里 **裁剪暴露面**。  

---

## 五、与 Hermes **原生工具**的关系（避免「重复即浪费」）

Hermes 已有例如 `read_file`、`terminal`、`browser_navigate` 等。5.2 的价值在于：

- **同一套对话里**，模型可 **多一个供应商** 的工具实现（尤其 **GA 浏览器桥**、**file_patch 习惯**、**卫星审计**）。  
- 若你认为重复过多：在 Hermes 侧 **关掉部分内置工具** 或 **限制 MCP 工具列表**（取决于 Hermes 版本能力）。

**这不是 5.2 包内能单方面决定的**，需要 **你作为发行方**写清「推荐工具组合」。

---

## 六、升级建议路径（给学员/团队）

```text
① 已稳定跑 V5.1.3（手动切档 + doctor 无红）
        ↓
② 备份 ~/.hermes/config.yaml
        ↓
③ 安装 phoenix_v52 venv + pip install -e ".[mcp,full,desktop,dev]"
        ↓
④ 写入 mcp_servers.phoenix_v52（绝对路径）
        ↓
⑤ 重启 gateway / Hermes
        ↓
⑥ 小规模试调用 MCP 工具（先 file_read / budget_snapshot）
        ↓
⑦ 再开 web_scan（需 Chrome 扩展）
```

---

## 七、小结（可对外口述）

- **5.1.3**：不死鸟的 **大脑与规矩**（路由、确认、模型、记忆、自愈）。  
- **5.2**：在 Hermes 上挂的 **手脚卫星**（本机工具 + GA 浏览器桥 + 预算审计）。  
- **提升点**：**可执行面、可观测性（审计）、与 GA 工具链对齐**；**不是**把 5.1.3 扔掉。

---

*文件名：`01_Phoenix_V5.2_对比_V5.1.3_提升了什么.md` · 与桌面包 `不死鸟_Phoenix_V5.2` 同目录。*
