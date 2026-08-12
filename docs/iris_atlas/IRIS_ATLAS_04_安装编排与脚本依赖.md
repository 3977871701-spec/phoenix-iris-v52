# Iris 图册 · 04 — 安装编排与脚本依赖

## 全栈主路径（大脑 + V5.2）

| 平台 | 入口脚本 | 说明 |
|------|----------|------|
| macOS / Linux | `phoenix_v52/scripts/install_full_stack.sh` | 先跑 `bundled/phoenix_v513/install.sh`（若存在）；再 `install_one_click.sh`。 |
| Windows | `phoenix_v52/scripts/install_full_stack.ps1` | **UTF-8 带 BOM**；先大脑 `install.ps1` 或 `install.bat`；再 `install.ps1`（V5.2）。 |
| 学员一键 | 各平台 `Iris_Install_*` | 内部转调上述全栈脚本。 |

### 失败条件（完整 Iris）

若 **`bundled/phoenix_v513`** 不存在、或无任一 `install.sh` / `install.ps1` / `install.bat`，且 **未**设置 `PHOENIX_IRIS_ALLOW_NO_BRAIN=1` → **立即退出 1**。防止「空壳 zip」 silent success。

### 开发跳过大脑

```bash
export PHOENIX_IRIS_ALLOW_NO_BRAIN=1
bash phoenix_v52/scripts/install_full_stack.sh
```

**仅本机**；禁止写入对外发行说明为默认路径。

## 仅 V5.2（大脑已装好）

| 平台 | 脚本 |
|------|------|
| macOS / Linux | `scripts/install_one_click.sh`（与 `install_macos.sh` 等价链） |
| Windows | 仓库根 `install_windows.bat` → `scripts/install_one_click.bat` → `scripts/install.ps1` |

## `install_one_click.sh` 做的事（顺序摘要）

1. 校验 `pyproject.toml`、`python3` ≥ 3.10。
2. `python -m venv .venv`，`pip install -e ".[mcp,full,desktop,dev]"`。
3. 运行 `merge_hermes_mcp_config.py --mcp-bin <venv>/phoenix-v52-mcp`。
4. 除非 `PHOENIX_SKIP_KEY_WIZARD=1`：运行 `setup_keys_optional.py`（路由/Key 向导）。
5. 除非 `PHOENIX_SKIP_POST_INSTALL=1`：运行 `post_install_status.py`（融合体检）。

## Windows 专用支撑脚本

| 文件 | 作用 |
|------|------|
| `scripts/windows_utf8_console.ps1` | 被 `install_full_stack.ps1` / `install.ps1` dot-source；控制台 UTF-8。 |
| `scripts/install.ps1` | V5.2 本机安装主逻辑（含 BOM 要求）。 |
| `scripts/verify_windows_release_encoding.sh` | 发行侧可选：编码自检。 |

## 调用关系图

```mermaid
flowchart LR
  subgraph iris_zip [桌面包根]
    IW[Iris_Install_Windows.bat]
    IM[Iris_Install_macOS.command]
    IFS[install_full_stack.sh]
    IFP[install_full_stack.ps1]
    B[bundled/phoenix_v513/install.*]
    IO[install_one_click.sh]
    IP[install.ps1]
  end
  IM --> IFS
  IW --> IFP
  IFS --> B
  IFS --> IO
  IFP --> B
  IFP --> IP
  IO --> Merge[merge_hermes_mcp_config.py]
  IP --> Merge
  IO --> Wiz[setup_keys_optional.py]
  IP --> Wiz
  IO --> Post[post_install_status.py]
  IP --> Post
```

---

*下一文件：[IRIS_ATLAS_05_Python包与运行时链路.md](./IRIS_ATLAS_05_Python包与运行时链路.md)*
