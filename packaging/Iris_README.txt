不死鸟 Phoenix · Iris（伊里斯）— **仅 macOS** 包内说明（packaging 副本）

本文件随 **Mac 专用分发** 覆盖 `phoenix_v52/packaging/Iris_README.txt`，避免出现非 macOS 安装说明。

**环境**：Python 3.10+；已安装 **Hermes for Mac**。

**人话**：和爱马仕里聊天、让 AI「帮你装」**不算**；必须在本机解压后双击 **`一键安装_Mac.command`** 跑完。

**一键安装**：请在**解压根目录**（与 `phoenix_v52` 同级）双击 **`一键安装_Mac.command`**。  
若权限：终端执行 `chmod +x 一键安装_Mac.command`。

**Python 不足 3.10**：打开同目录 `phoenix_v52/packaging/Iris_Install_Python_first.txt`。

**bundled 为空**：完整包必须含 `bundled/phoenix_v513/`；空则向老师要重打的 zip。

**429 / 轮转**：见 `phoenix_v52/docs/TROUBLESHOOTING_429_轮空与恢复路径.md`。

**Hermes `fallback_providers`**：勿写纯字符串列表；须 `{provider, model}`。见 `phoenix_v52/docs/HERMES_fallback_providers_格式约定.md`；装完体检 **⑩**。

**皮肤两行（无日期）**：顶栏 `Hermes × Phoenix🔥Iris` · 会话 `Phoenix🔥Iris` — 装完后见 `~/.hermes/hermes_skin_branding_SPEC.txt`。
