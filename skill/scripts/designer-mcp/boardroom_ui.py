"""董事长会议室 UCI 布局（五页）。

两个来自实机仿真的约束：
1. 多页 UCI 在运行时会在面板左侧叠一条页菜单（宽约 230px，浮在内容上），
   所以所有内容从 x=252 开始，左边那条留给它，别铺到 x=0。
2. 页跳转是 Q-SYS 页菜单自己管的，spec 表达不了，也不该再用按钮假装能跳——
   原先那排「返回 / 音频调整 / 视频矩阵」按钮已全部删除。
3. style="Text" 的控件默认带一块灰底，必须把 color 设成页面底色才看不出是输入框。
"""
from __future__ import annotations

BG = "#FF1C1D21"
CARD = "#FF2C2D33"
CARD_OFF = "#FF24252A"
ACCENT = "#FF2F8F5B"
BLUE = "#FF2F6FEB"
DANGER = "#FFFF453A"
TXT = "#FFFFFFFF"
MUTED = "#FF8A8A8E"
SOFT = "#FFC7C7CC"

X0 = 252          # 内容左边界，给左侧页菜单让位
X1 = 1236         # 内容右边界
COL2 = 746        # 第二列


def title(text, y=28, size=30):
    return {"type": "text", "text": text, "x": X0, "y": y, "w": 620, "h": 46,
            "color": TXT, "font_size": size, "align": "Left"}


def sub(text, y=80, x=X0, w=700, size=12):
    return {"type": "text", "text": text, "x": x, "y": y, "w": w, "h": 22,
            "color": MUTED, "font_size": size, "align": "Left"}


def label(text, x, y, w=460, size=13, color=MUTED):
    return {"type": "text", "text": text, "x": x, "y": y, "w": w, "h": 24,
            "color": color, "font_size": size, "align": "Left"}


def btn(control, text, x, y, w, h, color=CARD, off=CARD_OFF, size=18, radius=12,
        text_color=TXT):
    return {"type": "control", "component": "SYS", "control": control, "x": x, "y": y,
            "w": w, "h": h, "label": text, "style": "Button", "color": color,
            "off_color": off, "text_color": text_color, "font_size": size,
            "corner_radius": radius}


def fader(control, x, y, w=88, h=300):
    return {"type": "control", "component": "SYS", "control": control, "x": x, "y": y,
            "w": w, "h": h, "style": "Fader", "color": SOFT}


def led(control, x, y, s=44):
    return {"type": "control", "component": "SYS", "control": control, "x": x, "y": y,
            "w": s, "h": s, "style": "Led"}


def stext(control, x, y, w=420, h=44, size=18, align="Left", color=TXT):
    """透明的文本回显：color 用底色，否则会是一块灰框。"""
    return {"type": "control", "component": "SYS", "control": control, "x": x, "y": y,
            "w": w, "h": h, "style": "Text", "color": BG, "text_color": color,
            "font_size": size, "align": align}


# ------------------------------------------------------------------ 快捷模式

page_modes = {"name": "快捷模式", "color": BG, "elements": [
    title("董事长会议室"),
    sub("BOARDROOM · 一键场景"),
    stext("ModeStatus", 860, 30, 376, 48, 20, "Right"),

    btn("ModeMeeting", "会议模式", X0, 150, 470, 232, color=ACCENT, size=28),
    btn("ModePresentation", "演示模式", COL2, 150, 470, 232, color=ACCENT, size=28),
    btn("ModeAV", "影音模式", X0, 406, 470, 232, color=ACCENT, size=28),
    btn("ModeAllOff", "全部关闭", COL2, 406, 470, 232, off="#FF2A2226", size=28),

    label("切换场景会同时调整：麦克风 / 节目音量、两台显示器、灯光亮度、窗帘位置、8 路矩阵路由",
          X0, 690, 900, 13),
]}

# ------------------------------------------------------------------ 音频调整

def audio_column(x, cap, fader_ctl, mute_ctl, led_ctl, note):
    return [
        label(cap, x, 150),
        fader(fader_ctl, x, 190, 88, 300),
        btn(mute_ctl, "静音", x + 124, 190, 200, 76, off="#FF32232A", size=18),
        led(led_ctl, x + 150, 300, 44),
        label(note, x + 124, 370, 300, 13),
    ]


page_audio = {"name": "音频调整", "color": BG, "elements":
              [title("音频调整"), sub("推子直连 DSP：麦克风增益在 AEC 前，节目音量在扬声器前")]
              + audio_column(X0, "① 麦克风 · 会议发言", "MicGain", "MicMute", "MicLed",
                             "会议默认 −12 dB，演示 −18 dB")
              + audio_column(COL2, "② 节目 · 远端与媒体", "PgmGain", "PgmMute", "PgmLed",
                             "会议默认 −6 dB，演示 −20 dB")
              + [btn("AudioReset", "恢复到当前场景默认音量", X0, 640, 460, 76, off=CARD_OFF, size=16),
                 label("静音后 LED 熄灭；再按一次解除", X0, 736, 600)]}

# ------------------------------------------------------------------ 视频矩阵

def matrix_page():
    out_row, in_row = [], []
    w, gap = 112, 8
    for i in range(8):
        x = X0 + i * (w + gap)
        out_row.append(btn(f"MtxOut{i + 1}", f"OUT{i + 1}", x, 180, w, 64,
                           color=BLUE, size=15))
        in_row.append(btn(f"MtxIn{i + 1}", f"IN{i + 1}", x, 300, w, 64,
                          color=ACCENT, size=15))
    rows = []
    for i in range(4):
        y = 404 + i * 48
        rows.append(stext(f"MtxRow{i + 1}", X0, y, 460, 42, 15))
        rows.append(stext(f"MtxRow{i + 5}", COL2, y, 460, 42, 15))
    hint = stext("MtxHint", X0, 606, 900, 40, 13, "Left", MUTED)
    return {"name": "视频矩阵", "color": BG, "elements":
            [title("视频矩阵切换"), label("① 先点输出", X0, 148),
             label("② 再点信源（同一输出可直接改）", X0, 268)]
            + out_row + in_row + rows + [hint]}

# ------------------------------------------------------------------ 显示器

def display_row(i, y, cap):
    return [
        label(cap, X0, y, 460, 15, SOFT),
        btn(f"Disp{i}On", "开启", X0, y + 34, 280, 84, color=ACCENT, size=18),
        btn(f"Disp{i}Off", "关闭", X0 + 300, y + 34, 280, 84, off="#FF2A2226", size=18),
        led(f"Disp{i}Led", X0 + 608, y + 54, 44),
        stext(f"Disp{i}Text", X0 + 668, y + 56, 280, 44, 18),
    ]


page_display = {"name": "显示器", "color": BG, "elements":
                [title("显示器开关"), sub("两台显示器独立控制，也可整组开关")]
                + display_row(1, 150, "显示器 1 · 主屏（投影 / 大屏）")
                + display_row(2, 330, "显示器 2 · 副屏（洽谈区）")
                + [btn("DispAllOn", "全部开启", X0, 560, 280, 84, color=ACCENT, size=18),
                   btn("DispAllOff", "全部关闭", X0 + 300, 560, 280, 84,
                       off="#FF2A2226", size=18)]}

# ------------------------------------------------------------------ 灯光窗帘

def light_zone(prefix, x, cap):
    return [
        label(cap, x, 150, 460, 15, SOFT),
        fader(f"{prefix}Light", x, 190, 88, 280),
        btn(f"{prefix}LightOn", "灯光开", x + 124, 190, 190, 68, color=ACCENT, size=16),
        btn(f"{prefix}LightOff", "灯光关", x + 124, 266, 190, 68, off="#FF2A2226", size=16),
        led(f"{prefix}LightLed", x + 150, 360, 44),
        label("窗帘", x + 124, 432),
        btn(f"{prefix}CurtainOpen", "打开", x + 124, 462, 190, 60, color=BLUE, size=16),
        btn(f"{prefix}CurtainStop", "停止", x + 124, 530, 190, 60, off=CARD_OFF, size=16),
        btn(f"{prefix}CurtainClose", "关闭", x + 124, 598, 190, 60, off="#FF2A2226", size=16),
        stext(f"{prefix}CurtainText", x + 334, 472, 130, 40, 15, "Left", SOFT),
    ]


page_light = {"name": "灯光窗帘", "color": BG, "elements":
              [title("灯光窗帘"), sub("两个区域独立调光，窗帘 打开 / 停止 / 关闭")]
              + light_zone("Z1", X0, "区域一 · 董事长位")
              + light_zone("Z2", COL2, "区域二 · 洽谈区")}

PAGES = [page_modes, page_audio, matrix_page(), page_display, page_light]
