# QIO-WP-BT Bluetooth Wall Plate

> 来源: https://help.qsys.com/q-sys_10.5/Content/Hardware/IO_Expanders/QIO-WP-BT.htm
> 抓取时间: 2026-10-22
> 类别: I/O Expanders / 网络蓝牙音频端点

---

## 概述

QIO-WP-BT 是 Q-SYS 生态原生的网络蓝牙音频端点，提供无线音频流传输、双向电话桥接和 Auracast 广播音频，面向统一通信协作空间。

- 单 gang 墙插设计（北美 NA / 欧洲 EU 底盒两种版本）
- PoE 供电（IEEE 802.3af），单千兆网口
- 辅助 RJ45 扩展口（预留未来使用）

---

## 特性

- 原生蓝牙音频输入/输出和 Q-SYS 控制
- **Bluetooth 5.4**: A2DP + AVRCP（媒体流）、HFP（免提双向电话）
- **Auracast 广播音频发射**: 可向无限数量附近 Auracast 接收器/辅听设备流式传输
- 编解码器: SBC, AAC, aptX, aptX HD
- 前面板蓝牙配对按钮（瞬时按钮）
- NFC 碰一碰配对
- 软件可配 RGB 电源/状态 LED 和蓝牙状态 LED
- 可换面板（标配 RAL 9003 白 + 附赠 RAL 9011 黑）
- Q-SYS Designer 和 Reflect 中完整设备管理、配对控制和监控

---

## Inventory 组件

拖入设计后自动生成 4 个组件：

| 组件 | 说明 |
|------|------|
| Status (QIO-WP-BT) | 设备状态 |
| Bluetooth In (QIO-WP-BT) | 蓝牙音频输入 |
| Bluetooth Out (QIO-WP-BT) | 蓝牙音频输出 |
| Control (QIO-WP-BT) | 配对/连接控制 |

---

## 前面板

1. **Product Status LED** — 设备总状态（电源、ID 模式闪烁、故障），可自定义状态指示
2. **Bluetooth Pairing Button** — 瞬时按钮
   - **短按**: 进入配对模式，LED 蓝闪
   - **长按 5 秒**: 断开已连接设备，LED 灭
   - **蓝常亮**: 蓝牙已连接
   - **灭**: 蓝牙空闲/断开/LED 被禁用

## 顶部面板

- 通风孔（侧面也有）
- **Device Reset** — 回形针恢复默认网络设置和出厂设置
- **ID 按钮** — 回形针触发 ID 模式（需从墙上拆下才能按），也可通过 Q-SYS Designer 软件触发

---

## 典型应用

- 会议室 BYOD：员工手机蓝牙直连房间音响
- 电话桥接：HFP 双向通话接入会议系统
- Auracast 辅听：向助听器/Auracast 耳机广播音频
- UCI 触摸屏控制配对和音量
