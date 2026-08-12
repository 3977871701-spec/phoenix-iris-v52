# Iris 图册 · 01 — 版本、交付物与清单

## 对外名称（不要和「5.3」混叫）

| 名称 | 含义 |
|------|------|
| **不死鸟 Phoenix · Iris（伊里斯）统一交付包（Delivery r1）** | 对外主名称；**单 zip** 内含大脑编排 + V5.2 MCP。 |
| **Iris / 伊里斯** | 神话代号（彩虹女神、信使意象，与 Hermes 并列宣传）。 |
| **r1** | 交付清单版次；升版时改 `DELIVERY_MANIFEST.json` 的 `delivery_revision`。 |

## 软件版本三位一体

| 层 | 在仓库 / zip 中的位置 | 版本口径 |
|----|------------------------|----------|
| **大脑** | `bundled/phoenix_v513/`（**不**随 git 默认提交完整内容） | **V5.1.3** 产品线；以你们拷入的释放树为准。 |
| **MCP 手脚** | `phoenix_v52/`（Python 包 `phoenix-v52`） | **`pyproject.toml` → 5.2.1**。 |
| **Hermes Agent** | **不在**本 zip；学员单独安装 | 独立产品；路径与配置在 `~/.hermes/`。 |

**融合口径**：对外承诺「完整不死鸟 + Iris 编排」时，必须同时满足 **大脑目录真实存在** + **V5.2 安装成功**；缺一即不算完整交付（避免出现「zip 过去 bundled 是空的」）。

## `DELIVERY_MANIFEST.json`（机器可读清单）

路径：**`DELIVERY_MANIFEST.json`**（与 `pyproject.toml` 同级，即 `phoenix_v52` 项目根目录下）。

核心字段含义：

- **`delivery_id`**：`phoenix-iris-unified-r1`。
- **`components.phoenix_brain.expected_path`**：`bundled/phoenix_v513`。
- **`components.phoenix_mcp`**：`path: phoenix_v52`，`version` 与 PyPI 包一致。
- **`primary_entrypoints`**：`install_full_stack.sh` / `.ps1`（全栈）；`install_one_click.*`（仅 MCP）。
- **`release_preflight`**：`prepare_iris_bundled_brain.*`、`verify_iris_release_bundle.sh`、开发用 `PHOENIX_IRIS_ALLOW_NO_BRAIN`。

## PyPI / 入口命令

- **包名**：`phoenix-v52`（`pyproject.toml` `[project] name`）。
- **Console script**：`phoenix-v52-mcp` → `phoenix_v52.mcp_server:main`（安装后位于 venv `bin` 或 Windows `Scripts`）。

## 升版检查表（发行同事）

- [ ] 更新 `pyproject.toml` version（MCP 层）。
- [ ] 若大脑换代：重新执行 `prepare_iris_bundled_brain` 来源目录，并确认大脑自带 `install.*` 仍可用。
- [ ] 更新 `DELIVERY_MANIFEST.json` 中 `delivery_revision` 与描述字段。
- [ ] 更新 `不死鸟_Phoenix_Iris_r1_请先读.txt` 等文案中的 **r1** 字样（若改版次）。

---

*下一文件：[IRIS_ATLAS_02_zip与bundled物理结构.md](./IRIS_ATLAS_02_zip与bundled物理结构.md)*
