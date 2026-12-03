import os, re, json, glob

SRC = [
    ("QDS 10.5 自带(签名)", r"C:\Program Files\QSC\Q-SYS Designer 10.5\extensions", "*.qplug"),
    ("厂商插件库", r"C:\Users\longe\Documents\QSC\Q-Sys Designer\Assets\qsc-managed-plugins", "*.qplug*"),
    ("本机在用", r"C:\Users\longe\Documents\QSC\Q-Sys Designer\Plugins", "*.qplug"),
]

def fields(path):
    raw = open(path, "rb").read()
    if raw[:2] == b"PK":
        return {"fmt": "zip/加密", "name": "", "id": "", "ver": "", "author": ""}
    txt = raw.decode("utf-8", "ignore")
    def g(key):
        m = re.search(rf'\b{key}\s*=\s*"([^"]*)"', txt)
        if m: return m.group(1)
        m = re.search(rf'\b{key}\s*=\s*([^\s,}}\n]+)', txt)
        return m.group(1).strip('"') if m else ""
    return {
        "fmt": "text/lua",
        "name": g("Name"),
        "id": g("Id"),
        "ver": g("Version"),
        "author": g("Author"),
        "controls": len(re.findall(r'\bGetControls\b|\bControls\.\w+\s*=', txt)),
        "lines": txt.count("\n") + 1,
    }

rows = []
for label, root, pat in SRC:
    for p in glob.glob(os.path.join(root, "**", pat), recursive=True):
        if not os.path.isfile(p):
            continue
        try:
            f = fields(p)
        except Exception as e:
            f = {"fmt": f"err {e}", "name": "", "id": "", "ver": "", "author": ""}
        rows.append({
            "src": label,
            "file": os.path.basename(p),
            "rel": os.path.relpath(p, root).replace("\\", "/"),
            "kb": round(os.path.getsize(p) / 1024, 1),
            **f,
        })

print("total", len(rows))
for r in rows:
    if r["fmt"] != "text/lua":
        print("NON-TEXT:", r["src"], r["file"], r["fmt"], r["kb"], "KB")
json.dump(rows, open(r"C:\Users\longe\AppData\Local\Temp\qsysvideos\plugins.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# 统计
import collections
c = collections.Counter(r["src"] for r in rows)
print(dict(c))
empty_name = [r["file"] for r in rows if not r["name"]]
print("无 Name:", len(empty_name), empty_name[:5])
for r in rows[:3]:
    print(r)
