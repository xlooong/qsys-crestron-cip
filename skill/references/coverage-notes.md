# 覆盖审计（2026-10-10 复核）

本文件记录 `qsc-qplug-dev` 知识库的**收录边界**，用于回答"某份资料为什么查不到"，避免重复抓取。

## 一、Q-SYS 10.5 站点：已收全

| 口径 | 数值 |
|---|---|
| sitemap 条目总数 | 2361 |
| 其中 `.htm` 内容页 | 787 |
| `q-sys-10.5-docs/` 正文 md | 787（+ README/INDEX 共 789） |
| 逐页比对缺口 | 0 |

转换规则与早期版本一致：正文取 `div#mc-main-content`，MadCap 折叠面板还原为 H4，支撑矩阵展开成表，勾选图标转 `✓`，图片改绝对 URL。官方代码查看器的行号（代码块顶部 `1..N` 独立成行）已统一剔除。

## 二、DeveloperHelp：已收全

无 sitemap，只能从章节落地页枚举（`Content/<Section>/<Section>.htm`）：

| 章节 | 可达页数 |
|---|---|
| Getting_Started | 3 |
| Standards_Definitions | 6 |
| Development_Tools | 2 |
| Code_Examples | 20 |
| Recommended_Practices | 6 |

合计 37 页，全部入库。`Community`（404/SSL 失败）、`Books`（404）、`Tools`（404）三个落地页不可用，本地对应的 5 篇来自官方 PDF 与社区整理，保留原文件。

**命名差异**：官方现行页名是 `JSON_Example`、`Telnet_Example`；本地旧文件曾叫 `JSON_Object`、`Telnet`（来自 PDF，带中文批注）。两套现均保留：`*_Example` 是 10.5 官网原文，旧名文件是中文批注版。

## 三、演示视频：已收（逐段还原）

10.5 站点 31 段演示视频（28 webm / 2 mp4 / 1 wmv，共 819 秒）**全部无音轨**，是静音操作录屏，因此不适用语音转写，改用抽帧读图：

- 全量下载 31/31，总 178 MB（存临时目录，不入库）
- `ffmpeg fps=1` 抽帧 817 张，帧号 = 秒数；另生成 31 张 6 格预览图
- 逐段读图后写成 `references/video-demos.md`：按 Block Controller / UCI 变量与样式 / Relink / Remap / 其他 五组，每段记录来源页、时长、操作路径与结论

副产品（文档里没写的）：UCI 图标值就是 Material Icons 名（`laptop`/`videocam`/`desktop_mac`/`settings_input_hdmi`/`satellite`/`browser`），CSS 状态选择器写作 `.Class>:value(1)`。

## 四、本机插件样本：已建索引

`references/plugin-samples-index.md` 收录 125 个文件的元信息（不复制文件）：

| 来源 | 数量 | 可读源码 |
|---|---|---|
| QDS 10.5 `extensions\`（AtteroTech，带数字签名） | 28 | 28 |
| `Documents\QSC\...\qsc-managed-plugins` | 59 | 20 |
| `Documents\QSC\...\Plugins` | 38 | 31 |

含官方签名插件的结构模板（`DEVICE_NAME` / `Color` 调色板 / `PluginInfo.Name` 的 `分类~厂商~` 命名）与 `.qplugx2` 容器实测结构（JSON 外壳 + designtime/runtime 两套 AES 载荷 + signature）。

## 五、明确未收录

1. **1 个 `.ai` 引脚图**（UCI Toolbox Flexbox 页）—— 矢量源文件，不影响文字规则。
2. **站外资料**：QSC 支持站 KB、官方 GitHub 示例仓库、硬件数据表 PDF。
3. **10.4 文档库**：159/768 页，仅作旧版行为对照，不再补全（10.5 已全覆盖）。

> 更正：早期把「Plugin Encryption 兼容矩阵」列为站外缺口，实际上 `q-sys-10.5-docs/Plugin_Encryption_Tool.md` 已有 V1/V2/V3 与 QDS 版本对照表，无需再抓。

## 四、复用脚本

抓取与转换管线在 `C:\Users\longe\AppData\Local\Temp\qsysdocs\`（临时目录，重启可能被清）：

- `fetch_miss.py` — 按 CSV 增量补抓 + 转 md，6 线程，失败重试 3 次
- `index.py` — 重建 `INDEX.md`
- `strip_linenums.py` — 剔除代码块行号
- `devhelp_check.py` — 枚举 DeveloperHelp 章节页并与本地比对
- 解释器：`venv\Scripts\python.exe`（已装 markdownify / beautifulsoup4），必须设 `PYTHONIOENCODING=utf-8`

脚本属一次性工具，若目录丢失，按上述规则重建即可，不影响已入库内容。
