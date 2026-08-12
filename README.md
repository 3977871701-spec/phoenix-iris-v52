# 不死鸟 Phoenix V5.2 AutoExec（依托 Hermes + GenericAgent 能力融合）

**版本：5.2.1**

**完整技术规格书（路径 / 线路图 / 每模块工作逻辑，与 V5.1.3 规格同级）**：[`Phoenix_V5.2_Technical_Specification.md`](./Phoenix_V5.2_Technical_Specification.md)

**路由**：继续采用 **V5.1.3 手动切档**；本包只提供 **MCP 自动化执行层**，不参与自动路由。

## 安装

**新人防晕**：先看 [`docs/START_HERE_新人只看这一页.md`](./docs/START_HERE_新人只看这一页.md)；打 zip 时在根目录放 **`【START】新人只看这一页.md`**、**`Iris_README.txt`**、**`Iris_Install_Python_first.txt`**（Python 不够 3.10 时跟做），并从 [`packaging/`](./packaging/) 复制四个 **`Iris_Install_*`** 到 zip 最外层 —— **文件名用英文**，避免 Windows 自带解压把 **zip 里中文文件名**解成乱码；**用 Windows 本机**点 **`Iris_Install_Windows.bat`**；**老师要求或 Hermes 走 WSL** 点 **`Iris_Install_Windows_WSL.bat`**；**用苹果 Mac** 点 **`Iris_Install_macOS.command`**；**用 Linux** 点 **`Iris_Install_Linux.sh`**。每人只点自己那一条，不要四个都跑。

**统一交付（推荐对外）**：**不死鸟 Phoenix · Iris（伊里斯）统一交付包（Delivery r1）** — 完整说明见 [`docs/DELIVERY_Iris_伊里斯_统一交付包_完整安装说明.md`](./docs/DELIVERY_Iris_伊里斯_统一交付包_完整安装说明.md)；打 zip 时请把根目录 **[`不死鸟_Phoenix_Iris_r1_请先读.txt`](./不死鸟_Phoenix_Iris_r1_请先读.txt)** 一并复制到解压根目录。清单 [`DELIVERY_MANIFEST.json`](./DELIVERY_MANIFEST.json)。**对外 Iris zip**：打 zip 前必须把 5.1.3 拷进 `bundled/phoenix_v513/`（`scripts/prepare_iris_bundled_brain.sh` / `.ps1`），并跑 `scripts/verify_iris_release_bundle.sh`。学员侧运行 **`scripts/install_full_stack.sh`** / **`install_full_stack.ps1`**（缺大脑会失败；开发可设 `PHOENIX_IRIS_ALLOW_NO_BRAIN=1`）。**只装 V5.2**：`install_macos.sh` / `install_windows.bat`。脚本会合并 `mcp_servers.phoenix_v52`；**Hermes** 仍由学员先装官方包。

### macOS / Linux（推荐：`install_one_click`）

```bash
cd phoenix_v52
chmod +x scripts/install_one_click.sh
./scripts/install_one_click.sh
```

`scripts/install_macos.sh` 与上式等价（旧文档链兼容）。

### Windows（本机 Python）

```bat
cd phoenix_v52
install_windows.bat
```

（内部调用 `scripts/install_one_click.bat`，装完合并 `%USERPROFILE%\.hermes\config.yaml`。）

**说明**：Hermes Agent **官方以 Linux/macOS/WSL 为主**；若仅在 Windows 原生使用 Hermes，请优先 **WSL2**，再在 WSL 内安装本包与 Hermes。

## 依赖分组

| Extra | 用途 |
|-------|------|
| `mcp` | Hermes 挂载 `phoenix-v52-mcp` |
| `full` | 真浏览器桥（GenericAgent 移植：`bottle`、`requests`、`simple-websocket-server`、BeautifulSoup） |
| `desktop` | Win/Linux 全屏截图 `mss` |
| `dev` | `pytest` |
| `all` | 上述运行时依赖合集（不含 dev） |

## Hermes 配置

`~/.hermes/config.yaml`（路径改为你的 venv 实际位置）：

```yaml
mcp_servers:
  phoenix_v52:
    command: "/绝对路径/phoenix_v52/.venv/bin/phoenix-v52-mcp"
    args: []
```

Windows venv 可执行文件：`.venv\Scripts\phoenix-v52-mcp.exe`

## MCP 工具一览

见往期实现：文件三件套、`code_run`、浏览器 scan/js、便签、长期队列、技能流水、截图、ADB、预算与审计。

## 真浏览器

需 [GenericAgent](https://github.com/lsdefine/GenericAgent) 的 Chrome 扩展 `tmwd_cdp_bridge`；依赖见 `[full]`。

## 数据目录

`~/.hermes/phoenix_v52/`（`workspace/`、`memory/`）。

## 测试

```bash
pip install -e ".[dev]"
pytest -q
```

## 文档

- `docs/参考_Goose_Agent_拆解.md` — 对比独立 Agent「Goose」
- `content/宣传_Phoenix_V5.2_要点.md` — 宣传草稿
- `CHANGELOG.md`

## 第三方

`ga_port/` 来自 GenericAgent（MIT），见 `ga_port/THIRD_PARTY_NOTICES.md`。

## License

MIT
