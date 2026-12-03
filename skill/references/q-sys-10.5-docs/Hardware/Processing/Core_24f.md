# Core 24f

> 来源：https://help.qsys.com/Content/Hardware/Processing/Core_24f.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

The Q-SYS Core 24f processor provides a fully integrated audio, video, and control solution for installations with a mixture of analog and network channels, supporting meeting room environments or conferencing systems. Core 24f provides system audio, control, and VoIP telephony services, as well as Core services for other audio, video, and control peripherals.

#### Features

| Feature | Core 24f |
|---|---|
| Total network I/O channels | 160 x 160 |
| Total network I/O streams | 80 x 80 |
| Onboard I/O | 8x in, 8x out, 8x flex |
| Dante Channels | 8 x 8 included (licensable up to 64x 64) |
| Media/WAN Stream channel capacity | 36 x 36 |
| USB audio channels | 16 x 16 |
| AEC Channels (200ms) | ✓24 |
| VoIP Softphones | ✓8 |
| Local HDMI switching | No |
| Integrated USB Audio/Video Bridging | Yes |
| Multi-track Recording/Playback Channels | 4 ch recording/16 ch playback (expandable to 64 ch) |
| Onboard GPIO | 8 x 8 |
| Onboard RS232 Control Ports | ✓2 |
| Q-SYS peripheral limit | ✓96 |
| Size | 1RU |

#### Switching Modes

The Core 24f is configurable in Core Mode or Peripheral Mode. By default, the Core 24f ships from the factory in Core Mode. It's easy to switch modes.

#### Core Mode to Peripheral Mode

1. Open Core Manager for the Core 24f.
2. From the Utilities menu, change the Mode property to 'Peripheral'.
3. Click Switch.

Once the device reboots, you can then configure it using Configurator > Peripheral Manager. In your design, add the I/O-Core 24f to your design from the Inventory > Audio - Q-LAN menu. Once you save and run your design to the Core, the I/O-Core 24f will then be functional as a peripheral after its firmware updates.

#### Peripheral Mode to Core Mode

1. From Configurator (Tools > Show Configurator), locate the I/O-Core 24f from the I/O Devices category.
2. Click the device to open Peripheral Manager.
3. From the Utilities tab, change the Mode property to 'Core'.
4. Click Switch.

Once the device reboots, you can then configure it using Core Manager. In your design, be sure to change Core Properties > Model to 'Core 24f'. Once you save and run your design to the Core, the Core 24f will then be functional as a Q-SYS Core processor after its firmware updates.

#### Design Components

Available Inventory components depend on whether the Core 24f is configured for Core Mode or Peripheral Mode.

#### Core Mode

**Core Mode** allows the Q-SYS Core processor to operate as a standalone audio and control processing unit. In Core Mode, this Q-SYS Core functions independently without relying on an external Q-SYS system or design file.

#### Standard Components

- Status (Core)
- Mic/Line In (Core 24f)
- Line Out (Core 24f)
- Flex In (Core 24f)
- Flex Out (Core 24f)
- GPIO In (Core 8 Flex , Core 24f, and I/O-Core 24f)
- GPIO Out (Core 8 Flex , Core 24f, and I/O-Core 24f)
- Serial Port (Core and I/O Devices)
- Loudspeaker Monitor
- HID Keyboard
- HID Media
- HID Conferencing
- USB Input
- USB Output

#### External USB Audio

- External USB Audio Device In
- External USB Audio Device Out

#### USB Video Bridge

- USB Video Bridge

#### USB Audio Bridge

- USB Audio Bridge – Speakerphone / Sound Card In
- USB Audio Bridge – Speakerphone / Sound Card Out

#### Peripheral Mode (I/O-Core 24f)

**Peripheral Mode** allows the Q-SYS Core processor to operate as a peripheral device in an AV network rather than the central processing unit. In this mode, this Core can serve as an input/output expander, handling audio and control signals, while the core processing tasks are offloaded to a separate Q-SYS Core processor.

#### Standard Components

- Status (I/O-Core 24f)
- Mic/Line In (I/O-Core 24f)
- Line Out (I/O-Core 24f)
- Flex In (I/O-Core 24f)
- Flex Out (I/O-Core 24f)
- GPIO In (Core 8 Flex , Core 24f, and I/O-Core 24f)
- GPIO Out (Core 8 Flex , Core 24f, and I/O-Core 24f)
- Serial Port (Core and I/O Devices)
- Loudspeaker Monitor
- HID Keyboard
- HID Media
- HID Conferencing
- USB Input
- USB Output

#### External USB Audio

- External USB Audio Device In
- External USB Audio Device Out

#### USB Video Bridge

- USB Video Bridge

#### USB Audio Bridge

- USB Audio Bridge – Speakerphone / Sound Card In
- USB Audio Bridge – Speakerphone / Sound Card Out

#### Connections and Callouts

### Front Panel

![](https://help.qsys.com/Content/Resources/Images/Core24f/Front_Panel-Right.png)

1. **Air intake vents**
2. **2x20 character OLED display**
3. **PAGE button** — for screen navigation
4. **ID button** — invokes ID feature
5. **ID LED** — illuminates when ID feature is invoked
6. **POWER on** — LED

### Rear Panel

#### Left Side

![](https://help.qsys.com/Content/Resources/Images/Core24f/Rear_Panel-Left.png)

1. **Mic/Line Inputs** — (8 channels - orange) Balanced or Unbalanced plus +48V (P48) phantom power compliant with IEC 61938
2. **Flex Channels** — (8 channels - blue) Configurable as Mic/Line Input or Line Output per channel
3. **Line Outputs** — (8 channels - green) Balanced or Unbalanced
4. **General Purpose Outputs** — (8 pins, 2-9) Open collector (24V, 0.2A max), with pullups to 3.3V or TTL output
5. **Ground Reference** — (Pin 10 on each connector)
6. **12VDC Source** — (Pin 1 on each connector). Provides up to 0.2A per pin
7. **General Purpose Inputs** — (8 pins, 2-9) 0-24VDC analog, potentiometer, TTL digital or contact closure input. GPI 1 may be configured as a word clock input

#### Right Side

![](https://help.qsys.com/Content/Resources/Images/Core24f/Rear_Panel-Right.png)

1. **COM ports** — (dual) RS232, 3-terminal
2. **USB C Host** — Device or DisplayPort Alt Mode USB 3.1, source up to 2.0A to a Device
3. **USB A ports** — (dual) USB 3.1, source up to 900mA per port
4. **LAN ports** — (quad) Up to 2.5 Gbps per port
   - Two (2) 2.5 Gbps Ethernet ports for redundant networked audio (QLAN, AES67, VoIP, WAN, Media Streaming, etc.)
   - Two (2) 2.5 Gbps independent, auxiliary Ethernet ports
5. **Exhaust vents** — (do not block)
6. **AC mains inlet connector** — Supports universal (international) mains

#### Specifications

For complete product specs, refer to the Specifications Sheet on the Core 24f product page at qsys.com.
