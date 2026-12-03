# 插件交付：让 QRC / ECP 真的能访问到（外部访问权）

> 写插件只是第一步。**插件拖进设计后默认是"哑的"——外部任何协议都够不到它**，除非在设计里给组件块开 **Code Name + Script Access**。
> 这一节是插件的"交付门禁"，不通过就等于没做。
> 全部结论来自 2026-11-10 在 Q-SYS Designer 10.5 本机仿真上的两端口实测（No.83 / No.88 两个真实工程）。

## 1. 两条独立的路，别混为一谈

| 通道 | 端口 | 看到什么 | 需要什么条件 |
|---|---|---|---|
| **QRC** | **1710** | 所有 **Named Component**（组件级）+ 组件内**全部控件**（含未开放的） | 组件块上开 **Code Name 和 Script Access** |
| **ECP** | **1702** | 只有 **Named Control**（控件级，扁平的字符串 id） | 控件必须是"命名控制点"，且组件可访问 |

**关键区别**：
- **QRC 是组件粒度**：只要组件开了，它内部所有控件都能被枚举和读写（`Component.GetControls` 返回全量，含 `Read Only` / `Write Only`）。
- **ECP 是控件粒度**：**没有"列出全部"的命令**，只能 `cg <名字>` 逐个问，返回 `cv` 或 `bad_id`。
- 所以：**开了 Script Access ≠ 一定有 Named Control**；**没有 Named Control ≠ 不能对接**（还可以走 QRC）。

官方原文（`Control_Scripting/Component.md`）：
> "To create a Named Component, enable **Code Name and Script Access** for the component block."

## 2. 没开的后果（实测）

No.88 MMC（185 个组件 / 5165 个控件）里，**房间合并那批自研插件全部查不到**：

```
1710 GetComponents  →  185 个组件里没有：
   roomManual1-2-3 / 1-23 / 12-3 / 123 / FlowToCater
   RoomAutoSwitch   RoomCombineSync ×2   RoomUserModeSelector ×3
   SystemOn-OffTimer   WallOpenDebounce   crestronCIP   CrestronViscaCameraTrackFb ×6

1702 cg 这些名字  →  全部 bad_id
```

**结论：插件写得再好，没开 Script Access 就是黑盒。** 外部要切房间组合只能回 Designer 点。

反过来，开了的插件在 1710 里长这样（**Type 字段就是插件 GUID**）：

| 实例 | Type（= PluginInfo.Id） | 说明 |
|---|---|---|
| `R1CeilingMicFront` | `15f47939-2779-495a-881b-b10317365958` | 同一插件 6 个实例，Type 相同 |
| `PressandHold_R1-1` | `dc66736d-c2dd-4b5b-9a3e-0b8756773edf` | |
| `CamerasVISCA-R1-1` | `7c307beb-8afc-4029-9f5d-674baa4bd89d` | |

> ⚠️ **这条同时解决了 `pitfalls.md` #21 的"无法验证设计里组件用的是哪个插件 Id"** —— 见该条修订。

## 3. 怎么开（Designer 操作）

1. 选中组件（插件实例或任意内置组件）。
2. 打开**属性面板（Properties Panel）**，勾选：
   - **Code Name** → 填入唯一名字（成为 QRC/脚本里的组件名；建议沿用 `wxl_personal_plug` 前缀风格，全英文、无汉字、无空格）
   - **Script Access** → 设为允许（Q-SYS 10.x 里是下拉/勾选项，语义是"这个组件的控件对外可见"）
3. **重新部署（Deploy / Emulate 重启）**。**只改属性不重新部署，端口上不会变**。

**命名建议**：插件内部控件名（`GetControls` 里定义的 `Name`）决定 QRC 的控件路径；插件 `PluginInfo.Name` 决定它在 Designer 里的显示名。两者可以不同，**不要指望控件名自动变成 Named Control**。

## 4. 怎么验证（两个端口，各一条命令）

### 4.1 QRC 1710 —— 列全量组件

**报文必须以 `\0`（NUL, 0x00）结尾**。用 `\n` / `\r\n` / `\r` / 不结尾 → **静默丢弃，只有 EngineStatus，没有报错**。这是最容易踩的一条。

```python
import socket, json
s = socket.create_connection(("127.0.0.1", 1710), timeout=8)
s.sendall((json.dumps({"jsonrpc":"2.0","id":1,"method":"Component.GetComponents"}) + "\0").encode())
# 读回来第一帧永远是 EngineStatus，含 DesignName / DesignCode / Platform / IsEmulator / State
# 用它先确认"跑的是不是我要的那一版"
```

返回的每一项是**组件**，控件在 `Controls` 字段里；要看每个控件的 `Direction` 还要再发：

```python
{"jsonrpc":"2.0","id":2,"method":"Component.GetControls","params":{"Name":"R1CeilingMicFront"}}
```

`Direction` 三值：`Read/Write` / `Read Only` / `Write Only` —— **这才是"外部能不能写"的权威答案**，比看界面猜可靠。

### 4.2 ECP 1702 —— 逐条确认 Named Control

- 消息以 **`<LF>`** 结尾，响应以 `<CR><LF>` 结尾，**命令全小写**
- **没有"列出全部 Named Control"的命令**；`cg <名字>` 回 `cv` = 存在，回 `bad_id` = 不存在
- `cv` 一次带回全部状态：`cv "ID" "字符串" 数值 位置`（所以查值也用 `cg`，不需要另发 `sg`；`sg` 只返回系统状态 `sr`）
- keep-alive **60 秒**；批量连发可行（同一连接连发 30+ 条 `cg` 全部有响应）
- 只读控件写会回 `cro`；触发型用 `ct`（无返回）

```python
# 逐条验一个候选名单
for n in candidates:
    send("cg " + n + "\n")
# 统计 cv / bad_id，bad_id 的一律剔除
```

## 5. 交付前门禁清单（插件类组件）

- [ ] `PluginInfo.Id` 唯一（`[guid]::NewGuid().ToString()` 生成，全局不重复）
- [ ] `PluginInfo.Version` 已递增
- [ ] 面板底部有 Notes（中英双语，功能 / 引脚 / 属性）
- [ ] **设计里组件块已开 Code Name + Script Access** ← 本节重点
- [ ] **已重新部署**（只改属性不部署，端口不变）
- [ ] 1710 `Component.GetComponents` 里**能看到这个组件**，且 `Type` 等于本插件 `PluginInfo.Id`
- [ ] 若要给 ECP 用：为需要的控件建**命名控制点**，并 `cg` 逐条验过（`cv` 不是 `bad_id`）
- [ ] 只有 `Read/Write` 的控件才允许外部写；`Read Only` 写了会 `cro`

## 6. 三个判断口诀

1. **1710 查不到 = 没开 Code Name/Script Access**，不是网络问题、不是插件坏了。
2. **1702 回 `bad_id` = 这个名字不是 Named Control**，哪怕它在文件字节流里出现过（字节流里会混进组件内部控件名）。
3. **`Video Matrix` 这种名字**：在 No.83 里它是 Legend（界面文字），在 No.88 里它是真实的 `device_controller_script` 组件 —— **同名不同命，必须以 1710 的 Type 为准**。
