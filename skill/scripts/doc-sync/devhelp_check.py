import os, re, urllib.request, urllib.parse, sys
BASE = "https://help.qsys.com/DeveloperHelp/"
SECTIONS = ["Getting_Started", "Standards_Definitions", "Development_Tools",
            "Code_Examples", "Recommended_Practices", "Community", "Books", "Tools"]
LOCAL = r"C:\Users\longe\AppData\Local\Doubao\User Data\Default\.doubao\agent_mode\workspace\.user_skills\qsc-qplug-dev\references\developer-help"

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", "ignore")

found = {}
for s in SECTIONS:
    lp = f"{BASE}Content/{s}/{s}.htm"
    try:
        html = get(lp)
    except Exception as e:
        print(f"[{s}] 落地页不可用: {e}"); continue
    links = re.findall(r'href="([^"]+\.htm)"', html)
    n = 0
    for h in links:
        url = urllib.parse.urljoin(lp, h).split("#")[0]
        if "/DeveloperHelp/Content/" not in url:
            continue
        key = url.split("/Content/", 1)[1]
        if key not in found:
            found[key] = url; n += 1
    print(f"[{s}] 新增 {n} 条，累计 {len(found)}")

local = {}
for root, _, fs in os.walk(LOCAL):
    for f in fs:
        if f.endswith(".md"):
            rel = os.path.relpath(os.path.join(root, f), LOCAL).replace("\\", "/")
            local[rel[:-3].lower()] = rel[:-3]

print(f"\n站点可达内容页 {len(found)}，本地 {len(local)}")
remote_keys = {k[:-4].lower(): k for k in found}
miss = [(remote_keys[k], found[remote_keys[k]]) for k in remote_keys if k not in local]
extra = [v for k, v in local.items() if k not in remote_keys]
print("站点有、本地缺:", len(miss))
for n, u in sorted(miss): print("  MISS", n, "|", u)
print("本地有、站点未发现:", len(extra))
for e in sorted(extra): print("  EXTRA", e)
open(r"C:\Users\longe\AppData\Local\Temp\qsysdocs\devhelp_miss.txt", "w", encoding="utf-8").write(
    "\n".join(f"{n}\t{u}" for n, u in sorted(miss)))
