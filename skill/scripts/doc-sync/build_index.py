import os,glob,collections,re
OUT=r"C:\Users\longe\AppData\Local\Doubao\User Data\Default\.doubao\agent_mode\workspace\.user_skills\qsc-qplug-dev\references\q-sys-10.5-docs"
files=[p for p in glob.glob(os.path.join(OUT,"**","*.md"),recursive=True)]
groups=collections.defaultdict(list)
for p in files:
    rel=os.path.relpath(p,OUT).replace("\\","/")
    if rel in ("README.md","INDEX.md"): continue
    top=rel.split("/")[0] if "/" in rel else "(根目录)"
    title=open(p,encoding="utf-8").readline().lstrip("# ").strip() or os.path.basename(rel)
    groups[top].append((rel,title))
lines=["# Q-SYS 10.5 文档总索引","",
       f"> 共 {sum(len(v) for v in groups.values())} 篇，按官方章节分组；路径相对于 `q-sys-10.5-docs/`",""]
for top in sorted(groups):
    items=sorted(groups[top])
    lines += [f"## {top}（{len(items)}）",""]
    for rel,t in items:
        lines.append(f"- [{t}]({rel})")
    lines.append("")
open(os.path.join(OUT,"INDEX.md"),"w",encoding="utf-8").write("\n".join(lines))
print("章节数:",len(groups),"条目:",sum(len(v) for v in groups.values()))
for k in sorted(groups, key=lambda x:-len(groups[x]))[:8]:
    print(f"  {k}: {len(groups[k])}")
