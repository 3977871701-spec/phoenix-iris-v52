# Iris 图册 · 03 — 用户入口与 Hermes 路径

## 学员侧：四个「一键」入口（文件名全英文）

源文件位于 **`phoenix_v52/packaging/`**；**打 zip 时必须复制到解压根目录**（与 `phoenix_v52` 同级），不是留在 `packaging/` 里给学员点。

| 文件 | 适用场景 |
|------|----------|
| `Iris_Install_Windows.bat` | Windows 本机；Hermes 也在 Windows（或你明确走原生 Win 流程）。 |
| `Iris_Install_Windows_WSL.bat` | 老师要求 WSL，或 Hermes 只在 WSL/Linux；**在 Windows 侧双击**，内部再进 WSL 跑 shell 编排。 |
| `Iris_Install_macOS.command` | macOS；`chmod +x` 后双击或 `bash`。 |
| `Iris_Install_Linux.sh` | Linux；`chmod +x` 后 `./`。 |

**规则**：每人只执行**自己平台对应的一条**，不要四个全跑。

## 说明类入口（防乱码 / Python）

| 文件 | 作用 |
|------|------|
| `Iris_README.txt` | Windows 解压中文乱码时仍易打开的**英文文件名**说明；强调 7-Zip、Hermes 路径、WSL bat 用法。 |
| `Iris_Install_Python_first.txt` | Python < 3.10 时先看；含链接与 PATH。 |
| `不死鸟_Phoenix_Iris_r1_请先读.txt` | zip 根总导读（中文框线版）。 |
| `【START】新人只看这一页.md` | 与 `docs/START_HERE_新人只看这一页.md` 同内容副本。 |

## 脚本如何定位「桌面包根」

- **Windows `.bat`**：`cd /d "%~dp0"`，若当前目录下无 `phoenix_v52`，则尝试 `..`（支持把 bat 临时放在 `phoenix_v52\packaging\` 开发双击）。
- **macOS `.command`**：当前目录或上一级含 `phoenix_v52/scripts/install_full_stack.sh` 则定为 `ROOT`，再 `exec bash ./phoenix_v52/scripts/install_full_stack.sh`。

## Hermes 配置路径（融合默认）

| 平台 | 典型路径 |
|------|----------|
| macOS / Linux | `~/.hermes/config.yaml`、`~/.hermes/.env` |
| Windows | 同上（用户主目录下 `.hermes`）；部分启发式会扫 `%LOCALAPPDATA%\hermes\...`（见 `post_install_status.py`） |

安装脚本 **`merge_hermes_mcp_config.py`** 会把 `mcp_servers.phoenix_v52` 合并进 `config.yaml`，指向 venv 里的 `phoenix-v52-mcp` 可执行文件。

## Hermes 与本 zip 的边界

- **Hermes 安装包**：不在 Iris zip 内；学员须先完成 Hermes 官方安装（已装可跳过）。
- **「bundled 是空的」**：若 Hermes 侧提示空，优先怀疑 **发包未拷大脑** 或 **工作目录只指到了 `phoenix_v52`**，不是 Hermes 单方能「补全」。

## WSL 与 Windows 原生二选一

- 同一台机器不要混用「Win 原生 Python 全栈」与「WSL 内再装一套」除非你知道自己在做什么。
- `install_full_stack.sh` 在 **仅有 `install.sh` 大脑** 且你在 **cmd 调起错误** 的场景会失败；Windows 全栈应走 **`install_full_stack.ps1`**（大脑优先 `install.ps1` / `install.bat`）。

---

*下一文件：[IRIS_ATLAS_04_安装编排与脚本依赖.md](./IRIS_ATLAS_04_安装编排与脚本依赖.md)*
