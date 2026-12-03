# Status (NVM-302D)

> 来源：https://help.qsys.com/Content/Schematic_Library/vstreamer_nvm_decoder_status.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

The Status component provides hardware monitoring and device identification for the NVM-302D decoder. It displays the device's operational health, network information, power status, thermal conditions, and network AV stream statistics. Use this component to monitor the NVM-302D at-a-glance, identify the physical device on the network, and diagnose hardware or connectivity issues.

The Status component is a subcomponent of the NVM-302D Decoder. It is automatically included as part of the NVM-302D in the Inventory and can be placed in the schematic to expose its control pins for scripting, UCI integration, or automated monitoring.

#### Status (NVM-302D) vs. Status (NVM-302E)

The NVM-302D Status component is nearly identical to the NVM-302E Status component. Key differences:

- Power — The NVM-302D shows a single PoE LED (PoE=30W, Class 4). The NVM-302E shows two PoE LEDs (PoE=30W, Class 4 and PoE=45W, Class 5) because the encoder draws more power.

- Network AV Sources tab — The NVM-302D shows HDMI Output 1 columns (decoder receiving and outputting streams). The NVM-302E shows Mediacast Output 1 columns (encoder transmitting streams). The NVM-302D also includes additional video statistics: Source Name, BMcast IP Src, Packets Lost, Packet Loss %, Sequence Errs, and HW Drop Count.

- No Encoder section — The NVM-302E Status includes encoder-specific statistics (resolution, bitrate, format, frame rate) that do not appear on the NVM-302D.

#### Properties

The Status component does not have its own properties. When the Status component is selected, the Properties pane displays the parent NVM-302D properties (Name, Location, Is Required, Dynamically Paired, External USB Audio, Routing Groups), Mediacast properties (Input Count), and AV Display properties, but none of these belong to the Status component itself. For NVM-302D device properties, see Decoder (NVM-302D). For AV Display properties, see HDMI AV Display (NVM-302D).

#### Controls

The Status control panel has three tabs: Status, Network AV Sources, and Core Stream Details.

### Status Tab

#### NVM-302D Status

| Control | Type | Description |
|---|---|---|
| Status LED | LED | Overall device status indicator. Color and text reflect current state. |
| Status | Text | Displays the current status: OK, Initializing, Compromised, Missing, Fault, Unknown, or Not Present. |
| ID | Button | Flashes the ID LED on the physical NVM-302D hardware and the Status component in Q-SYS Designer. The indicators flash for 5 minutes unless stopped by pressing the button again. Useful for identifying which physical device corresponds to a component in the design. |
| Processor Temp. | Text (read-only) | Displays the processor temperature. |
| Chassis Temp. | Text (read-only) | Displays the chassis temperature. |
| Fan | Text (read-only) | Displays the fan speed. |

#### Power

| Control | Type | Description |
|---|---|---|
| PoE=30W, Class 4 | LED | Glows green when the NVM-302D is receiving PoE+ Class 4 power (30W). |

#### Network

| Control | Type | Description |
|---|---|---|
| Clock Offset | Text (read-only) | Displays the PTP clock offset from the grandmaster. |
| Grandmaster | Text (read-only) | Displays the PTP grandmaster clock identity. |
| Parent Port | Text (read-only) | Displays the PTP parent port identity. |

#### LAN A

| Control | Type | Description |
|---|---|---|
| Link | LED | Glows green when the network link is active. |
| IP Address | Text (read-only) | Displays the device's IP address. |
| Mode | Text (read-only) | Displays the network mode. |
| Speed | Text (read-only) | Displays the network link speed in Mbps. |
| PTPv2 State | Text (read-only) | Displays the PTPv2 synchronization state. |

#### USB Reset

| Control | Type | Description |
|---|---|---|
| USB Reset | Button | Resets USB Bridging/HID. Note: This resets all USB bridging and HID connections. |

### Network AV Sources Tab

#### Audio

| Control | Type | Description |
|---|---|---|
| HDMI Output 1 Details | Text (read-only) | Displays audio stream details forHDMI Output 1. |
| Reset Details | Button | Resets the audio stream details. |

#### Video

| Control | Type | Description |
|---|---|---|
| Reset Statistics | Button | Resets all video statistics counters to zero. |
| Source Name | Text (read-only) | Name of the source stream being decoded for HDMI Output 1. |
| Bitrate | Text (read-only) | Current video bitrate being received. |
| Peak Bitrate | Text (read-only) | Peak video bitrate since last reset. |
| BMcast IP Src | Text (read-only) | IP address of the Mediacast source (encoder). |
| Packets Lost | Text (read-only) | Number of lost packets. |
| Packet Loss % | Text (read-only) | Packet loss as a percentage. |
| Packet Count | Text (read-only) | Total received packet count. |
| Sequence Errs | Text (read-only) | Number of sequence errors detected. |
| HW Drop Count | Text (read-only) | Number of packets dropped by hardware. |
| Network Test | Button | Initiates a network test for the video stream. |

### Core Stream Details Tab

#### Audio Streams

| Control | Type | Description |
|---|---|---|
| Input Details (Audio to Core) | Text (read-only) | Displays details for the audio stream from the NVM-302D to the Q-SYS Core. |
| Output Details (Audio from Core) | Text (read-only) | Displays details for the audio stream from the Q-SYS Core to the NVM-302D. |
| Reset Details | Button | Resets the audio stream details. |

#### Control Pins

#### Core Networked Audio

| Pin Name | Control Type | Value | String | Position | Direction | Description |
|---|---|---|---|---|---|---|
| Input Stream Details | Text | — | text | — | Output | Audio stream details (NVM-302D to Core). |
| Output Stream Details | Text | — | text | — | Output | Audio stream details (Core to NVM-302D). |
| Reset Details | Trigger | 0 1 | false true | 0 1 | Input / Output | Reset audio stream details. |

#### Network - Clocking

| Pin Name | Control Type | Value | String | Position | Direction | Description |
|---|---|---|---|---|---|---|
| Clock Offset | Text | — | text | — | Output | PTP clock offset from grandmaster. |
| Grandmaster | Text | — | text | — | Output | PTP grandmaster clock identity. |
| Parent Port | Text | — | text | — | Output | PTP parent port identity. |

#### Network - LAN A

| Pin Name | Control Type | Value | String | Position | Direction | Description |
|---|---|---|---|---|---|---|
| Active | LED | 0 1 | false true | 0 1 | Output | Network link active. |
| IP Address | Text | — | text | — | Output | Device IP address. |
| Mode | Text | — | text | — | Output | Network mode. |
| Speed | Text | — | text | — | Output | Network link speed (Mbps). |
| PTP State | Text | — | text | — | Output | PTPv2 synchronization state. |

#### Networked Audio - HDMI Output 1

| Pin Name | Control Type | Value | String | Position | Direction | Description |
|---|---|---|---|---|---|---|
| Details | Text | — | text | — | Output | Audio stream details for HDMI Output 1. |
| Reset Details | Trigger | 0 1 | text | 0 1 | Input / Output | Reset audio stream details. |

#### Networked Video - HDMI Output 1

| Pin Name | Control Type | Value | String | Position | Direction | Description |
|---|---|---|---|---|---|---|
| Bitrate | Text | — | text | — | Output | Current video bitrate. |
| BMcast IP Src | Text | — | text | — | Output | Mediacast source IP address. |
| HW Drop Count | Text | — | text | — | Output | Packets dropped by hardware. |
| Network Test | Trigger | 0 1 | false true | 0 1 | Input / Output | Initiate network test. |
| Packet Count | Text | — | text | — | Output | Total received packet count. |
| Packet Loss % | Text | — | text | — | Output | Packet loss percentage. |
| Packets Lost | Text | — | text | — | Output | Number of lost packets. |
| Peak Bitrate | Text | — | text | — | Output | Peak video bitrate since last reset. |
| Sequence Errors | Text | — | text | — | — | Sequence errors detected. |
| Source | Text | — | text | — | — | Source stream name. |

#### Networked Video

| Pin Name | Control Type | Value | String | Position | Direction | Description |
|---|---|---|---|---|---|---|
| Chassis Temperature | Text | — | text | — | Output | Chassis temperature. |
| Fan 1 RPM | Text | — | text | — | Output | Fan speed (RPM). |
| Identify | Button | 0 1 | false true | 0 1 | Input / Output | Flash ID LED on physical device. |
| Networked Video Reset Statistics | Trigger | 0 1 | false true | 0 1 | Input / Output | Reset all video statistics counters. |
| NVM-302D Status | Text | 0–5 | OK, Compromised, Fault, Not Present, Missing, Initializing | — | Output | Device status. |
| PoE=30W, Class 4 | LED | 0 1 | false true | 0 1 | Output | PoE+ Class 4 power active. |
| Processor Temperature | Text | — | text | — | Output | Processor temperature. |
| USB Reset | Trigger | 0 1 | false true | 0 1 | Input / Output | Reset USB Bridging / HID. |
