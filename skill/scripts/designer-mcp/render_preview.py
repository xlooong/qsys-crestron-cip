"""按 spec 里的真实坐标渲染 5 个 UCI 页面的布局预览（不是 Designer 截图）。

样例状态取"会议模式"下的取值；左侧那条灰栏是按实机行为画的 Q-SYS 页菜单，
内容区的左边界要让开它。
"""
from __future__ import annotations

import json
import pathlib

from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).parent
SPEC = json.loads((HERE / "boardroom_spec.json").read_text(encoding="utf-8"))
OUT = HERE / "preview"
OUT.mkdir(exist_ok=True)

FONTS = [r"C:\Windows\Fonts\msyh.ttc", r"C:\Windows\Fonts\msyhbd.ttc", r"C:\Windows\Fonts\simhei.ttf"]
NAV_W = 224          # 实机页菜单宽度（实测约 210–230）


def font(size: int):
    for p in FONTS:
        if pathlib.Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def argb(hexstr, default=(255, 255, 255)):
    h = (hexstr or "").lstrip("#")
    if len(h) == 8:
        return tuple(int(h[i:i + 2], 16) for i in (2, 4, 6))
    if len(h) == 6:
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    return default


SAMPLE_TEXT = {
    "ModeStatus": "会议模式",
    "Disp1Text": "已开启", "Disp2Text": "已开启",
    "Z1CurtainText": "关闭", "Z2CurtainText": "关闭",
    "MtxHint": "正在编辑 OUT1 · 点右侧信源即切换",
}
for i in range(1, 9):
    SAMPLE_TEXT[f"MtxRow{i}"] = f"OUT{i}     ←     IN1"

KNOB_VALUE = {"MicGain": (-12, -40, 0), "PgmGain": (-6, -40, 10),
              "Z1Light": (70, 0, 100), "Z2Light": (70, 0, 100)}
LED_ON = {"MicLed": True, "PgmLed": True, "Disp1Led": True, "Disp2Led": True,
          "Z1LightLed": True, "Z2LightLed": True}
BTN_ON = {"ModeMeeting": True}


def draw_nav(d, img, pages, active_index):
    """Q-SYS 运行时叠在面板左侧的页菜单。"""
    d.rectangle((0, 0, NAV_W, 800), fill=(43, 44, 49))
    d.line((NAV_W, 0, NAV_W, 800), fill=(60, 62, 68), width=1)
    y = 26
    f = font(19)
    for i, name in enumerate(pages):
        if i == active_index:
            d.rectangle((0, y - 6, NAV_W - 8, y + 42), fill=(28, 29, 33))
            d.polygon([(NAV_W - 8, y + 6), (NAV_W - 8, y + 30), (NAV_W + 8, y + 18)],
                      fill=(43, 44, 49))
        d.text((18, y + 2), name, font=f, fill=(255, 255, 255) if i == active_index else (200, 200, 205))
        y += 54


def draw_page(page, path, pages, active_index):
    img = Image.new("RGB", (1280, 800), argb(page.get("color", "#FF1C1D21")))
    d = ImageDraw.Draw(img)
    for el in page.get("elements", []):
        x, y, w, h = (int(el.get(k, 0)) for k in ("x", "y", "w", "h"))
        if el["type"] == "text":
            f = font(int(el.get("font_size", 18)))
            txt = el.get("text", "")
            tw = d.textlength(txt, font=f)
            tx = x if el.get("align", "Left") == "Left" else x + w - tw
            d.text((tx, y + max(0, (h - f.size) // 2)), txt, font=f, fill=argb(el.get("color")))
            continue

        ctl = el.get("control", "")
        style = el.get("style", "Button")
        if style == "Fader":
            d.rounded_rectangle((x + w // 2 - 3, y + 12, x + w // 2 + 3, y + h - 12), radius=3,
                                fill=(38, 39, 43))
            val, lo, hi = KNOB_VALUE.get(ctl, (0, 0, 100))
            frac = 0 if hi == lo else (val - lo) / (hi - lo)
            hy = int(y + h - 20 - frac * (h - 40))
            d.rounded_rectangle((x + w // 2 - 30, hy - 11, x + w // 2 + 30, hy + 11), radius=7,
                                fill=(214, 217, 222))
            continue
        if style == "Led":
            on = LED_ON.get(ctl, False)
            d.ellipse((x, y, x + w, y + h), fill=(47, 143, 91) if on else (44, 45, 50),
                      outline=(70, 72, 78), width=1)
            continue
        if style == "Text":
            f = font(int(el.get("font_size", 18)))
            txt = SAMPLE_TEXT.get(ctl, "—")
            align = el.get("align", "Left")
            tw = d.textlength(txt, font=f)
            tx = x if align == "Left" else (x + w - tw if align == "Right" else x + (w - tw) / 2)
            d.text((tx, y + max(0, (h - f.size) // 2)), txt, font=f, fill=argb(el.get("text_color")))
            continue

        on = BTN_ON.get(ctl, False)
        fill = argb(el.get("color", "#FF2C2D33")) if on else argb(el.get("off_color", "#FF24252A"))
        d.rounded_rectangle((x, y, x + w, y + h), radius=int(el.get("corner_radius", 12)),
                            fill=fill, outline=(62, 64, 70), width=1)
        label = el.get("label") or ctl
        f = font(int(el.get("font_size", 18)))
        tw = d.textlength(label, font=f)
        d.text((x + (w - tw) / 2, y + (h - f.size) / 2 - 2), label, font=f,
               fill=argb(el.get("text_color", "#FFFFFFFF")))

    if active_index is not None:
        draw_nav(d, img, pages, active_index)
    img.save(path)
    print("  ", path.name, img.size)


uci = SPEC["ucis"][0]
names = [p["name"] for p in uci["pages"]]
print("rendering", uci["name"], "pages:")
for i, page in enumerate(uci["pages"]):
    draw_page(page, OUT / f"{i + 1}_{page['name']}.png", names, i)
