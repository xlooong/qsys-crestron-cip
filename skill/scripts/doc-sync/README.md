# 文档库 / 索引的生成脚本

这些是 2026-12-03 重建知识库时用的脚本，留着是为了**可复现**，不参与 qplug 校验。

| 脚本 | 作用 |
|---|---|
| `fetch_miss.py` | 按官方 sitemap 补抓缺失页，先落 HTML 再转 md，3 次退避 |
| `html2md.py` | 官方帮助页 → Markdown（去导航、保留代码块与表格） |
| `strip_linenums.py` | 清掉官方代码查看器混进代码块的 `1..N` 行号 |
| `verify105.py` | 比对 sitemap 的 `.htm` 与目录内 md 文件名，输出缺口 |
| `build_index.py` | 重建 `q-sys-10.5-docs/INDEX.md` |
| `devhelp_check.py` | 核对 DeveloperHelp 页面与本地文件 |
| `scan_plugins.py` | 扫本机插件目录，提取 `PluginInfo` 元信息 → `plugins.json` |
| `make_plugin_index.py` | 由 `plugins.json` 生成 `references/plugin-samples-index.md` |
| `map_video_pages.py` | 反查每段视频被哪些文档页引用 → `video_pages.tsv` |
| `pick_keyframes.py` | 按帧间差异挑关键帧，拷进 `references/video-frames/` |
| `make_frames_index.py` | 生成 `references/video-frames/README.md` |

注意：脚本里的输入/输出路径写的是当时的临时目录（`%TEMP%\qsysdocs`、`%TEMP%\qsysvideos`），复用前先改这两个常量；依赖 `markdownify`、`beautifulsoup4`、`Pillow` 与 `ffmpeg/ffprobe`。
