# 官方演示视频逐段还原（31 段）

> 来源：help.qsys.com 10.5 站点 `Content/Resources/Multimedia|Videos/` 下全部视频
> 处理方式：全量下载 → ffprobe → **1 fps 抽帧**（817 帧，帧号=秒）→ 6 格预览逐段读图还原
> 说明：31 段**全部无音轨**，是静音操作录屏，因此没有转写，内容结论均由画面还原
> 抓取日期：2026-12-03

## 使用方式

- 想知道「某个操作在 Designer 里长什么样、点哪里」，先按主题查本表，再回对应文档页读文字规则。
- **关键画面已留存**：每段视频挑 2–3 张变化最大的帧，放在 `video-frames/<视频名>/<秒数>s.jpg`，总索引 `video-frames/README.md`。
- 帧号约定：`012s` = 第 12 秒。需要复核某一步时，直接看该秒的截图。
- 视频只演示操作路径，**参数取值与规则以文档页为准**；两者冲突以文档为准。

---

## 一、Block Controller（6 段）

### `BlockController_NamedControls.webm`（57 s｜`Schematic_Library/device_controller.md`）

在 Block Controller 里操作**具名控件（Named Controls）**的完整路径：

1. 原理图放一个 Audio Player（自带 AudioPlayerPlay / AudioPlayerGain / AudioPlayerMute 三个具名控件）。
2. 打开 Block Controller 组件 → 左侧 palette 选 **Blocks** → 展开 **Named Controls**，能看到这三个控件。
3. 把 `trigger named control AudioPlayerPlay` 拖进画布 → 点播放即触发。
4. 拖 `set control AudioPlayerGain Value to 0.75` → 把增益设为 0.75。
5. 同理 `set control AudioPlayerMute Value to 1`。

**要点**：palette 里的具名控件是**自动带出**的，不需要手写名字；`Value` 是下拉属性，`0.75`/`1` 是值槽。

### `BlockController_NamedComponents.webm`（35 s｜`Schematic_Library/device_controller.md`）

具名**组件**（Named Components）的事件绑定：

1. 原理图放一个 Gain，把组件名设为 `MyGain`。
2. Block Controller → palette → **Named Components** → `MyGain` 出现在列表里。
3. 拖 `on named component MyGain` 进画布，事件下拉选 `Gain` → `change`。
4. 在块体内放 `Debug Print "The gain has changed"`。

**事件下拉的候选**：None / Bypass / Invert / Mute / Gain（不同组件类型候选不同）。

### `Block_Controller_NamedComponents2.webm`（36 s｜`Schematic_Library/device_controller.md`）

同一功能的另一版本，补充了两个前提：

- 组件必须**先命名**（画面里 Gain 名字为 `MyGain`），否则 Named Components 列表里没有它。
- 组件属性里 **Script Access = Yes** 才能被 Block Controller / 脚本访问（画面中在 Gain 的 Properties 里切换 Yes/No）。
- 块显示为 `on named component MyGain` → `Gain` → `change`，体内 `Debug Print "Gain has Changed"`。

### `BlockController_Timeline.webm`（7 s｜`Schematic_Library/device_controller.md`）

延时块的嵌套方式：

- 基础块：`after time (s)` + 值槽 + `do`。
- 往 `do` 里再拖一个 `then after time (s)`，形成链式延时；可连续嵌套多层。
- **注意**：拖进 `do` 区域时块会变成 `then after time (s)`，这是链式语义，不是两个独立定时器。

### `BlockController_UCI_Layers.webm`（15 s｜`Schematic_Library/device_controller.md`）

UCI 编辑器的**图层（Layers）**用法：

- 画面里的设备图（Core、摄像机、触摸屏、功放、Q-SYS logo）分别归入图层 `core` / `conference` / `touchscreen` / `logo` / `amplifiers`。
- 选中某图层即整体选中该层元素；图层用于成组显示/隐藏与统一调整。

### `BlockController_UCI_SharedLayers.webm`（12 s｜`Schematic_Library/device_controller.md`）

**共享图层（Shared Layers）**：

- 同一图层（Q-SYS / QSC 50 周年 logo + Toggle Time 按钮 + 时钟）在 Page 1 和 Page 2 同时可见。
- 点击 Toggle Time 后**两页状态同步**（时钟持续走、按钮状态一致）。
- 用途：页眉 logo、全局状态栏、全局按钮只做一次，跨页复用。

---

## 二、UCI 变量与样式（5 段）

### `Change_Icons_Variables.webm`（36 s｜`Schematic_Library/uci_variables.md`）

用变量切换按钮图标：

- Variables 面板里 `Source1Type` / `Source2Type` / `Source3Type` 的值是图标名（`file:dl/default`、`mac`、`dvr`、`pc` 等）。
- UCI Script 里两种写法：
  - 方法 1：`Uci.Variables.Source1Type.EventHandler = function(ctl) Controls.btn1.CssClass = ctl.Value end` —— 变量变化时把值直接赋给按钮的 `CssClass`。
  - 方法 2：按钮事件里反写变量 `Uci.Variables.Source1Type.Value = "mac"`。
- Debug Output 打印 `Single Display` 等当前值，可用来核对绑定是否生效。

### `Changing_Colors_Variables.webm`（38 s｜`Schematic_Library/uci_variables.md`）

用变量改配色与圆角：

- `bgcolor` 用取色器改（RGB + Alpha，画面里 0,0,0 / 100%），整页背景实时变。
- `PrimaryColor` / `SecondaryColor` 改按钮填充与描边。
- `btnRadius` 从 0 改到 40，按钮直角变圆角。
- 结论：**颜色、圆角都能做成变量**，运行时改值即换肤，不用改 CSS 文件。

### `Var-changing_icons.webm`（32 s｜`Schematic_Library/uci_variables.md`）

图标名的取值全集（画面逐个切换）：

`file:dl/default`、`laptop`、`settings_input_hdmi`、`desktop_windows`、`videocam`、`desktop_mac`、`satellite`、`browser`

**重要**：这些是 **Material Icons 的图标名**，不是任意字符串。写变量前先确认图标名存在，拼错会显示空白。

### `Styles_Example_CreateCSSFile.webm`（27 s｜`Schematic_Library/uci_styles.md`）

样式包目录规范：

1. 打开 `文档\QSC\Q-Sys Designer\Styles`（初始为空）。
2. 新建文件夹作为样式包名，如 `MyStyle`。
3. 包内放 `style.css` 与图片资源（如 `QSC_Logo.png`）。
4. 目录名 = UCI 属性里可选的 Style 名。

### `Styles_Example_AuthorCSS.webm`（24 s｜`Schematic_Library/uci_styles.md`）

CSS 写法（VS Code 编辑 `style.css`）：

```css
/* 普通态 */
.GainBypassButton{ background-color: rgba(40,100,100,1.0); }

/* 值/按下态：类名后接 >:value(1) */
.GainBypassButton>:value(1){ background-color: rgba(0,200,200,1.0); }

.RouterText{
  color: rgba(0,0,0,1.0);
  font-size: 24;
  border-radius: 12;
  background-color: rgba(175,175,175,1.0);
  text-align: center
}

/* 图片路径相对于 css 文件所在目录 */
.TextBlock { background-image: url(QSC_Logo.png); }
```

**要点**：状态选择器是 `>:value(1)`；`font-size` / `border-radius` 直接写数字不带 `px`；`url()` 相对 CSS 文件。

### `Styles_Example_InstallStyle.webm`（15 s｜`Schematic_Library/uci_styles.md`）

把样式包注册进 Designer：

1. 菜单 **Tools → Manage UCI Styles...**
2. 弹窗 "Manage Design Styles" → Available Styles 列出 `MyStyle`
3. 点 **Install Style** → 提示 "No Preview Supplied"（无预览图属正常）→ OK

### `Styles_Example_SetCSSClass.webm`（13 s｜`Schematic_Library/uci_styles.md`）

给控件挂类名：

1. UCI 里选中控件 → Properties → **CSS Class Name** 下拉。
2. 选 `GainLeverFader` / `GainInvertButton` / `GainMuteButton` / `GroupBox` / `RouterButton` / `RouterText` / `TextBox` 等。
3. 挂上后画布出现 **CSS Status: "The link between this UI and the CSS file Has been Established"**，样式立即生效（画面里推子变黄）。

### `Styles_Example_ApplyStyle.webm`（20 s｜`Schematic_Library/uci_styles.md`）

把样式包应用到整个 UCI：

- UCI 属性里 **Style** 下拉选 `MyStyle`，Type `TSC-80-G2`，Page Type `Landscape`。
- 选后出现 "The link between this UI and the CSS file Has been Established"；清空（选 none）则提示 "Has Not Been Established"，恢复默认外观。
- **顺序**：先 Install Style 注册，再在 UCI 属性里选 Style，最后给单个控件挂 CSS Class Name。

---

## 三、UCI 控件重连 Relink（6 段）

工具入口：**Tools → UCI Relink**（10.5 里与 Remap 并列）。适用于组件改名/换设备后，UCI 控件与原理图控件断链。

### `UCI-Unlinking_LinkIcon.webm`（27 s｜`Schematic_Library/uci_control_relink.md`）

- 每个已绑定控件上有一个**链接图标**；点它可以解除绑定。
- 解除后控件进入孤立（orphan）状态，图标变橙色/红色，画布上可看到未连接标记。

### `FindingMappedComponents_RelinkUCI.webm`（14 s｜`uci_control_relink.md`）

- 左侧面板 **Found in Name** 搜索框按名字过滤组件（如 `1000`、`CXD-Q`）。
- 结果列表显示每个组件当前被多少个 UCI 控件映射（`(0)(1)(2)(5)`）。
- 点选某组件，原理图中对应组件高亮 —— 用来反查「这个控件到底绑在谁身上」。

### `RelinkComponents_RelinkTool.webm`（34 s｜`uci_control_relink.md`）

标准重连流程：

1. 选中断链的控件（如 AMP STATUS）。
2. 打开 Relink 面板 → **Select Component by Name** 下拉选目标组件（Core 110f / QIO-ML8 / …）。
3. 在 **Select Control** 列表里选对应控件（可按名字搜索）。
4. 点 **Relink** 完成绑定；右侧属性面板同步显示新映射。

### `UCI_Relink_RelinkingIcons.webm`（28 s｜`uci_control_relink.md`）

- 重连后链接图标由橙变绿，画布上控件右上角的链接标记恢复。
- 演示同一 UCI 内多个控件（AMP STATUS / SPEAKER 1-4 STATUS）逐个重连，逐个变绿。
- 结论：链接图标颜色就是**绑定状态的唯一可视信号**，交付前扫一遍有没有橙色图标即可。

### `ResolvingOrphans_RelinkUCI.webm`（28 s｜`uci_control_relink.md`）

孤立控件的处理：

- 组件被删除/改名后，UCI 控件显示 **?** 占位（红色），提示无法解析。
- 打开 Select Control by Name → 选新组件 → 在 Match 列指定对应控件 → 确认，**?** 消失、恢复绑定。

### `UCI_Relink_Test.mp4`（31 s｜`Schematic_Library/uci_control_relink.md`）

端到端演练（"UCI Test Field" 工程）：

- 原理图含 Core 110f、QIO-ML4i、QIO-ML8、扬声器等。
- 依次演示 Digital (0/100%)、Select Control by Name、Relink，验证改名/换设备后整页 UCI 可恢复。

---

## 四、UCI 控件重映射 Remap（7 段）

工具入口：**Tools → Remap UCI Controls (BETA)**。与 Relink 的区别：Remap 面向**整页 UCI 换目标组件/批量复制**，Relink 面向**单个断链控件**。

### `UCI_Control_Remap_Example_New_UCI.webm`（39 s｜`Schematic_Library/uci_control_remap.md`）

- 复制现有 UCI（Room 1-1UC → Room 2-1UC）得到新页面。
- Tools → Remap UCI Controls (BETA) → Search by Name 选目标组件（Room2-1UC 相关组件）。
- 在列表里勾选要映射的控件，确认后新 UCI 直接指向新组件。

### `UCI_Control_Remap_Find_Mapped_Components.webm`（10 s｜`uci_control_remap.md`）

- Remap 弹窗顶部 **Search by Name** 过滤；列表项右侧括号是**已映射控件数**。
- 点某项，原理图对应组件高亮（橙色框），用于确认目标组件选对没有。

### `UCI_Control_Remap_Find_Controls.webm`（17 s｜`uci_control_remap.md`）

- 弹窗内可按控件名搜索（如 `zoom`），只留下匹配的控件条目。
- 适合在大 UCI 里快速定位某个具体控件再重映射。

### `UCI_Control_Remap_View_Filter.webm`（39 s｜`uci_control_remap.md`）

- 视图分组开关：**Group by Page Name** / **Group by Page and Layer Name**，按页面、图层折叠。
- 图标颜色含义：绿=已映射、红=未映射/孤立、橙=部分匹配。
- 列表可展开到单个控件（如 Pan-Tilt-Zoom 下的 Zoom Out / Zoom In）。

### `UCI_Control_Remap_Ind_Control.webm`（28 s｜`uci_control_remap.md`）

- 展开到**单个控件级**做映射，选中条目时 UCI 画布上对应控件高亮。
- 适用于只换某一个控件、其余保持不动的场景。

### `UCI_Control_Remap_Component_Swap.webm`（29 s｜`uci_control_remap.md`）

**换组件类型时的关键行为**：

- 弹窗警告 "Component Swap: Remap doesn't contain the following controls: Bypass / Invert / Mute"。
- 三个选项：**Cancel** / **Remap Matching Controls**（只映射同名控件，其余丢弃）/ **Remap All**（全部按当前列表映射）。
- 结论：换组件类型前先确认公共控件名，否则会丢控件。

### `UCI_Control_Remap_Resolve_Orphans.webm`（23 s｜`uci_control_remap.md`）

- 删除/替换组件后，UCI 控件变成 **?**（Unknown），Remap 列表里归到 `?` 条目（括号内是数量）。
- 展开 `?` → 选中具体控件 → 指定新组件（如 `MyNewGain`）→ 确认，**?** 消失。

### `UCI_Control_Remap_Resolve_Ind_Orphans.webm`（19 s｜`uci_control_remap.md`）

- 上一条的**单控件版**：只处理某个 `?` 控件，不动同组其它控件。
- 列表里 `?` 下会展开具体控件名（如 SPEAKER 1 STATUS），选中后单独指定目标。

---

## 五、其他（4 段）

### `Zones_Divisible_Rooms_gif.mp4`（45 s｜`Schematic_Library/nvm_zone.md`）

可分合会议室（Divisible Rooms）演示：

- NV-32-H 的 Zone 组件列出 Room1–Room4 Output，右侧是 Group 勾选与 Single Display 选择。
- 勾选 Group 把 Room1+Room2 合并 → 两个输出框变绿并同步；取消则恢复独立。
- 右侧 "Select Control by Name" 用于指定合并后由哪个显示设备出图。
- 结论：合并/拆分靠 **Zone 的 Group 变量**驱动，UCI 上只需绑一个布尔量。

### `Flexbox_UCI_Example_WMV.wmv`（29 s｜`Schematic_Library/uci_toolbox_flexbox.md`）

Flexbox 动态按钮列表演示：

- Variables 面板有 `computer` / `dvd` / `camera` / `apple_tv` 四个布尔变量。
- 勾选/取消后，Input Select 面板里的按钮实时增减，**剩余按钮自动重排**（Flexbox 容器负责布局）。
- 结论：可用变量控制按钮可见性，不需要写坐标；按钮增减由容器重新流式排布。
- 注：该视频为早期 WMV，分辨率 406×478，画面较糊。

### `corner_radius_adjust.webm`（11 s｜`Q-Sys_Designer/014_Graphic_Tools.md`）

- 选中矩形后，左上角有一个小圆点手柄；拖动它即可把直角矩形调成圆角乃至椭圆。
- 这是 Designer 图形工具里的**圆角半径拖拽**，与 CSS 的 `border-radius` 是两套机制（前者是图形属性，后者是样式）。

（`UCI_Relink_Test.mp4` 同时是 Relink 的端到端演练，见第三节。）

---

## 六、可复用的结论（写插件/UCI 时直接照做）

| 场景 | 结论 |
|---|---|
| Block Controller 调具名控件 | palette 直接拖 `trigger named control` / `set control X <prop> to`，名字自动带出 |
| Block Controller 监听组件 | 组件先命名 + Script Access=Yes，再拖 `on named component X <event> change` |
| 链式延时 | `after time (s)` 的 `do` 里拖 `then after time (s)` |
| UCI 图标切换 | 变量值 = Material Icons 名（`laptop` / `videocam` / `desktop_mac` …），不是任意字符串 |
| UCI 换肤 | 变量 `bgcolor` / `PrimaryColor` / `btnRadius` 可在运行时改 |
| CSS 挂载 | Tools → Manage UCI Styles 安装 → UCI 属性选 Style → 控件填 CSS Class Name |
| CSS 状态 | `.Class>:value(1){…}`；`font-size`/`border-radius` 不带单位 |
| 控件断链 | 单个用 UCI Relink，整页/批量用 Remap UCI Controls (BETA)；换组件类型注意「Remap Matching Controls」会丢非同名控件 |
| 可分合会议室 | Zone 组件 + Group 布尔变量，合并后输出同步 |
| 动态按钮 | Flexbox 容器 + 布尔变量控制可见性，自动重排 |
