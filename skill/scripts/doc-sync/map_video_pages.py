import os,re,glob
DOC=r"C:\Users\longe\AppData\Local\Doubao\User Data\Default\.doubao\agent_mode\workspace\.user_skills\qsc-qplug-dev\references\q-sys-10.5-docs"
urls=[l.strip() for l in open(r"C:\Users\longe\AppData\Local\Temp\qsysvideos\video_urls.txt",encoding="utf-8") if l.strip()]
md={}
for p in glob.glob(os.path.join(DOC,"**","*.md"),recursive=True):
    s=open(p,encoding="utf-8",errors="ignore").read()
    md[os.path.relpath(p,DOC)]=s
rows=[]
for u in urls:
    fn=u.rsplit("/",1)[-1]
    hits=[k for k,v in md.items() if fn in v]
    rows.append((fn,"|".join(hits)))
open(r"C:\Users\longe\AppData\Local\Temp\qsysvideos\video_pages.tsv","w",encoding="utf-8").write("\n".join(f"{a}\t{b}" for a,b in rows))
for a,b in rows: print(f"{a:52} -> {b or '[无引用页]'}")
