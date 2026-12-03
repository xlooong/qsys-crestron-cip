# HID Media

> 来源：https://help.qsys.com/Content/Schematic_Library/usb_ccontrols.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

Use the HID Media component to control media application playback, including volume level, on a remote PC or Mac computer connected to a Q-SYS device that supports the HID Media component.

#### Q-SYS Device Support

HID Keyboard, HID Media, and HID Conferencing are inventory components included with these Q-SYS devices:

- Core Nano
- Core 8 Flex
- Core 24f
- Core 110f and Core 110c
- NV-21-HU Network Video Endpoint
- NV-32-H (Core Capable) Network Video Endpoint
- NVM-302E Network Video Encoder
- NVM-302D Network Video Decoder
- I/O-USB Bridge
- TSC-70-G3
- TSC-101-G3

#### Requirements

- You need a USB A / B cable to connect a PC or Mac computer to the Q-SYS device.
- HID Media is designed to control a remote computer – connected to a Q-SYS device supporting the HID Media component – from another Q-LAN-connected device, such as a computer or touch screen controller. Do not use the component directly from the computer connected to the Q-SYS device, as unexpected behavior can occur.
- For devices with a USB-B port, connect a USB A / B cable between the computer and the Q-SYS devices' USB-B port.
- For devices with only a USB-C port (such as NVM-302E, NVM-302D, NV-21-HU and Core 24f), connect a USB-C cable between the computer and the Q-SYS device's USB-C port.

#### Configuration Overview

1. Connect the USB A / B cable's rectangular 'A' connector to a USB port on a PC or Mac computer.
2. Connect the other end of the cable, the square 'B' connector, to the **USB B** port on the rear panel of the Q-SYS Core 110f processor.

   **Note:** These steps use a Core 110f as an example. For NVM-302E or NVM-302D devices, connect the computer to the device's USB-C port using a USB-C cable. The remaining steps are the same — drag the HID Media component from the device's inventory tree into the schematic.
3. On another PC connected to the Q-SYS network, drag the HID Media component into your schematic from the Core 110f inventory tree.
4. Press F5 to save your design to the Core and run it.
5. Double-click the component to open the control panel. Use the buttons to remotely control playback within a Core-connected computer media application.

**Note:** The Core-connected computer's OS determines which media application is controlled.

#### Properties

**Tip:** For additional properties that are not listed, refer to the Properties Panel help topic for more information.

#### Controls

The HID Media component includes standard media control functions:

| [图](https://help.qsys.com/Content/Resources/Images/Icons/HID_Scan_Previous.png) | Scan Previous Key |
|---|---|
| [图](https://help.qsys.com/Content/Resources/Images/Icons/HID_Play_Pause.png) | Play Pause Key |
| [图](https://help.qsys.com/Content/Resources/Images/Icons/HID_Scan_Next.png) | Scan Next Key |
| [图](https://help.qsys.com/Content/Resources/Images/Icons/HID_Volume_Mute.png) | Volume Mute Key |
| [图](https://help.qsys.com/Content/Resources/Images/Icons/HID_Volume_Down.png) | Volume Down Key |
| [图](https://help.qsys.com/Content/Resources/Images/Icons/HID_Volume_Up.png) | Volume Up Key |
| [图](https://help.qsys.com/Content/Resources/Images/Icons/HID_Eject.png) | Eject Key |

#### Control Pins

| Pin Name | Value | String | Position | Pins Available |
|---|---|---|---|---|
| Connected LED | 0 1 | disabled enabled | 0 1 | Output |
| Eject Key | 0 1 | false true | 0 1 | Input / Output |
| Play Pause Key | 0 1 | false true | 0 1 | Input / Output |
| Scan Next Key | 0 1 | false true | 0 1 | Input / Output |
| Scan Previous Key | 0 1 | false true | 0 1 | Input / Output |
| Volume Down Key | 0 1 | false true | 0 1 | Input / Output |
| Volume Mute Key | 0 1 | false true | 0 1 | Input / Output |
| Volume Up Key | 0 1 | false true | 0 1 | Input / Output |
