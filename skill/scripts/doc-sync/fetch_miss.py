import os, sys, csv, time, threading, urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
sys.path.insert(0, r"C:\Users\longe\AppData\Local\Temp\qsysdocs")
from html2md import convert

CSV = r"C:\Users\longe\AppData\Local\Temp\qsysdocs\miss105.csv"
OUT = r"C:\Users\longe\AppData\Local\Doubao\User Data\Default\.doubao\agent_mode\workspace\.user_skills\qsc-qplug-dev\references\q-sys-10.5-docs"
RAW = r"C:\Users\longe\AppData\Local\Temp\qsysdocs\raw4"
os.makedirs(RAW, exist_ok=True)
rows = [r for r in csv.DictReader(open(CSV, encoding="utf-8-sig"))]
lock = threading.Lock(); done = [0]
ok, fail = [], []

def rel_of(url):
    if "/Content/" in url:
        return url.split("/Content/", 1)[1]
    if "/MicroContent/" in url:
        return "MicroContent/" + url.split("/MicroContent/", 1)[1].split("/")[-1]
    return url.rsplit("/", 1)[-1]

def work(r):
    url = r["Url"].strip()
    rel = rel_of(url)
    if not rel.lower().endswith(".htm"):
        return ("skip", rel, "")
    data = None; err = None
    for a in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = resp.read()
            if len(data) < 800:
                raise RuntimeError(f"small {len(data)}")
            break
        except Exception as e:
            err = e; data = None; time.sleep(1.2 * (a + 1))
    if data is None:
        return ("fail", rel, str(err))
    raw = os.path.join(RAW, rel.replace("/", "_")[:-4] + ".htm")
    open(raw, "wb").write(data)
    md = os.path.join(OUT, rel[:-4] + ".md")
    try:
        t, n = convert(raw, md, url)
    except Exception as e:
        return ("fail", rel, f"convert {e}")
    return ("ok", rel, f"{n} [{t}]")

with ThreadPoolExecutor(max_workers=6) as ex:
    futs = [ex.submit(work, r) for r in rows]
    for f in as_completed(futs):
        k, rel, info = f.result()
        with lock:
            done[0] += 1
            (ok if k == "ok" else fail).append((k, rel, info))
            if done[0] % 40 == 0:
                print(f"[{done[0]}/{len(rows)}]", flush=True)

print(f"\n=== ok={sum(1 for x in ok if x[0]=='ok')} fail={len(fail)} / {len(rows)} ===")
for x in fail: print("FAIL", x[0], x[1], x[2])
