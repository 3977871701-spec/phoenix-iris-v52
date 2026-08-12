# Iris（Mac）全栈安装 — 客户交互全流程清单

> 与 **`一键安装_Mac.command`** → `install_macos_only.sh` → `install_full_stack.sh` 行为一致。  
> **无输入** = 终端只打印，客户不用打字；**有输入** = 必须按键或输入后回车。

---

## 〇、总览（客户会经历几大块）

| 大块 | 脚本 | 主要交互 |
|------|------|----------|
| A | 访达里 **`一键安装_Mac.command`** | 可选：系统弹窗点「好」 |
| B | **`install_full_stack.sh`** | 无输入（仅标题）；**在调用大脑前** 自动探测 Hermes `config.yaml` 是否已有 `model.default` + `model.base_url`（见 **C3c**） |
| C | **`bundled/phoenix_v513/install.sh`**（大脑） | **多处输入**（[6/7] 可选简化 **5 问** 或完整 **13 问**：模型 / URL / Provider / Key） |
| D | **`install_one_click.sh`**（V5.2） | **pip 无输入**；末尾 **Iris 向导 + 体检** |
| E | **`setup_keys_optional.py`** | **选 1/2**；选五档时另有 **建议块 +（macOS）弹窗 + y/N**；再 **多把 Key 回车或填写** |
| F | **`post_install_status.py`** | 无输入，只出报告 |

> **冷启动 vs 老用户（大脑）**：编排里 **`[1/3]` 每次都会执行** zip 内的 `bundled/phoenix_v513/install.sh`，**不会**因为「本机好像已经有过 5.1.3」就跳过。从没装过 → 会新建 `~/.hermes/phoenix`；以前装过 → 以 **当前 Iris zip 里的大脑文件为准做覆盖/升级**（`[1/7]` 有备份）。所以「某位学员早升级过」和「另一位全新机」在 **大脑是否执行** 上没有区别。  
> **「自动探测」只作用于问卷体验**：`B` 里跑的 **`hermes_brain_preflight`** 仅决定大脑 **[6/7]** 走 **Hermes 对齐快速路径** 还是 **完整/简化问卷**（见 **C3c**），**不是**「搜到已装 5.1.3 就不装」的逻辑。

### 〇-b、讲师口播（防踩坑）

把 zip 丢给 Hermes 里「让 AI 安装」**不会**完成本机一键：不会稳定创建 `.venv`、不会可靠合并 `mcp_servers.phoenix_v52`。学员必须 **解压 → 双击 `一键安装_Mac.command`**。

---

## A、双击「一键安装_Mac.command」

| 步骤 | 客户看到什么 | 要做什么 |
|------|----------------|----------|
| A1 | （若系统允许）AppleScript 对话框：`Iris（Mac 专用）将开始全栈安装。请保持网络畅通，点「好」继续。` | 点 **「好」**；若没弹窗可忽略 |
| A2 | 终端里开始跑 `install_macos_only.sh` → `install_full_stack.sh` | 保持终端不关 |

---

## B、`install_full_stack.sh`（编排层，无客户输入）

| 步骤 | 终端典型输出 | 输入 |
|------|----------------|------|
| B1 | `=== 不死鸟 Phoenix · Iris（伊里斯）— 全栈编排（大脑 + V5.2）===` 及桌面包根路径 | 无 |
| B2 | `[1/3] 执行 5.1.3 大脑 install.sh ...` | 无（接着进入大脑脚本） |
| B3 | `[2/3] 安装 Phoenix V5.2（末尾含 Key/路由向导）...` | 无（大脑全部结束后才出现） |

---

## C、大脑 `bundled/phoenix_v513/install.sh`

### C0、开场说明（只读，无输入）

- 标题：`Phoenix 一键安装程序` + 平台 `macOS`
- 提示看 `START_HERE.md`、`DELIVERY_GUIDE.md` 等
- `⚠️ 这个脚本不会自动弹网页。它会在终端里一步步引导你输入配置。`
- 列表：将安装到 `$PHOENIX_HOME`（一般为 `~/.hermes/phoenix`）、同步插件、皮肤、记忆/压缩/检查点、**引导填写模型与 Key**、配置五档映射、**自动重启 Gateway**；**不内置任何开发者 Key**

### C1、**有输入** — 是否开始

| 提示原文 | 客户操作 |
|----------|----------|
| `确认开始安装？(y/N):` | 输入 **`y`** 再回车开始；**其它或回车** = 取消退出 |

### C2、Hermes 入口检查（无输入；失败会直接退出）

- **未装 Hermes**、或 **`hermes` 被 Phoenix 劫持** → **`❌`** 并退出（需先修好再装）。
- **仅装 Hermes GUI、官方 CLI 未进 PATH**（终端里 `which hermes` 为空）但 **`~/.hermes` 已存在**（macOS）→ **黄色 `⚠️` 警告后仍继续安装**；装完请从「应用程序」打开 Hermes，并按官方文档把 `hermes` 加入 PATH 后再在终端执行 `hermes gateway …`。
- 脚本会尝试：PATH、`~/.local/bin/hermes`、Homebrew 常见路径、`/Applications` 下名称含 **Hermes** 的 `.app` 内可执行文件。

### C3、[1/7]～[5/7]（无输入）

| 段 | 内容概要 |
|----|----------|
| [1/7] | 备份 `config.yaml`、`.env`、`phoenix` 到 `~/.hermes/backups/phoenix_preinstall_*` |
| [2/7] | 拷贝大脑文件到 `~/.hermes/phoenix` |
| [3/7] | 同步 `phoenix_full` 插件到 Hermes |
| [4/7] | 安装皮肤 `~/.hermes/skins/phoenix.yaml` |
| [5/7] | 写入 Hermes 基础 YAML（皮肤、压缩、检查点、记忆、插件列表等） |

### C3b、产品理想顺序 vs 当前脚本顺序（先对齐预期）

| 维度 | 说明 |
|------|------|
| **产品理想** | 先让客户选 **Iris「单默认模型」还是「五档全路由」**（对应后面 **E1** 的 1/2），再带着选择去理解「日常要接哪条线、填几把 Key」。 |
| **当前实现** | **E1 在整包最后**（V5.2 装完才跑）；**大脑 [6/7] 先问模型/URL/Key**。因此学员会在 **尚未选 1/2** 时先看到 MiMo 等示例默认。 |
| **已做缓解** | 大脑 `install.sh` 在 [6/7] 开头增加了 **防懵总提示**；可选 **「简化配置」(y)** 只问 5 项（高档/兜底模型与 URL/Key 用安装器内置默认，适合一把聚合 Key）。完整模式仍保留 **13 问**；每步 **`read` 行首 `[n/13·只填…]` / `[简n/5·只填…]`** 标明本步是模型名、URL、Provider 还是 Key。 |
| **若要代码级「先 1/2 再 [6/7]」** | 需改编排（`install_full_stack.sh` 等），与大脑脚本拆段；**本清单当前仍按现有执行顺序书写**。 |

### C3c、Hermes 已配默认模型时的「快速路径」（编排层）

- **触发**：`install_full_stack.sh` 在调用大脑 `install.sh` **之前** 运行 `phoenix_v52/scripts/hermes_brain_preflight.py --export-bash`；若 `~/.hermes/config.yaml` 中 **`model.default`（或 `model` 块下的 default）与 `model.base_url` 均非空**，则导出 `PHOENIX_HERMES_PREFLIGHT_READY=1`。
- **效果**：大脑 **[6/7]** 内 **跳过**「简化 5 问 / 完整 13 问」问卷，**直接**用 Hermes 的模型 id + Base URL 对齐 Phoenix；高档默认模型 id 仍与「简化配置」相同。Key：若 `.env` 已有 `PHOENIX_DAILY_API_KEY` 则不再问；若 Hermes 的 `model.api_key` 为明文则尝试同步；否则 **只问一次** Key。
- **不触发**：无 `config.yaml`、缺 PyYAML、缺 `model.default` 或 `model.base_url`、或设置 **`PHOENIX_FORCE_BRAIN_MODEL_WIZARD=1`**（强制走完整问卷，调试用）。

### C4、[6/7] — **引导配置模型与 Key（全程有输入）**

先打印说明：

- `说明：这里填的是用户自己的 Key。安装包没有内置任何开发者 Key。`
- `模型链路说明：primary 是默认入口；fallback 是欠费/超时/失败时的救场模型。`
- `本地模型也可以做 fallback，例如 Ollama/LM Studio/vLLM 的 OpenAI 兼容地址。`
- （脚本会再打印三行「填写顺序」总提示，并说明 **简化 vs 完整**。）

#### C4a、分支：`是否使用简化配置？(y/N):`

| 选择 | 含义 | 会问几题 |
|------|------|----------|
| **`y`** | 高档（/深度、/大神、/真神）模型 id、兜底 Base URL/Provider/Key 使用安装器**内置默认**；日常与高档共用同一 `Base URL`，填 Key 时同时写入 `PHOENIX_DAILY_API_KEY` 与 `PHOENIX_PREMIUM_API_KEY` | **5**（每步 `read` 行内以 **`[简n/5·只填…]`** 标明本步是模型名 / URL / Provider / Key） |
| **`N` 或回车** | 完整模式，可自行定制每一档 | **13**（每步 **`[n/13·只填…]`** 前缀 + 冒号后输入） |

#### C4b、简化路径（5 问）

脚本会先打印一行总顺序：**模型名 → 模型名 → URL → Provider → Key**。

| 序号 | 本步只填 | 不要填 | 终端 `read` 提示要点（前缀已写明类型） |
|------|----------|--------|----------------------------------------|
| 简1/5 | 日常主用 **模型名称**（model id） | URL、Key | `[简1/5·只填模型名称…] 日常聊天默认用哪个模型？ … [xiaomi/mimo-v2.5]:` |
| 简2/5 | 日常兜底 **模型名称** | URL、Key | `[简2/5·只填模型名称] …救场用哪个模型？ … [xiaomi/mimo-v2-flash]:` |
| 简3/5 | 日常 **Base URL** | 模型名、Key | `[简3/5·只填URL] …https://… …:` |
| 简4/5 | 日常 **Provider 短名** | 整段 URL、Key | `[简4/5·只填Provider短名] … [nous-api]:` |
| 简5/5 | 日常 **API Key**（不回显） | 模型名当 Key | `[简5/5·只填API Key] …:` |

脚本会打印一行说明：默认深度/大神/真神模型 id 已写入（与完整模式默认值相同），日后可改 `config`。

#### C4c、完整路径（13 问）

每步在 **`read` 提示行首**用 **`[n/13·只填模型名称|只填URL|只填Provider短名|只填API Key]`** 标明类型；方括号末尾为默认值，回车即采用。

| 序号 | 本步**只填** | **不要**填 | 终端 `read` 提示要点 |
|------|-------------|------------|----------------------|
| 1/13 | 日常主用 **模型 id** | URL、Key | `[1/13·只填模型名称] … [xiaomi/mimo-v2.5]:` |
| 2/13 | 日常兜底 **模型 id** | URL、Key | `[2/13·只填模型名称] …` |
| 3/13 | 日常 **Base URL** | 模型名、Key | `[3/13·只填URL] …` |
| 4/13 | 日常 **Provider 名称** | URL、Key | `[4/13·只填Provider短名] …` |
| 5/13 | 日常 **API Key**（不回显） | 模型名当 Key | `[5/13·只填API Key] …` |
| 6/13 | 兜底 **Base URL** | 模型名、Key | `[6/13·只填URL] …` |
| 7/13 | 兜底 **Provider** | URL、Key | `[7/13·只填Provider短名] …` |
| 8/13 | 兜底 **API Key**（不回显） | 模型名 | `[8/13·只填API Key] …` |
| 9/13 | `/深度` **模型 id** | URL、Key | `[9/13·只填模型名称] …` |
| 10/13 | `/大神` **模型 id** | URL、Key | `[10/13·只填模型名称] …` |
| 11/13 | `/真神` 第二路 **模型 id** | URL、Key | `[11/13·只填模型名称] …` |
| 12/13 | 高档 **Base URL** | 模型名、Key | `[12/13·只填URL] …` |
| 13/13 | 高档 **API Key**（不回显） | 模型名 | `[13/13·只填API Key] …` |

随后脚本会写 `config.yaml` / `config.json` 路由与 `phoenix_open`，**本段无再输入**。

### C5、[7/7] — 自检 + Doctor + Gateway（一般无输入）

- Python 语法检查、`doctor.py --fix`、`hermes gateway restart`、`doctor.py --verify`、安装后 Hermes 复检。  
- 若 Doctor 在个别版本里另有提问，**以当时终端为准**。

### C6、大脑安装结束横幅（只读）

- `✅ Phoenix 安装完成`、文档路径、`下一步建议`（你好、普通问句、`/深度` 测高档等）。

---

## D、`install_one_click.sh`（V5.2）

| 段 | 说明 | 输入 |
|----|------|------|
| D1 | 创建 `.venv`、`pip install`（耗时，仅日志） | 无 |
| D2 | `=== Phoenix V5.2.1 安装完成 ===`、合并 MCP 到 **`$HERMES_HOME/config.yaml`**（未设则 `~/.hermes`）；**合并失败会 FAIL 退出**（勿忽略红字） | 补救：`phoenix_v52` 下 `bash scripts/repair_iris_mcp_merge.sh` |
| D3 | `=== Key / 路由向导 ... ===` 进入 **E** | 见下节 |

---

## E、`setup_keys_optional.py`（Iris：单模型 vs 五档 + 通用 Key）

### E0、开场（只读）

- 大标题：`小爷的不死鸟 · Iris（伊里斯）· 安装引导（路由二选一）`
- 说明轮空、MCP、装完有「融合体检」等。

### E1、**有输入** — 路由二选一

| 提示原文 | 客户操作 |
|----------|----------|
| `请按键：1 = 单默认模型   2 = 五档路由（直接回车默认 1）:` | **`1` 或回车** = 单默认模型；**`2`** = 五档；其它会要求重输 |

### E2、选 [1] 时（只读说明 + Key）

- 打印三件事：Hermes 设默认模型、下面填 Key、重启试「你好」。
- `下面逐项输入 API Key；**直接回车跳过该项**（输入过程默认不回显）。`
- 依次出现 **getpass** 行（**每项可回车跳过**）：

| 提示样式 | 含义 |
|----------|------|
| `OpenAI  [OPENAI_API_KEY]:` | OpenAI 系 Key |
| `Anthropic  [ANTHROPIC_API_KEY]:` | Anthropic 系 |
| `Google AI  [GOOGLE_API_KEY]:` | Google |
| `DeepSeek  [DEEPSEEK_API_KEY]:` | DeepSeek |
| `Moonshot  [MOONSHOT_API_KEY]:` | Moonshot |
| `MiniMax  [MINIMAX_API_KEY]:` | MiniMax |

若 **六项全跳过**，会再问：

| 提示原文 | 客户操作 |
|----------|----------|
| `仍跳过？请输入大写 YES 确认跳过，其它任意键重新填 Key:` | 填 **`YES`** 才允许零 Key 继续；否则重新填一轮 |

### E3、选 [2] 时（五档）

1. **终端**：先打印一块「五档路由 · 配 Key 建议」（建议第三方聚合、一把 Key 多模型；并提示大脑 [6/7] 可选「简化配置」）。
2. **macOS 可选**：系统弹窗 `display alert`（标题「不死鸟 · Iris」），文案概要同上（无弹窗环境可忽略）。
3. **有输入**：`你是否已有「一把可调多模型」的聚合/中转 Key？(y=是；N/回车=否):` —— 仅影响后续几行引导话术（有聚合强调同 Base URL + 简化配置；无聚合强调按 INSTALL 逐项）。
4. 再打印「您选择了 [2]…」、五档口令说明 + 逐项 **同上 getpass**（五档模式可不强制六项都有，但须与大脑侧 Key / URL / 模型 id 对齐）。

### E4、收尾（只读为主）

- 可能写入 `~/.hermes/.env`、`phoenix_install_profile.json`、复制 `hermes_skin_branding_SPEC.txt`、写 `Iris_路由使用提示.txt`。
- `── 接下来：小爷的不死鸟 · 安装融合体检（自动扫描）──`

---

## F、`post_install_status.py`（融合体检，无输入）

- 打印带 **①～⑫**（或当前版本板块数）的 **✓ / ! / ✗** 表，**不要求按键**；由 **`install_one_click.sh` 自动调用**，学员无需再跑其它检测命令。

### F2、讲师 / 售后逐项对照（可选）

- **对照表（打印或投屏）**：同目录 **`IRIS_学员版安装验收对照表.md`** —— **不是给学员看的**；学员只看安装终端里自动打印的融合体检表即可。  
- **额外 shell 自检**（CI / 深度排障）：`phoenix_v52/scripts/verify_student_iris_install.sh`（与 ①～⑫ 有重叠，**非学员必做**）。

---

## G、安装全部结束（Mac）

- 终端提示重启 Hermes；可能 **自动打开** `~/.hermes/Iris_路由使用提示.txt`（或皮肤 SPEC）所在访达位置。

---

## 与「先选单模型/五档再填大脑 Key」的说明

- **产品理想**：先 **E1 选 1/2**，再填大脑 [6/7] 的 URL/Key，学员心智更顺。  
- **当前代码**：仍是 **先 [6/7] → 再装 V5.2 → 最后 E1**；若要调换，需改编排脚本与大脑安装分段。  
- **当前已做**：大脑 [6/7] 有 **简化 5 问 / 完整 13 问** 分支；Iris 向导选 **五档** 时有 **聚合 Key 建议**（含 macOS 弹窗）与 **y/N** 分流话术；清单 **C3b / C4 / E3** 与终端一致。

---

*文档随 Iris Mac 分发更新；若脚本文案有改动，请以 `bundled/phoenix_v513/install.sh` 与 `phoenix_v52/scripts/setup_keys_optional.py` 为准。*
