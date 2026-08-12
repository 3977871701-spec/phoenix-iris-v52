# Iris 图册 · 02 — zip 与 `bundled` 物理结构

## 桌面包根（Iris root）定义

**桌面包根** = 解压后、**同时**包含以下两者的目录：

- `bundled/`
- `phoenix_v52/`

给 Hermes / 学员说明工作目录时，必须指向这一层，**不要**只指到 `phoenix_v52` 子目录（否则相对路径找不到大脑）。

## 推荐目录树（完整对外 zip）

```text
不死鸟_Phoenix_Iris_r1/          ← 或纯英文 Phoenix_Iris_r1/（减少 Windows 解压乱码）
  不死鸟_Phoenix_Iris_r1_请先读.txt
  Iris_README.txt
  Iris_Install_Python_first.txt
  【START】新人只看这一页.md
  Iris_Install_Windows.bat
  Iris_Install_Windows_WSL.bat
  Iris_Install_macOS.command
  Iris_Install_Linux.sh
  bundled/
    phoenix_v513/                 ← V5.1.3 大脑完整释放树（由 prepare 脚本写入）
      install.sh 或 install.ps1 或 install.bat
      ...（大脑其余文件）
  phoenix_v52/                    ← 本仓库 V5.2 可安装树
    pyproject.toml
    phoenix_v52/
    scripts/
    packaging/
    docs/
    ...
```

## 仓库克隆 vs 对外 zip

| 场景 | `bundled/phoenix_v513` | 说明 |
|------|-------------------------|------|
| **Git 克隆** | 常为 **空或不存在**（体积/版权原因不入库） | 开发全栈可设 `PHOENIX_IRIS_ALLOW_NO_BRAIN=1`；**禁止**用于发给学员的 zip。 |
| **对外 zip** | **必须完整** | 打 zip 前：`prepare_iris_bundled_brain` + `verify_iris_release_bundle.sh`。 |

## `bundled/README.txt`

路径：`phoenix_v52/bundled/README.txt`。向打包同事重复强调：

1. 完整 Iris **必须**带齐 5.1.3。
2. 打 zip 前两条命令的顺序。
3. zip 根必备文件列表（从 `packaging/` 复制）。

## 防「空目录」操作顺序（发行金线）

1. 本地准备好 **已解压的 5.1.3 大脑根目录**（内含 `install.*` 之一）。
2. 在**桌面包根**的父级工作区执行（脚本会自动写到与 `phoenix_v52` 平级的 `bundled/phoenix_v513`）：

   ```bash
   bash phoenix_v52/scripts/prepare_iris_bundled_brain.sh /path/to/大脑解压根
   bash phoenix_v52/scripts/verify_iris_release_bundle.sh
   ```

3. 确认 `bundled/phoenix_v513` 内文件量合理（非空、有 install）。
4. 再打 zip；Mac 打包建议排除 `__MACOSX`（见 DELIVERY 文档第十一节）。

## Windows 打包机等价命令

```text
powershell -NoProfile -ExecutionPolicy Bypass -File phoenix_v52\scripts\prepare_iris_bundled_brain.ps1 -SourcePath <5.1.3解压根>
bash phoenix_v52/scripts/verify_iris_release_bundle.sh
```

（若 Windows 无 bash，可在 WSL 或 Git Bash 中跑 verify 脚本。）

---

*下一文件：[IRIS_ATLAS_03_用户入口与Hermes路径.md](./IRIS_ATLAS_03_用户入口与Hermes路径.md)*
