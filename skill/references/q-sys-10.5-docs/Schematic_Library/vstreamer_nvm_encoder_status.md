# Status (NVM-302E)

> 来源：https://help.qsys.com/Content/Schematic_Library/vstreamer_nvm_encoder_status.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

The Status component provides hardware monitoring and device identification for the NVM-302E encoder. It displays the device's operational health, network information, firmware version, power status, thermal conditions, and encoding statistics. Use this component to monitor the NVM-302E at-a- glance, identify the physical device on the network, and diagnose hardware or connectivity issues.

The Status component is a subcomponent of the NVM-302E Encoder. It is automatically included as part of the NVM-302E in the Inventory and can be placed in the schematic to expose its control pins for scripting, UCI integration, or automated monitoring.

#### Properties

The Status component does not have its own properties. When the Status component is selected, the Properties pane displays the parent NVM-302E properties and sibling subcomponent properties (e.g., HDMI AV Source 1), but none of these belong to the Status component itself. For NVM-302E device properties, see Encoder (NVM-302E). For AV Source properties, see HDMI AV Source (NVM-302E).

#### Controls

The Status NVM-302E control panel has three tabs: Status, Network AV Sources, Core Stream Details.

### Status Tab

#### NVM-302E Status

| Control | Type | Description |
|---|---|---|
| Status LED | LED | Overall device status indicator. Color and text reflect current state. |
| Status | Text | Displays the current status: OK, Initializing, Compromised, Missing, Fault, Unknown, or Not Present. |
| ID | Button | Flashes the ID LED on the physical NVM-302E hardware and the Status component in Q-SYS Designer. The indicators flash for 5 minutes unless stopped by pressing the button again. Useful for identifying which physical device corresponds to a component in the design. |
| Processor Temp. | Text (read-only) | Displays the processor temperature. |
| Chassis Temp. | Text (read-only) | Displays the chassis temperature. |
| Fan | Text (read-only) | Displays the fan speed. |

#### Power

| Control | Type | Description |
|---|---|---|
| PoE=30W, Class 4 | LED | Glows green when the NVM-302E is receiving PoE+ Class 4 power (30W). |
| PoE=45W, Class 5 | LED | Glows green when the NVM-302E is receiving PoE++ Class 5 power (45W). |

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
| Speed (Mbps) | Text (read-only) | Displays the network link speed in Mbps. |
| PTPv2 State | Text (read-only) | Displays the PTPv2 synchronization state. |

#### USB Reset

| Control | Type | Description |
|---|---|---|
| USB Reset | Button | Resets USB Bridging/HID. Note: This resets all USB bridging and HID connections. |

### Network AV Sources Tab

#### Audio

| Control | Type | Description |
|---|---|---|
| Mediacast Output 1 Details | Text (read-only) | Displays audio stream details for Mediacast Output 1. |
| Reset Details | Button | Resets the audio stream details. |

#### Video

| Control | Type | Description |
|---|---|---|
| Reset Statistics | Button | Resets all video statistics counters to zero. |
| Tx Count | Text (read-only) | Total transmitted packet count for Mediacast Output 1. |
| Drop Count | Text (read-only) | Number of dropped packets. |
| Payload Count | Text (read-only) | Total payload count. |
| Bitrate | Text (read-only) | Current video bitrate. |
| Peak Bitrate | Text (read-only) | Peak video bitrate since last reset. |
| DSCP | Text (read-only) | Differentiated Services Code Point value for the video stream. |
| Network Test | Button | Initiates a network test for the video stream. |

### Core Stream Details Tab

#### Audio Streams

| Control | Type | Description |
|---|---|---|
| Input Details | Text (read-only) | Displays details for the audio stream from the NVM-302E to the Q-SYS Core. |
| Output Details (Audio from Core) | Text (read-only) | Displays details for the audio stream from the Q-SYS Core to the NVM-302E. |
| Reset Details | Button | Resets the audio stream details. |

#### Control Pins

#### Core Networked Audio

| Pin Name | Control Type | Value | String | Position | Direction | Description |
|---|---|---|---|---|---|---|
| Input Stream Details | Text | — | text | — | Output | Audio stream details (NVM-302E to Core). |
| Output Stream Details | Text | — | text | — | Output | Audio stream details (Core to NVM-302E). |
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
| Link | LED | 0 1 | false true | 0 1 | Output | Network link active. |
| IP Address | Text | — | text | — | Output | Device IP address. |
| Mode | Text | — | text | — | Output | Network mode. |
| Speed | Text | — | text | — | Output | Network link speed (Mbps). |
| PTPv2 State | Text | — | text | — | Output | PTPv2 synchronization state. |

#### Networked Audio - Mediacast Output 1

| Pin Name | Control Type | Value | String | Position | Direction | Description |
|---|---|---|---|---|---|---|
| Details | Text | — | text | — | Output | Audio stream details for Mediacast Output 1. |
| Reset Details | Trigger | 0 1 | text | 0 1 | Input / Output | Reset audio stream details. |

#### Networked Video

| Pin Name | Control Type | Value | String | Position | Direction | Description |
|---|---|---|---|---|---|---|
| Chassis Temperature | Text | — | text | — | Output | Chassis temperature. |
| Fan 1 RPM | Text | — | text | — | Output | Fan speed (RPM). |
| Identify | Button | 0 1 | false true | 0 1 | Input / Output | Flash ID LED on physical device. |
| Networked Video Reset Statistics | Trigger | 0 1 | false true | 0 1 | Input / Output | Reset all video statistics counters. |
| NVM-302E Status | Text | 0–5 | OK, Compromised, Fault, Not Present, Missing, Initializing | — | Output | Device status. |
| PoE=30W, Class 4 | LED | 0 1 | false true | 0 1 | Output | PoE+ Class 4 power active. |
| PoE=45W, Class 5 | LED | 0 1 | false true | 0 1 | Output | PoE++ Class 5 power active. |
| Processor Temperature | Text | — | text | — | Output | Processor temperature. |
| USB Reset | Trigger | 0 1 | false true | 0 1 | Input / Output | Reset USB Bridging / HID. |
