# 不死鸟 Phoenix · **Iris（伊里斯）** 统一交付包 — 完整安装说明（定稿 r1）

> **新人先别看本文。** 请打开 **`docs/START_HERE_新人只看这一页.md`**（打包时请在 zip 根目录再放一份 **`【START】新人只看这一页.md`** 同内容副本）。  
> **神话代号**：**Iris / 伊里斯** — 彩虹女神、众神信使之一，与 Hermes「传讯」气质相合。  
> **本文定位**：写清 **叫什么、要几个包、谁先谁后、装完怎么验收**；**Windows 编码与乱码** 见 **第六节**（务必给工程/打包同事看）。  
> **配套**：`DELIVERY_MANIFEST.json`、`bundled/README.txt`、`README_安装顺序_两种用户必看.md`。  
> **zip 根目录**：除 **`不死鸟_Phoenix_Iris_r1_请先读.txt`** 外，从 **`phoenix_v52/packaging/`** 复制 **`Iris_README.txt`**、**`Iris_Install_Python_first.txt`**（**先装 Python 3.10+** 图文+链接；版本不够时安装脚本会提示打开）、**`Iris_Install_Windows.bat`**、**`Iris_Install_Windows_WSL.bat`**、**`Iris_Install_macOS.command`**、**`Iris_Install_Linux.sh`** 与 **`【START】新人只看这一页.md`**（同 `docs/START_HERE` 内容）到解压根目录。

---

## 一、这一版叫什么？还叫不叫「5.3」？

**不建议**把整包营销成「5.3」——容易和真实软件版本混淆（大脑仍是 **V5.1.3** 产品线，MCP 卫星是 **V5.2.1**）。

| 名称 | 含义 |
|------|------|
| **不死鸟 Phoenix · Iris（伊里斯）统一交付包（Delivery r1）** | **对外主名称**：一个 zip 编排两层；**Iris** = 本版神话代号；**r1** = 交付清单版次。 |
| **V5.1.3** | 不死鸟**大脑**（`bundled/phoenix_v513` 里那份，以你们实际放入的版本为准）。 |
| **V5.2.1** | 不死鸟 **MCP 手脚**（本仓库 `phoenix_v52`，`pyproject.toml` 版本号）。 |
| **Hermes Agent** | **独立产品**；由你们**另给学员官方安装包**，**不**随本交付包再分发（除非你们另有许可与打包策略）。 |

一句话对外：**「请下载：不死鸟 Phoenix · Iris（伊里斯）统一交付包 r1；先装 Hermes；再解压本包按下面做。」**

---

## 二、学员到底要拿几个「安装包」？

| 序号 | 内容 | 谁给 | 是否必须 |
|------|------|------|----------|
| ① | **Hermes 官方安装包** | 你们发给学员（与不死鸟 zip **可分两个链接**） | **必须先能装上**（已装可跳过） |
| ② | **不死鸟 Phoenix · Iris 统一交付包 r1**（**只发一个 zip 给全班**） | 你们发给学员 | 装不死鸟必用 |

**同一个 zip、多系统共用**：zip 里**同时**包含 **`Iris_Install_Windows.bat` / `Iris_Install_Windows_WSL.bat` / `Iris_Install_macOS.command` / `Iris_Install_Linux.sh`** 四个入口；学员解压后 **只按自己系统点其中一个**（勿四个全点），说明见 **`Iris_README.txt`**。**不要**再按 Windows/Mac 各打一个 zip——增加分发与版本分叉成本。

**统一 zip 解压后目录（打包时请按此结构）：**

```text
Phoenix_Iris_r1/                     ← 推荐根目录名（纯英文，全平台解压最省心；对外 zip 文件名可仍用中文）
  不死鸟_Phoenix_Iris_r1_请先读.txt
  Iris_README.txt                      ← 纯英文文件名；说明「四个 Iris_Install_* 各给谁用」+ 乱码自救（UTF-8-BOM）
  Iris_Install_Python_first.txt       ← Python 不够 3.10 时先看：下载链接 + PATH + 自检（UTF-8-BOM）
  【START】新人只看这一页.md
  Iris_Install_Windows.bat            ← 给「用 Windows 本机、Hermes 也在 Windows」的同学；双击
  Iris_Install_Windows_WSL.bat         ← 给「老师要求 WSL」或「Hermes 只在 WSL/Linux」的同学；双击后进 WSL2 安装（没装 WSL 勿点）
  Iris_Install_macOS.command          ← 给「用苹果 Mac」的同学；chmod +x 后双击或 bash
  Iris_Install_Linux.sh               ← 给「用 Linux」的同学；chmod +x 后 ./Iris_Install_Linux.sh
  bundled/
    phoenix_v513/
  phoenix_v52/
```

- **只有一个不死鸟 zip** 即可；**Hermes 不算在「不死鸟 zip」里**，但学员心里要记「两件事：先 Hermes，再不死鸟」。

---

## 三、学员只看这三步（防晕极简）

1. **装 Hermes**（没有才装；装过跳过）——用你们提供的 **Hermes 官方安装包**。  
2. **解压 Iris 包**。**在 Windows 上若发现中文文件名乱码**：先打开 **`Iris_README.txt`**（文件名全英文，记事本可正常读说明）；其它系统可直接看 **`【START】新人只看这一页.md`**。若 **`py -3 --version` / `python3 --version` 低于 3.10**：先打开 **`Iris_Install_Python_first.txt`** 跟做，装完再跑一键。  
3. **按系统一键**（每人只点自己那一条）：**用 Windows 本机**双击 **`Iris_Install_Windows.bat`**；**老师要求或 Hermes 走 WSL** 则双击 **`Iris_Install_Windows_WSL.bat`**；**用苹果 Mac** 用 **`Iris_Install_macOS.command`**；**用 Linux** 执行 **`./Iris_Install_Linux.sh`**（均需已复制到解压根目录，见第二节目录树）。装完跟向导、看体检，**重启 Hermes**。

---

## 四、全栈安装（5.1.3 大脑 + 5.2 MCP）

**优先用第三节「一键」脚本**（已复制到解压根目录时）：Windows / WSL / macOS / Linux 见上表，内部仍调用本节下列命令。

若需**手动**在 **解压根目录**（例如 `不死鸟_Phoenix_Iris_r1`）执行：

**macOS / Linux**

```bash
chmod +x phoenix_v52/scripts/install_full_stack.sh
./phoenix_v52/scripts/install_full_stack.sh
```

**Windows（PowerShell）**

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\phoenix_v52\scripts\install_full_stack.ps1
```

**脚本会做什么（顺序）**

1. **必须有** `bundled/phoenix_v513/`，且其中含 **`install.sh` / `install.ps1` / `install.bat` 之一**；否则 **立即失败**（完整 Iris 不允许「只有壳」）。发行方打 zip 前用 `scripts/prepare_iris_bundled_brain.sh`（或 Windows 下同名 `.ps1`）把 5.1.3 拷入，并跑 `scripts/verify_iris_release_bundle.sh`。仅在本机克隆调试、暂不装大脑：设置环境变量 **`PHOENIX_IRIS_ALLOW_NO_BRAIN=1`** 后再跑全栈（勿用于发给学员的包）。  
2. 按平台执行大脑安装脚本（Windows 优先 `install.ps1` / `install.bat`）。  
3. 再执行 **V5.2**（创建 `phoenix_v52/.venv`、`pip install`、合并 `~/.hermes/config.yaml` 里的 `mcp_servers.phoenix_v52`）。  
4. 运行 **小爷的不死鸟 · 路由/Key 向导**（`setup_keys_optional.py`）：选 **单默认模型** 或 **五档全路由**，并写入 `phoenix_install_profile.json`。  
5. 运行 **Iris 融合体检**（`post_install_status.py`）：**9 个板块**自检 + 提示本包 **15 个 MCP 工具** 需重启 Hermes 后生效。

若只要 **V5.2 手脚层**、不要本编排器：不要用 `install_full_stack`，改用下节 **「只装 V5.2」** 入口。

---

## 五、只装 V5.2（大脑已装好，老用户）

在 `phoenix_v52/` 目录：

- macOS / Linux：`./scripts/install_one_click.sh`（或 `install_macos.sh`）  
- Windows：双击 `install_windows.bat`

同样含 **向导 + 融合体检**（除非设置跳过环境变量，见第十节）。

---

## 六、Windows 专章（编码、乱码、ParserError — 一次说清）

### 6.1 根因（为什么「装个脚本也炸」）

| 现象 | 常见根因 |
|------|----------|
| **双击 `Iris_Install_*.bat` 首行出现「锘?echo」、整窗乱码命令** | 多为 **UTF-8-BOM + cmd 默认 ANSI** 叠加；或拿到的是 **被微信/旧工具改坏编码** 的副本。本仓库 **`Iris_Install_*.bat` 已固定为无 BOM 纯 ASCII**；请向老师要 **最新 zip**，用 **7-Zip** 解压后再双击。 |
| **解压后**中文文件名变成 **「浣跨敤…」「涓嶆楦…」** 等 | zip 在 **Mac / 部分工具** 下生成时，文件名按 **UTF-8** 存；Windows **资源管理器 → 解压全部** 有时按 **GBK** 去解，**不是文件坏了**。**自救**：① 根目录四个安装入口已改为 **纯英文 `Iris_Install_*`**，请按 **`Iris_README.txt`** 对照点击；② 用 **7-Zip** 重新解压并打开 **UTF-8 文件名**；③ 发行方下次打 zip 时根文件夹可用纯英文 **`Phoenix_Iris_r1`**。 |
| **360 压缩等解压** 或 **bat / 安装过程中文乱码** | 尽量用 **7-Zip**；安装脚本已在 **PowerShell 子进程** 内强制 **UTF-8 控制台代码页**；仍乱码时见 **`Iris_README.txt`**（Windows 终端、字体、系统 UTF-8 Beta）。 |
| `ParserError`、缺引号/括号、中文变成「锟斤拷」 | **Windows PowerShell 5.1** 把 **UTF-8 无 BOM** 的 `.ps1` 当成 **系统 ANSI（如 GBK）** 读，源码里的中文串被掰断，整文件语法错位。 |
| `.bat` 里 `echo` 中文乱码 | cmd 默认代码页不是 UTF-8。 |

### 6.2 Iris r1 本仓库已做的修复（「七七八八」里与编码相关的）

| 项 | 说明 |
|----|------|
| **`Iris_Install_*.bat` / `Iris_README.txt`** | 安装入口使用 **纯英文文件名**；**`Iris_Install_*.bat` 为 UTF-8 无 BOM + 全 ASCII**（首行即 `@echo off`），避免 **中文区 cmd** 把 UTF-8-BOM 读成 **「锘?」** 导致整份 bat 语法崩；仍含 **`chcp 65001`** 以便后续英文输出稳定。`Iris_README.txt` 为 UTF-8-BOM 中文说明。 |
| **`scripts/windows_utf8_console.ps1`** | `install.ps1` / `install_full_stack.ps1` 共用：**Win32 SetConsoleCP / SetConsoleOutputCP(65001)** + UTF-8 .NET 编码；编排器里 **嵌套 powershell.exe -File** 会先 dot-source 再跑，减轻 **子进程** 中文输出乱码。 |
| **`scripts/install.ps1` / `scripts/install_full_stack.ps1`** | 以 **UTF-8 带 BOM** 保存；**`.gitattributes`** 固定 **`eol=crlf`**，减少 zip 在 Windows 上换行异常。 |
| **`install_windows.bat` / `scripts/install_one_click.bat`** | 首行 **`chcp 65001 >nul`**，改善 cmd 内中文输出。 |
| **`install.ps1` 内** | 在 Windows PowerShell **5.x** 下尝试 **`chcp 65001`** 并设置 **Console 输入/输出为 UTF-8**，减轻 `Write-Host` 乱码。 |

### 6.3 大脑（`bundled/phoenix_v513`）里的脚本 — 必须由你们发行侧保证

| 项 | 说明 |
|----|------|
| **`install.ps1`（若有）** | **必须 UTF-8 带 BOM**；否则 5.1.3 大脑在 Win 上仍会 ParserError。 |
| **修法** | VS Code：**通过编码保存 → UTF-8 with BOM**；或 Python：`open(p,encoding='utf-8').read()` → `open(p,'w',encoding='utf-8-sig').write(...)`。 |
| **打 zip** | 勿对 `.ps1` 做「去 BOM」或错误转码；Git 检出若丢 BOM，发版前用上面 Python 再写一遍。 |

### 6.4 仍异常时的降级

| 做法 | 说明 |
|------|------|
| 换 **PowerShell 7+** 执行 | 对 UTF-8 **无 BOM** 的容忍度更好（**仍建议**发布物统一 BOM，以兼容系统自带 5.1）。 |
| Hermes 用 **WSL2** | 官方体验以 Linux/WSL 为主，可绕开大量原生 Windows 边角。 |

### 6.5 `Iris_Install_Windows_WSL.bat`（Windows 上触发 WSL 内安装）

| 项 | 说明 |
|----|------|
| **适用** | 本机已安装 **WSL2** 且默认发行版可 `bash`；希望 **在 Linux 环境** 跑 `install_full_stack.sh`（与原生 `Iris_Install_Windows.bat` 二选一，勿混用两套 Python）。 |
| **原理** | 用 `wsl wslpath -a` 把 **Iris 根目录**（含 `phoenix_v52` 的那一层）转成 `/mnt/...`，再在 WSL 内 `cd` 后执行 `bash ./phoenix_v52/scripts/install_full_stack.sh`。**仍须在 Windows 侧双击 .bat**，不要在 WSL 里直接执行 `.bat` 文本。 |
| **失败** | 若 `wslpath` 报错或路径含极端特殊字符：请手动打开 **WSL 终端**，`cd` 到对应 `/mnt/c/...` 后执行同一 `bash` 命令。 |

---

## 七、装完怎么算「真的装完了」？

1. **融合体检**里 **「✗」越少越好**；重点看：`mcp_servers.phoenix_v52`、`phoenix-v52-mcp` 路径存在、`~/.hermes/.env` 是否有 Key（单模型路径至少一把）。  
2. **重启 Hermes / gateway**（改 `config.yaml` 或 `.env` 后必须重启）。  
3. 对话里试：**你好**；若用 MCP，再试工具（见 `INSTALL_不死鸟_Phoenix_V5.2_完整安装说明.md` 验收表）。

---

## 八、路径对照（新人 / 老人）

| 学员状态 | 做法 |
|----------|------|
| 什么都没有 | ① Hermes → ② Iris 统一交付包 → `install_full_stack` |
| 已有 Hermes，没有不死鸟 | ② Iris 统一交付包 → `install_full_stack` |
| 已有 Hermes + 5.1.3，只要 5.2 | `phoenix_v52` 下 `install_one_click` / `install_windows.bat` |
| 只要工具、不要大脑（非完整口径） | 只装 5.2；不推荐对外默认承诺「完整不死鸟」 |

---

## 九、轮空 / 超时（新人常见）

向导 **选 [1] 单默认模型**：Hermes 固定默认模型 + **至少一把 Key**，先能说话再学五档。  
向导 **选 [2] 五档**：按 **V5.1.3 INSTALL** 配齐各档；**渠道 / Base URL / 模型 id** 勿混挂。  
详见 `README_安装顺序_两种用户必看.md` **§〇点六**。

---

## 十、无人值守 / CI（可选）

| 环境变量 | 作用 |
|----------|------|
| `PHOENIX_SKIP_KEY_WIZARD=1` | 跳过路由/Key 向导 |
| `PHOENIX_SKIP_POST_INSTALL=1` | 跳过融合体检 |
| `PHOENIX_INSTALL_NONINTERACTIVE=1` | Windows `install.ps1` 末尾不按 Enter（编排器已设） |
| `PHOENIX_V52_PKG` | 指向 `phoenix_v52` 根（体检脚本用；安装脚本会自动设） |

---

## 十一、发行方打 zip 自检清单（你们内部）

- [ ] zip 内**勿带入** Mac 自动生成的 **`__MACOSX/`** 垃圾夹（占体积、误导学员）；Mac 侧请用 `zip -r` 排除或专用打包脚本，勿直接「右键 → 压缩」默认产物。  
- [ ] zip 根目录已从 **`phoenix_v52/packaging/`** 复制：**`Iris_README.txt`**、**`Iris_Install_Python_first.txt`**、**`Iris_Install_Windows.bat`**、**`Iris_Install_Windows_WSL.bat`**、**`Iris_Install_macOS.command`**、**`Iris_Install_Linux.sh`**，以及 **`【START】新人只看这一页.md`**、**`不死鸟_Phoenix_Iris_r1_请先读.txt`**。
- [ ] `bundled/phoenix_v513/` 内为 **完整 5.1.3 释放内容**，且含 **install** 入口；**`install.ps1` 已 UTF-8-BOM**。  
- [ ] `phoenix_v52/` 为当前 **V5.2.1** 可安装树（含 `pyproject.toml`、`scripts/`）。  
- [ ] 根目录推荐名 **`不死鸟_Phoenix_Iris_r1/`**；若学员 **Windows 解压中文路径乱码** 反馈多，发行包可改用纯英文根目录名 **`Phoenix_Iris_r1/`**（内容不变）。  
- [ ] 更新 `DELIVERY_MANIFEST.json` 中 `delivery_revision`（如 `r2`）及 **`codename_*`**（若换代号），便于溯源。

---

## 附录 A · 神话代号：r1 已定为 Iris；后续版本候选

| 英文名 | 常见中译 | 备注 |
|--------|----------|------|
| **Iris** | **伊里斯** | **r1 已采用** |
| Pheme | 菲墨 | 传言、声名 |
| Caduceus | 商神杖 | Hermes 符号 |
| Angelos | 安哲洛斯 | 希腊语「使者」，与 angel 同源 |

---

*不死鸟 Phoenix · **Iris（伊里斯）** · Delivery **r1** · 组件版本以 `DELIVERY_MANIFEST.json` 与 `pyproject.toml` 为准。*
