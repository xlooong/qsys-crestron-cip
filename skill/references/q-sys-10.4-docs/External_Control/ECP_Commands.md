# ECP Commands（External Control Protocol 命令参考）

> 来源: https://help.qsys.com/q-sys_10.4/#External_Control_APIs/ECP/ECP_Commands.htm
> 已在 2026-11-02 全文抓取归类。ECP 是 Q-SYS 最原始的 Named Control 外部控制协议，v1.0 起存在，
> 已被 QRC 取代但仍全版本支持。端口 **1702**。

## 基本信息

| 项 | 值 |
|---|---|
| 端口 | **1702**（TCP） |
| 消息编码 | ASCII |
| EOM（消息结束） | `<LF>` 0x0A（一行一条命令） |
| 响应结尾 | `<CR><LF>`（客户端需忽略 `<CR>`） |
| 参数分隔 | 空格 |
| keep-alive | **每 60 秒必须通信一次**，否则 Core 关闭连接 |
| 大/小写 | 命令字符串**区分大小写，全小写** |
| 认证 | 可选 `login NAME PIN`；未登录会收 `login_required` |

### keep-alive 关键规则
- 客户端必须**至少每 60 秒**向 Core 通信一次，否则 socket 被关闭。
- 通常靠高频 `cgp`（Change Group Poll）充当 keep-alive。
- 若不便 Poll，可定期 `sg`（Status Get），或 `csv` 到一个不用的 control（无返回响应）。
- 通信停止时 Core 会发 `rc`（response close）然后断连。

### 数据类型 / 编码
| 类型 | 说明 |
|---|---|
| unsigned integer | 0 ~ 4294967294 |
| floating point | 32-bit 浮点 |
| string | ASCII；含空格须用双引号；引号转义 `\"`；反斜杠转义 `\\`；LF→`\n`；CR→`\r` |
| 开头 | 无起始标记，丢弃上一 EOM 后的空白，第一个非空白字符即下一条开始 |

**示例**：
```
css text "multi\r\nline"    → 设置多行文本（GUI 显示 2 行）
cg text extra                → bad_command "expected EOM"（EOM 前多余参数）
```

---

## 命令速查表（Command Quick Reference）

| 命令标题 | 命令串 | 语法 | 响应 |
|---|---|---|---|
| Change Group Add | `cga` | `cga CHANGE_GROUP_ID CONTROL_ID` | none / bad_change_group_handle / bad_id |
| Change Group Clear | `cgclr` | `cgclr CHANGE_GROUP_ID` | none / bad_change_group_handle |
| Change Group Create | `cgc` | `cgc CHANGE_GROUP_ID` | none / bad_change_group_handle / too_many_change_groups |
| Change Group Destroy | `cgd` | `cgd CHANGE_GROUP_ID` | none / bad_change_group_handle |
| Change Group Invalidate | `cgi` | `cgi CHANGE_GROUP_ID` | none（下次 Poll 返回全部控件） |
| Change Group Poll | `cgp` | `cgp CHANGE_GROUP_ID` | cv / cmvv / cgpa / bad_change_group_handle |
| Change Group Poll No ACK | `cgpna` | `cgpna CHANGE_GROUP_ID` | cv / cmvv / bad_change_group_handle |
| Change Group Remove | `cgr` | `cgr CHANGE_GROUP_ID CONTROL_ID` | none / bad_change_group_handle / bad_id |
| Change Group Schedule | `cgs` | `cgs CHANGE_GROUP_ID POLL_PERIOD_MS` | none / bad_change_group_handle |
| Change Group Schedule No ACK | `cgsna` | `cgsna CHANGE_GROUP_ID POLL_PERIOD_MS` | none / bad_change_group_handle |
| Control Get | `cg` | `cg CONTROL_ID` | cv / cvv / bad_id |
| Control Get Metadata | `cgm` | `cgm CONTROL_ID` | cmv / cmvv / bad_id |
| Control Set Position | `csp` | `csp CONTROL_ID CONTROL_POSITION` | cv / bad_id |
| Control Set Position Ramp | `cspr` | `cspr CONTROL_ID CONTROL_POSITION RAMP_TIME` | nothing / bad_id |
| Control Set Position Vector | `cspv` | `cspv CONTROL_ID NUM_POSITIONS POS1 POS2...` | nothing / bad_id |
| Control Set Position Vector Ramp | `cspvr` | `cspvr CONTROL_ID NUM_POS POS1..POSx RAMP_TIME` | nothing / bad_id |
| Control Set String | `css` | `css CONTROL_ID CONTROL_STRING` | cv / bad_id |
| Control Set String Vector | `cssv` | `cssv CONTROL_ID NUM_STRINGS STR1 STR2...` | nothing / bad_id |
| Control Set Value | `csv` | `csv CONTROL_ID CONTROL_VALUE` | cv / bad_id |
| Control Set Value Ramp | `csvr` | `csvr CONTROL_ID CONTROL_VALUE RAMP_TIME` | nothing / bad_id |
| Control Set Value Vector | `csvv` | `csvv CONTROL_ID NUM_VALUES V1 V2...` | nothing / bad_id |
| Control Set Value Vector Ramp | `csvvr` | `csvvr CONTROL_ID V1 V2... Vx RAMP_TIME` | nothing / bad_id |
| Control Trigger | `ct` | `ct CONTROL_ID` | nothing / bad_id |
| Login | `login` | `login NAME PIN` | login_success / login_failed / login_required |
| Snapshot Load | `ssl` | `ssl SNAPSHOT_BANK SNAPSHOT_NUMBER RAMP_TIME` | none |
| Snapshot Save | `sss` | `sss SNAPSHOT_BANK SNAPSHOT_NUMBER` | none |
| Status Get | `sg` | `sg` | sr |

---

## 响应速查表（Response Quick Reference）

| 响应标题 | 响应串 | 语法 | 响应给 |
|---|---|---|---|
| Change Group Poll Ack | `cgpa` | `cgpa` | cgp |
| Control Metadata Value | `cmv` | `cmv CONTROL_ID metadata_aspect CONTROL_STRING CONTROL_VALUE CONTROL_POSITION` | cgm / cgp |
| Control Metadata Vector Value | `cmvv` | `cmvv CONTROL_ID metadata_aspect COUNT STRING... COUNT VALUE... COUNT POS...` | cgm / cgp |
| Control Read Only | `cro` | `cro CONTROL_ID` | csp / css / csv |
| Control Value | `cv` | `cv CONTROL_ID CONTROL_STRING CONTROL_VALUE CONTROL_POSITION` | cgp / cg / csp / css |
| Control Vector Value | `cvv` | `cvv CONTROL_ID COUNT STRING... COUNT VALUE... COUNT POS...` | cg |
| Core Not Active | `core_not_active` | `core_not_active` | csp / css / csv / ssl / sss / ct |
| Invalid Change Group Handle | `bad_change_group_handle` | `bad_change_group_handle CHANGE_GROUP_ID` | cga..cgs |
| Invalid Command | `bad_command` | `bad_command STRING` | Any command |
| Invalid Control Id | `bad_id` | `bad_id CONTROL_ID` | cga / cgr / cg / cgm / csp / css / ct |
| Login Failed | `login_failed` | `login_failed` | login |
| Login Required | `login_required` | `login_required` | 访问需登录的 Core |
| Login Success | `login_success` | `login_success` | login |
| Status Response | `sr` | `sr DESIGN_NAME DESIGN_ID IS_PRIMARY IS_ACTIVE` | sg |
| Too Many Change Groups | `too_many_change_groups` | `too_many_change_groups` | cgc |

### `cv` 响应示例
```
cv "gain1" "-100dB" -100 0
cv "pos1" ".586" 0.586406 0.586406
```
cv = CONTROL_ID + CONTROL_STRING（文本状态）+ CONTROL_VALUE（数值）+ CONTROL_POSITION（0~1 位置）。

### `cvv`（Vector Control，如 Meter）示例
```
cvv "meter1" 4 "-100dB" "-100dB" "-100dB" "-100dB" 4 -100 -100 -100 -100 4 0 0 0 0
```
= ID + COUNT字符串 + 字符串数组 + COUNT数值 + 数值数组 + COUNT位置 + 位置数组。
**Vector Control 只能读（cg 返回 cvv），不能写。**

### Metadata 响应
`cmv` / `cmvv` 返回控件的**元数据**（非当前状态）：
| metadata_aspect | 名称 | 说明 |
|---|---|---|
| 0 | none | 不应出现 |
| 1 | range | 最小值/最大值（2 元素浮点向量） |
| 2 | choices | 字符串数组（下拉选项） |
| 3 | color | 控件颜色（非 normal 状态时） |
| 4 | indeterminant | Boolean，position>0.5 = 表示未知/多值 |
| 5 | invisible | Boolean，position>0.5 = 当前不可见 |
| 6 | disabled | Boolean，position>0.5 = 置灰/禁用 |
| 7 | legend | String，按钮上的图例文字 |

---

## 命令详解（要点）

### Change Group（核心监控机制）
1. `cgc CHANGE_GROUP_ID` — 创建。单客户端最多 **4 个**；CHANGE_GROUP_ID 是 32-bit 无符号整数（建议用小号减流量）。已存在的 ID 静默忽略。
2. `cga CHANGE_GROUP_ID CONTROL_ID` — 添加 Named Control。
3. `cgp CHANGE_GROUP_ID` — 轮询。返回自上次 Poll 以来变化的所有控件状态（cv/cvv），末尾加 `cgpa`。
   - **首次 Poll 返回组内全部控件状态**（re-sync 机制，断线重连后靠此同步）。
4. `cgs CHANGE_GROUP_ID POLL_PERIOD_MS` — 定时自动轮询。最小 30ms；填 0 关闭。按此周期自动发 cgp。
5. `cgsna` / `cgpna` — 无 ACK 版本（不发 cgpa）。
6. `cgi` — 使组内控件全部"标记为已变化"，下次 Poll 返回全部。
7. `cgclr` — 清空；`cgd` — 销毁；`cgr` — 移除单个（移除后下次 Poll 仍可能返回）。

**Change Group Poll 响应示例**：
```
cv "slope" "12dB/Oct" 12 0.142857
cmvv "slope" 2 4 "12 dB/Oct" "24 dB/Oct" "36 dB/Oct" "48 dB/Oct" 0 0
cgpa
```

### Control Get（cg）
- 非向量控件：返回 cv（string/value/position 三要素）。
- 向量控件：返回 cvv（三个数组）。

### Control Set
- `csv CONTROL_ID VALUE` — 按数值设置（返回 cv 确认）。
- `css CONTROL_ID STRING` — 按字符串设置。
- `csp CONTROL_ID POSITION` — 按位置(0~1)设置，经 range+mapping 换算成值。
- `csvr/cspr`（Ramp）— 带渐变，**不返回最终 cv**，需 `cg` 查最终值。
- 对只读控件 Set 会返回 `cro`（control_read_only）。

### Control Trigger（ct）
- 触发 trigger 类型控件（如 Audio Player 的 Play 按钮）。`ct play`，无返回。

### Login
- `login NAME PIN`。NAME+PIN 须是 Q-SYS System 里有效用户且有 External Control 权限。
- 若需要登录的系统收到无参访问 → `login_required`。
- `login_failed` 后 socket 自动关闭。

### Snapshot
- `ssl SNAPSHOT_BANK SNAPSHOT_NUMBER RAMP_TIME` — 加载快照（RAMP_TIME 为渐变秒数）。
- `sss SNAPSHOT_BANK SNAPSHOT_NUMBER` — 保存快照。

### Status Get（sg）
- `sg` → `sr DESIGN_NAME DESIGN_ID IS_PRIMARY IS_ACTIVE`。
- DESIGN_ID：每次设计部署/仿真时生成唯一串。
- IS_PRIMARY / IS_ACTIVE：冗余对判断主备。

---

## 操作对象：Named Control

ECP 只能操作 **Named Control**（在设计器里把控件设为 External Control 并命名）。
- 在 Q-SYS Designer：**选中控件 → 勾选/命名 External Control（Named Control）→ 每个控件唯一名**。
- CONTROL_ID 即该 Named Control 的名字。
- 需先 Run（Core）或 Emulate（Designer）设计。
- 可用 **Telnet** 到 1702 调试命令（ECP 是 ASCII 行协议，telnet 直接输命令）。

### 连接方式
- Core：TCP 到 `core_ip:1702`。
- Emulate：TCP 到 `localhost` / 本机名 / IP `:1702`。
- 也可用 **Q-SYS Communications Library**（.NET 高级封装）。

### 冗余 Core
- 对主备两 Core 都保持 TCP 连接，用 `sg` 定期轮询状态。
- 所有命令只发给 **active** Core。
- 校验两 Core 的 DESIGN_ID + IS_PRIMARY 是否为一对。
- 命令可能因切换丢失，重要命令需靠 Poll 校验。

---

## 与 QRC 的关系（重要）

| 维度 | ECP | QRC |
|---|---|---|
| 端口 | 1702 | 1710 |
| 格式 | ASCII 行协议（LF 结尾） | JSON-RPC 2.0（null 结尾） |
| 操作对象 | 仅 Named Control | Named Control + Component（组件内控件）+ Mixer + LoopPlayer + PA Router |
| 定位 | 原始/legacy，全版本支持 | 最新、最全 |
| Component 级 | **不支持** | 支持（Component.Get/Set/GetControls/GetComponents） |

> **结论**：ECP 只能控制"已配置为 Named Control"的控件；组件内多控件（如 Selector 的 selector.0、Mixer 的 input.I.output.J.gain）
> 若要 ECP 访问，须在设计器里逐个 expose 为 Named Control。QRC 的 Component 方法可直接访问组件内控件，无需预置 Named Control。

## 实测踩坑（2026-11-02，Crestron Simpl# 对接规划）
- ECP 是 ASCII 行协议，**比 QRC 简单**（无 JSON 解析，按空格 split 即可），但**只覆盖 Named Control**。
- 若目标控件已是 Named Control（如 `gain1`、`slope`），ECP 用 `csv gain1 6.2` 一行即可设值，比 QRC 的 JSON-RPC 轻量。
- 60s keep-alive 是硬约束：建议 `cgs` 定时轮询（周期 ≤ 30s）天然满足，或定期发 `sg`。
- 首次连接后 `cgc` + `cga` 全部目标控件 + `cgp`，首次 Poll 即全量同步（等价 QRC 的 Invalidate）。

---

## 本项目 ECP 对接：Named Controls 清单（Q-SYS Designer 导出）

> 来源：Q-SYS Designer → File → Export → External Controls，导出 `External Controls.xml`。
> 2026-11-02 用户提供，已归档 `DeviceIntegrations/QSC-QRC/External-Controls-Named.xml`。

### ⚠️ 关键：ECP 用 `ControlId`（下划线命名），不是 QRC 组件内控件名（点号）

Designer 导出的每个 Named Control 有 `ControlId`（ECP 的 CONTROL_ID）与组件内控件名（QRC 用）是**两套命名**：

| 组件 | ECP ControlId（下划线） | QRC 组件内控件名（点号） |
|---|---|---|
| Selector | `label_0` / `value_0` / `selector_0` | `label.0` / `value.0` / `selector.0` |
| Mixer 8x8 | `input_1_output_1_gain` | `input.1.output.1.gain` |
| Custom Controls | `trigger_1` / `text_display_1` / `led_1` | `trigger.1` / `text.display.1` / `led.1` |
| Gain | `bypass` / `invert` / `mute` / `gain` | 一致（无实例后缀） |
| Flip-Flop | `set` / `reset` / `toggle` / `state` / `out` / `not` | 一致（无实例后缀） |

> ECP 命令里 CONTROL_ID **必须用下划线版 ControlId**（如 `csv input_1_output_1_gain 6.2`、`ct trigger_1`、`css text_display_1 "..."`）。

### 完整 CONTROL_ID 清单（可读/可写）

| ControlId | Component | Type | Mode | 范围 |
|---|---|---|---|---|
| `bypass` `invert` `mute` | Gain | Boolean | RW | |
| `gain` | Gain | Float | RW | -100 ~ 20 |
| `label_0`~`label_3` | Selector | String | RW | |
| `value_0`~`value_3` | Selector | String | RW | |
| `selector_0`~`selector_3` | Selector | Boolean | RW | |
| `selector` | Selector | String | RW | 当前选中项 |
| `value` | Selector | String | **R** | 输出文本 |
| `input_1_output_1_gain` ... `input_8_output_8_gain` | Mixer 8x8 | Float | RW | -100 ~ 10（64 个） |
| `set` `reset` `toggle` | Flip-Flop | Trigger | RW | |
| `state` | Flip-Flop | Boolean | RW | |
| `out` `not` | Flip-Flop | Boolean | **R** | |
| `trigger_1` | Custom Controls | Trigger | RW | |
| `text_display_1` | Custom Controls | String | **R** | 只读显示 |
| `led_1` | Custom Controls | Boolean | **R** | 只读显示 |

> 只读（R）控件：只能 `cg`/`cgp` 读，`csv`/`css`/`ct` 会返回 `cro`（control_read_only）。

### ECP 对应本项目各 join 的映射（规划）
- **Gain**：D10/D11/D12 → `ct`/`csv` bypass/invert/mute；A70 → `csv gain db`；S2 → 读 gain dB
- **Selector**：D1-D4 → `csv selector_0..3`；S4/S5 → `css label_0..3`/`value_0..3`
- **Mixer 8x8**：A1-A64 → `csv input_I_output_J_gain`（-100~10）
- **Flip-Flop**：D20/D21/D22 → `ct set/reset/toggle`；D23 反馈 state
- **Custom Controls**：D30 → `ct trigger_1`；S10 读 text_display_1（只读）；D31 读 led_1（只读）

> 注：ECP 无 Component 方法，Mixer 64 个 gain 已在 XML 全部 expose 为 Named Control，故 ECP 可直接控制。
