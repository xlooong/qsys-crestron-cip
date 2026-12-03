# qsys-designer-mcp 示例脚本

从 `nerif-tafu/qsys-designer-mcp` 的实测工程里整理，配合 `references/designer-mcp.md` 使用。
这些脚本直接以 stdio 说 JSON-RPC 2.0 调 server，不依赖 MCP SDK。

| 文件 | 作用 |
|---|---|
| `mcp_client.py` | 极简客户端：`initialize` / `tools/call` / `resources/read` |
| `step0_probe.py` | 探测 Designer 版本、Core 型号、placeable、组件类与引脚 |
| `step0b_versions.py` / `step0c_shape.py` | 单看版本解析与接口字段真实形状 |
| `step1_build.py` | 建图 → 读回 → 静态检查（含故意做坏的 mix-minus 对照） |
| `step1b_mixer.py` | 查 mixer 交叉点控件名（`input_1_output_2_gain`） |
| `step2_emulate.py` | 起仿真 → QRC 读写 → 截图 → 只清理自家 `room_demo*` 草稿 |
| `capability_probe.py` / `capability_probe2.py` | UCI 能力探针（`page` 元素被拒、`count` 不支持等结论出自这里） |
| `boardroom_build.py` / `boardroom_ui.py` / `boardroom_spec.json` | 董事长会议室：Core 110f、5 页 UCI、68 控件、90 元素 |
| `boardroom_test.py` | 27 条运行时断言 |
| `render_preview.py` | 不启动 Designer，按 spec 坐标把 UCI 渲染成 PNG（Pillow） |
| `room_spec.json` | 最小会议室 spec，改参数即可重建 |

前置：

```powershell
$env:PYTHONIOENCODING = "utf-8"
$env:QSYS_DESIGNER_DIR = "C:\Program Files\QSC\Q-SYS Designer 10.3"
python step0_probe.py
python step1_build.py
python step2_emulate.py
```

脚本里的路径是当时的工作目录（`C:\Users\longe\Desktop\qsc test`），换机器先改 `BASE` / 输出路径。
`step2_emulate.py` 会拉起 Designer 约 40–60 秒；跑之前确保 Designer 没开别的设计，否则它会停下不动手。
