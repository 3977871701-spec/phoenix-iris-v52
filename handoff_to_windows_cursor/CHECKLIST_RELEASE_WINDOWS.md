# Windows 发行自检清单（Iris 完整 zip）

打给学员的 zip **必须**「头尾对齐」：**5.1.3 大脑 + 5.2.1 MCP** 都在同一解压根下，且无空目录。

## A. 打入大脑（打包机上有 5.1.3 解压目录时）

在包含 `phoenix_v52` 文件夹的 **桌面包根** 的上一级……不对，脚本逻辑是：

- `phoenix_v52` 与 `bundled` 应处在**同一父目录**（Iris 桌面包根）。
- 在任意目录执行（把路径改成你的）：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File "X:\path\to\phoenix_v52\scripts\prepare_iris_bundled_brain.ps1" -SourcePath "X:\path\to\extracted_phoenix_v513_root"
```

## B. 校验 bundled（必跑）

有 Git Bash 或 WSL：

```bash
bash phoenix_v52/scripts/verify_iris_release_bundle.sh
```

失败则 **禁止打 zip**。

## C. zip 根必备文件（从 `phoenix_v52\packaging\` 复制到解压根）

- `不死鸟_Phoenix_Iris_r1_请先读.txt`（在 `phoenix_v52` 上一级或仓库里那份，按你们布局复制）  
- `Iris_README.txt`  
- `Iris_Install_Python_first.txt`  
- `【START】新人只看这一页.md`（与 `docs\START_HERE_新人只看这一页.md` 同内容）  
- `Iris_Install_Windows.bat`  
- `Iris_Install_Windows_WSL.bat`  
- `Iris_Install_macOS.command`  
- `Iris_Install_Linux.sh`  

## D. 7-Zip 解压冒烟

1. 把 zip 拷到干净目录，用 **7-Zip → Extract**。  
2. 打开解压后的根，确认 **无**「只有 `phoenix_v52` 没有 `bundled`」或 **`bundled\phoenix_v513` 空**」。  
3. **`py -3 --version`** ≥ 3.10。  
4. 双击 **`Iris_Install_Windows.bat`**（或按场景 WSL bat），装完看体检输出，**重启 Hermes**。

## E. 编码回归（改 ps1 后必做）

- 用 VS Code「通过编码保存」确认 **`install_full_stack.ps1` / `install.ps1`** 为 **UTF-8 with BOM**。  
- 可选：在 Mac CI 或本机跑 `scripts/verify_windows_release_encoding.sh`（若环境有 bash）。

## F. 禁止事项

- 不要把「未跑 prepare、bundled 为空」的 zip 发学员。  
- 不要用「去 BOM」工具批量处理 `*.ps1`（会破坏 Windows PS5.1）。

---

*对照仓库：`docs/DELIVERY_Iris_伊里斯_统一交付包_完整安装说明.md` 第十一节。*
