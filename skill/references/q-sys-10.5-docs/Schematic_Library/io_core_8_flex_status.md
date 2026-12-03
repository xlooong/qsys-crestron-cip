# Status (I/O-Core 8 Flex)

> 来源：https://help.qsys.com/Content/Schematic_Library/io_core_8_flex_status.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

A Q-SYS Core 8 Flex is capable of operating simply as a peripheral I/O device. In this mode, you add the I/O-Core 8 Flex from the Inventory, and then configure a separate Q-SYS Core processor to run your design. In Peripheral Mode, you can configure the same Flex, GPIO, Serial Port, and HID components as Core Mode.

**Note:** Loudspeaker Monitor and USB routing via the USB Input and USB Output components is not supported in Peripheral Mode for the Core 8 Flex. HID Keyboard, HID Media, and HID Conferencing are supported.

#### Switching Modes

Use Q-SYS Core Manager to switch a Q-SYS Core 8 Flex to I/O-Core 8 Flex mode. For more information, see Utilities in the Core Manager Help.

**Note:** After switching to I/O-Core 8 Flex mode, use Q-SYS Configurator (within Q-SYS Designer Software) to discover and configure the device within the I/O Devices category. Selecting the I/O-Core 8 Flex opens Peripheral Manager, which you can also use to change the mode back to Core 8 Flex mode.

#### Properties

### I/O-Core 8 Flex Properties

**Tip:** For additional properties that are not listed, refer to the Properties Panel help topic for more information.

#### Is Network Redundant

Selecting Yes allows a device to maintain network connectivity even if one network path fails. If a network problem occurs, the secondary network takes over automatically.

#### Controls

#### ID

Click to display the ID indicator on the I/O-Core 8 Flex front panel, as well as flash an indicator in Q-SYS Configurator next to the associated I/O-Core 8 Flex. The front panel shows the ID indicator for 5 minutes unless you press the ID button again.

#### Status

Component status is conveyed with the Status LED and Status box, which uses both color and text to indicate the current condition:

- **OK (0)**: The device is functioning normally.
- **Compromised (1)**: The device is functioning, but a non-fatal problem exists. Refer to the Status box for details.
- **Fault (2)**: The device is malfunctioning or is not properly configured. Refer to the Status box for details.
- **Not Present (3)**: If applicable to the device, this status appears when the device is not connected to the network and its Is Required component property is set to 'No'. This status also appears if the device component's Dynamically Paired property is set to 'Yes', pairing has not been assigned in Core Manager, and the device component's Is Required property is set to 'Yes'. See Dynamic Pairing.
- **Unknown (3)**: This status appears during a Core reboot (for example, during a firmware update), or when a design is being uploaded to the Core and before it has started running.
- **Missing (4)**: The device cannot be discovered.
- **Initializing (5)**: The device is in the process of a firmware, patch, or configuration update, or the design is starting.

#### Processor Temp.

The current temperature, in Celsius, of the I/O-Core 8 Flex processor.

#### Chassis Temp.

The current temperature, in Celsius, of the I/O-Core 8 Flex chassis.

#### Chassis Fan

Indicates the current RPMs of the I/O-Core 8 Flex chassis fan.

#### Details

This section only appears when the Verbose property is set to 'Yes', and displays any error conditions. Contact Support if you see any errors reported here. Click Reset Details to clear the information.

## Network

#### Grandmaster

Displays either the Q-SYS Core processor name or the PTP Clock GUID. Note that:

- There can only be one Grandmaster for a Q-SYS design (for all LAN interfaces of the device). It is possible for Q-SYS to resolve to a PTP Grandmaster present on LAN B, if enabled and present.
- If available, the Core Name is displayed instead of the raw PTP clock GUID. (The Core Name is not available in some clocking topologies – for example, when a higher priority boundary clock between systems is present or with some Software Dante configurations, as when the Core syncs indirectly to another device via Software Dante’s boundary clock.)
- A PTP Clock GUID can look similar to a MAC address, but is not the same and may not be related to a device’s actual MAC address.
- If the PTP Clock GUID is derived from a MAC address (whether a Q-SYS Core processor or third-party device), it can be any MAC address on that device (any LAN interface, including those without a network connection).

#### Clock Offset

Indicates how much of an offset exists, in microseconds, between the device and the network Grandmaster.

#### Parent Port

The clock Parent Port is the device and interface name to which the device is syncing. Typically, this is the Grandmaster.

#### LAN A and/or B

#### Link

When the LED is lit, it means the interface is "UP," signifying that the network connection is active and functioning properly. Conversely, when the LED is not illuminated, it indicates that the interface is "DOWN," suggesting that there may be issues with the network connection.

#### IP Address

Displays the IP Address the Core is connected to.

#### Mode

Determines how device operates within the network environment.

*Auto*: The network interface automatically negotiates it settings with the network infrastructure.

*Static*: The network interface's settings are manually configured by the user, including the IP address, subnet mask, gateway, and other parameters.

*Off*: Disables the network interface, preventing it from sending or receiving network traffic.

#### Speed

Refers to the data transfer rate supported by a network interface or connection. Speed indicates the transfer rate of megabits per second (Mbps).

#### PTPv2 State

Refers to the operational state or role of a network device or interface.

*Passive*: A device in the passive state is not actively transmitting or receiving data.

*Slave*: A device in the slave state is subordinate to another device, known as the master.

*Master*: A device in the master state holds authority or control over one or more slave devices in a network.

*Uncalibrated*: The uncalibrated state indicates a transition state between modes.

#### Control Pins

| Pin Name | Value | String | Position | Pins Available |
|---|---|---|---|---|
| Chassis Fan RPM | n | n | - | Output |
| Chassis Temperature | n . n | n . n °C | - | Output |
| Clock Grandmaster Name | (text) | (text) | (text) | Output |
| Clock Offset From Master | - | n us | - | Output |
| Clock Parent Port Name | (text) | (text) | (text) | Output |
| Details | (text) | (text) | (text) | Output |
| I/O-Core 8 Flex Status | 0 1 2 3 4 5 | OK (Green) Compromised (Orange) Fault (Red) Not Present (Gray) Missing (Red) Initializing (Blue) | - | Output |
| Identify | 0 1 | false true | 0 1 | Input / Output |
| Processor Temperature | n . n | n . n °C | - | Output |
| Reset Details | 0 1 | false true | 0 1 | Input / Output |
