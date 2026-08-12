# INSTALL — 不死鸟 Phoenix V5.2 完整安装说明

> **本文定位**：把「从拿到桌面包 → 能用 MCP」**写在一处**，避免只在 README / 规格书里分散找。  
> **Iris 统一交付包（5.1.3 + 5.2 一条命令）**：见 **[`DELIVERY_Iris_伊里斯_统一交付包_完整安装说明.md`](./DELIVERY_Iris_伊里斯_统一交付包_完整安装说明.md)**（定稿主文档）。  
> **先读谁**：若你**还没分清**自己是「从零」还是「老用户只加 5.2」，请先打开 **`README_安装顺序_两种用户必看.md`**。

---

## 〇、两种人怎么用（与本包「一键」的边界）

| 你是谁 | 怎么做 | 本包 `install_macos.sh` 管到哪一步 |
|--------|--------|-----------------------------------|
| **从没装过不死鸟** | 先 **Hermes** → 再 **V5.1.3 底座**（你们另一条交付物）→ 再跑本包脚本接 MCP | **只一键安装 V5.2（MCP）**；**不**含 Hermes / 5.1.3 安装 |
| **已装 V5.1.3** | 直接跑本包脚本，再把 MCP 写进 `config.yaml`，重启 Hermes | **一键安装 V5.2** 即完成本层 |

**本 zip 默认仍指「仅 V5.2 层」**；若你使用 **Iris 统一交付包**（内含 `bundled/phoenix_v513`），则可在解压根目录用 **`install_full_stack`** 一键编排 **5.1.3 + 5.2**，详见 **`DELIVERY_Iris_伊里斯_统一交付包_完整安装说明.md`**。

---

## 一、安装包是什么（你手里应有什么）

**桌面包路径**：

```text
~/Desktop/不死鸟_Phoenix_V5.2/
```

**必备子目录/文件**：

| 项 | 说明 |
|----|------|
| `phoenix_v52/` | Python 项目根（含 `pyproject.toml`、`phoenix_v52/` 源码包） |
| `install_macos.sh` | macOS / Linux 一键安装 |
| `phoenix_v52/install_windows.bat` | Windows 本机安装（Hermes 仍建议 WSL2） |
| `00_目录索引_所有文件在这里.md` | 文档总入口 |

---

## 二、环境要求

| 项 | 要求 |
|----|------|
| Python | **3.10+**（推荐 3.11–3.12；本机已测含 3.14 venv） |
| Hermes | 已安装且能正常对话；`~/.hermes/config.yaml` 可编辑 |
| 网络 | **首次** `pip install` 需联网拉依赖 |
| 真浏览器工具（可选） | Chrome + GenericAgent `tmwd_cdp_bridge` 扩展（见 `phoenix_v52/README.md`） |

---

## 三、macOS / Linux 安装（推荐）

### 3.1 命令

```bash
cd ~/Desktop/不死鸟_Phoenix_V5.2
chmod +x install_macos.sh
./install_macos.sh
```

脚本会：

1. 在 `phoenix_v52/.venv` 创建虚拟环境  
2. 执行 `pip install -e ".[mcp,full,desktop,dev]"`  
3. **打印** `phoenix-v52-mcp` 的**绝对路径**（下一步要用）

### 3.2 接入 Hermes

编辑 **`~/.hermes/config.yaml`**，在合适缩进下增加（**command 改成你终端里打印的路径**）：

```yaml
mcp_servers:
  phoenix_v52:
    command: "/绝对路径/.../不死鸟_Phoenix_V5.2/phoenix_v52/.venv/bin/phoenix-v52-mcp"
    args: []
```

### 3.3 重启

重启 **Hermes** 或 **gateway**（与你平时改 `config.yaml` 后一致）。

---

## 四、Windows 安装

### 4.1 本机 Python

```bat
cd 桌面\不死鸟_Phoenix_V5.2\phoenix_v52
install_windows.bat
```

### 4.1a PowerShell 一键安装（避免乱码 / ParserError）

若你曾遇到 **`install.ps1` 中文乱码**、**字符串未闭合**、**缺少右括号 `)`** 等解析错误，多半是脚本被存成了 **UTF-8 无 BOM**，而 **Windows PowerShell 5.x 会按系统代码页误读**。本仓库的 `phoenix_v52/scripts/install.ps1` 已按 **UTF-8 带 BOM** 保存；打 zip 时不要对该文件做「去 BOM」或错误转码。

在 **`phoenix_v52` 目录**下执行：

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\install.ps1
```

（可选）已安装 **PowerShell 7+** 时，对无 BOM 的 UTF-8 容忍度更好，但仍建议发布物统一为 **UTF-8-BOM**，以兼容系统自带的 Windows PowerShell。

### 4.2 Hermes 与 WSL

- **官方 Hermes 体验以 WSL2 / Linux 为主**；若主用 Windows，建议在 **WSL2 内**重复 **第三节**（Linux 路径）。  
- 若坚持 Windows 原生 Hermes：`config.yaml` 里 `command` 指向：

```text
...\phoenix_v52\.venv\Scripts\phoenix-v52-mcp.exe
```

### 4.3 接入与重启

同 **3.2 / 3.3**，路径改为 Windows 形式。

---

## 五、装后验收（建议逐项打勾）

| 步骤 | 操作 | 期望 |
|------|------|------|
| 1 | `cd phoenix_v52 && .venv/bin/python -c "import phoenix_v52; print(phoenix_v52.__version__)"` | 打印 **5.2.x** |
| 2 | 同上目录 `pytest -q` | **全绿**（需已 `pip install -e ".[dev]"`，安装脚本已含 dev） |
| 3 | Hermes 里对话，让模型调用 **`phoenix_v52_budget_snapshot`**（或 Hermes 显示的 `mcp_phoenix_v52_*` 同名工具） | 返回 JSON，含 `limits` / `usage` |
| 4 | 试 **`phoenix_v52_file_read`** 读一小文件 | 成功或明确路径错误 |
| 5 | （可选）配置 Chrome 扩展后试 **`web_scan`** | 有标签或明确「无标签」提示 |

---

## 六、装前 vs 装后（对照一句话）

| 状态 | 说明 |
|------|------|
| **装前（推荐全栈用户）** | 已有 Hermes + 不死鸟 V5.1.3 大脑；**尚无** `phoenix_v52` MCP 进程。 |
| **装前（仅 Hermes、无 5.1.3）** | 仅有 Hermes；**无**不死鸟大脑；装完 5.2 后只有 MCP 工具，**不等于**完整不死鸟产品口径。 |
| **装后** | `config.yaml` 注册 `mcp_servers.phoenix_v52` 且重启成功 → 模型可多调一组 **本机执行工具**；数据在 `~/.hermes/phoenix_v52/`。 |

---

## 七、卸载 / 回滚

1. 编辑 `~/.hermes/config.yaml`，**删除或注释**整个 `phoenix_v52` 的 `mcp_servers` 条目。  
2. 重启 Hermes / gateway。  
3. （可选）删除 `~/.hermes/phoenix_v52/` 目录以清数据。  
4. （可选）删除桌面包或 `phoenix_v52/.venv`。

---

## 八、常见问题

| 现象 | 处理 |
|------|------|
| MCP 工具不出现 | `command` 是否**绝对路径**？Hermes 是否**重启**？ |
| `Permission denied` | `chmod +x install_macos.sh`；或检查 venv 是否在受保护目录 |
| 仅要文件/终端、不要浏览器 | 可只装 `pip install -e ".[mcp,dev]"`，不装 `[full]`（浏览器工具会报缺依赖） |

---

## 九、文档索引（装完还想深读）

- `README_安装顺序_两种用户必看.md`（本目录 `docs/` 内）  
- 桌面包另有 `00_目录索引_所有文件在这里.md`  
- `01` / `02` / `03` 三份叙事 MD  
- `Phoenix_V5.2_Technical_Specification.md`  

---

*不死鸟 Phoenix V5.2 · 安装包交付物的一部分 · 与桌面包同目录。*
