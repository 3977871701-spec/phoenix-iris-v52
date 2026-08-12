# Iris 图册 · 07 — 装后体检与环境变量

## 脚本：`scripts/post_install_status.py`

- **定位**：安装末尾「**Iris 融合体检**」；启发式检查 Hermes 与 V5.2 是否接上。
- **不做**：不发起网络请求；不替代 5.1.3 官方 doctor。
- **跳过**：`PHOENIX_SKIP_POST_INSTALL=1`（CI / 无人值守）。

## 九个检查板块（与代码 `add(...)` 顺序一致）

| 序号 | 标题（简） | ✓ 含义概要 |
|------|------------|------------|
| ① | `~/.hermes` 目录 | Hermes 已创建用户配置区。 |
| ② | `config.yaml` | 存在才可合并 MCP。 |
| ③ | `mcp_servers.phoenix_v52` | YAML 中已写入 phoenix_v52 段。 |
| ④ | `phoenix-v52-mcp` 路径 | `command` 指向的文件真实存在。 |
| ⑤ | V5.2 虚拟环境 | `.venv/bin/phoenix-v52-mcp` 或 Windows `Scripts\phoenix-v52-mcp.exe`。 |
| ⑥ | `~/.hermes/.env` 内 Key | 至少一项含 `KEY` 且非空（防轮空）；未通过标 `!`。 |
| ⑦ | `phoenix_install_profile.json` | 向导档案；无则 `!`。 |
| ⑧ | 大脑目录启发式 | 常见路径是否存在 `phoenix` / `phoenix_full`；弱提示。 |
| ⑨ | GA / 浏览器桥关键字 | `config.yaml` 是否出现 ga 相关线索；可选。 |

图标：**✓** 就绪；**!** 建议处理；**✗** 需尽快处理。

脚本内常量 **`MCP_TOOL_COUNT = 15`** 与 `mcp_server.py` 工具数对齐。

## 常用环境变量一览

| 变量 | 典型值 | 作用 |
|------|--------|------|
| `PHOENIX_IRIS_ALLOW_NO_BRAIN` | `1` | 全栈安装时跳过大脑（仅开发）。 |
| `PHOENIX_SKIP_KEY_WIZARD` | `1` | 跳过 `setup_keys_optional.py`。 |
| `PHOENIX_SKIP_POST_INSTALL` | `1` | 跳过融合体检。 |
| `PHOENIX_SKIP_PYTHON_DOWNLOAD_PAGE` | `1` | Python 版本不够时不自动打开下载页。 |
| `PHOENIX_INSTALL_NONINTERACTIVE` | `1` | Windows `install.ps1` 末尾不等待 Enter；编排器会设。 |
| `PHOENIX_V52_PKG` | 绝对路径 | 指向 `phoenix_v52` 项目根；体检脚本读取。 |

## 装完验收（人工）

1. 体检 **✗** 尽量清零；重点 ③④⑤⑥。  
2. **重启 Hermes**（改 MCP 配置后必须）。  
3. 对话试「你好」；需要时再试 MCP 工具。

---

*下一文件：[IRIS_ATLAS_08_文档地图.md](./IRIS_ATLAS_08_文档地图.md)*
