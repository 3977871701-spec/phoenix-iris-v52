# Hermes `fallback_providers` 格式约定（避免「降级永远不生效」）

## 徐光杰报告在说什么（一句话）

有人在 `~/.hermes/config.yaml` 里把 **`fallback_providers` 写成「字符串列表」**（例如 `- "aicodewith"`）。**旧版 Hermes** 在 Gateway / AIAgent 里只认 **`{provider, model}` 的 dict**，字符串会被 **`continue` 静默丢掉**，结果：**降级链一直是空的**，主模型一挂就**直接失败**，日志里还**看不出配置写错了**。

这与 **不死鸟大脑里的「档内 fallback」**（`model_tiers`）不是同一套东西：这里是 **Hermes 全局**的「跨 provider / 跨渠道」备份链。

## 正确写法（推荐，生产必用）

每一项必须是 **字典**，且同时有 **`provider`** 与 **`model`**（真实模型 id，以你渠道为准）：

```yaml
fallback_providers:
  - provider: deepseek
    model: deepseek/deepseek-v4-flash
  - provider: aicodewith
    model: aicodewith/deepseek-v4-flash
  - provider: vveai
    model: vveai/gpt-5.2-codex-high
```

改完后执行 **`hermes gateway restart`**（或完全退出再开 Hermes），再试主渠道故意不可用时的行为。

## 不要这样写（旧版会整链失效）

```yaml
fallback_providers:
  - "aicodewith"
  - "vveai"
```

若你已从上游拿到 **带 `fallback_normalize` 的 Hermes**，字符串可能被**启发式**转成 `{provider, model: "<id>/default"}` 并打 **warning**；**`/default` 未必存在**，生产环境仍请改成上表那种 **显式 model**。

## 自动修复（本仓库）

合并 Hermes MCP 后，**`install_one_click.sh`** 会调用：

`python3 phoenix_v52/scripts/fix_hermes_fallback_providers.py --apply`

行为：**先备份** `~/.hermes/config.yaml`，再把「列表里的纯字符串」项改为 **`{provider: 原串, model: <model.default>}`**；若该项是 **标量占位符**（如 **`"[]"`**、**`"null"`**、**`"~"`**），则改为 **真正的空列表 `[]`**（不再被体检判成「标量字符串」）。其它标量字符串按「单渠道名」收成一条 dict。`model.default` 来自当前 YAML；也可手动 `… --model '渠道/模型id' --apply`。若缺默认模型且需 dict 转换则跳过并打印提示。不需要自动改时设环境变量 **`PHOENIX_SKIP_FALLBACK_PROVIDERS_FIX=1`**。

## 自检

安装 Iris 后跑的 **`post_install_status.py` 融合体检** 会多查一项 **「⑩ fallback_providers」**：发现字符串项会标 **`!`** 并提示改法（若已用上述脚本成功改写，该项应变为 **✓**）。

## 相关文档

- Hermes 官方用户说明：[Fallback Providers](https://hermes-agent.nousresearch.com/docs/user-guide/features/fallback-providers)（以你安装的 Hermes 版本为准）
