# Iris 图册 · 05 — Python 包与运行时链路

## 包布局（`phoenix_v52/` 目录 = 项目根）

可安装包名为 **`phoenix_v52`**（import 名），分发名为 **`phoenix-v52`**。

```
phoenix_v52/
  pyproject.toml
  README.md
  CHANGELOG.md
  DELIVERY_MANIFEST.json
  install_windows.bat
  phoenix_v52/           ← Python 包本体
    __init__.py
    mcp_server.py         ← FastMCP 入口；phoenix-v52-mcp
    session_state.py      ← 会话、预算、路径解析
    agent_loop.py
    formatting.py
    skill_snapshot.py
    memory_ops.py
    adb_ops.py
    desktop_ops.py
    browser_bridge.py
    executor/
      __init__.py
      file_ops.py
      terminal_ops.py
    automation/
      __init__.py
      action_ledger.py
      auto_exec_loop.py
      budget_guard.py
      planner.py
      risk_policy.py
    ga_port/
      __init__.py
      simphtml.py
      tm_webdriver.py
      THIRD_PARTY_NOTICES.md
  scripts/                ← 安装、合并、向导、体检、prepare/verify
  tests/
  docs/
  packaging/
  bundled/
  content/
```

## 依赖分组（`pyproject.toml` `[project.optional-dependencies]`）

| extra | 用途 |
|-------|------|
| `mcp` | `mcp`、`pyyaml`；挂载 MCP 必备。 |
| `full` | 浏览器桥相关：`bottle`、`requests`、`simple-websocket-server`、`beautifulsoup4`。 |
| `desktop` | `mss` 截图（Win/Linux）。 |
| `dev` | `pytest`。 |
| `all` | 运行时合集（不含 dev）。 |

一键安装使用：`-e ".[mcp,full,desktop,dev]"`（开发体检含 pytest）。

## 主进程入口

- **MCP STDIO**：`python -m phoenix_v52.mcp_server` 或 venv 中的 `phoenix-v52-mcp`（由 setuptools `project.scripts` 注册）。

## 与其它层的关系（概念）

- **V5.1.3 大脑**：独立安装；提供主对话与路由等（以大脑 INSTALL 为准）。
- **V5.2**：Hermes 的 **MCP 卫星**；`mcp_server` 暴露工具；`merge_hermes_mcp_config` 写入 Hermes。

## 测试

- 目录：`tests/`；配置见 `pyproject.toml` `[tool.pytest.ini_options]`。
- 验收安装不等价于跑通全部单测；单测用于开发回归。

---

*下一文件：[IRIS_ATLAS_06_MCP卫星工具与门控.md](./IRIS_ATLAS_06_MCP卫星工具与门控.md)*
