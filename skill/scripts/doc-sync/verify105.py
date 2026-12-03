import re,os
x=open(r"C:\Users\longe\AppData\Local\Temp\qsysdocs\sitemap-10.5.xml",encoding="utf-8",errors="ignore").read()
urls=[u for u in re.findall(r"<loc>(.*?)</loc>",x) if u.lower().endswith(".htm")]
ROOT=r"C:\Users\longe\AppData\Local\Doubao\User Data\Default\.doubao\agent_mode\workspace\.user_skills\qsc-qplug-dev\references\q-sys-10.5-docs"
have={os.path.splitext(f)[0].lower() for r,_,fs in os.walk(ROOT) for f in fs if f.endswith(".md")}
miss=[u for u in urls if os.path.splitext(u.rstrip("/").split("/")[-1])[0].lower() not in have]
print("sitemap 内容页:",len(urls)," 目录 md:",sum(1 for r,_,fs in os.walk(ROOT) for f in fs if f.endswith('.md')))
print("仍缺:",len(miss))
for u in miss[:10]: print("  ",u)
