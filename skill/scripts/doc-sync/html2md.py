import sys, re, os
from urllib.parse import urljoin
from bs4 import BeautifulSoup
from markdownify import markdownify as md

DROP = ['script','style','noscript','nav','footer','header']

def cell_text(td):
    imgs = [i.get("src", "") for i in td.find_all("img") if "check" not in i.get("src", "").lower()
            and "transparent.gif" not in i.get("src", "").lower()]
    mark = "✓" if td.find("img", src=re.compile(r"check", re.I)) else ""
    sup = "".join(s.get_text(strip=True) for s in td.find_all("sup"))
    txt = td.get_text(" ", strip=True).replace("\xa0", " ").strip()
    txt = re.sub(r"\s+", " ", txt)
    extras = " ".join(f"[图]({u})" for u in imgs if u)
    if mark:
        return (mark + sup + (" " + extras if extras else "")).strip()
    if extras:
        return (txt + " " + extras).strip()
    return txt

def table_to_md(tbl):
    rows = tbl.find_all("tr")
    if not rows:
        return ""
    grid = {}
    maxc = 0
    for r, tr in enumerate(rows):
        c = 0
        for cell in tr.find_all(["td", "th"], recursive=False):
            while (r, c) in grid:
                c += 1
            cs = int(cell.get("colspan", 1) or 1)
            rs = int(cell.get("rowspan", 1) or 1)
            val = cell_text(cell)
            # 支持矩阵：纯数字是脚注编号，代表“支持”
            if re.fullmatch(r"\d+\.?", val):
                val = "✓" + val.rstrip(".")
            elif val in ("=", "✓", "✔"):
                val = "✓"
            for dr in range(rs):
                for dc in range(cs):
                    grid[(r + dr, c + dc)] = val
            c += cs
            maxc = max(maxc, c)
    nrows = len(rows)
    def get(r, c):
        return grid.get((r, c), "").replace("|", "\\|")
    header = [get(0, c) for c in range(maxc)]
    if not any(header):
        header = ["col%d" % (i + 1) for i in range(maxc)]
    out = ["| " + " | ".join(header) + " |",
           "|" + "|".join(["---"] * maxc) + "|"]
    for r in range(1, nrows):
        out.append("| " + " | ".join(get(r, c) for c in range(maxc)) + " |")
    return "\n".join(out)

def convert(html_path, out_path, source_url):
    html = open(html_path, encoding="utf-8", errors="ignore").read()
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup.find_all(DROP):
        tag.decompose()
    main = soup.find(id="mc-main-content") or soup.body
    if main is None:
        raise SystemExit("no content")
    # 去掉面包屑
    for sel in main.select(".MCBreadcrumbsBox, .MCBreadcrumbsBox_0, #mc-toc-wrapper, .MCRelationshipsProxy"):
        sel.decompose()

    # MadCap 折叠面板（div.dropDown）→ 标题 + 正文，保留层级结构
    for dd in reversed(main.select("div.dropDown")):
        head = dd.find(class_="MCDropDownHead")
        body = dd.find(class_="MCDropDownBody")
        title_txt = head.get_text(" ", strip=True) if head else ""
        wrap = soup.new_tag("div")
        if title_txt:
            h = soup.new_tag("h4")
            h.string = title_txt
            wrap.append(h)
        if body:
            for child in list(body.children):
                wrap.append(child.extract())
        dd.replace_with(wrap)

    # 折叠面板占位图（transparent.gif）无意义，删除；其余图片改为绝对地址
    for img in main.find_all("img"):
        src = img.get("src", "")
        if "transparent.gif" in src.lower():
            img.decompose()
            continue
        if src and not src.startswith(("http://", "https://", "data:")):
            img["src"] = urljoin(source_url, src)

    h1 = main.find(["h1"])
    title = h1.get_text(" ", strip=True) if h1 else (soup.title.string or os.path.basename(out_path))

    # 表格先替换为占位符，避免 markdownify 破坏
    placeholders = {}
    for i, tbl in enumerate(main.find_all("table")):
        key = f"<<<TABLE{i}>>>"
        placeholders[key] = table_to_md(tbl)
        tbl.replace_with(soup.new_string("\n\n" + key + "\n\n"))

    body = md(str(main), heading_style="ATX", bullets="-", strip=["a"])
    for k, v in placeholders.items():
        body = body.replace(k, "\n\n" + v + "\n\n")

    body = re.sub(r"\n{3,}", "\n\n", body).strip()
    # 去掉正文首行重复标题
    lines = body.split("\n")
    while lines and (not lines[0].strip() or lines[0].strip().lower() == title.lower()
                     or lines[0].strip() == "# " + title):
        lines = lines[1:]
    body = "\n".join(lines).strip()

    head = (f"# {title}\n\n"
            f"> 来源：{source_url}\n"
            f"> Q-SYS Help 版本：10.5　抓取日期：2026-12-03\n\n")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(head + body + "\n")
    return title, len(body)

if __name__ == "__main__":
    print(convert(sys.argv[1], sys.argv[2], sys.argv[3]))
