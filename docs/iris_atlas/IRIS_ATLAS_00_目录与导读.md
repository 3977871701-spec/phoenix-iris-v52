# Iris（伊里斯）图册 · 00 — 目录与导读

本目录 **`docs/iris_atlas/`** 是 **不死鸟 Phoenix · Iris 统一交付（Delivery r1）** 的「全量结构 / 路由 / 入口」图册，按板块拆成多份 Markdown，便于分工与检索。

## 阅读顺序（建议）

| 顺序 | 文件 | 内容 |
|------|------|------|
| 0 | 本文件 | 总导读、总览图、与其它文档关系 |
| 1 | [IRIS_ATLAS_01_版本交付物与清单.md](./IRIS_ATLAS_01_版本交付物与清单.md) | 5.1.3 大脑 + 5.2.1 MCP、DELIVERY_MANIFEST、命名 |
| 2 | [IRIS_ATLAS_02_zip与bundled物理结构.md](./IRIS_ATLAS_02_zip与bundled物理结构.md) | 桌面包根、`bundled/`、`phoenix_v52/`、防空目录 |
| 3 | [IRIS_ATLAS_03_用户入口与Hermes路径.md](./IRIS_ATLAS_03_用户入口与Hermes路径.md) | 四平台 Iris_Install_*、Hermes 根路径、WSL |
| 4 | [IRIS_ATLAS_04_安装编排与脚本依赖.md](./IRIS_ATLAS_04_安装编排与脚本依赖.md) | install_full_stack / one_click / install.ps1 链 |
| 5 | [IRIS_ATLAS_05_Python包与运行时链路.md](./IRIS_ATLAS_05_Python包与运行时链路.md) | `phoenix_v52` 包内模块、依赖 extras |
| 6 | [IRIS_ATLAS_06_MCP卫星工具与门控.md](./IRIS_ATLAS_06_MCP卫星工具与门控.md) | 15 工具、Budget/Risk/Ledger |
| 7 | [IRIS_ATLAS_07_装后体检与环境变量.md](./IRIS_ATLAS_07_装后体检与环境变量.md) | 9 板块体检、CI 跳过变量 |
| 8 | [IRIS_ATLAS_08_文档地图.md](./IRIS_ATLAS_08_文档地图.md) | 仓库内所有对外/对内文档索引 |
| 9 | [IRIS_ATLAS_09_Mac与Windows分工与接手掌.md](./IRIS_ATLAS_09_Mac与Windows分工与接手掌.md) | 双端开发边界、Windows 移交包位置 |

## 权威长文（与图册关系）

- **【首选】Iris 统一版总册（大脑 + MCP + 交付一体）**：[`../../Phoenix_Iris_伊里斯_统一版_完整技术规格书.md`](../../Phoenix_Iris_伊里斯_统一版_完整技术规格书.md) — 与 V5.1.3 规格书体例对齐的 **单文件** 全架构说明。
- **学员/发行完整流程**：[`../DELIVERY_Iris_伊里斯_统一交付包_完整安装说明.md`](../DELIVERY_Iris_伊里斯_统一交付包_完整安装说明.md)（含 Windows 编码专章）。
- **新人一页**：[`../START_HERE_新人只看这一页.md`](../START_HERE_新人只看这一页.md)。
- **技术规格（仅 V5.2 MCP 增量）**：[`../../Phoenix_V5.2_Technical_Specification.md`](../../Phoenix_V5.2_Technical_Specification.md)。

## 总览图（三位一体 +  zip 边界）

```mermaid
flowchart TB
  subgraph external [学员自备 · 不在 Iris zip 内]
    H[Hermes 官方安装包]
  end
  subgraph zip [Iris 统一交付 zip 内]
    R[桌面包根: 不死鸟_Phoenix_Iris_r1 或 Phoenix_Iris_r1]
    IR[Iris_README / Iris_Install_* / START / 请先读]
    B[bundled/phoenix_v513 大脑 V5.1.3]
    P[phoenix_v52 MCP V5.2.1]
    R --> IR
    R --> B
    R --> P
  end
  H -->|先装| U[学员机器]
  zip -->|解压后一键| U
  U -->|config.yaml| HC[~/.hermes]
  P -->|merge_hermes_mcp_config| HC
```

## 关键成功标准（头尾对齐）

1. **zip 内** `bundled/phoenix_v513/` **非空**且含 `install.sh` / `install.ps1` / `install.bat` **之一**（发行前跑 `verify_iris_release_bundle.sh`）。
2. **zip 根** 已复制 `packaging/` 下全部 Iris 英文入口与说明（见图册 02）。
3. **版本口径**：大脑以放入目录为准；MCP 以 `pyproject.toml` 的 **5.2.1** 为准；对外营销名见图册 01。

---

*图册与仓库代码同步；若改脚本或增删 MCP 工具，请同步更新 06、07 中的数量与名称。*
