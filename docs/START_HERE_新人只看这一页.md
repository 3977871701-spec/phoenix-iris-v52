# 不死鸟 · Iris（伊里斯）— 新人只看这一页

读完这一页就够。**其它长文都是备查**，不用先啃。

---

## 先讲一句大实话（为什么你会觉得天塌了）

**没有任何压缩包能「直接丢进 Hermes，让爱马仕自己装到电脑里」。**  
Hermes 是跑在你电脑上的**程序**；压缩包只是**文件**。要让东西装上电脑，**必须**在你这台机器上**解压**并**执行安装**（双击脚本或终端里跑命令）。  
Hermes **可以帮你**：在你已经能跟它说话之后，**让它照着下面的话去终端执行**——但你得先有 Hermes、有解压好的文件夹。

---

## 第 1 件事：Hermes 必须先能用（没有就装，有就跳过）

用你们老师给的 **Hermes 官方安装包** 装好，打开一次，能对话为止。  
这一步装不上：**找 Hermes / 系统环境**，不是不死鸟 zip 能替代的。

---

## 第 2 件事：解压 zip，按你的系统「一键」选一条（只做一下）

解压后最外层应有 **`phoenix_v52`**、**`bundled/phoenix_v513`**（完整 Iris zip 内应已带好 5.1.3；若缺说明发包漏拷大脑，请向老师要重打的包）。**装 V5.2 需要本机 Python 3.10+**（低于 3.10 会在 pip 阶段报错；Windows 可先执行 `py -3 --version` 自查）。  
**所有「一键」脚本都在 `phoenix_v52/packaging/` 里**；打 zip 时请**复制到解压根目录**（和 `phoenix_v52` 同级），学员就不用进子文件夹找。

**Windows 自带解压有时会乱码中文文件名**（zip 来自 Mac 时常见）：根目录已提供 **纯英文文件名** 的 **`Iris_README.txt`**（先看说明）和四个 **`Iris_Install_*`** 安装入口，**按自己系统只点其中一个**。

**一眼看懂**：下表第二列是 **英文文件名**（复制、口述都方便）；**你是哪种情况，就只点对应那一个**；不要四个都点一遍。

| 你是什么情况 | 该点哪一个（在解压根目录） | 多一句说明 |
|--------------|---------------------------|------------|
| **用 Windows 电脑**，Hermes 也在 **Windows 里**跑 | 双击 **`Iris_Install_Windows.bat`** | 最常见；全程在本机 Windows 里装。 |
| **老师要求用 WSL**，或 Hermes 只在 **WSL / Linux 里**跑 | 双击 **`Iris_Install_Windows_WSL.bat`** | 会进 **WSL2** 再跑安装；**没装 WSL 不要点这个**。 |
| **用苹果 Mac** | **`Iris_Install_macOS.command`**：**右键 → 打开**，或终端里 `bash Iris_Install_macOS.command` | 若提示权限：`chmod +x Iris_Install_macOS.command` |
| **用 Linux**（各发行版） | 终端：`chmod +x Iris_Install_Linux.sh && ./Iris_Install_Linux.sh` | 脚本需已在解压根目录（与 `phoenix_v52` 同级）。 |

**打 zip 时建议根目录至少带这些副本**（从 `phoenix_v52/packaging/` 复制出来即可）：

- `Iris_README.txt`（**Windows 乱码时先看**；纯英文文件名）  
- `Iris_Install_Python_first.txt`（**Python 不够 3.10 时先看**：下载链接 + PATH；装失败时脚本也会提示）  
- `Iris_Install_Windows.bat`  
- `Iris_Install_Windows_WSL.bat`  
- `Iris_Install_macOS.command`  
- `Iris_Install_Linux.sh`  
- `【START】新人只看这一页.md`（与本文件同内容）  
- `不死鸟_Phoenix_Iris_r1_请先读.txt`  

---

## WSL 说明（避免装两套搞混）

- **WSL 里装的 Python / venv** 和 **Windows 里装的** 不是同一套。你选了 **`Iris_Install_Windows_WSL.bat`**，就请在 **WSL 里跑的 Hermes** 去用对应路径（安装日志里会有）。  
- **没装 WSL**：不要用 WSL 那条，用 **`Iris_Install_Windows.bat`**。

---

## 可选：让 Hermes「帮你点」安装（你已经能跟它说话时）

把路径改成你的，复制进 Hermes：

```text
我的不死鸟 Iris 包已解压在：/你的路径/不死鸟_Phoenix_Iris_r1

请在本机终端执行全栈安装：
- 若是 macOS/Linux：cd 到该目录后执行 bash ./phoenix_v52/scripts/install_full_stack.sh
- 若是 Windows 原生：cd 到该目录后执行 powershell -NoProfile -ExecutionPolicy Bypass -File .\phoenix_v52\scripts\install_full_stack.ps1
- 若是 Windows 且用 WSL：先 wsl，再在 WSL 里 cd 到对应 /mnt/... 路径后执行同上 bash 命令

若报错，把终端完整输出贴给我。
```

---

## 装完怎么知道成了？

脚本结束会出现 **「融合体检」**。然后 **完全退出再打开 Hermes**（或重启 gateway），发一句「你好」试机。

---

## 一直转圈 / 终端里出现 429、Rate limit？

那是 **模型服务商限流或套餐用完**，不是「压缩包坏了」。**先看** `phoenix_v52/docs/TROUBLESHOOTING_429_轮空与恢复路径.md`（或 zip 里若有副本 **`Iris_TROUBLESHOOTING_API_429_zh.txt`**）。新人选了安装向导 **[1] 单默认模型** 时，一般只盯 **Hermes 默认模型 + 一把 Key** 是否对上；五档全配用户还要核对每一档的渠道是否混挂。

---

## 还不行？

把 **融合体检截图 + 终端最后 30 行** 发给老师。
