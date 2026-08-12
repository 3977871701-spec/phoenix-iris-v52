# Changelog

## 5.2.1

- **一键安装**：`scripts/install_one_click.sh`（macOS/Linux）、`scripts/install_one_click.bat`（Windows）；根目录 `一键安装.command` / `一键安装.bat` 双击入口；安装后 **`merge_hermes_mcp_config.py` 自动合并** `~/.hermes/config.yaml` 中的 `mcp_servers.phoenix_v52`（**不删除**已有其它 MCP / 5.1.3 相关配置，并备份原文件）。
- `mcp` 可选依赖增加 **PyYAML**（用于合并配置）。
- 跨平台桌面截图：macOS `screencapture`，Windows/Linux 可选 `mss`（`[desktop]` extra）。
- Windows 安装脚本 `install_windows.bat`；macOS `scripts/install_macos.sh`（现转调 `install_one_click.sh`）。
- 补充测试：终端 `code_run`、内存目录、`desktop_ops`（隔离 HOME）、`merge_hermes_mcp_config`。
- 文档：Goose 拆解参考、宣传要点草稿。
- **Iris / macOS 引导与 Hermes 皮肤定稿**：`setup_keys_optional.py` 选五档时当场打印 `/深度` `/大神` `/真神` 用法；装完写入 `~/.hermes/Iris_路由使用提示.txt`、复制 `packaging/hermes_skin_branding_SPEC.txt` → `~/.hermes/hermes_skin_branding_SPEC.txt`（顶栏 **Hermes × Phoenix🔥Iris**、会话 **Phoenix🔥Iris**，无日期）；`phoenix_install_profile.json` 增加 `skin_header_zh` / `skin_chat_tag_zh`；`Iris_Install_macOS.command` 装完 AppleScript 提示；`install_one_click.sh` 在 macOS 上对提示文件 `open -R`。
- **Mac 专用学员分发**：`delivery_macos_only/`（根层 **`一键安装_Mac.command`**、`README_安装_Mac专用.md`、`USAGE_Hermes与五档_纯使用说明.md`**）；`scripts/install_macos_only.sh`（非 Darwin 拒绝执行）；`scripts/build_macos_only_delivery.sh` → **`dist/Phoenix_Iris_Mac_only_r1/`**（剔除 Windows 启动器与 `phoenix_v52` 内 Windows 安装脚本副本；替换 `packaging/Iris_README.txt` / `README.txt` 为 Mac-only 文案；带 `bundled/` 占位）。

## 5.2.0

- 首版 Phoenix V5.2 MCP 卫星：GenericAgent 浏览器栈移植、执行器、预算/风险/审计。
