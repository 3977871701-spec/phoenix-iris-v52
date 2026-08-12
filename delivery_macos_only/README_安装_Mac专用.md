# 不死鸟 Phoenix · Iris — **仅 macOS** 安装说明

## 人话一句（发给学员置顶）

**和爱马仕聊天、让机器人「帮你装 zip」不算安装。** 必须在 Mac 上**解压 zip**，在解压根双击 **`一键安装_Mac.command`**，等终端跑完，再**完全退出 Hermes 重开**。否则常出现：界面皮肤像更新了，但 **phoenix_v52 卫星没写进 config**。

> 本说明与 **`一键安装_Mac.command`** 配套；**不含** Windows / Linux 安装步骤。  
> 本机构建自检环境示例：**macOS 26.4.1（arm64）**；你的机器以 `sw_vers` 为准，需能运行 **Hermes for Mac** 与 **Python 3.10+**。  
> 若群里曾发过多个 zip：解压后请看根目录 **`00_分发包标识.txt`**（时间与文件名即本包身份）；微信里文件名可能被截断，以解压后该文件为准。  
> **桌面找最新主包**：访达 → **桌面**，找 **`Phoenix🔥🔥Iris_macOS_…….zip`**（**双火焰**，一个压缩包，直接发学员）。若你用了 **`IRIS_ZIP_IN_DESKTOP_FOLDER=1`**，zip 才会在 **`Iris_Mac安装包_这里解压`** 子文件夹里。

## 你需要先有什么

1. **Hermes Agent（爱马仕）** 已安装并能正常对话（官方 `.dmg` / `.pkg` 按 Hermes 文档安装）。本包**不提供** Hermes 安装程序。  
2. **本 zip 解压根** 必须同时包含 **`bundled/phoenix_v513/`**（完整 **V5.1.3 大脑**，目录名是 `phoenix_v513` 不是「5.1.3」；安装时会写入 **`~/.hermes/phoenix`**）与 **`phoenix_v52/`**（**V5.2 / Iris MCP**）—— **Iris = 一体包**，学员**不再**单独拿一份 5.1.3 往里塞。解压后若只看到 `phoenix_v52` 文件夹、没有单独名为「5.1.3」的包，**属正常**：大脑在 **`bundled/phoenix_v513/`** 里。  
   **发行方流程**（在「桌面包根」、即与 `phoenix_v52` 同级）：先 `bash phoenix_v52/scripts/prepare_iris_bundled_brain.sh <5.1.3解压根>`，再 `bash phoenix_v52/scripts/verify_iris_release_bundle.sh`，最后 `bash phoenix_v52/scripts/build_macos_only_delivery.sh`。  
   **打桌面 zip**（`bash phoenix_v52/scripts/package_iris_macos_desktop_zip.sh`）：**默认**在 **桌面根目录** 生成 **`Phoenix🔥🔥Iris_macOS_日期时间.zip`** —— **就一个文件**，直接拖进微信发学员即可。若你希望 zip 放进桌面子文件夹，再加 **`IRIS_ZIP_IN_DESKTOP_FOLDER=1`**（默认 **Iris_Mac安装包_这里解压**）。**访达自定义 zip 图标**不可靠，仅 **`PHOENIX_ZIP_TRY_FINDER_ICON=1`** 时尝试。  
   若桌面包根下尚无完整 `bundled/phoenix_v513`，**构建脚本会直接失败**（禁止打出「半包」误发给学员）；仅本地搭空目录可用 `PHOENIX_ALLOW_EMPTY_BRAIN_ZIP=1`。
3. **Python 3.10+**（`python3 --version`）。不足请先装 [python.org](https://www.python.org/downloads/) 并勾选 PATH。

## 一键安装（推荐）

1. 把整个文件夹放到任意路径（**不要有中文路径**可减少边角问题）。  
2. 在 **访达** 里双击 **`一键安装_Mac.command`**。  
   - 若提示来自未知开发者：「系统设置 → 隐私与安全性」放行，或右键 → **打开**。  
   - 若提示无执行权限：打开「终端」，执行：  
     `chmod +x "/你的路径/一键安装_Mac.command"`  
     再双击。  
3. 安装过程中会先跑 **大脑** `bundled/phoenix_v513/install.sh`（终端里会问模型与 Key），再跑 **V5.2** 与 **Key / 路由向导**、**融合体检**。  
4. **完全退出并重新打开 Hermes**（或重启 gateway），发一句「你好」试机。

**融合关口（默认）**：一键末尾的体检若 **②③④⑤** 任一项为 ✗，安装器会 **整段失败退出**，避免「以为装好了其实卫星没接上」。排障可临时设 `PHOENIX_LOOSE_POST_INSTALL=1`（勿发给学员作常规步骤）。若需「任一 ✗ 都失败」用 `PHOENIX_STRICT_POST_INSTALL=1`。

### 大脑脚本第 [6/7] 步：新人怎么填（没有 MiMo 也别慌）

方括号 `[xxx]` 只是**示例默认值**，**不是你的真实配置**。你不用 MiMo、不用 Nous，就**不要一路回车**。

脚本会**按顺序**问（和「一次填三项」是一回事，拆成多行更安全）：

| 顺序 | 问什么 | 新人怎么填 |
|------|--------|------------|
| 1 | 日常 **primary** 模型名 | 填你在 **三方控制台 / Hermes 里** 日常用的 **完整模型 id**（与渠道文档一致，例如某中转上的 `gpt-5.5` 写法）。**不要**用不认识的默认 `xiaomi/mimo-v2.5`。 |
| 2 | 日常 **fallback** 兜底模型名 | 填**更便宜或更稳**的备用模型 id；可与 primary 同族，或后面填本地 Ollama。 |
| 3 | 日常 **Base URL** | 填该渠道的 **OpenAI 兼容**接口根地址（通常带 `/v1`）。 |
| 4 | 日常 **Provider 名称** | 填渠道要求的 **provider 字符串**（与 Hermes `config.yaml` 里 `model.provider` 或供应商文档一致，如 `custom` / 聚合商给的名字）。 |
| 5 | 日常 **API Key** | **粘贴你自己的 Key**（输入不回显）。**没有 Key 可暂时回车**，装完后再手改 `~/.hermes/.env`，但**不接 Key 远程模型不会出字**。 |
| 6 起 | 兜底 URL / 兜底 Key、高档模型名、高档 URL/Key 等 | 按提示：**回车**多表示「与上一项相同」；本地兜底可填 `http://127.0.0.1:11434/v1` 一类。 |

更细的「三层模型」说明见解压后 **`bundled/phoenix_v513/INSTALL_CUSTOMER_一页纸.md`**。

## 手动安装（与一键等价）

在**解压根目录**（与 `phoenix_v52` 同级）打开终端：

```bash
bash ./phoenix_v52/scripts/install_macos_only.sh
```

## 仅开发、暂不装大脑

```bash
export PHOENIX_IRIS_ALLOW_NO_BRAIN=1
bash ./phoenix_v52/scripts/install_macos_only.sh
```

**勿**用空 `bundled` 发给学员。

## Hermes 全局降级 `fallback_providers`（易踩大坑，必看）

若你在 `~/.hermes/config.yaml` 里配了 **跨渠道备份模型链**，**不要**写成「只有 provider 名字的字符串列表」（如 `- "aicodewith"`）。**旧版 Hermes 会静默跳过**，结果主模型一挂就**从不降级**，且不易察觉。

**正确**：每一项都是带 **`provider` + `model`** 的字典（真实模型 id）。安装后 **`post_install_status.py` 融合体检** 会多查 **「⑩ fallback_providers」** 并提示。  
**一键安装** 在合并 MCP 后会自动执行 **`phoenix_v52/scripts/fix_hermes_fallback_providers.py --apply`**（用当前 `model.default` 把字符串项收成 dict；先备份 `config.yaml.bak_phoenix_*`）。不需要可设 **`PHOENIX_SKIP_FALLBACK_PROVIDERS_FIX=1`**。

完整说明与示例：**`phoenix_v52/docs/HERMES_fallback_providers_格式约定.md`**（zip 内随包）。

## 常见：已装 Hermes 仍提示「未检测到 hermes」

只装了 **Hermes 图形界面**、或 **官方 `hermes` CLI 没进 PATH** 时，终端里 `command -v hermes` 会空，但本机其实已有爱马仕。当前 **`bundled/phoenix_v513/install.sh`** 会依次：查 PATH、常见路径（如 `~/.local/bin/hermes`）、以及 **`/Applications` 下名称含 Hermes 的 `.app`** 内的可执行文件；若仍找不到，但 **`~/.hermes` 目录已存在**（说明多半用过 Hermes），在 **macOS 上会警告并允许继续安装**。装完请从「应用程序」打开 Hermes；若要在终端执行 `hermes gateway …`，请按 Hermes 文档安装 CLI 或配置 PATH。高级排障可设 **`PHOENIX_SKIP_HERMES_CLI_CHECK=1`**（勿作为学员常规步骤）。

## 常见：大脑在，但对话里 **没有 phoenix_v52 MCP 工具**

说明 **`mcp_servers.phoenix_v52` 没写进 Hermes 正在用的 `config.yaml`**（或旧版一键在合并失败时仍继续跑完）。在**解压根的 `phoenix_v52` 目录**（与 `pyproject.toml` 同级），且已有一键安装生成的 **`.venv`** 时执行：

```bash
bash scripts/repair_iris_mcp_merge.sh
```

若 Hermes 配置根目录不是默认 `~/.hermes`，先 `export HERMES_HOME=你的目录`（其下应有 `config.yaml`）再执行。成功后**完全退出并重启 Hermes**。新包的一键安装会在 MCP 合并失败时 **直接退出并报 FAIL**，避免误以为装完。

## 装完读什么

- **每一步终端会问什么（对照用）**：同目录 **`IRIS_安装交互全流程清单.md`**（建议讲师打印或投屏）  
- **学员转发用（融合 / 皮肤 / MCP 是否接上）**：解压根同目录 **`IRIS_学员_融合与皮肤自检（转发用）.txt`**（可复制发群；说明「Hermes 自带 MCP」≠ `phoenix_v52` 卫星）。  
- **装完逐项对照（仅讲师/售后）**：同目录 **`IRIS_学员版安装验收对照表.md`**；学员以安装窗口 **自动融合体检（①～⑫）** 为准，无需再跑脚本。
- **纯使用（五档 + Hermes）**：同目录 **`USAGE_Hermes与五档_纯使用说明.md`**  
- **429 / 轮转**：`phoenix_v52/docs/TROUBLESHOOTING_429_轮空与恢复路径.md`（解压后路径以你机器为准）  
- **皮肤（`phoenix`）**：安装器写入 **`~/.hermes/skins/phoenix.yaml`**，并在 `config.yaml` 设 **`display.skin: phoenix`**。顶栏 **`Hermes × Phoenix🔥Iris`** 等文案以该皮肤文件里的 **`branding`** 为准。界面里若仍带 **`v0.12.0`** 一类字样，多为 **Hermes 应用自身版本**，与 Iris 发行号不是同一套；**完全退出 Hermes 再打开**后应看到新品牌行。若从 **源码/工作区** 启动 Hermes 且 **`HERMES_HOME` 不是 `~/.hermes`**，请在该目录下确认 **`skins/phoenix.yaml`** 是否已随安装更新。  
- **皮肤定稿说明（给人看的）**：`~/.hermes/hermes_skin_branding_SPEC.txt`（与运营/皮肤同事对齐时用）
- **全局降级 YAML 格式**：`phoenix_v52/docs/HERMES_fallback_providers_格式约定.md`

## 与「全平台仓库包」的区别

本 **Mac 专用** 分发由脚本剔除 **Windows 安装入口与 phoenix_v52 内 Windows 专用脚本**，避免 Mac 用户误点 `.bat`；**不**从上游删除 Git 仓库中的 Windows 支持。
