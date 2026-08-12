不死鸟 Phoenix · Iris（伊里斯）统一交付包（Delivery r1）— 打 zip 目录约定

**对外发的完整 zip：必须带齐 5.1.3 大脑**（位于与 `phoenix_v52` **同级**的 `bundled/phoenix_v513/`，不是空壳）。
Git 克隆常不含大脑文件；**打 zip 前**在打包机上执行：
  bash phoenix_v52/scripts/prepare_iris_bundled_brain.sh <5.1.3解压根>
  然后必跑：bash phoenix_v52/scripts/verify_iris_release_bundle.sh
Windows 打包机可用：phoenix_v52\scripts\prepare_iris_bundled_brain.ps1 -SourcePath <解压根>
仅在本机调试、故意不要大脑：安装全栈前 export PHOENIX_IRIS_ALLOW_NO_BRAIN=1（勿发给学员）。

解压根目录推荐名：
  不死鸟_Phoenix_Iris_r1/

根目录必备（从 phoenix_v52/packaging/ 全部复制到此）：
  不死鸟_Phoenix_Iris_r1_请先读.txt
  Iris_README.txt
  Iris_Install_Python_first.txt
  【START】新人只看这一页.md
  Iris_Install_Windows.bat
  Iris_Install_Windows_WSL.bat
  Iris_Install_macOS.command
  Iris_Install_Linux.sh

目录结构：
  bundled/phoenix_v513/
  phoenix_v52/

一键含义（看文件名选自己那条，勿全点）：
  【用 Windows、Hermes 也在 Windows】→ 双击 Iris_Install_Windows.bat
  【老师要求 WSL 或 Hermes 只在 WSL/Linux】→ 双击 Iris_Install_Windows_WSL.bat（没装 WSL 勿点）
  【用苹果 Mac】→ chmod +x Iris_Install_macOS.command 后双击或 bash
  【用 Linux】→ chmod +x Iris_Install_Linux.sh && ./Iris_Install_Linux.sh

完整长文：phoenix_v52/docs/DELIVERY_Iris_伊里斯_统一交付包_完整安装说明.md
packaging 索引：phoenix_v52/packaging/README.txt

Hermes 官方包由你们单独发；本 zip 不含 Hermes。
