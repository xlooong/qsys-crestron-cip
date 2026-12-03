# 本机 QPlug 样本索引

> 用途：写插件前找同类实现、对照真实结构与属性写法；**只索引不复制**，文件仍在原位
> 扫描日期：2026-12-03　共 125 个文件（28 官方签名 + 59 厂商库 + 38 本机在用，含重复）

## 怎么用

1. 先按设备/厂商在本表定位文件；
2. 直接打开原路径（`.qplug` 是 Lua 文本，可全文搜索）；
3. 对照重点：`PluginInfo` 写法、`GetControls` 的控件表、`GetControlLayout` 的坐标、`GetProperties` 的默认值、`EventHandler` 的引脚名。

> `.qplugx2` / `.qplugx` 不是 zip，而是**带加密载荷的 JSON 容器**，无法直接读源码；只能作为「存在哪些厂商插件」的目录信息（结构见文末）。

## QDS 10.5 自带(签名)（28 个，可读源码 28 个）

| 文件 | 设备/标识 | 版本 | 大小 | 行数 | Id(前8) |
|---|---|---|---|---|---|
| `AtteroTech_AxiomBT1.qplug` | AtteroTech AxiomBT1 | 1.2 | 130.5 KB | 1969 | `f7f1aef2` |
| `AtteroTech_AxiomUSB1.qplug` | AtteroTech AxiomUSB1 | 1.2 | 110.2 KB | 1658 | `0386c51a` |
| `AtteroTech_AxonA4Flex.qplug` | AtteroTech AxonA4Flex | 2.3 | 150.6 KB | 2157 | `6437523f` |
| `AtteroTech_AxonA4Mio.qplug` | AtteroTech AxonA4Mio | 2.3 | 107.2 KB | 1455 | `b36d36f4` |
| `AtteroTech_AxonA8Mio.qplug` | AtteroTech AxonA8Mio | 2.3 | 108.1 KB | 1472 | `9fb0cf63` |
| `AtteroTech_AxonC1.qplug` | AtteroTech AxonC1 | 2.3 | 151.2 KB | 2478 | `440f1e43` |
| `AtteroTech_AxonD2i.qplug` | AtteroTech AxonD2i | 1.2 | 108.9 KB | 1450 | `b2c761c9` |
| `AtteroTech_AxonDBU.qplug` | AtteroTech AxonDBU | 1.3 | 190.5 KB | 2748 | `199d0c56` |
| `AtteroTech_DTH1620.qplug` | AtteroTech DTH1620 | 1.2 | 97.1 KB | 1284 | `92ab3fc3` |
| `AtteroTech_SynapseD16Mio.qplug` | AtteroTech SynapseD16Mio | 2.3 | 110.0 KB | 1531 | `3234587c` |
| `AtteroTech_SynapseD32i.qplug` | AtteroTech SynapseD32i | 2.3 | 99.2 KB | 1314 | `dba9ed9a` |
| `AtteroTech_SynapseD32Mi.qplug` | AtteroTech SynapseD32Mi | 2.3 | 105.6 KB | 1421 | `fffdd179` |
| `AtteroTech_SynapseD32o.qplug` | AtteroTech SynapseD32o | 2.3 | 103.3 KB | 1379 | `d88f7fbc` |
| `AtteroTech_unA6IO-BT.qplug` | AtteroTech unA6IO-BT | 2.2 | 131.9 KB | 2000 | `5adbd0c7` |
| `AtteroTech_unA6IO.qplug` | AtteroTech unA6IO | 2.2 | 125.4 KB | 1905 | `18570aed` |
| `AtteroTech_unAIO2x2+.qplug` | AtteroTech unAIO2x2+ | 2.2 | 123.4 KB | 1858 | `025e00f6` |
| `AtteroTech_unAX2IO+.qplug` | AtteroTech unAX2IO+ | 2.2 | 125.1 KB | 1908 | `ae1f3fbc` |
| `AtteroTech_unAX4I.qplug` | AtteroTech unAX4I | 2.2 | 123.2 KB | 1852 | `c1708c52` |
| `AtteroTech_unBT2A.qplug` | AtteroTech unBT2A | 2.2 | 110.7 KB | 1652 | `38a8e489` |
| `AtteroTech_unD3IO.qplug` | AtteroTech unD3IO | 2.2 | 84.6 KB | 1076 | `46683e88` |
| `AtteroTech_unD4I-L.qplug` | AtteroTech unD4I-L | 2.2 | 92.3 KB | 1248 | `0cb92de4` |
| `AtteroTech_unD6IO-BT.qplug` | AtteroTech unD6IO-BT | 2.3 | 127.9 KB | 1830 | `c5aa3b2c` |
| `AtteroTech_unD6IO.qplug` | AtteroTech unD6IO | 2.2 | 100.5 KB | 1387 | `d154d573` |
| `AtteroTech_unDIO2x2+.qplug` | AtteroTech unDIO2x2+ | 2.2 | 98.5 KB | 1339 | `62eb4c81` |
| `AtteroTech_unDX2IO+.qplug` | AtteroTech unDX2IO+ | 2.2 | 100.3 KB | 1392 | `8929a961` |
| `AtteroTech_unDX4I.qplug` | AtteroTech unDX4I | 2.2 | 97.9 KB | 1326 | `5f84960f` |
| `AtteroTech_unHX2D.qplug` | AtteroTech unHX2D | 2.3 | 106.5 KB | 1456 | `dd53a0f4` |
| `AtteroTech_ZIP4.qplug` | AtteroTech ZIP4 | 2.4 | 159.2 KB | 2677 | `e2897232` |

## 厂商插件库（59 个，可读源码 59 个）

| 文件 | 设备/标识 | 版本 | 大小 | 行数 | Id(前8) |
|---|---|---|---|---|---|
| `absen-icon-display-plugin.qplugx2` | absen-icon-display-plugin | — | 77.4 KB | 1 | `—` |
| `Acroname%20USBHub3c.qplugx2` | Acroname USBHub3c | — | 91.2 KB | 1 | `—` |
| `AT-OME-PS62.qplug` | AT-OME-PS62 | 1.0 | 55.3 KB | 1598 | `at-ome-p` |
| `automaticcamerapresetrecall.qplug` | automaticcamerapresetrecall | 112.0.0.6 | 1188.1 KB | 5726 | `6ddbd63b` |
| `averptzcameras_1.1.1006.0.qplugx` | averptzcameras 1.1.1006.0 | — | 126.9 KB | 1 | `—` |
| `avproedge_ac-axion-4.qplugx` | avproedge ac-axion-4 | — | 200.0 KB | 1 | `—` |
| `avproedge_ac-axion-8.qplugx` | avproedge ac-axion-8 | — | 200.5 KB | 1 | `—` |
| `avproedge_ac-axion-x.qplugx` | avproedge ac-axion-x | — | 200.0 KB | 1 | `—` |
| `avproedge_ac-cx42-auhd.qplugx` | avproedge ac-cx42-auhd | — | 168.5 KB | 1 | `—` |
| `avproedge_ac-cx62-auhd.qplugx` | avproedge ac-cx62-auhd | — | 168.5 KB | 1 | `—` |
| `avproedge_ac-cx84-auhd.qplugx` | avproedge ac-cx84-auhd | — | 168.5 KB | 1 | `—` |
| `avproedge_ac-mx-1616.qplugx` | avproedge ac-mx-1616 | — | 199.8 KB | 1 | `—` |
| `avproedge_ac-mx-42.qplugx` | avproedge ac-mx-42 | — | 199.9 KB | 1 | `—` |
| `avproedge_ac-mx-42x.qplugx` | avproedge ac-mx-42x | — | 199.9 KB | 1 | `—` |
| `avproedge_ac-mx-44.qplugx` | avproedge ac-mx-44 | — | 199.8 KB | 1 | `—` |
| `avproedge_ac-mx-44hdbt.qplugx` | avproedge ac-mx-44hdbt | — | 200.0 KB | 1 | `—` |
| `avproedge_ac-mx-82.qplugx` | avproedge ac-mx-82 | — | 199.9 KB | 1 | `—` |
| `avproedge_ac-mx-88.qplugx` | avproedge ac-mx-88 | — | 199.8 KB | 1 | `—` |
| `avproedge_ac-mx-88hdbt.qplugx` | avproedge ac-mx-88hdbt | — | 200.0 KB | 1 | `—` |
| `avproedge_ac-mxio-auhd-gen2.qplugx` | avproedge ac-mxio-auhd-gen2 | — | 229.3 KB | 1 | `—` |
| `avproedge_ac-mxio-auhd-hdbt.qplugx` | avproedge ac-mxio-auhd-hdbt | — | 159.0 KB | 1 | `—` |
| `avproedge_mv41.qplugx2` | avproedge mv41 | — | 406.0 KB | 1 | `—` |
| `brightsign.qplugx` | brightsign | — | 140.5 KB | 1 | `—` |
| `cci_utilities_autoshutdown_v1.1.qplug` | cci utilities autoshutdown v1.1 | 1.1 | 98.7 KB | 1201 | `d73a9cdf` |
| `cci_utilities_customkeyboard_v1.0.qplug` | cci utilities customkeyboard v1.0 | 1.0 | 104.0 KB | 1043 | `c5ccaf58` |
| `cci_utilities_custompasscode_v1.2.qplug` | cci utilities custompasscode v1.2 | 1.2 | 94.1 KB | 940 | `0acc5e26` |
| `cci_utilities_pressholdprivacy_v1.0.qplug` | cci utilities pressholdprivacy v1.0 | 1.0 | 90.4 KB | 843 | `c028a4bc` |
| `cci_utilities_serialgather_v1.0.qplug` | cci utilities serialgather v1.0 | 1.0 | 80.4 KB | 455 | `2380a42c` |
| `commandsendandreceiveutility.qplug` | commandsendandreceiveutility | 1.3 | 95.4 KB | 2790 | `0ba3f34a` |
| `epsonprojector.qplugx2` | epsonprojector | — | 125.4 KB | 1 | `—` |
| `fifoqueue.qplug` | fifoqueue | 0.1 | 8.6 KB | 220 | `f7319594` |
| `Genelec_SmartIP_Speakers.qplugx2` | Genelec SmartIP Speakers | — | 128.7 KB | 1 | `—` |
| `genericdisplay.qplugx2` | genericdisplay | — | 180.2 KB | 1 | `—` |
| `MaxhubIFPAndCommercialDisplays.qplugx2` | MaxhubIFPAndCommercialDisplays | — | 152.7 KB | 1 | `—` |
| `MicrosoftTeamsWebhookIntegration.qplug` | MicrosoftTeamsWebhookIntegration | 0.0 | 5.5 KB | 240 | `a983ac6c` |
| `netgearavline.qplugx2` | netgearavline | — | 123.0 KB | 1 | `—` |
| `Nexus.qplugx2` | Nexus | — | 1224.3 KB | 1 | `—` |
| `onscreenkeyboard.qplug` | onscreenkeyboard | 1.0 | 10.8 KB | 326 | `3f5e3fb2` |
| `pjlink.qplug` | pjlink | 3.4 | 73.4 KB | 2407 | `80a40a84` |
| `PJLink.qplug` | PJLink | 3.5.0.0 | 74.8 KB | 2455 | `80a40a84` |
| `Q-SYS_KNX-Companion.1.0.0.0.qplugx2` | Q-SYS KNX-Companion.1.0.0.0 | — | 149.3 KB | 1 | `—` |
| `Q-SYS_KNX-IP.1.0.0.4.qplugx2` | Q-SYS KNX-IP.1.0.0.4 | — | 216.4 KB | 1 | `—` |
| `qrcodetool.qplug` | qrcodetool | 1.4 | 10.2 KB | 266 | `5db9d5f2` |
| `samsungcommercialdisplay.qplug` | samsungcommercialdisplay | 1.4 | 54.8 KB | 1537 | `bd0a5e74` |
| `SamsungCommercialDisplay.qplug` | SamsungCommercialDisplay | 1.5 | 55.3 KB | 1557 | `bd0a5e74` |
| `seervision.qplugx2` | seervision | — | 984.7 KB | 1 | `—` |
| `sennheiser tcc2 tcp v1_4_0.qplug` | sennheiser tcc2 tcp v1 4 0 | 1.4.0 | 137.0 KB | 3827 | `SENNHEIS` |
| `sennheiser%20speechline%20digital%20wireless.qplugx2` | sennheiser speechline digital wireless | — | 170.3 KB | 1 | `—` |
| `Sennheiser%20TCC2%20TCP.qplugx2` | Sennheiser TCC2 TCP | — | 179.3 KB | 1 | `—` |
| `Shure-MXA310-v1.0.3.qplugx` | Shure-MXA310-v1.0.3 | — | 353.3 KB | 2 | `—` |
| `shureaxient.qplug` | shureaxient | 2.0 | 32.7 KB | 381 | `d9834701` |
| `ShureDigitalWirelessSystems.qplugx2` | ShureDigitalWirelessSystems | — | 280.0 KB | 1 | `—` |
| `shuremxaseries.qplugx2` | shuremxaseries | — | 1229.6 KB | 1 | `—` |
| `ShureMXASeries.qplugx2` | ShureMXASeries | — | 1229.6 KB | 1 | `—` |
| `SpeechPlugin.qplugx2` | SpeechPlugin | — | 147.9 KB | 1 | `—` |
| `TASCAM_MediaPlayers_Recorders.qplugx2` | TASCAM MediaPlayers Recorders | — | 415.2 KB | 1 | `—` |
| `televic-confero.qplugx2` | televic-confero | — | 125.1 KB | 1 | `—` |
| `visca.qplug` | visca | 1.1 | 59.2 KB | 2127 | `caf1fd83` |
| `visca.qplug` | visca | 1.1 | 59.1 KB | 2121 | `caf1fd83` |

## 本机在用（38 个，可读源码 38 个）

| 文件 | 设备/标识 | 版本 | 大小 | 行数 | Id(前8) |
|---|---|---|---|---|---|
| `Activu-AIS-Connect.qplug` | Activu-AIS-Connect | 0.9 | 33.8 KB | 758 | `Activu C` |
| `AIspeechControl.qplug` | AIspeechControl | 1.1.1 | 52.3 KB | 1747 | `dfa913b1` |
| `AIspeechControl_v1.0.1_backup.qplug` | AIspeechControl v1.0.1 backup | 1.0.1 | 30.5 KB | 1044 | `dfa913b1` |
| `allen-heath-qu-mixer-plugin.qplug` | allen-heath-qu-mixer-plugin | 1.0.1 | 40.3 KB | 788 | `5b589c6d` |
| `AtlonaUsbSwitch.qplug` | AtlonaUsbSwitch | 1.3.1 | 24.3 KB | 928 | `c4f5a6b7` |
| `Avonic-Visca.qplug` | Avonic-Visca | 0.0.0.0-master | 15.7 KB | 594 | `qsysc.av` |
| `CIPConnectFromCrestronAnalog.qplug` | CIPConnectFromCrestronAnalog | 1.0.0 | 16.0 KB | 649 | `a043d86b` |
| `CIPSignalTester.qplug` | CIPSignalTester | 1.0.0 | 14.0 KB | 544 | `a1b2c3d4` |
| `crestronCIP.qplug` | crestronCIP | 1.1.22 | 63.8 KB | 1888 | `b7e8a2c1` |
| `CrestronViscaCameraTrackFb.qplug` | CrestronViscaCameraTrackFb | 1.0.0 | 22.8 KB | 828 | `c1d2e3f4` |
| `CrossfadeRouter.qplug` | CrossfadeRouter | 1.2 | 20.0 KB | 865 | `333c8f3d` |
| `CurtainControl.qplug` | CurtainControl | 1.0.9 | 12.3 KB | 521 | `abe969db` |
| `ExamplePlugin.qplug` | ExamplePlugin | 1.0.0.15 | 27.7 KB | 657 | `24fb5acc` |
| `HTTPClient.qplug` | HTTPClient | 0.0 | 8.5 KB | 319 | `<guid>` |
| `InogeniToggle.qplug` | InogeniToggle | 1.0 | 65.3 KB | 374 | `366c55dd` |
| `LEA-Amplifier-Plugin.qplug` | LEA-Amplifier-Plugin | 1.4.2.0 | 75.3 KB | 2487 | `ec24adbd` |
| `ModbusFrameBuilder.qplug` | ModbusFrameBuilder | 1.4.0 | 20.1 KB | 766 | `b2c3d4e5` |
| `MultipleOneShot.qplug` | MultipleOneShot | 1.0 | 8.2 KB | 199 | `54832185` |
| `press-and-hold-v1.0.qplug` | press-and-hold-v1.0 | 1.0 | 4.2 KB | 206 | `dc66736d` |
| `PressAndHold.qplug` | PressAndHold | 1.0 | 4.6 KB | 208 | `pressand` |
| `protocol-peeper.qplug` | protocol-peeper | 1.0 | 205.0 KB | 1034 | `410cc364` |
| `PTZOptics-Q-SYS-1-0-5-0.qplug` | PTZOptics-Q-SYS-1-0-5-0 | 1.0.5.0-main | 41.4 KB | 1433 | `71ab77bf` |
| `RoomAutoSwitch.qplug` | RoomAutoSwitch | 1.0.0 | 24.5 KB | 801 | `d4e5f6a7` |
| `RoomCombineSync.qplug` | RoomCombineSync | 1.1.0 | 27.8 KB | 1026 | `a3d91576` |
| `roomManual.qplug` | roomManual | 1.1.0 | 12.6 KB | 515 | `f2a3b4c5` |
| `RoomUserModeSelector.qplug` | RoomUserModeSelector | 1.0.0 | 16.0 KB | 591 | `c3d4e5f6` |
| `RoomVolInit.qplug` | RoomVolInit | 1.0.0 | 7.8 KB | 333 | `b7e2c4a8` |
| `Sennheiser EWDX  v2_0_0.qplug` | Sennheiser EWDX  v2 0 0 | 2.0.0 | 158.8 KB | 3658 | `SENNHEIS` |
| `ShutdownTimer.qplug` | ShutdownTimer | 1.0 | 12.3 KB | 531 | `8208165b` |
| `System On-Off Timer.qplug` | System On-Off Timer | 1.2.0 | 22.1 KB | 822 | `c4f5d6e7` |
| `SystemCountdown.qplug` | SystemCountdown | 1.0.0 | 10.8 KB | 459 | `d5e6f7a8` |
| `TCPSocket.qplug` | TCPSocket | 0.0 | 13.1 KB | 454 | `<guid>` |
| `TriggerToMomentary.qplug` | TriggerToMomentary | 1.0.0 | 13.4 KB | 502 | `dd562b2e` |
| `UDPSocket.qplug` | UDPSocket | 0.0 | 5.9 KB | 200 | `<guid>` |
| `UI Material Library.qplug` | UI Material Library | 1.0.0 | 12.8 KB | 538 | `e1f2a3b4` |
| `VISCA_IP.qplug` | VISCA IP | 1.3 | 45.5 KB | 1236 | `cd6215b3` |
| `ViscaCamera.qplug` | ViscaCamera | 2.3.0.0 | 44.3 KB | 1181 | `7c307beb` |
| `WallOpenDebounce.qplug` | WallOpenDebounce | 1.5.0 | 11.9 KB | 492 | `6a8d9634` |

## 结构速查：官方签名插件长什么样

以 `AtteroTech_AxiomBT1.qplug`（130 KB / 1969 行）为例，可直接当模板参照：

```lua
--[[ BEGIN DIGITAL SIGNATURE ... END DIGITAL SIGNATURE ]]
-- Attero Tech Axiom BT1 plugin for Q-Sys 8.4+
DEVICE_NAME = "Axiom BT1"

Color = { Orange = {242,89,0}, White = {255,255,255}, ... }   -- 统一调色板
PluginInfo = {
  Name = "Enterprise Manager~Attero Tech~",
  Id = "f7f1aef2-...", Version = "1.2", Author = "QSC"
}
```

**可复用的做法**：
- 顶部先定义 `DEVICE_NAME` 与 `Color` 调色板，后续布局只引用变量，改色一处生效；
- `PluginInfo.Name` 用 `分类~厂商~` 形式，Designer 的插件树按它分层；
- 签名块必须保留在文件最前，否则 QDS 会判定插件被篡改（自带插件全部带签名）。

## 附：`.qplugx2` 容器结构（实测）

10.5 插件库里的 `.qplugx2` 是明文 JSON 外壳 + AES 加密载荷：

```json
{
  "mode": "CoreAndEmulate",
  "version": 2,
  "language": "Lua",
  "designtime": { "key": "…base64…", "iv": "…base64…", "data": "…base64…" },
  "runtime":    { "key": "…base64…", "iv": "…base64…", "data": "…base64…" },
  "signature":  "…base64…"
}
```

要点：
- `designtime` 是 Designer 里可编辑的版本，`runtime` 是部署到 Core 的版本，两套独立密钥。
- `mode` 取值含 `CoreAndEmulate`（Core 与模拟器都可用）。
- 容器本身不含明文 Lua，`GetControls` / `GetControlLayout` 都无法静态提取 —— 需要源码只能找厂商要 `.qplug` 或源工程。
- 这与 `references/q-sys-10.5-docs/Plugin_Encryption_Tool.md` 的 V3 加密是两个层面：`.qplugx2` 是打包产物，V3 指加密算法版本。

## 已知边界

- 本表只覆盖本机三个目录；QSC 官方插件库（qsc-managed-plugins）更新后需重扫。
- `.qplugx2` 无法静态解析，版本号只能从文件名猜。
- 厂商库里有同名不同版本的包（如 `AIspeechControl` 与 `_backup`），以 Designer 实际加载的为准。