# Iris 图册 · 09 — Mac 与 Windows 分工与接手掌

## 原则

- **Mac 本机**：Python 功能开发、bash 链、`prepare_iris_bundled_brain.sh`、单测、文档与图册维护。
- **Windows 本机**：**无法被 Mac 替代**的编码与路径行为（PowerShell 5.1、BOM、cmd、`install_full_stack.ps1`、学员双击 bat、7-Zip 解压验收）。
- **Hermes**：只能在各操作系统 **真实环境** 里验证；不要假设 zip 内可代验。

## 建议分工表

| 工作项 | 主责（推荐） | 备注 |
|--------|--------------|------|
| `phoenix_v52/**/*.py` 功能与单测 | Mac / 任意 Unix | Windows 路径注意点在 `session_state` / 脚本若有盘符逻辑需双测 |
| `install_full_stack.sh` / `install_one_click.sh` | Mac | 与 Linux CI 一致 |
| `install_full_stack.ps1` / `install.ps1` / `windows_utf8_console.ps1` | **Windows** | **必须 UTF-8 BOM**；`.gitattributes` eol=crlf |
| `Iris_Install_Windows*.bat` | **Windows** 验收 | 无 BOM ASCII + `chcp 65001` |
| `prepare_iris_bundled_brain.ps1` | Windows 或 Mac 仅生成 zip 前在 Win 跑一遍 | 与 `.sh` 等价 |
| `verify_iris_release_bundle.sh` | 任意有 bash 的环境 | 打 zip 前必跑 |
| 打 **对外 zip**、排除 `__MACOSX` | Mac 或 Windows | 最终 zip 必须在 **Windows 7-Zip** 解压冒烟 |
| 大脑 `install.ps1` BOM | **发行方大脑包维护者** | 大脑不在本仓库完整托管时由提供方保证 |

## Windows 接手掌（给另一台 Cursor）

已打好的移交包（**只含说明与清单，不含整个仓库**）：

- **目录**：`phoenix_v52/handoff_to_windows_cursor/`
- **单文件归档**：`phoenix_v52/handoff_to_windows_cursor.tar.gz`（约 3KB 文本包；Mac 上已 `tar -czf` 生成；Windows 用 7-Zip 可解。与完整项目 zip 无关，仅移交说明。）

解压后请先读 **`README_WINDOWS_CURSOR.md`**，再按 **`CHECKLIST_RELEASE_WINDOWS.md`** 执行。

## Git 协作建议

- Mac 侧 **不要**改 Windows 脚本的换行与 BOM；若必须改，用仓库规定的编码保存。
- Windows 侧 MR 专注 `*.ps1`、`*.bat`、`install_one_click.bat` 与发行验证文档。

---

*图册结束；回到总导读：[IRIS_ATLAS_00_目录与导读.md](./IRIS_ATLAS_00_目录与导读.md)*
