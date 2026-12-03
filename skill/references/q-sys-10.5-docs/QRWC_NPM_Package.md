# QRWC NPM Package (@q-sys/qrwc)

> 来源: https://github.com/qsys-sd/qrwc (README)
> 抓取时间: 2026-10-22
> 仓库: qsys-sd/qrwc (TypeScript, 18 stars)
> 要求: QDS 10.0.0+

---

## 概述

QRWC 是 Q-SYS 官方 NPM 库，用于 Web/Node 应用通过 WebSocket 与 Q-SYS Core 的设计控件交互。

**包名**: `@q-sys/qrwc`
**连接地址**: `wss://{core-ip}/qrc-public-api/v0`

---

## 安装

```bash
npm install @q-sys/qrwc
```

---

## 快速开始（含 Token 认证）

```typescript
import { Qrwc } from '@q-sys/qrwc'

const qrwc = await Qrwc.createQrwc({
  host: '192.168.1.100',           // Core IP/hostname
  apiKey: '{your-qrc-access-key}', // Access Control 开启时必填（即 Access Token）
  pollingInterval: 350            // 可选，默认 350ms
})

if (!qrwc) throw new Error('QRWC failed to connect')

// 监听控件更新
const gain = qrwc.components.Gain_0.controls.gain
gain.on('update', ({ Value, String, Bool }) => {
  console.log(`Gain: ${Value}`)
})

// 写控件
await gain.update(10)

// 关闭
qrwc.close()
```

> **关键**: `apiKey` 就是 Core Manager > Access Management > Access Tokens 里创建的 token。Core 开启 Access Control 后必须传，否则省略。

---

## 连接模式

### Managed 模式（推荐）
传 `host`，QRWC 自动管理连接、断线重连（指数退避）。

```typescript
const qrwc = await Qrwc.createQrwc({
  host: '192.168.1.100',
  apiKey: 'token...',
  reconnect: {
    maxAttempts: 5,     // 默认 5
    delay: 5000,        // 首次退避 ms，默认 5000
    maxDelay: 5000,     // 退避上限 ms
    backoffFactor: 1    // 每次退避倍数
  }
})
```

### Unmanaged 模式
自己创建 WebSocket，QRWC 不自动重连。

```typescript
const socket = new WebSocket('wss://192.168.1.100/qrc-public-api/v0')
const qrwc = await Qrwc.createQrwc({ socket })
```

`host` 和 `socket` 二选一。

---

## 自签名证书

Core 默认自签名证书，`wss://` 会失败。Node 环境传 dispatcher：

```typescript
import { Agent } from 'undici'
const qrwc = await Qrwc.createQrwc({
  host: '192.168.1.100',
  dispatcher: new Agent({ connect: { rejectUnauthorized: false } })
})
```

浏览器环境需 Core 用 CA 签发的证书。

---

## 控件操作

### 读取
```typescript
const state = qrwc.components.Gain_0.controls.gain.state
// state.Value, state.String, state.Position, state.Bool, state.Type, state.Direction
```

### 写入
```typescript
await control.update(20)                    // number → Value
await control.update('Hello')                // string → String
await control.update(true)                   // bool → Bool (1/0)
await control.update({ Value: 20 })          // 显式
await control.update({ String: 'text' })     // 显式
await control.update({ Position: 0.5 })       // 位置
```

### 事件监听（三层）
```typescript
// 1. 全局：所有控件更新
qrwc.on('update', (component, control, state) => { ... })

// 2. 组件级：某组件所有控件
qrwc.components.Gain_0.on('update', (control, state) => { ... })

// 3. 控件级（推荐）：单个控件
control.on('update', (state) => { ... })
```

### 连接事件
```typescript
qrwc.on('disconnected', (reason) => { ... })
qrwc.on('reconnected', () => { ... })
qrwc.on('engineStatus', (status) => { ... })
```

---

## EngineStatus

连接后自动推送 Core 状态：

```typescript
qrwc.engineStatus
// {
//   Platform: 'Core 8 Flex',
//   State: 'Active',          // Idle | Active | Standby
//   DesignName: 'QRWC_Basic_File',
//   DesignCode: 'JFtMjsiUg05G',
//   IsRedundant: false,
//   IsEmulator: false
// }
```

---

## 完整选项

```typescript
{
  // 连接（二选一）
  host: string,              // managed: wss://{host}/qrc-public-api/v0
  socket: WebSocket,        // unmanaged: 自建 socket

  // 通用
  apiKey?: string,           // Access Control 开启时必填
  pollingInterval?: number,  // 默认 350ms，最小 34ms
  componentFilter?: (c) => boolean,  // 只连接部分组件
  timeout?: number,          // 默认 5000ms
  logger?: { error, warn, info, debug, trace },  // 兼容 pino/console

  // managed 专属
  dispatcher?: Agent,        // undici Agent（Node 自签名证书）
  reconnect?: { maxAttempts, delay, maxDelay, backoffFactor }
}
```

---

## 注意事项

- **只有标记为 Scriptable 的组件才能通过 QRWC 访问**
- 复杂控件名用方括号访问：`qrwc.components['Text_Box'].controls['text.1']`
- 仓库含 React 和 Node 示例（`examples/` 目录）
- 维护方: qsys-sd (Q-SYS 官方)
