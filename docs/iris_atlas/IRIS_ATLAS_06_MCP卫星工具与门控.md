# Iris 图册 · 06 — MCP 卫星工具与门控

## 服务元信息

- **MCP 名**：`phoenix-v52`（FastMCP 实例名与说明见 `mcp_server.py`）。
- **版本工具**：`phoenix_v52_version` → 返回 `phoenix_v52.__version__`（应与 `pyproject.toml` 一致）。

## 门控体系（调用前）

1. **Budget（预算）**：会话内动作次数、估算 token、vision 次数等；超限返回 `gate: budget`。
2. **Risk（风险分级）**：`risk_policy.classify_action` / `requires_confirmation`；高风险工具需参数 **`user_confirmed_high_risk=true`**（与 Phoenix 确认门对齐）。
3. **Ledger（审计）**：`_ledger` 记录工具名、目标、摘要、风险级、耗时。

会话对象：`PhoenixV52MCPSession`（`session_state.py`）。

## 工具清单（15 个，与 `post_install_status.py` 中 `MCP_TOOL_COUNT` 一致）

以下名称即 Hermes / MCP 客户端中可见的 **tool 名**（实现于 `phoenix_v52/mcp_server.py`）：

| # | 工具名 | 用途摘要 |
|---|--------|----------|
| 1 | `phoenix_v52_version` | 返回当前包版本字符串。 |
| 2 | `phoenix_v52_budget_reset` | 重置本会话预算计数。 |
| 3 | `phoenix_v52_budget_snapshot` | 预算快照 JSON。 |
| 4 | `phoenix_v52_file_read` | 按行读文件，支持关键字与截断。 |
| 5 | `phoenix_v52_file_patch` | 唯一匹配块替换。 |
| 6 | `phoenix_v52_file_write` | 写入/追加文件。 |
| 7 | `phoenix_v52_code_run` | 执行代码片段（受门控）。 |
| 8 | `phoenix_v52_interrupt_code_run` | 中断进行中的 code run。 |
| 9 | `phoenix_v52_web_scan` | 网页扫描（依赖 full extra 路径）。 |
| 10 | `phoenix_v52_web_execute_js` | 在页面上下文执行 JS。 |
| 11 | `phoenix_v52_update_working_checkpoint` | 工作检查点更新。 |
| 12 | `phoenix_v52_start_long_term_update` | 长期任务/状态更新起点。 |
| 13 | `phoenix_v52_crystallize_skill` | 技能固化相关。 |
| 14 | `phoenix_v52_desktop_screenshot` | 桌面截图（desktop extra）。 |
| 15 | `phoenix_v52_adb_shell` | ADB shell 类能力。 |

**维护约定**：增删 `@mcp.tool` 时，务必同步修改 `scripts/post_install_status.py` 中的 **`MCP_TOOL_COUNT`** 与本文档/发行说明。

## 与 GenericAgent / 浏览器桥

- `ga_port/` 提供 HTML/WebDriver 等相关能力；浏览器桥是否在 Hermes 全局配置中出现，体检脚本用启发式扫描 `config.yaml` 关键字（见图册 07）。

---

*下一文件：[IRIS_ATLAS_07_装后体检与环境变量.md](./IRIS_ATLAS_07_装后体检与环境变量.md)*
