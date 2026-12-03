# -*- coding: utf-8 -*-
import os, json, re

SK = r"C:\Users\longe\AppData\Local\Doubao\User Data\Default\.doubao\agent_mode\workspace\.user_skills\qsc-qplug-dev"
IDX = os.path.join(SK, r"references\video-frames")
DEMO = os.path.join(SK, r"references\video-demos.md")
rep = json.load(open(r"C:\Users\longe\AppData\Local\Temp\qsysvideos\keyframes.json", encoding="utf-8"))
demo = open(DEMO, encoding="utf-8").read()
heads = re.findall(r"^### `([^`]+)`（(\d+) s｜`([^`]+)`）", demo, re.M)
meta = {h[0].rsplit(".", 1)[0]: (int(h[1]), h[2]) for h in heads}

lines = ["# 演示视频关键帧", "",
         "31 段官方演示视频（全静音录屏）的关键步骤截图，共 90 张。",
         "帧号 = 该视频的第几秒；`score` 是按画面差异算出的相对变化强度（1.00 = 该视频变化最大的一帧），不是内容评分。",
         "逐段文字说明见 `../video-demos.md`。", "",
         "| 视频 | 时长 | 关键帧 | 说明页 |", "|---|---|---|---|"]
missing = []
for name in sorted(rep):
    dur, page = meta.get(name, ("?", "?"))
    cells = []
    for f in rep[name]:
        rel = f"{name}/{f['sec']:03d}s.jpg"
        if os.path.exists(os.path.join(IDX, rel)):
            cells.append(f"[{f['sec']}s]({rel})")
        else:
            missing.append(rel)
    lines.append(f"| `{name}` | {dur} s | {' · '.join(cells)} | `{page}` |")
lines += ["", "## 用法", "",
          "- 回忆某段操作的具体界面时，先按视频名进目录看图，再回 `../video-demos.md` 读文字步骤。",
          "- 换机器/换版本后 UI 有出入时，以截图里的控件名与字段顺序为参照。", ""]
open(os.path.join(IDX, "README.md"), "w", encoding="utf-8").write("\n".join(lines))
print("写 README, 视频", len(rep), "缺图", missing)
