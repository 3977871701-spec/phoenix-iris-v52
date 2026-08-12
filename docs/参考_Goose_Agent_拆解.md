# Goose（goose-main）项目拆解摘要

> 源码样本来自本机 `goose-main.zip`（README 标注已迁移至 Linux Foundation AAIF）。

## 它是什么

**Goose** 是面向桌面的**通用 AI Agent**：强调「本机运行」，不是单一脚本型小工具。

- **桌面端**：macOS / Linux / Windows 原生应用（Rust + 生态内 UI，如 Tauri 相关路径在仓库中可见）。
- **CLI**：命令行安装脚本（官方文档 `goose-docs.ai`）。
- **API**：可嵌入其它环境。
- **协议**：支持 **MCP**（Model Context Protocol）连接扩展；README 称可接 **70+** 扩展。
- **模型**：对接 **15+** 提供商（Anthropic、OpenAI、Google、Ollama、OpenRouter、Azure、Bedrock 等）；并提到通过 **ACP** 使用现有订阅。

## 技术栈（从仓库结构推断）

- **语言**：**Rust** 为主（workspace `Cargo.toml`，`rust-version` 等）。
- **核心 crate 划分**（`crates/`）：
  - `goose`：核心库
  - `goose-cli`：CLI
  - `goose-server`：服务端 / API 相关
  - `goose-mcp`：MCP 集成
  - `goose-sdk`：SDK
  - 另有测试与 ACP 宏等支撑 crate。
- **技能 / Agent 配置**：`.agents/skills/`、`/.claude/`、`/.codex/`、`/.cursor/` 等目录下有同名 skill 链接或副本，偏「多 IDE / 多 Agent 入口」分发策略。

## 与不死鸟 Phoenix / Hermes 的关系（怎么对标）

| 维度 | Goose | Phoenix V5.2（本包） |
|------|--------|----------------------|
| 定位 | 独立 Agent 产品（桌面+CLI+API） | **Hermes 卫星**：MCP 扩展执行层 |
| 路由/人格 | 产品内置（未在此摘要展开） | **手动切档**为主，与 Hermes/Phoenix 大脑一致 |
| 扩展 | MCP 生态 | 同为 MCP，对齐 GenericAgent 工具思想 |
| 许可证 | Apache-2.0（仓库声明） | MIT（本包 + GA 浏览器栈声明） |

**结论**：Goose 是**完整垂直产品**；Phoenix V5.2 是**在 Hermes 上叠一层自动化与审计**，二者不必二选一，但**不要指望把 Goose 整包「合并进」不死鸟**——可借鉴的是 **MCP 扩展组织、桌面分发思路**，而非替换 Hermes 主进程。

## 参考链接（以 README 为准）

- 文档：<https://goose-docs.ai/docs/quickstart>
- 组织：Agentic AI Foundation (AAIF)，Linux Foundation
