import os, re, glob

ROOT = r"C:\Users\longe\AppData\Local\Doubao\User Data\Default\.doubao\agent_mode\workspace\.user_skills\qsc-qplug-dev\references"
FENCE = re.compile(r"```[^\n]*\n((?:\d+\n){3,})")
hit, fixed = [], 0

def clean(path):
    global fixed
    s = open(path, encoding="utf-8").read()
    if "```" not in s:
        return False
    changed = False
    out = []
    i = 0
    lines = s.split("\n")
    res = []
    idx = 0
    while idx < len(lines):
        ln = lines[idx]
        if ln.startswith("```"):
            res.append(ln)
            j = idx + 1
            nums = []
            while j < len(lines) and re.fullmatch(r"\d+", lines[j].strip() or "x"):
                nums.append(int(lines[j].strip())); j += 1
            if len(nums) >= 3 and nums[0] == 1 and nums == list(range(1, len(nums) + 1)):
                changed = True
                idx = j
                continue
        res.append(ln); idx += 1
    if not changed:
        return False
    s2 = "\n".join(res)
    s2 = re.sub(r"[ \t]+\n", "\n", s2)
    open(path, "w", encoding="utf-8").write(s2)
    fixed += 1
    return True

files = glob.glob(os.path.join(ROOT, "**", "*.md"), recursive=True)
for p in files:
    try:
        raw = open(p, encoding="utf-8").read()
    except Exception:
        continue
    if FENCE.search(raw):
        hit.append(p)
        clean(p)
print("含行号代码块的文档:", len(hit), " 已清洗:", fixed)
for p in hit[:8]:
    print("  ", os.path.relpath(p, ROOT))
