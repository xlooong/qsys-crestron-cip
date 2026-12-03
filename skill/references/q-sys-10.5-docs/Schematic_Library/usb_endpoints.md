# USB Endpoints

> 来源：https://help.qsys.com/Content/Schematic_Library/usb_endpoints.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

The topic provides a comprehensive overview of various devices and their maximum allowed USB endpoints, detailing both input and output counts.

#### Q-SYS Devices that Support USB Endpoints

- NV-32-H (Core Capable) Network Video Endpoint
- I/O-USB Bridge
- Core Nano
- Core 110f
- Core 24f
- TSC-50-G3
- TSC-70-G3
- TSC-101-G3
- Core 8 Flex
- NV-21-HU Network Video Endpoint

#### USB Endpoint Input and Output Counts

- USB Video Bridging = 2 inputs
- HID Conferencing = 1 input and 1 output
- HID Keyboard = 1 input and 1 output
- HID Media = 1 input and 1 output

  **Note:** When adding HID media or keyboard functionality, the USB endpoint input count will not increase if USB output is already in the design.
- USB EC Speakerphone 1 In = 1 input
- USB Sound Card 2 In = 1 Input
- USB In = 1 Input
- USB Output - counted as 2 inputs and 2 outputs

#### Allowed Inputs and Outputs per Device

This table represents the max allowed USB Endpoints of the following devices that support USB Endpoints.

| Device | Mode 1 | Allowed Inputs | Allowed Outputs |
|---|---|---|---|
| NV-32-H (Core Capable) Network Video Endpoint | Core Mode | ✓9 | ✓7 |
| NV-32-H (Core Capable) Network Video Endpoint | Peripheral Mode | ✓9 | ✓7 |
| NV-32-H (Core Capable) Network Video Endpoint | Encoder / Decoder | ✓9 | ✓7 |
| I/O-USB Bridge |  | ✓8 | ✓5 |
| Core Nano | Core Mode | ✓8 | ✓5 |
| Core Nano | Peripheral Mode | ✓8 | ✓5 |
| Core 110f | Core Mode | ✓10 | ✓7 |
| Core 110f | Peripheral Mode | ✓10 | ✓7 |
| Core 24f | Core Mode | ✓16 | ✓16 |
| Core 24f | Peripheral Mode | ✓16 | ✓16 |
| TSC-50-G3 TSC-70-G3 TSC-101-G3 |  | ✓5 | ✓4 |
| Core 8 Flex | Core Mode | ✓9 | ✓6 |
| Core 8 Flex | Peripheral Mode | ✓7 | ✓6 |
| NV-21-HU Network Video Endpoint | Encoder / Decoder | ✓5 | ✓5 |

###### 1. Mode is only applicable for those Cores that can switch between Core and Peripheral Mode or Encoder / Decoders.
