# Access Tokens (QRWC Token Authentication)

> 来源: https://help.qsys.com/q-sys_10.5/Content/Core_Manager/Core_Management/Access_Tokens.htm
> 抓取时间: 2026-10-22
> 用途: 外部 Web 应用通过 QRWC 连接 Q-SYS Core 的认证参考

---

## 概述

Access Tokens 为外部 Web 应用通过 **QRWC（Q-SYS Remote WebSocket Control）** 连接 Q-SYS Core 提供安全认证方式。当 Core 开启 Access Control 后，外部应用在每条消息中携带 token，Core Manager 验证后才执行操作。

**前提**: Access Control 必须开启（Core Manager > Access Management > Users）。关闭时此页面隐藏。

---

## Token 属性

| 列 | 说明 |
|----|------|
| Name | 创建时给定的唯一名称 |
| Type | 连接类型（如 QRWC） |
| Token | 仅显示后 4 位字符，完整 token 创建后不再显示 |
| Username | 创建 token 的用户 |
| Date Created | 创建时间 |

---

## 创建 Token

1. Core Manager → Core Management → Access Management → Access Tokens
2. 点击 **+ New Token**
3. 输入唯一名称（重名报错）
4. 点击 **Create**
5. 弹窗显示完整 token → **立即复制并安全保存**（关闭后无法再查看）
6. 关闭弹窗，token 出现在表格中

**限制**: Core 最多 **100 个活跃 token**。第 101 个报错 "Unable to create more than 100 access tokens"。

**建议**: 每个应用/集成用独立 token，名称标明用途（如 `Lobby-Dashboard`），方便单独撤销。

---

## 使用 Token

Web 应用通过 QRWC 连接 Core 时，在初始连接握手时传入 access token：
- 参考 QRWC 文档和 NPM Package
- 通过 `apiKey` 等方式传递 token

---

## 撤销 Token

1. 勾选要撤销的 token（表头勾选可全选）
2. 点击 **Revoke**
3. 确认对话框点 **Revoke**
4. Core Manager 立即断开使用该 token 的活跃 WebSocket 会话

**不可逆**: 撤销后无法恢复，应用需用新 token 重新配置。

---

## 角色权限

| Role | View Tokens | Create Tokens | Revoke Tokens |
|------|:-----------:|:------------:|:------------:|
| Administrator | ✓ | ✓ | ✓ |
| Technician | ✓ | ✗ | ✗ |
| Viewer | ✓ | ✗ | ✗ |
| Custom (Full Access) | ✓ | ✓ | ✓ |
| Custom (View) | ✓ | ✗ | ✗ |

---

## Event Log

- Token 创建: `QRWC token "<token-name>" created.`
- Token 撤销: `QRWC token "<token-name>" revoked.`（批量撤销时每个 token 单独记一条）

---

## 关闭 Access Control 时

- Access Tokens 页面从导航隐藏
- QRWC 外部 Web 应用不再需要 token 认证
- **注意**: 关闭前应先撤销所有活跃 token；重新开启时需为应用生成新 token

---

## Q-SYS Reflect

Access Tokens 可通过 Q-SYS Reflect 远程查看/创建/撤销，界面和权限与本地 Core Manager 完全一致。
