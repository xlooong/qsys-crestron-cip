# Q-SYS QRC 协议完整参考

> 来源：Home Assistant qsys-qrc 集成（nkvoll/home-assistant-qsys-qrc）+ 官方文档实测

## 基本信息

| 项目 | 值 |
|---|---|
| 端口 | 1710 (TCP) |
| 协议 | JSON-RPC 2.0 |
| 分隔符 | `\0` (null terminator) |
| 编码 | UTF-8 |
| 认证 | 可选（Logon 方法，username/password） |

## 连接流程

1. TCP 连接到 `core_ip:1710`
2. （可选）发送 `Logon` 命令认证
3. 发送 `StatusGet` 获取 Core 状态
4. 创建 Change Group，添加要监控的控件
5. 启动 Poll 循环（每 N 毫秒发一次 Poll 请求）
6. 发 `NoOp` 心跳保持连接（30 秒一次）

## 核心 API

### 连接管理

| 方法 | 参数 | 说明 |
|---|---|---|
| `NoOp` | 无 | 心跳，保持连接不被断开 |
| `Logon` | `{User: "name", Password: "pass"}` | 登录认证 |
| `StatusGet` | 无 | 获取 Core 状态（设计名、版本、冗余状态等） |

### 组件操作（Component）

| 方法 | 参数 | 说明 |
|---|---|---|
| `Component.GetComponents` | 无 | 获取所有命名组件列表 |
| `Component.GetControls` | `{Name: "ComponentName"}` | 获取组件所有控件的完整信息 |
| `Component.Get` | `{Name: "...", Controls: [{Name: "..."}]}` | 获取指定控件的值 |
| `Component.Set` | `{Name: "...", Controls: [{Name: "...", Value: ...}]}` | 设置控件值 |

### Change Group 操作

| 方法 | 参数 | 说明 |
|---|---|---|
| `ChangeGroup.AddComponentControl` | `{Id: "...", Component: {Name: "...", Controls: [{Name: "..."}]}}` | 添加组件控件到 Change Group |
| `ChangeGroup.AddControl` | `{Id: "...", Controls: ["name1", "name2"]}` | 添加 Named Control 到 Change Group |
| `ChangeGroup.Poll` | `{Id: "..."}` | 轮询 Change Group，返回自上次 Poll 以来的变化 |
| `ChangeGroup.Remove` | `{Id: "...", Controls: [...]}` | 从 Change Group 移除控件 |
| `ChangeGroup.Destroy` | `{Id: "..."}` | 销毁 Change Group |
| `ChangeGroup.Invalidate` | `{Id: "..."}` | 使 Change Group 失效，下次 Poll 返回所有控件状态 |
| `ChangeGroup.Clear` | `{Id: "..."}` | 清空 Change Group |

## 响应格式

### 请求响应（有 id）

```json
{
  "jsonrpc": "2.0",
  "result": true,
  "id": 123
}
```

### Poll 响应（result 格式，带 id）

```json
{
  "jsonrpc": "2.0",
  "result": {
    "Id": "my_group",
    "Changes": [
      {
        "Component": "Gain",
        "Name": "bypass",
        "Value": 1.0,
        "String": "bypassed",
        "Position": 1.0
      }
    ]
  },
  "id": 456
}
```

**注意**：Poll 响应是 **result 格式**（带 id），不是 notification 格式（没有 method 字段）。

### 错误响应

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": 7,
    "message": "Unknown component name"
  },
  "id": 789
}
```

## 错误码完整列表

| Code | 说明 |
|---|---|
| -32700 | Parse error. Invalid JSON |
| -32600 | Invalid request. Not a valid Request object |
| -32601 | Method not found |
| -32602 | Invalid params |
| -32603 | Server error |
| 2 | Invalid Page Request ID |
| 3 | Bad Page Request |
| 4 | Missing file |
| 5 | Change Groups exhausted |
| 6 | Unknown change group |
| 7 | Unknown component name |
| 8 | Unknown control |
| 9 | Illegal mixer channel index |
| 10 | Logon required |

## 控件类型

| Type | Value 格式 | 说明 |
|---|---|---|
| Boolean | `1.0` / `0.0`（浮点数） | 布尔值，按 float 解析再转 bool |
| Float | 浮点数值 | 模拟量（增益、音量等） |
| Integer | 整数值 | 整数 |
| Text | 字符串 | 文本 |
| Trigger | 触发（无返回值） | 脉冲触发 |

**重要**：布尔控件的 Value 是 **浮点数** `1.0` / `0.0`，不是 JSON 布尔值 `true` / `false`。

## 控件命名规则

### Selector 组件
- 控件名：`selector.0` ~ `selector.N`
- **从 0 开始**（selector.0 是第一个选项）

### Mixer 组件
- 控件名：`input.I.output.J.gain`
- I = 输入通道号（从 1 开始）
- J = 输出通道号（从 1 开始）

### Gain 组件
- 控件名：`bypass` / `invert` / `mute` / `gain`
- **没有 `input.1.` 前缀**（直接是控件名）

## Change Group 限制

- 最大并发 Change Groups：512
- External Control System（外部控制系统）：最多 **4 个**
- 每个 Change Group 内控件数量无限制

## 最佳实践

1. **连接后先 StatusGet**：确认 Core 状态正常
2. **断线自动重连**：指数退避（1s → 1.5x → 最大 60s）
3. **重连后重建 Change Group**：所有已订阅的控件重新添加
4. **Poll 间隔**：500ms ~ 1s，不要太频繁
5. **心跳 NoOp**：30 秒一次，防止连接被断开
6. **先用 Component.GetControls 探测**：不要猜控件名和类型
7. **Toggle 状态从 Poll 反馈同步**：不要靠初始猜测，Poll 回来后更新状态变量

## 开源参考项目

| 项目 | 语言 | 说明 |
|---|---|---|
| nkvoll/home-assistant-qsys-qrc | Python | Home Assistant 集成，最完整的实现 |
| qsys-tools/qsys-qrc-proxy | JavaScript | WebSocket 代理 |
| qsys-tools/qrc-client-js | TypeScript | 官方 JS 客户端 |
| gagehelton/qsys | Python | Python wrapper |
| mexxs/pyqsys | Python | Python 库 |
