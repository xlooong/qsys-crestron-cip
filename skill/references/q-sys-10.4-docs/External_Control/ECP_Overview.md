# External Control Protocol (ECP) Overview

> 来源: https://help.qsys.com/q-sys_10.5/#External_Control_APIs/ECP/ECP_Overview.htm
> 2026-11-02 更新为完整版（10.5，与 10.4 一致）。

Q-SYS External Control Protocol (ECP) 是最原始的 Named Control 外部控制协议，v1.0 起存在，
已被 QRC 取代但仍全版本支持。基于 ECP 开发的第三方控制代码**无需重写**即可继续用。

> 操作对象是 **Named Control**（须在 Designer 里预置命名）。命令列表见同目录 `ECP_Commands.md`。

## Requirements（要求）
- 需具备 TCP/IP socket 编程或 .NET framework 库知识。健壮地建立连接、处理错误非易事。

## Connections（连接，端口 1702）
- TCP/IP 连到 **1702** 端口。也可用 Q-SYS Communications Library。
- **keep-alive：每 60 秒必须至少通信一次**，否则 Core 关闭 socket。
  - 高频 `cgp`（Change Group Poll）天然充当 keep-alive。
  - 否则定期 `sg`（Status Get），或 `csv` 到未用 control（无返回）。
- **连接 Core**：Core 须有设计已加载且处于 Run 模式。
- **连接 Emulate**：设计须在 Designer 中打开并处于 Emulate 模式。
  - TCP 用 `localhost`（本机）/ 本机名 / IP，端口 1702。

## Change Groups（变更组）
1. `cgc`（CreateChangeGroup）创建。
2. `cga`（AddControlToChangeGroup）添加控件/指示器。
3. `cgp`（PollChangeGroup）轮询。
4. 响应：变更控件返回 cv/cvv（ControlResponse/ControlVectorResponse），末尾 `cgpa`（ChangeGroupAck）。
   - **首次 Poll 返回组内全部控件状态**（re-sync）。
   - metadata 变化返回 cmv/cmvv。
- 另见 `Change_Groups.md`。

## Procedure（对接流程）
1. Q-SYS Designer 里选中要暴露的控件，**逐个命名**（每个唯一名）。
2. 在 Core 上 Run，或 Emulate 设计。
3. 测试外部控制：第三方系统经 TCP/Communications Library 访问。
   - 可选：用 **Telnet 到 1702** 测试（ECP 是 ASCII 行协议，可直接输命令），命令见 ECP_Commands.md。
4. 第三方系统即可控制 Q-SYS。

## Controlling Redundant Cores（冗余 Core）
- 对主备两 Core 都保持 TCP 连接。
- 定期 `sg` 轮询状态。
- 所有命令发给 **active** Core。
- 校验两 Core 的 DESIGN_ID + IS_PRIMARY 确为同一冗余对。
- 命令可能因切换丢失，重要命令靠 Poll 校验。

## 与 QRC 关系
- ECP（1702，ASCII Named Control）是 QRC（1710，JSON-RPC，含 Component 级）的前身/子集。
- ECP 只覆盖 Named Control；QRC 额外支持 Component（组件内控件）/Mixer/LoopPlayer/PA Router。
