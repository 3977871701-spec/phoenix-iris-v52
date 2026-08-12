# macOS 专用开发范围（本机只做这一板块）

**目标**：在 **苹果 macOS** 上迭代 `phoenix_v52` 与 Iris 交付物时，**不混入** Windows 编码/BOM 实验，保证主分支在 Unix 上可测、可发 PR。

## Hermes Agent 安装包（~20MB）

本仓库 **不包含** Hermes `.pkg` / `.dmg`。请你把官方安装包放在固定路径（例如 `~/Installers/Hermes/`），在 `docs/MACOS_ONLY_DEV.md` 或团队 wiki 写清 **版本号 + 校验和**；安装脚本 **不会**自动替你装 Hermes（避免静默装 GUI 应用的政策与签名问题）。  
若你后续把 **Hermes 皮肤 YAML 的 schema** 从安装包里抽成片段放进本仓库（只含字段名、不含二进制），我可以再写 **`scripts/apply_hermes_skin_iris.sh`** 做一键写入 `~/.hermes/skins/`（需你提供样例）。

## 本板块包含

| 类别 | 路径 / 动作 |
|------|----------------|
| **Mac 专用学员包（无 Windows 入口）** | `delivery_macos_only/`：根层 **`一键安装_Mac.command`**、`README_安装_Mac专用.md`、`USAGE_Hermes与五档_纯使用说明.md`；用 **`bash scripts/build_macos_only_delivery.sh`** 生成 **`dist/Phoenix_Iris_Mac_only_r1/`**（内为精简后的 `phoenix_v52/`，已剔除 `.bat`/`.ps1` 安装脚本与 Win 启动器；`packaging/Iris_README.txt` 等已换 Mac-only 文案） |
| Python 包与单测 | `phoenix_v52/phoenix_v52/`、`tests/`、`pytest` |
| Bash 安装链 | `scripts/install_full_stack.sh`、`install_one_click.sh`、**`install_macos_only.sh`（仅 Darwin）**、`prepare_iris_bundled_brain.sh`、`verify_iris_release_bundle.sh` |
| macOS 一键（全平台仓库内） | `packaging/Iris_Install_macOS.command` |
| 文档与图册 | `docs/`、`docs/iris_atlas/`、`Phoenix_Iris_伊里斯_统一版_完整技术规格书.md` |
| 打包前大脑同步 | 在 macOS 上对「桌面包根」执行 `prepare_iris_bundled_brain.sh` |

**生成仅 Mac 分发目录：**

```bash
bash phoenix_v52/scripts/build_macos_only_delivery.sh
# 输出：phoenix_v52/dist/Phoenix_Iris_Mac_only_r1/
# 将 bundled/phoenix_v513 放在与该目录同级后打 zip，即纯 Mac 学员包
```

## 本板块明确不做（交给 Windows 同事）

- `*.ps1` UTF-8 BOM 维护、cmd 双击 `Iris_Install_Windows*.bat` 冒烟  
- 7-Zip 解压 zip 的 Windows 验收  

## 推荐本机命令

```bash
cd /path/to/phoenix_v52
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[mcp,full,desktop,dev]"
pytest -q
```

---

*与桌面 `ELLI_伊里斯_Mac本机优化/` 镜像目录配合使用；权威仍以 git 仓库为准。*
