# 安装顺序 — 两种用户必看

> **新人防晕**：先看 **`docs/START_HERE_新人只看这一页.md`**（zip 根放 **`【START】新人只看这一页.md`**）；从 **`phoenix_v52/packaging/`** 把 **`Iris_README.txt`**、**`Iris_Install_Python_first.txt`** 与四个 **`Iris_Install_*`** 复制到解压根目录 —— **安装入口为纯英文文件名**（避免 Windows 解压中文名乱码）；说明见 **`Iris_README.txt`** 与 START 一页。**Python 不够 3.10** 先跟 **`Iris_Install_Python_first.txt`**。**Windows 本机**用 **`Iris_Install_Windows.bat`**；**WSL / Hermes 走 Linux** 用 **`Iris_Install_Windows_WSL.bat`**；**苹果 Mac** 用 **`Iris_Install_macOS.command`**；**Linux** 用 **`Iris_Install_Linux.sh`**。每人只执行自己那一条。  
> **统一对外名**：**不死鸟 Phoenix · Iris（伊里斯）统一交付包（Delivery r1）** —— 完整说明见 **[`DELIVERY_Iris_伊里斯_统一交付包_完整安装说明.md`](./DELIVERY_Iris_伊里斯_统一交付包_完整安装说明.md)**；清单见仓库根 [`DELIVERY_MANIFEST.json`](../DELIVERY_MANIFEST.json)；zip 根请放 **[`不死鸟_Phoenix_Iris_r1_请先读.txt`](../不死鸟_Phoenix_Iris_r1_请先读.txt)**。

---

## 学员只看这三步

1. **装 Hermes**（没有才装；已有跳过）——用你们单独发的 **Hermes 官方安装包**。  
2. **解压 Iris 包**。**Windows 若中文文件名乱码**：先打开 **`Iris_README.txt`**；否则看 **`【START】新人只看这一页.md`**。  
3. **按系统一键**（每人只点自己那一条）：**用 Windows 本机**双击 **`Iris_Install_Windows.bat`**；**老师要求或 Hermes 用 WSL** 则双击 **`Iris_Install_Windows_WSL.bat`**；**用苹果 Mac** 用 **`Iris_Install_macOS.command`**；**用 Linux** 执行 **`./Iris_Install_Linux.sh`** → **重启 Hermes**。

---

> **本 zip 的定位**：这是 **Phoenix V5.2（MCP 扩展层）** 的交付包，**不包含** Hermes 安装程序，也**不包含**不死鸟 **V5.1.3 大脑** 的完整安装包。  
> **一键安装**：**桌面包**根目录的 `install_macos.sh` / `phoenix_v52/install_windows.bat`；**本仓库**为 `scripts/install_macos.sh` / `install_windows.bat`。它们完成 **V5.2 层**（venv + `phoenix-v52-mcp` + 合并 MCP），**末尾自带 Key/路由向导**（可选单模型兜底或五档说明）。**不是**从零一键变成「不死鸟全栈」——全栈仍需 **Hermes + 5.1.3 大脑**（可用 `install_full_stack` 编排；**Hermes 本体** 仍须单独安装）。

---

## 〇、先读这一句：5.2 有没有「包含」5.1.3？

| 问题 | 答案 |
|------|------|
| 5.2 是不是 5.1.3 的替代品？ | **不是**。5.1.3 是 Hermes **进程内**大脑插件；5.2 是 **独立 MCP 进程**。产品上是「叠罗汉」。 |
| 能不能把 5.1.3 **源代码焊进**这一个 Python 仓库？ | 在未把大脑源码并入 monorepo 的前提下，**不能**字面合并成一个 pip 包；能做的是 **一个 zip + 编排脚本** 连续装两层。 |
| 学员能不能「只点一次」装完大脑 + 5.2？ | **能**：见 **「〇点五、Iris 统一桌面包」**（`install_full_stack`）。仍须用户 **事先装好 Hermes**。 |

---

## 〇点五、Iris 统一桌面包（推荐对外只发这一个 zip）

目录约定见 `phoenix_v52/bundled/README.txt`。摘要：

```text
不死鸟_Phoenix_Iris_r1/
  不死鸟_Phoenix_Iris_r1_请先读.txt
  bundled/phoenix_v513/
  phoenix_v52/
```

在 **桌面包根目录** 执行：

- macOS / Linux：`./phoenix_v52/scripts/install_full_stack.sh`
- Windows：`powershell -NoProfile -ExecutionPolicy Bypass -File .\phoenix_v52\scripts\install_full_stack.ps1`

顺序：**必须**先有完整 `bundled/phoenix_v513`（含 `install.*`）→ 再装 V5.2（venv + pip + 合并 `mcp_servers.phoenix_v52`）→ 安装脚本末尾自带 **Key / 路由向导**（`setup_keys_optional.py`：选「单模型兜底」或「五档全路由」，并写入 `phoenix_install_profile.json`）。缺大脑时编排器**直接失败**；只要手脚请改用 `install_one_click` / `install_windows.bat` 等。开发克隆仓库不设大脑：先 `export PHOENIX_IRIS_ALLOW_NO_BRAIN=1`。

---

## 〇点六、新人「轮空」、一直 `Request timed out` 怎么办？

| 现象 | 常见根因 | 兜底做法 |
|------|----------|----------|
| 重试多次后仍超时 | 某一档 **没 Key**、或 **渠道名 / Base URL / 模型 id** 不一致（错配到别家 API） | 安装向导选 **[1] 入门**：Hermes **固定一个默认模型** + **至少填一个**对应渠道的 Key；先能对话再学五档。 |
| 想用语令 `/深度` 等切档 | 需要 **5.1.3 大脑** 与 **五档 Key 全齐** | 向导选 **[2] 完整**，并严格按 **V5.1.3 INSTALL** 配齐；向导里已提示「不要 MiniMax 渠道指到 DeepSeek URL」类错配。 |

说明：**真正拦截「空档仍去请求」** 属于 5.1.3 大脑 / Hermes 侧逻辑；本仓库在安装期用 **问答 + 最少一 Key + 档案 JSON** 把新人推到安全默认，减少蒙圈。自动化 CI 可设 **`PHOENIX_SKIP_KEY_WIZARD=1`** 跳过向导。

装完向导后会自动运行 **「小爷的不死鸟 · Iris 融合体检」**（`post_install_status.py`）：共 **9 个板块**自检（Hermes 目录、config、MCP 合并、可执行文件、venv、`.env` Key、向导档案、大脑目录启发式、GA 配置关键字），并提示本包 **15 个 MCP 工具点** 需重启 Hermes 后才生效。CI 可设 **`PHOENIX_SKIP_POST_INSTALL=1`** 跳过。

---

## 为什么不分两个 zip（除非你要单独卖 MCP）

| 方案 | 说明 |
|------|------|
| **推荐：一个包 + 本文分轨** | 学员只记一个文件夹；老用户直接跑脚本；新手先看下面「路径 A」。维护一份文档即可。 |
| **两个包** | 例如 `不死鸟_V5.1.3_底座.zip` + `不死鸟_V5.2_MCP.zip`。适合**渠道分开卖**或**法律上不能混装**时再拆；否则容易版本对不齐、用户搞混先装谁。 |
| **真·全栈一键（编排器）** | 本仓库已提供 **`install_full_stack`**：在统一 zip 内顺序调用「5.1.3 安装脚本 + V5.2 安装」；**不包含** Hermes 安装器。若还要图形安装器 App，那是另一层产品。 |

---

## 路径 A：从来没装过不死鸟（从零开始）

**目标**：拿到「Hermes + 不死鸟大脑 + 5.2 手脚」的完整体验。

1. **安装 Hermes**  
   按你们现有教程 / 官方文档（本包不提供 Hermes 安装包）。

2. **安装不死鸟 V5.1.3 + V5.2（推荐：统一 zip + 一条命令）**  
   完整 Iris zip 内应已含 **`bundled/phoenix_v513/`**（发行方用 `prepare_iris_bundled_brain` 打入）；在桌面包根执行 **`./phoenix_v52/scripts/install_full_stack.sh`**（Windows 用同路径的 **`install_full_stack.ps1`**）。编排器先跑大脑安装脚本，再装 V5.2；**V5.2 安装末尾自带 Key/路由向导**（见 **「〇点六」**）。详见上文 **「〇点五」**。

   若你仍使用「旧的两段式」交付：先按 **`不死鸟_Phoenix_V5.1.3`** 自带 INSTALL 装大脑，再单独跑 V5.2 的 `install_macos.sh` / `install_windows.bat`，然后手动把 MCP 写进 `config.yaml`（与下面 3–5 步等价）。

3. **（仅旧流程）再装本包 V5.2（一键）**  
   ```bash
   cd ~/Desktop/不死鸟_Phoenix_V5.2
   chmod +x install_macos.sh
   ./install_macos.sh
   ```  
   脚本结束会打印 **`phoenix-v52-mcp` 的绝对路径**。

4. **（仅旧流程）把 MCP 并进 Hermes**  
   在 **`~/.hermes/config.yaml`** 里增加脚本打印的 `mcp_servers.phoenix_v52` 段（与现有不死鸟配置**并存**，不要删 5.1.3 那段）。细节见 **`INSTALL_不死鸟_Phoenix_V5.2_完整安装说明.md`**。（`install_full_stack` 已含自动合并时可跳过手写。）

5. **重启 Hermes / gateway**，按该 INSTALL 里的「装后验收」勾选项自测。

---

## 路径 B：已经装过 V5.1.3，只想加 5.2

**目标**：不动大脑，只加 MCP 工具层。

1. **桌面包**：在 `不死鸟_Phoenix_V5.2/` 根目录执行 `./install_macos.sh`。**本仓库**：在 `phoenix_v52/` 下执行 `./scripts/install_macos.sh`（或 Windows 下 `install_windows.bat`）。
2. 把打印出的路径写入 **`~/.hermes/config.yaml`** 的 `mcp_servers.phoenix_v52`。
3. 重启 Hermes。

---

## 路径 C（可选，非「完整不死鸟」口径）：只要 Hermes + 工具，不要 5.1.3 大脑

技术上可以：**只装 Hermes** → 再跑本脚本 → 注册 MCP。模型能调 V5.2 提供的本机工具，但**没有** V5.1.3 那套不死鸟大脑行为与知识封装。  
若对外承诺的是「不死鸟完整版」，**不要**走这条当默认路径；仅在内部实验或极简场景说明即可。

---

## 和 INSTALL 长文的关系

- **先看本文**：决定你是路径 A 还是 B。  
- **再看** **`INSTALL_不死鸟_Phoenix_V5.2_完整安装说明.md`**：具体命令、`config.yaml` 片段、验收表、排障。

---

*不死鸟 Phoenix V5.2 · 桌面包根与 `phoenix_v52/docs/` 各放一份便于查找。*
