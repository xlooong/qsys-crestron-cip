# Core Nano

> 来源：https://help.qsys.com/Content/Hardware/Processing/Core_Nano.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

The Q-SYS Core Nano audio, video and control (AV&C) processor extends the applications of the Q-SYS Ecosystem into a wider range of smaller-scale installations across corporate, higher education, healthcare and beyond. Built on the same foundational technology as the rest of the Q-SYS processor portfolio, including the best-in-class Q-SYS Core 110f, Core Nano is designed for applications with lower network channel capacity and/or targeted processing requirements.

**Note:** For installation and connection instructions, drawings, and other documentation, refer to the Resources section on the Core Nano product page on the QSC website.

#### Features

**Note:** Q-SYS Scaling Licenses expand the capabilities of the Core Nano. Refer to the Licensing topic for more information.

| Feature | Core Nano |
|---|---|
| Total Network I/O | 64 x 64 |
| Onboard I/O | N/A |
| Software-based Dante Capacity | 8 x 8 included (up to 32 x 32) |
| USB Audio Channel Count | 8 x 8 |
| AEC Processors | ✓8 |
| VoIP Instances | ✓2 |
| Onboard AV Bridging (USB) | Yes |
| Onboard GPIO | N/A |
| Onboard RS232 Control Ports | ✓2 |
| Q-SYS Peripheral Limit 1 | ✓32 |
| Size | 1/2 rack, 1RU |

###### 1. Includes native Q-SYS cameras, I/O (including NL), NV, TSCs, paging stations, Extensions and plugins with their “Is Managed” property set to “Yes”. It does not include Streaming I/O, Loudspeakers, Scripts or plugins with their “Is Managed” property set to “No”.

#### Switching Modes

The Core Nano is configurable in Core Mode or Peripheral Mode. By default, the Core Nano ships from the factory in Core Mode. It's easy to switch modes.

#### Core Mode to Peripheral Mode

1. Open Core Manager for the Core Nano.
2. From the Utilities menu, change the Mode property to 'Peripheral'.
3. Click Switch.

Once the device reboots, you can then configure it using Configurator > Peripheral Manager. In your design, add the I/O-Core Nano to your design from the Inventory > Audio - Q-LAN menu. Once you save and run your design to the Core, the I/O-Core Nano will then be functional as a peripheral after its firmware updates.

#### Peripheral Mode to Core Mode

1. From Configurator (Tools > Show Configurator), locate the I/O-Core Nano from the I/O Devices category.
2. Click the device to open Peripheral Manager.
3. From the Utilities tab, change the Mode property to 'Core'.
4. Click Switch.

Once the device reboots, you can then configure it using Core Manager. In your design, be sure to change Core Properties > Model to 'Core Nano'. Once you save and run your design to the Core, the Core Nano will then be functional as a Q-SYS Core processor after its firmware updates.

#### Design Components

Available Inventory components depend on whether the Core Nano is configured for Core Mode or Peripheral Mode.

#### Core Mode

**Core Mode** allows the Q-SYS Core processor to operate as a standalone audio and control processing unit. In Core Mode, this Q-SYS Core functions independently without relying on an external Q-SYS system or design file.

#### Standard Components

- Status (Core)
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

#### USB Video Bridge

- USB Video Bridge

#### USB Audio Bridge

- USB Audio Bridge – Speakerphone / Sound Card In
- USB Audio Bridge – Speakerphone / Sound Card Out

#### Peripheral Mode (I/O-Core Nano)

**Peripheral Mode** allows the Q-SYS Core processor to operate as a peripheral device in an AV network rather than the central processing unit. In this mode, this Core can serve as an input/output expander, handling audio and control signals, while the core processing tasks are offloaded to a separate Q-SYS Core processor.

#### Standard Components

- Status (I/O-Core Nano)
- Serial Port (Core and I/O Devices)
- HID Keyboard
- HID Media
- HID Conferencing
- USB Input
- USB Output

#### External USB Audio

- External USB Audio Device In
- External USB Audio Device Out

#### USB Video Bridge

- USB Video Bridge

#### USB Audio Bridge

- USB Audio Bridge – Speakerphone / Sound Card In
- USB Audio Bridge – Speakerphone / Sound Card Out

#### Connections and Callouts

### Front Panel

![](https://help.qsys.com/Content/Resources/Images/Hardware/Cores/Core_8Flex-Nano/Nano_front.png)

1. Power LED – Illuminates blue when the Q-SYS Core Nano is powered on.
2. ID LED – Blinks when placed into ID Mode via ID Button or Q-SYS Configurator.
3. ID Button – Locates the Q-SYS Core Nano in Q-SYS Designer and Configurator. Pressing the button for 10 seconds resets the Core to its default network settings and host name and also clears the currently running design.

### Rear Panel

![](https://help.qsys.com/Content/Resources/Images/Hardware/Cores/Core_8Flex-Nano/Nano_rear.png)

1. RS232 – COM x2. 3-position, 3.5mm connector
2. USB Type C – USB 3.1, Host port, DisplayPort, Device port (when USB Type B not in use)
3. USB Type B – USB 3.0, dedicated Device port
4. LAN A – RJ45, 1000 Mbps, primary, Q-LAN, AES67, Dante, VoIP, WAN streaming, control
5. USB Type A – USB 3.0 x2, Host ports
6. LAN B – RJ45, 1000 Mbps, backup, Q-LAN, AES67, Dante, VoIP, WAN streaming, control
7. USB Type A – USB 3.0 x2, Host ports
8. AC mains – IEC 60320, C14 receptacle, universal power in (100V – 240V, 50/60 Hz)

#### Specifications

Refer to the Specifications Sheet on the Core Nano product page at qsys.com.
