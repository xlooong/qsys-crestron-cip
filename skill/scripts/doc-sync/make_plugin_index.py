import json, os, re, collections

rows = json.load(open(r"C:\Users\longe\AppData\Local\Temp\qsysvideos\plugins.json", encoding="utf-8"))
OUT = r"C:\Users\longe\AppData\Local\Doubao\User Data\Default\.doubao\agent_mode\workspace\.user_skills\qsc-qplug-dev\references\plugin-samples-index.md"

def guess_ver(fn):
    m = re.search(r'(\d+\.\d+(?:\.\d+)*)', fn)
    return m.group(1) if m else ""

def dev_name(r):
    b = r["file"]
    b = re.sub(r'\.(qplugx2?|qplug)$', '', b)
    b = b.replace("%20", " ").replace("_", " ").strip()
    return b

groups = collections.OrderedDict()
for r in rows:
    groups.setdefault(r["src"], []).append(r)

lines = [
    "# 本机 QPlug 样本索引",
    "",
    "> 用途：写插件前找同类实现、对照真实结构与属性写法；**只索引不复制**，文件仍在原位",
    "> 扫描日期：2026-12-03　共 125 个文件（28 官方签名 + 59 厂商库 + 38 本机在用，含重复）",
    "",
    "## 怎么用",
    "",
    "1. 先按设备/厂商在本表定位文件；",
    "2. 直接打开原路径（`.qplug` 是 Lua 文本，可全文搜索）；",
    "3. 对照重点：`PluginInfo` 写法、`GetControls` 的控件表、`GetControlLayout` 的坐标、`GetProperties` 的默认值、`EventHandler` 的引脚名。",
    "",
    "> `.qplugx2` / `.qplugx` 是加密或打包格式，**不可直接读源码**；只能作为「存在哪些厂商插件」的目录信息。",
    "",
]

for src, rs in groups.items():
    rs.sort(key=lambda x: x["file"].lower())
    text_n = sum(1 for x in rs if x["fmt"] == "text/lua")
    lines += [f"## {src}（{len(rs)} 个，可读源码 {text_n} 个）", ""]
    lines += ["| 文件 | 设备/标识 | 版本 | 大小 | 行数 | Id(前8) |", "|---|---|---|---|---|---|"]
    for r in rs:
        if r["fmt"] == "text/lua":
            lines.append(
                f'| `{r["file"]}` | {dev_name(r)} | {r["ver"] or "—"} | {r["kb"]} KB | {r["lines"]} | `{(r["id"] or "—")[:8]}` |'
            )
        else:
            lines.append(
                f'| `{r["file"]}` | {dev_name(r)} | {guess_ver(r["file"]) or "—"} | {r["kb"]} KB | 加密 | — |'
            )
    lines.append("")

lines += [
    "## 结构速查：官方签名插件长什么样",
    "",
    "以 `AtteroTech_AxiomBT1.qplug`（130 KB / 1969 行）为例，可直接当模板参照：",
    "",
    "```lua",
    '--[[ BEGIN DIGITAL SIGNATURE ... END DIGITAL SIGNATURE ]]',
    '-- Attero Tech Axiom BT1 plugin for Q-Sys 8.4+',
    'DEVICE_NAME = "Axiom BT1"',
    "",
    "Color = { Orange = {242,89,0}, White = {255,255,255}, ... }   -- 统一调色板",
    "PluginInfo = {",
    '  Name = "Enterprise Manager~Attero Tech~",',
    '  Id = "f7f1aef2-...", Version = "1.2", Author = "QSC"',
    "}",
    "```",
    "",
    "**可复用的做法**：",
    "- 顶部先定义 `DEVICE_NAME` 与 `Color` 调色板，后续布局只引用变量，改色一处生效；",
    "- `PluginInfo.Name` 用 `分类~厂商~` 形式，Designer 的插件树按它分层；",
    "- 签名块必须保留在文件最前，否则 QDS 会判定插件被篡改（自带插件全部带签名）。",
    "",
    "## 已知边界",
    "",
    "- 本表只覆盖本机三个目录；QSC 官方插件库（qsc-managed-plugins）更新后需重扫。",
    "- `.qplugx2` 无法静态解析，版本号只能从文件名猜。",
    "- 厂商库里有同名不同版本的包（如 `AIspeechControl` 与 `_backup`），以 Designer 实际加载的为准。",
]

open(OUT, "w", encoding="utf-8").write("\n".join(lines))
print("rows:", len(rows), "bytes:", os.path.getsize(OUT))
print("\n".join(lines[:30]))
