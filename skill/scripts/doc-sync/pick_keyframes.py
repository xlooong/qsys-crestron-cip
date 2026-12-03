# -*- coding: utf-8 -*-
"""从 1fps 帧里挑画面变化峰值作为关键步骤帧，拷进 skill。"""
import os, re, json, shutil
from PIL import Image, ImageChops, ImageStat

SRC = r"C:\Users\longe\AppData\Local\Temp\qsysvideos\frames"
DST = r"C:\Users\longe\AppData\Local\Doubao\User Data\Default\.doubao\agent_mode\workspace\.user_skills\qsc-qplug-dev\references\video-frames"

def thumb(p):
    im = Image.open(p).convert("L")
    im.thumbnail((160, 160))
    return im

report = {}
total = 0
for name in sorted(os.listdir(SRC)):
    d = os.path.join(SRC, name)
    if not os.path.isdir(d):
        continue
    files = sorted(f for f in os.listdir(d) if f.endswith(".jpg"))
    if not files:
        continue
    prev, scores = None, []
    for f in files:
        t = thumb(os.path.join(d, f))
        if prev is not None and prev.size == t.size:
            scores.append((int(re.findall(r"\d+", f)[0]), ImageStat.Stat(ImageChops.difference(prev, t)).mean[0]))
        prev = t
    if not scores:
        continue
    mx = max(s for _, s in scores) or 1.0
    # 局部峰值 + 最小间隔 3s
    cand = [(sec, s) for i, (sec, s) in enumerate(scores)
            if s > 0.8 and (i == 0 or s >= scores[i-1][1]) and (i == len(scores)-1 or s >= scores[i+1][1])]
    cand.sort(key=lambda x: -x[1])
    picked = []
    for sec, s in cand:
        if all(abs(sec - p) >= 3 for p, _ in picked):
            picked.append((sec, s))
        if len(picked) == 3:
            break
    picked.sort()
    if not picked:
        picked = [(scores[len(scores)//2][0], 0.0)]
    out = os.path.join(DST, name)
    os.makedirs(out, exist_ok=True)
    rec = []
    for sec, s in picked:
        srcf = os.path.join(d, f"f_{sec:03d}.jpg")
        if not os.path.exists(srcf):
            continue
        dstf = os.path.join(out, f"{sec:03d}s.jpg")
        shutil.copy2(srcf, dstf)
        rec.append({"sec": sec, "score": round(s / mx, 2), "file": f"{name}/{sec:03d}s.jpg",
                    "kb": round(os.path.getsize(dstf) / 1024)})
        total += 1
    report[name] = rec

json.dump(report, open(r"C:\Users\longe\AppData\Local\Temp\qsysvideos\keyframes.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("视频数", len(report), "关键帧", total,
      "体积", round(sum(f["kb"] for r in report.values() for f in r) / 1024, 1), "MB")
for k, v in list(report.items())[:5]:
    print(k, [f"{f['sec']}s({f['score']})" for f in v])
