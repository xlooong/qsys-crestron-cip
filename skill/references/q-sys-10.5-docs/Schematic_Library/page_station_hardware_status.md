# Status (Page Station)

> 来源：https://help.qsys.com/Content/Schematic_Library/page_station_hardware_status.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

The Page Station Status component provides status information for the physical Page Station, including clock, temperature, network communications, and other information.

#### Inputs and Outputs

#### Inputs

*The Page Station Status component has no inputs.*

#### Outputs

*The Page Station Status component has no outputs.*

#### Properties

**Tip:** For additional properties that are not listed, refer to the Properties Panel help topic for more information.

### Page Station Properties

#### Verbose

Displays the Networking and Audio Stream details for LAN A (and LAN B, if applicable to the device). You must have Is Network Redundant set to Yes to see LAN B details. Verbose is enabled by default.

#### Model

Selects the Model of the Page Station. Initially, you choose the model when you place the Page Station into the Inventory. You can change it here if needed.

#### Enable Expander

Enables the Page Station to support the use of the Page Station Expander (PS-X ). The PS-X allows you to connect a Q-SYS handheld microphone that can be mounted in the same general area as the Page Station. For example, the Page Station is mounted on the airline gate desk, whereas the PS-X is mounted at the gate itself.

When the Expander is enabled, the Aux Mic, and GPIO components are no longer available.

#### Controls

### Page Station Status

#### Status LED

This LED changes color to indicate the current status of the Page Station. See Page Station Status for the meanings of the various colors.

#### Page Station Status

Component status is conveyed with the Status LED and Status box, which uses both color and text to indicate the current condition:

- **OK (0)**: The device is functioning normally.
- **Compromised (1)**: The device is functioning, but a non-fatal problem exists. Refer to the Status box for details.
- **Fault (2)**: The device is malfunctioning or is not properly configured. Refer to the Status box for details.
- **Not Present (3)**: If applicable to the device, this status appears when the device is not connected to the network and its Is Required component property is set to 'No'. This status also appears if the device component's Dynamically Paired property is set to 'Yes', pairing has not been assigned in Core Manager, and the device component's Is Required property is set to 'Yes'. See Dynamic Pairing.
- **Unknown (3)**: This status appears during a Core reboot (for example, during a firmware update), or when a design is being uploaded to the Core and before it has started running.
- **Missing (4)**: The device cannot be discovered.
- **Initializing (5)**: The device is in the process of a firmware, patch, or configuration update, or the design is starting.

#### Clock Offset

This text field displays the clock difference between the Page Station and the **Master Clock**. The unit of measure is indicated in the text readout.

#### Grandmaster

Displays either the Q-SYS Core processor name or the PTP Clock GUID. Note that:

- There can only be one Grandmaster for a Q-SYS design (for all LAN interfaces of the device). It is possible for Q-SYS to resolve to a PTP Grandmaster present on LAN B, if enabled and present.
- If available, the Core Name is displayed instead of the raw PTP clock GUID. (The Core Name is not available in some clocking topologies – for example, when a higher priority boundary clock between systems is present or with some Software Dante configurations, as when the Core syncs indirectly to another device via Software Dante’s boundary clock.)
- A PTP Clock GUID can look similar to a MAC address, but is not the same and may not be related to a device’s actual MAC address.
- If the PTP Clock GUID is derived from a MAC address (whether a Q-SYS Core processor or third-party device), it can be any MAC address on that device (any LAN interface, including those without a network connection).

#### Temperature

Text field indicating the current temperature inside the Page Station, measured in Celsius. Typically about 60° C.

#### ID

The ID button is used to identify the associated Q-SYS Designer Page Station Status component, and the Page Station's Network Configuration screen in Q-SYS Configurator.

When you click this button the ID buttons associated with this Page Station flash. The buttons will flash for five minutes unless you click one of the buttons to turn it off.

#### Parent Port

The clock Parent Port is the device and interface name to which the Core is syncing. Typically, this is the Grandmaster.

#### Details

Text indicating the Details of the status of the Page Station. The information in this field is updated regularly and is cumulative. The following information is displayed as running totals:

| fpga_fifo_error | xmit_dma_busy |
|---|---|
| recv_fifo_error | card_clock_error |
| xmit_fifo_error | sequence_error |
| recv_dma_error | VCXO_clock_sync_loss |
| xmit_dma_error | NIC_clock_sync_loss |
| recv_dma_error | floating_point_NAN |
| recv_dma_busy |  |

#### Reset Details

Click this button to reset the information in the **Details** field to zero.

### Power

#### POE A/Aux

LED indicating if the PoE on LAN A is active or not, or if the auxiliary power supply is connected and active or not.

#### POE B

LED indicating if the PoE on LAN B is active or not. You must have I

### Audio Streams

To see both LAN A and LAN B information you must have Network Redundant set to Yes in the Properties.

To see the Input and Output Details for LAN A/B, you must have Verbose set to Yes in the Properties.

#### Input OK

LED indicating the status of the Input Audio Stream for LAN A or LAN B.

#### Input Details

Text indicating the details of the status of the Page Station Input Audio Stream. The information in this field is updated regularly. The following information is displayed as running totals:

| id |
|---|
| connected |
| dscp |
| accept_count |
| drop_count |
| missing_count |
| duplicate_count |
| on_time |
| too_late |
| pt_mismatch |
| size_mismatch |

#### Output OK

LED indicating the status of the Output Audio Stream for LAN A or LAN B.

#### Output Details

Text indicating the details of the status of the Page Station Output Audio Stream. The information in this field is updated regularly. The following information is displayed as running totals:

| id |
|---|
| connected |
| dscp |
| accept_count |
| drop_count |
| missing_count |
| duplicate_count |
| on_time |
| too_late |
| pt_mismatch |
| size_mismatch |

#### Suppress

Toggle button that suppresses the input of the associated component. When the Suppress button is on, and the status of the suppressed input changes, the Suppress button automatically turns off (un-suppresses), and the status of that item can be displayed

#### Control Pins

The available **Control Pins** depend on settings in **Properties**.

### General

| Pin Name | Value | String | Position | Pins Available |
|---|---|---|---|---|
| Clock Offset From Master | – | 0 ms to n ms | – | Output |
| Details | Text Field | Text Field | Text Field |  |
| LAN A/B Input Stream Details 1 , 2 | Text Field | Text Field | Text Field | Output |
| LAN A/B Input Stream OK 1 | 0 1 | false true | 0 1 | Output |
| LAN A/B Output Stream Details 1 , 2 | Text Field | Text Field | Text Field | Output |
| LAN A/B Output Stream OK 1 | 0 1 | false true | 0 1 | Output |
| Page Station Status 2 | 0 1 2 3 4 | OK (green) Compromised (orange) Fault (red) Unknown (red) Updating (blue) | 0 0.250 0.500 0.750 1.00 | Output |
| POE A/Aux Active | 0 1 | false true | 0 1 | Output |
| POE B Active | 0 1 | false true | 0 1 | Output |
| Reset Details | trigger | trigger | trigger | Input / Output |
| Temperature | nn.n | nn.n °C | 0 to 1.00 | Output |
| 1. LAN B information available only if Is Network Redundant is set to Yes in the Properties 2. LAN A/B and Page Station Status Details available only if Verbose is set to Yes in the Properties. | 1. LAN B information available only if Is Network Redundant is set to Yes in the Properties 2. LAN A/B and Page Station Status Details available only if Verbose is set to Yes in the Properties. | 1. LAN B information available only if Is Network Redundant is set to Yes in the Properties 2. LAN A/B and Page Station Status Details available only if Verbose is set to Yes in the Properties. | 1. LAN B information available only if Is Network Redundant is set to Yes in the Properties 2. LAN A/B and Page Station Status Details available only if Verbose is set to Yes in the Properties. | 1. LAN B information available only if Is Network Redundant is set to Yes in the Properties 2. LAN A/B and Page Station Status Details available only if Verbose is set to Yes in the Properties. |
