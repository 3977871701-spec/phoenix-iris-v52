# Windows 侧 Cursor — Iris 接手说明

你在 **Windows** 上打开本仓库的 **`phoenix_v52`** 时，请把本目录当作 **Mac 同事移交的「责任边界 + 验收清单」**，不要依赖 Mac 替你验证 PowerShell / 双击 bat / 7-Zip 解压。

## Mac 同事如何生成「整夹移交包」

在 Mac 上于仓库根执行：

`bash phoenix_v52/scripts/pack_desktop_windows_bundle.sh`

会在 **`~/Desktop/ELLI_伊里斯_移交_Windows`** 生成含 **全部 docs、packaging、脚本镜像、规格书** 的文件夹，你可整夹交给本机 Cursor。

## 你负责什么

1. **`scripts/install_full_stack.ps1`**、**`scripts/install.ps1`**、**`scripts/windows_utf8_console.ps1`**  
   - 保持 **UTF-8 带 BOM**（PowerShell 5.1 会按系统 ANSI 误读无 BOM UTF-8）。  
   - 合并、发 PR 前在 **Windows PowerShell 5.1** 下跑通全栈（有大脑目录时）。

2. **`packaging/Iris_Install_Windows.bat`**、**`Iris_Install_Windows_WSL.bat`**  
   - **无 UTF-8 BOM**、**纯 ASCII**（首行 `@echo off`），避免 cmd 「锘?」炸解析。  
   - 从 **资源管理器双击** 冒烟（不是只在 IDE 里打开）。

3. **`scripts/prepare_iris_bundled_brain.ps1`**  
   - 在 Windows 打包机上把已解压的 **5.1.3 大脑根** 同步到 `bundled\phoenix_v513\`。

4. **发行 zip 的 Windows 侧验收**  
   - 用 **7-Zip** 解压（不要用易改文件名的国产解压）。  
   - 确认解压根下 **同时** 有 `bundled\phoenix_v513`（非空、有 `install.ps1` 或 `install.bat`）和 `phoenix_v52`。  
   - 详细步骤见同目录 **`CHECKLIST_RELEASE_WINDOWS.md`**。

5. **大脑 `bundled\phoenix_v513\install.ps1`**（若存在）  
   - 须 **UTF-8 BOM**；若大脑包由别的团队提供，把要求转给提供方。

## Mac 负责什么（你别在 Windows 上抢）

- Python 业务代码主要在 **`phoenix_v52/phoenix_v52/`**；bash 主链 **`install_full_stack.sh`** / **`install_one_click.sh`**。  
- 图册与大部分文档在 **`docs/`**、**`docs/iris_atlas/`**。

## 读完本目录后下一步

1. 打开 **`FILES_WINDOWS_SCOPE.txt`**，确认你维护的路径列表。  
2. 按 **`CHECKLIST_RELEASE_WINDOWS.md`** 做一轮 **prepare → verify → 打 zip → 本机双击 Iris_Install_Windows.bat**。  
3. Hermes 联调只在 **本机已装 Hermes** 的环境做（移交包不含 Hermes）。

## 仓库内权威长文

- `phoenix_v52/docs/DELIVERY_Iris_伊里斯_统一交付包_完整安装说明.md`（第六节 Windows 专章）  
- `phoenix_v52/docs/iris_atlas/`（全量结构图册，00–09）

---

*生成方式：Mac 侧写入 `handoff_to_windows_cursor/` 并打 `handoff_to_windows_cursor.tar.gz`。*
