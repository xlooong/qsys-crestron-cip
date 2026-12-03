# Status

> 来源：https://help.qsys.com/Content/Control_Scripting/status_overview.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

This topic provides a comprehensive overview of the status control, detailing how the Status LED and Status box use both color and text to indicate the current condition of the device. Additionally, this topic covers the meaning behind the control pins, explaining their values, string positions, and the available pins.

### Controls

Component status is conveyed with the Status LED and Status box, which uses both color and text to indicate the current condition:

- **OK (0)**: The device is functioning normally.
- **Compromised (1)**: The device is functioning, but a non-fatal problem exists. Refer to the Status box for details.
- **Fault (2)**: The device is malfunctioning or is not properly configured. Refer to the Status box for details.
- **Not Present (3)**: If applicable to the device, this status appears when the device is not connected to the network and its Is Required component property is set to 'No'. This status also appears if the device component's Dynamically Paired property is set to 'Yes', pairing has not been assigned in Core Manager, and the device component's Is Required property is set to 'Yes'. See Dynamic Pairing.
- **Unknown (3)**: This status appears during a Core reboot (for example, during a firmware update), or when a design is being uploaded to the Core and before it has started running.
- **Missing (4)**: The device cannot be discovered.
- **Initializing (5)**: The device is in the process of a firmware, patch, or configuration update, or the design is starting.

### Control Pins

| Pin Name | Value | String | Position | Pins Available |
|---|---|---|---|---|
| Status | 0 1 2 3 4 5 | OK (Green) Compromised (Orange) Fault (Red) Not Present (Gray) Missing (Red) Initializing (Blue) | - | Output |
