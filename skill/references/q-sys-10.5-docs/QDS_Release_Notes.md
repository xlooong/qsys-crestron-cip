# What's New in Q-SYS 10.5

> 来源: https://help.qsys.com/q-sys_10.5/#Q-Sys_Designer/QDS_Release_Notes.htm
> 抓取时间: 2026-10-22
> 发布日期: 2026-09-29 (v10.5.0)
> 用途: qplug 开发与系统集成参考

---

## 与插件/Lua 开发直接相关 ⭐

### 1. V3 Plugin Encryption（插件加密升级）
- QDS 10.5 支持 **V3 加密插件**，提供更强的 IP 保护
- **含 V3 加密插件的设计需要 QDS 10.5+ 才能加载**
- 插件加密格式与版本兼容性见知识库文章 "Q-SYS Plugin Encryption Formats & Compatibility Matrix"

### 2. QRWC Token-Based Security（外部 Web 应用安全认证）
- QRWC（Q-SYS Remote WebSocket Control）新增 **token 认证**
- Access Control 开启后，外部 Web 应用必须在连接握手时传 token
- 详见 [Access_Tokens.md](Access_Tokens.md)

### 3. Timer.CallAfter in Lua co-routine 崩溃修复 ⭐⭐
- **已修复**: 在 Lua co-routine 中使用 `Timer.CallAfter` 会导致崩溃或系统不稳定
- **影响**: 我们写的 Lua 脚本如果在 co-routine 里调 Timer.CallAfter，在 10.5 之前可能崩溃；10.5 已修复
- **注意**: 升级到 10.5 后此问题解决；但如果目标 Core 还在 10.4，仍需避免在 co-routine 里用 Timer.CallAfter

### 4. UCI Style 注释导致 HTML UCI 冻结修复
- **已修复**: UCI Style 定义中注释掉属性（如 meter 的 `value(1)` 选择器内）会导致 HTML UCI 冻结
- 浏览器控制台反复报 "UCI Viewer Drawing Exception"
- 10.5 已修复

### 5. .NET 10 升级
- QDS 和 Q-SYS Administrator 从 .NET 8 升级到 .NET 10
- 安装依赖变化见 Software Requirements

---

## 新硬件

### QIO-WP-BT Bluetooth Wall Plate
- 无线 BYOD 音频墙插
- 蓝牙连接个人设备，立体声流传输 + 电话会议接入房间音响
- PoE 供电，配对/音量可通过 UCI 触摸屏控制
- 北美/欧洲两种尺寸，黑白面板可换

### NVM-302E / NVM-302D USB AV Bridging
- NVM-302E（编码器）/ NVM-302D（解码器）支持无驱动 USB AV 桥接
- USB-C 连接电脑，桥接视频（最高 1080p）+ 音频 + HID 会议控制
- 加入设计 Inventory 自动提供 USB Video Bridge / USB Audio Bridge / HID Conferencing 子组件
- 需要 USB 3.0+

---

## Designer 功能增强

### Hard Link 命名
- Hard Link 新增 Name 字段，可给硬连接起描述性名称
- IP 地址仍保留以兼容旧版本

### Convert Wires to Signal Names
- Edit Mode 下右键导线 → "Convert to Signal Names"
- 自动将原理图导线替换为信号名标签，所有连接引脚同步更新
- 内联 Signal Name Editor 自动预填推断标签

### Signal Tracing（信号追踪诊断）⭐
- 可视化诊断工具，高亮端到端信号路径
- 选择导线或信号名 → 追踪完整路径（跨原理图页）
- 双向：从源向前、从目的向后、或从中点双向
- 按信号类型着色，可配置线型
- Emulate 和 Run 模式都可用
- 自定义颜色/线型/组件高亮：File > Preferences > Signal Tracing

### UCI Layer Tree 双击展开全部
- UCI Editor Layers 标签页，双击展开/折叠箭头 → 一次展开所有嵌套项
- 包括 sub-layers、flexboxes、groups、controls
- 单击仍为逐级展开

---

## 平台默认值变化

| 项目 | 旧默认 | 10.5 新默认 |
|------|--------|-------------|
| Status Block Verbose | No | **Yes**（立即显示完整状态详情） |
| Control Link Redundant Network | Yes | **No**（避免单网系统误报 compromised network） |
| Control/Process Compute Usage | Beta | **Production-ready**（Lua Compute Usage 仍 Beta） |

---

## 安全增强

### Core 配置备份/恢复
- Core Manager 支持完整/选择性系统配置备份恢复
- 加密 passphrase 保护的备份归档（网络参数、访问管理、外设配置）
- **不含设计文件 .qsys 和用户文件**（这些仍用原有方式备份）

### Local Core Authentication
- QDS 连接 Access Control 开启的 Core 时支持直接本地认证
- 断线重连后保持会话，无需重复登录

### Session Timeout 可配
- 空闲会话超时可设 **1-120 分钟**（默认 5 分钟）
- 升级时旧值 >120 自动调为 120 并记 Warning

### Viewer 角色安全统一
- Viewer 角色在 QDS / Reflect / API 三处一致限制：只能查看状态/日志/配置，不能修改或拉取运行设计

### QRC 认证事件记录 Username
- Access Control 开启时，Event Log 记录 QRC 连接事件的认证用户名

---

## 停产产品（Discontinued）

| 类别 | 型号 |
|------|------|
| **Core** | Core 110f, Core 510i, Core 610, Core 5200, vCore Control |
| **触摸屏** | TSC-47w-G2, TSC-55w-G2, TSC-80w-G2, TSC-116w-G2 |
| **视频** | NC-110 |
| **吸顶扬声器** | AD-C4T, AD-C4T-LP, AD-C6T, AD-C6T-LP, AD-C820, AD-C821, AD-C1200, AD-C81Tw |
| **壁挂扬声器** | AD-S6, AD-S282H, AC-C2T, AC-C2T-LP |
| **舞台扬声器** | AP-212sw, AP-4122m FOH/MON, AP-5102, AP-5122, AP-5122m FOH/MON, AP-5152 |
| **E 系列** | E110, E112, E115, E118, E215 |
| **线阵** | ILA (WL2082-i), WideLine-10 (WL2102-w), WideLine-8 (WL3082) |
| **低音** | WL118-sw, WL212-sw, WL218-sw, GP212-sw, GP218-sw |
| **影院** | SC 系列多款, SR 系列多款, RSB-212, SB 系列多款 |

> ⚠️ **注意**: Core 110f 和 TSC G2 系列已停产。新项目选型需注意。

---

## 其他修复（摘要）

- Hard Links 列表重复/无效 IP 修复
- QIO-L24O 音频时钟/流错误导致断音修复
- Sennheiser TCC-M Plus 设备识别/Dynamic Pairing 修复
- Dante 单播订阅在网络断开重连后不重连修复
- 中断/失败的固件更新导致外设不可发现修复
- Reflect 重复连接失败耗尽 TCP 内存修复
- 无 CN 的 TLS 证书导致 Core 无响应修复
- 用户名含特殊字符时 QDS Emulate 崩溃修复
- 多分组移动后连线消失/信号名冻结修复
- 浅色/深色主题反相修复
- >60Hz 刷新率显示器上 QDS 卡顿修复
- Viewer 角色可通过 QDS 做运行时修改修复（安全）
- NC-Pro15x 多解码器并发流质量降级修复
- NV-32 反复切换源后进入 fault 修复
- USB bridging 黑屏/断连修复

---

## 升级注意事项

1. **含 V3 加密插件的设计需要 QDS 10.5+**
2. 升级前查看 Software Compatibility
3. Control Link Redundant Network 新建设备默认 No，旧设计保留原设置
4. Session timeout 旧值 >120 自动调为 120
5. Core 110f/TSC G2 等停产产品在 Designer 中移到 Discontinued 分类
