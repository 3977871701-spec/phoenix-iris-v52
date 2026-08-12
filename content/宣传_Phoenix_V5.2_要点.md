# 不死鸟 Phoenix V5.2 — 对外宣传要点（草稿）

## 一句话

**在不动 V5.1.3 手动路由的前提下，给 Hermes 装上 GenericAgent 级「手脚」——文件、终端、真浏览器桥、截图、ADB、便签与技能流水，全程带预算与审计。**

## 三大卖点

1. **稳**：路由仍用手动档；自动化是 **MCP 外挂**，误触成本高动作要显式确认参数。  
2. **全**：对齐 GenericAgent 核心工具面（读/改文件、跑代码、扫页/执行 JS、工作便签、长期队列、技能沉淀）。  
3. **跨平台**：macOS / Linux / Windows（**Hermes 本体在 Windows 上建议 WSL2**）；截图 macOS 用系统工具，Win/Linux 用可选 `mss`。

## 适合谁

- 已在用 **Hermes × Phoenix V5.1.3** 的学员与团队。  
- 需要 **本机真执行**（浏览器登录态、本地脚本、批处理文件）又不想换整套 Agent 的人。

## 合规表述建议

- 不写「全自动路由」——当前版本强调 **手动切档 + 自动化执行层**。  
- 真浏览器需用户自行加载 **GenericAgent CDP 扩展**（开源、MIT），避免过度承诺「开箱即连」。

## 安装记忆点

- 桌面包：`不死鸟_Phoenix_V5.2` → `install_macos.sh` / `install_windows.bat`。  
- Hermes：`mcp_servers.phoenix_v52.command` 指向 `.venv` 里的 `phoenix-v52-mcp`。

## 版本

- 包版本：**5.2.1**（见 `phoenix_v52.__version__`）。
