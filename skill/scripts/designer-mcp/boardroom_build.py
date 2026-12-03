"""董事长会议室控制程序：生成 spec -> build_design -> read_design -> check_design。

结构：
  音频是真链路（麦克风 -> 增益 -> AEC -> 混音 -> 节目音量 -> 扬声器），UI 的推子直接驱动 DSP；
  显示器 / 视频矩阵 / 灯光 / 窗帘是界面状态机，真机驱动留在 Lua 的 send_* 空函数里。
UCI 五页：快捷模式 / 音频调整 / 视频矩阵 / 显示器 / 灯光窗帘。
"""
from __future__ import annotations

import json
import os
import pathlib

from mcp_client import McpStdioClient

VERSION = "10.3"
HERE = pathlib.Path(__file__).parent
OUT = HERE / "boardroom.qsys"
SPEC_OUT = HERE / "boardroom_spec.json"

from boardroom_ui import BG, PAGES  # 五页布局在 boardroom_ui.py


# ----------------------------------------------------------------------------- Lua

LUA = r'''
-- ============================================================================
-- 董事长会议室 · 控制逻辑（占位版）
-- 音频为真链路；显示器 / 视频矩阵 / 灯光 / 窗帘为界面状态机，
-- 真机驱动统一放在 send_* 四个空函数里，接入设备时只改那里。
-- ============================================================================

local MIC  = Component.New("MIC_TRIM")
local PROG = Component.New("VOL_PROG")

local route    = {1, 2, 3, 4, 5, 6, 7, 8}   -- 每个输出当前选的信源
local sel      = 1
local disp     = {true, true}
local light    = {70, 70}
local curtain  = {"关闭", "关闭"}
local modeName = "会议模式"

-- ---- 真机驱动入口（现在为空） ----------------------------------------------
local function send_display(i, on) end
local function send_light(i, level) end
local function send_curtain(i, action) end
local function send_matrix(out, src) end

-- ---- 界面刷新（只在值真的变了时才写，避免事件回环） ------------------------
local function set_bool(ctl, v)
  if ctl.Boolean ~= v then ctl.Boolean = v end
end

local function refresh_mode()
  set_bool(Controls.ModeMeeting, modeName == "会议模式")
  set_bool(Controls.ModePresentation, modeName == "演示模式")
  set_bool(Controls.ModeAV, modeName == "影音模式")
  Controls.ModeStatus.String = modeName
end

local function refresh_audio()
  MIC["gain"].Value  = Controls.MicGain.Value
  MIC["mute"].Value  = Controls.MicMute.Boolean
  PROG["gain"].Value = Controls.PgmGain.Value
  PROG["mute"].Value = Controls.PgmMute.Boolean
  set_bool(Controls.MicLed, not Controls.MicMute.Boolean)
  set_bool(Controls.PgmLed, not Controls.PgmMute.Boolean)
end

local function refresh_display()
  set_bool(Controls.Disp1Led, disp[1])
  set_bool(Controls.Disp2Led, disp[2])
  Controls.Disp1Text.String = disp[1] and "已开启" or "已关闭"
  Controls.Disp2Text.String = disp[2] and "已开启" or "已关闭"
end

local function refresh_light()
  if Controls.Z1Light.Value ~= light[1] then Controls.Z1Light.Value = light[1] end
  if Controls.Z2Light.Value ~= light[2] then Controls.Z2Light.Value = light[2] end
  set_bool(Controls.Z1LightLed, light[1] > 0)
  set_bool(Controls.Z2LightLed, light[2] > 0)
  Controls.Z1CurtainText.String = curtain[1]
  Controls.Z2CurtainText.String = curtain[2]
end

local function refresh_matrix()
  local names = {"MtxRow1", "MtxRow2", "MtxRow3", "MtxRow4",
                 "MtxRow5", "MtxRow6", "MtxRow7", "MtxRow8"}
  for i = 1, 8 do
    Controls[names[i]].String = "OUT" .. i .. "     ←     IN" .. route[i]
  end
  local outs = {"MtxOut1", "MtxOut2", "MtxOut3", "MtxOut4",
                "MtxOut5", "MtxOut6", "MtxOut7", "MtxOut8"}
  for i = 1, 8 do
    set_bool(Controls[outs[i]], sel == i)
  end
  Controls.MtxHint.String = "正在编辑 OUT" .. sel .. " · 点右侧信源即切换"
end

-- ---- 模式 ----------------------------------------------------------------
local function apply_mode(name)
  modeName = name
  if name == "会议模式" then
    Controls.MicGain.Value = -12
    Controls.PgmGain.Value = -6
    set_bool(Controls.MicMute, false)
    set_bool(Controls.PgmMute, false)
    disp = {true, true}
    light = {70, 70}
    curtain = {"关闭", "关闭"}
    route = {1, 1, 1, 1, 1, 1, 1, 1}
  elseif name == "演示模式" then
    Controls.MicGain.Value = -18
    Controls.PgmGain.Value = -20
    set_bool(Controls.MicMute, false)
    set_bool(Controls.PgmMute, false)
    disp = {true, false}
    light = {30, 30}
    curtain = {"打开", "关闭"}
    route = {2, 2, 2, 2, 2, 2, 2, 2}
  elseif name == "影音模式" then
    Controls.MicGain.Value = -20
    Controls.PgmGain.Value = -10
    set_bool(Controls.MicMute, true)
    set_bool(Controls.PgmMute, false)
    disp = {true, true}
    light = {10, 10}
    curtain = {"关闭", "关闭"}
    route = {3, 3, 3, 3, 3, 3, 3, 3}
  else
    modeName = "全部关闭"
    set_bool(Controls.MicMute, true)
    set_bool(Controls.PgmMute, true)
    disp = {false, false}
    light = {0, 0}
    curtain = {"关闭", "关闭"}
  end
  refresh_audio()
  refresh_display()
  refresh_light()
  refresh_matrix()
  refresh_mode()
end

-- ---- 模式按钮 ------------------------------------------------------------
Controls.ModeMeeting.EventHandler = function()
  if Controls.ModeMeeting.Boolean then apply_mode("会议模式") else refresh_mode() end
end
Controls.ModePresentation.EventHandler = function()
  if Controls.ModePresentation.Boolean then apply_mode("演示模式") else refresh_mode() end
end
Controls.ModeAV.EventHandler = function()
  if Controls.ModeAV.Boolean then apply_mode("影音模式") else refresh_mode() end
end
Controls.ModeAllOff.EventHandler = function() apply_mode("全部关闭") end

-- ---- 音频 ----------------------------------------------------------------
Controls.MicGain.EventHandler = function() refresh_audio() end
Controls.MicMute.EventHandler = function() refresh_audio() end
Controls.PgmGain.EventHandler = function() refresh_audio() end
Controls.PgmMute.EventHandler = function() refresh_audio() end
Controls.AudioReset.EventHandler = function()
  Controls.MicGain.Value = -12
  Controls.PgmGain.Value = -6
  set_bool(Controls.MicMute, false)
  set_bool(Controls.PgmMute, false)
  refresh_audio()
end

-- ---- 显示器 --------------------------------------------------------------
Controls.Disp1On.EventHandler  = function() disp[1] = true  ; send_display(1, true)  ; refresh_display() end
Controls.Disp1Off.EventHandler = function() disp[1] = false ; send_display(1, false) ; refresh_display() end
Controls.Disp2On.EventHandler  = function() disp[2] = true  ; send_display(2, true)  ; refresh_display() end
Controls.Disp2Off.EventHandler = function() disp[2] = false ; send_display(2, false) ; refresh_display() end
Controls.DispAllOn.EventHandler = function()
  disp = {true, true}
  send_display(1, true)
  send_display(2, true)
  refresh_display()
end
Controls.DispAllOff.EventHandler = function()
  disp = {false, false}
  send_display(1, false)
  send_display(2, false)
  refresh_display()
end

-- ---- 灯光 / 窗帘 ----------------------------------------------------------
Controls.Z1Light.EventHandler = function()
  light[1] = Controls.Z1Light.Value
  send_light(1, light[1])
  refresh_light()
end
Controls.Z2Light.EventHandler = function()
  light[2] = Controls.Z2Light.Value
  send_light(2, light[2])
  refresh_light()
end
Controls.Z1LightOn.EventHandler  = function() light[1] = 100 ; send_light(1, 100) ; refresh_light() end
Controls.Z1LightOff.EventHandler = function() light[1] = 0   ; send_light(1, 0)   ; refresh_light() end
Controls.Z2LightOn.EventHandler  = function() light[2] = 100 ; send_light(2, 100) ; refresh_light() end
Controls.Z2LightOff.EventHandler = function() light[2] = 0   ; send_light(2, 0)   ; refresh_light() end

Controls.Z1CurtainOpen.EventHandler  = function() curtain[1] = "打开" ; send_curtain(1, "open")  ; refresh_light() end
Controls.Z1CurtainStop.EventHandler  = function() curtain[1] = "停止" ; send_curtain(1, "stop")  ; refresh_light() end
Controls.Z1CurtainClose.EventHandler = function() curtain[1] = "关闭" ; send_curtain(1, "close") ; refresh_light() end
Controls.Z2CurtainOpen.EventHandler  = function() curtain[2] = "打开" ; send_curtain(2, "open")  ; refresh_light() end
Controls.Z2CurtainStop.EventHandler  = function() curtain[2] = "停止" ; send_curtain(2, "stop")  ; refresh_light() end
Controls.Z2CurtainClose.EventHandler = function() curtain[2] = "关闭" ; send_curtain(2, "close") ; refresh_light() end

-- ---- 视频矩阵 ------------------------------------------------------------
local outCtl = {"MtxOut1", "MtxOut2", "MtxOut3", "MtxOut4",
                "MtxOut5", "MtxOut6", "MtxOut7", "MtxOut8"}
local inCtl  = {"MtxIn1", "MtxIn2", "MtxIn3", "MtxIn4",
                "MtxIn5", "MtxIn6", "MtxIn7", "MtxIn8"}
for i = 1, 8 do
  Controls[outCtl[i]].EventHandler = function()
    if Controls[outCtl[i]].Boolean then
      sel = i
      refresh_matrix()
    end
  end
end
for i = 1, 8 do
  Controls[inCtl[i]].EventHandler = function()
    route[sel] = i
    send_matrix(sel, i)
    refresh_matrix()
  end
end

-- ---- 初始化（直接落到会议模式，避免用控件默认值覆盖 DSP 存储值） -------------
apply_mode("会议模式")
'''

# ----------------------------------------------------------------------------- controls

CONTROLS = [
    # 翻页按钮：Q-SYS 的页跳转是 UCI 按钮自身的属性，spec 表达不了，
    # 这里只保证控件存在、可绑定；页目标需在 Designer 的 UCI 编辑器里各设一次。
    {"name": "NavHome", "type": "button", "button_type": "trigger"},
    {"name": "NavAudio", "type": "button", "button_type": "trigger"},
    {"name": "NavMatrix", "type": "button", "button_type": "trigger"},
    {"name": "NavDisplay", "type": "button", "button_type": "trigger"},
    {"name": "NavLight", "type": "button", "button_type": "trigger"},

    {"name": "ModeMeeting", "type": "button", "button_type": "toggle"},
    {"name": "ModePresentation", "type": "button", "button_type": "toggle"},
    {"name": "ModeAV", "type": "button", "button_type": "toggle"},
    {"name": "ModeAllOff", "type": "button", "button_type": "trigger"},
    {"name": "ModeStatus", "type": "status_text"},

    {"name": "MicGain", "type": "knob", "unit": "dB", "min": -40, "max": 0},
    {"name": "MicMute", "type": "button", "button_type": "toggle"},
    {"name": "MicLed", "type": "led"},
    {"name": "PgmGain", "type": "knob", "unit": "dB", "min": -40, "max": 10},
    {"name": "PgmMute", "type": "button", "button_type": "toggle"},
    {"name": "PgmLed", "type": "led"},
    {"name": "AudioReset", "type": "button", "button_type": "trigger"},

    {"name": "Disp1On", "type": "button", "button_type": "trigger"},
    {"name": "Disp1Off", "type": "button", "button_type": "trigger"},
    {"name": "Disp1Led", "type": "led"},
    {"name": "Disp1Text", "type": "status_text"},
    {"name": "Disp2On", "type": "button", "button_type": "trigger"},
    {"name": "Disp2Off", "type": "button", "button_type": "trigger"},
    {"name": "Disp2Led", "type": "led"},
    {"name": "Disp2Text", "type": "status_text"},
    {"name": "DispAllOn", "type": "button", "button_type": "trigger"},
    {"name": "DispAllOff", "type": "button", "button_type": "trigger"},
]

for z in ("Z1", "Z2"):
    CONTROLS += [
        {"name": f"{z}Light", "type": "knob", "unit": "Percent", "min": 0, "max": 100},
        {"name": f"{z}LightOn", "type": "button", "button_type": "trigger"},
        {"name": f"{z}LightOff", "type": "button", "button_type": "trigger"},
        {"name": f"{z}LightLed", "type": "led"},
        {"name": f"{z}CurtainOpen", "type": "button", "button_type": "trigger"},
        {"name": f"{z}CurtainStop", "type": "button", "button_type": "trigger"},
        {"name": f"{z}CurtainClose", "type": "button", "button_type": "trigger"},
        {"name": f"{z}CurtainText", "type": "status_text"},
    ]

for i in range(1, 9):
    CONTROLS.append({"name": f"MtxOut{i}", "type": "button", "button_type": "toggle"})
for i in range(1, 9):
    CONTROLS.append({"name": f"MtxIn{i}", "type": "button", "button_type": "trigger"})
for i in range(1, 9):
    CONTROLS.append({"name": f"MtxRow{i}", "type": "status_text"})
CONTROLS.append({"name": "MtxHint", "type": "status_text"})

# ----------------------------------------------------------------------------- design

SPEC = {
    "core": {"model": "Core 110f", "name": "Core-1"},
    "usb_sound_cards": 1,
    "pages": ["Audio", "Control"],
    "components": [
        {"name": "MIC_IN", "inventory": "Mic/Line In", "page": "Audio", "x": 60, "y": 120},
        {"name": "MIC_TRIM", "class": "gain", "label": "Mic Trim", "page": "Audio", "x": 320, "y": 120,
         "script_access": "All", "values": {"gain": -12, "mute": False}},
        {"name": "AEC_01", "class": "acoustic_echo_canceler_simd", "page": "Audio", "x": 540, "y": 120,
         "properties": {"channel_count": 1}, "script_access": "All"},
        {"name": "USB_RX", "inventory": "USB Sound Card 1 In", "page": "Audio", "x": 60, "y": 400},
        {"name": "MIX_SPK", "class": "mixer", "label": "Speaker Mix", "page": "Audio", "x": 800, "y": 120,
         "properties": {"n_inputs": 2, "n_outputs": 1}, "script_access": "All"},
        {"name": "VOL_PROG", "class": "gain", "label": "Program Level", "page": "Audio", "x": 1020, "y": 120,
         "script_access": "All", "values": {"gain": -6, "mute": False}},
        {"name": "SPK_OUT", "inventory": "Line Out", "page": "Audio", "x": 1240, "y": 120},
        {"name": "USB_TX", "inventory": "USB Sound Card 1 Out", "page": "Audio", "x": 1020, "y": 400},
        {"name": "SYS", "class": "device_controller_script", "label": "Boardroom Control",
         "page": "Control", "x": 120, "y": 120, "script_access": "All",
         "text_controller": {"controls": CONTROLS, "lua": LUA}},
    ],
    "wires": [
        ["MIC_IN.out.1", "MIC_TRIM.in.1"],
        ["MIC_TRIM.out.1", "AEC_01.in.Microphone"],
        ["USB_RX.out.1", "AEC_01.in.Reference"],
        ["USB_RX.out.1", "MIX_SPK.in.1"],
        ["AEC_01.out.Conference", "MIX_SPK.in.2"],
        ["MIX_SPK.out.1", "VOL_PROG.in.1"],
        ["VOL_PROG.out.1", "SPK_OUT.in.1"],
        ["AEC_01.out.Conference", "USB_TX.in.1"],
    ],
    "ucis": [{"name": "董事长会议室", "pages": PAGES}],
}

PATH_RULES = [
    {"name": "麦克风到远端", "from": "MIC_IN.out.1", "to": "USB_TX", "expect": True},
    {"name": "远端不回到远端（mix-minus）", "from": "USB_RX.out.1", "to": "USB_TX", "expect": False},
    {"name": "远端到扬声器", "from": "USB_RX.out.1", "to": "SPK_OUT", "expect": True},
    {"name": "麦克风到扬声器", "from": "MIC_IN.out.1", "to": "SPK_OUT", "expect": True},
]

SPEC_OUT.write_text(json.dumps(SPEC, indent=2, ensure_ascii=False), encoding="utf-8")
print("spec:", SPEC_OUT, os.path.getsize(SPEC_OUT), "bytes;",
      len(CONTROLS), "controls,", sum(len(p["elements"]) for p in SPEC["ucis"][0]["pages"]),
      "UCI elements on", len(SPEC["ucis"][0]["pages"]), "pages")

with McpStdioClient() as c:
    c.initialize()

    print("\n== lua_check ==")
    print("  ", json.dumps(c.call("lua_check", {"code": LUA}), ensure_ascii=False)[:600])

    print("\n== build_design ==")
    built = c.call("build_design", {"spec": SPEC, "path": str(OUT), "overwrite": True,
                                    "designer_version": VERSION})
    print(f"   {built['components']} components, {built['wires']} wires, {built['uci_elements']} UCI elements, "
          f"{built['bytes']} bytes")
    print("   warnings:", built.get("warnings") or "none")
    print("   unconfirmed:", built.get("unconfirmed_values") or "none")

    print("\n== read_design ==")
    rd = c.call("read_design", {"path": str(OUT)})
    print("   components:", [x.get("name") for x in rd.get("components", [])])
    uci = (rd.get("ucis") or [{}])[0]
    print("   uci:", uci.get("name"), "pages:", [(p.get("name"), len(p.get("elements") or []))
                                                 for p in uci.get("pages", [])])

    print("\n== check_design ==")
    chk = c.call("check_design", {"path": str(OUT), "paths": PATH_RULES,
                                  "allow_unconnected": ["MIC_IN", "SPK_OUT", "USB_RX", "USB_TX"]})
    print(f"   passed={chk.get('passed')} failed={chk.get('failed')}")
    for r in chk.get("results", []):
        print(f"   [{'PASS' if r['pass'] else 'FAIL'}] {r['check']}"
              + ("" if r["pass"] else f"  <- {json.dumps(r.get('detail'), ensure_ascii=False)}"))
