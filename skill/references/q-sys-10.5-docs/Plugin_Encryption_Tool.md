# Plugin Encryption Tool (V3)

> 来源: https://help.qsys.com/DeveloperHelp/Content/Development_Tools/Plugin_Encryption_Tool.htm
> 抓取时间: 2026-10-22
> 用途: qplug 加密保护源码

---

## 概述

插件加密工具将 `.qplug` 转换为加密的 `.qplugx` 文件，保护开发者源码。加密后的代码不可读、不可修改，确保使用的代码就是加密时的代码。

**下载**: GitHub (Q-SYS 官方 Plugin Encryption Tool)

---

## 语法

```bash
cd <plugin_tool_folder>
./plugin_tool.exe encrypt "<input.qplug>" "<output.qplugx>"
```

### 示例

```bash
./plugin_tool.exe encrypt "TestPlugin.qplug" "TestPlugin.qplugx"
```

---

## 加密版本兼容（10.5 更新）

| 加密版本 | 支持的 QDS 版本 | 说明 |
|----------|----------------|------|
| V1/V2 | QDS 9.x - 10.4 | 旧版加密 |
| **V3** | **QDS 10.5+** | 10.5 新增，增强安全保护 |

**重要**:
- 含 V3 加密插件的设计**需要 QDS 10.5+ 才能加载**
- V3 提供更强的 IP 保护和最新加密标准
- 检查插件加密版本: Q-SYS Plugin Encryption Formats & Compatibility Matrix (KB 文章)
- 加密后的 .qplugx 不能修改，修改需重新加密

---

## 使用流程

1. 下载 Plugin Encryption Tool (GitHub)
2. 命令行运行 `plugin_tool.exe encrypt input.qplug output.qplugx`
3. 将 .qplugx 分发给客户/部署
4. 客户 QDS 10.5+ 可直接拖入使用，源码不可见

> **注意**: 加密工具版本需与目标 QDS 版本匹配。V3 加密需使用 10.5 版工具。
