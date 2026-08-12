# Iris / 伊里斯 — Hermes 皮肤与展示名（定稿 · 无日期）

> **PHOENIX** 为不死鸟官方英文拼写。  
> 本节是 **Hermes Agent 皮肤** 上可见的 **两行定稿**（你指定的 🔥 版）；**不写任何日期**。  
> **可复制到皮肤 YAML 的字段**见同目录打包文件 **`packaging/hermes_skin_branding_SPEC.txt`**（纯文本，可放进 zip 根给运营）。

---

## 1. Hermes 皮肤 — 两处文案（定稿）

| 位置 | 文案 |
|------|------|
| **最上面**（开机 / 顶栏 / 品牌条：Hermes × 不死鸟融合那一行） | **`Hermes × Phoenix🔥Iris`** |
| **下面聊天区**（输入框附近 / 会话区短标） | **`Phoenix🔥Iris`** |

**变体（字体不支持 🔥 时）**：`Hermes × Phoenix | Iris` / `Phoenix | Iris`（需全渠道统一一种）。

**禁止**：`2026-05-14`、`_build_003`、commit、zip 内版本日期出现在 **上述两处**。

---

## 2. 与「关于」页、安装档案的区别

| 位置 | 可否写版本 / 时间 |
|------|-------------------|
| 皮肤顶栏 + 会话短标 | **否**（保持你要求的干净品牌） |
| `phoenix_install_profile.json` 里的 `written_at` | **可**（运维溯源，不进皮肤） |
| 仓库 `CHANGELOG.md` | **可** |

---

## 3. 落地责任

| 谁 | 做什么 |
|----|--------|
| **Hermes 皮肤维护** | 把 §1 两行写入 `~/.hermes/skins/` 下实际皮肤文件（字段名以 Hermes 安装包为准） |
| **Iris zip** | 根目录可带 **`hermes_skin_branding_SPEC.txt`**（从 `packaging/` 复制） |

---

## 4. MCP 工具展示名

Hermes 里 MCP 工具前缀以 Hermes 为准；**不必**改成 `Iris_`，避免破坏路由。

---

*代号：Iris / 伊里斯；与 Hermes Agent 融合展示：顶栏 Hermes × Phoenix🔥Iris，会话 Phoenix🔥Iris。*

**读不懂「第二棒 / YAML 字段名」？** 请看 **`docs/白话_Hermes皮肤YAML与apply脚本第二棒.md`**。  
**429 / 轮转 / 自愈与客户下一步？** 请看 **`docs/TROUBLESHOOTING_429_轮空与恢复路径.md`** §3。
