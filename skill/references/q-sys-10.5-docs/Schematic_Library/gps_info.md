# GPS Info

> 来源：https://help.qsys.com/Content/Schematic_Library/gps_info.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

The GPS Info component displays various information received from connected GPS receiver hardware. Most often this hardware is used in conjunction with the Loop Player to synchronize audio playback between systems. This information is transmitted to the Core over RS-232 in NMEA 0183 format.

**Note:** All information may not be available depending on the features and configuration of the specific GPS hardware.

#### Inputs and Outputs

### Inputs and Outputs

Control components do not have traditional input and output pins. If a Control Pin is available for the component, an input or output will appear.

Control Pins represent the controls available in the component's Control Panel. Control Pins are used to link controls between Schematic Elements, and link to / from Control Scripts. Control Pin signal pins are represented by a ![](https://help.qsys.com/Content/Resources/Images/Control_Connection.png) square, and the wiring is represented by a thick blue / white line.

#### Properties

**Tip:** For additional properties that are not listed, refer to the Properties Panel help topic for more information.

### GPS Info Properties

*This component has no configurable properties*.

#### Controls

#### Status

Component status is conveyed with the Status LED and Status box, which uses both color and text to indicate the current condition:

- **OK (0)**: The device is functioning normally.
- **Compromised (1)**: The device is functioning, but a non-fatal problem exists. Refer to the Status box for details.
- **Fault (2)**: The device is malfunctioning or is not properly configured. Refer to the Status box for details.
- **Not Present (3)**: If applicable to the device, this status appears when the device is not connected to the network and its Is Required component property is set to 'No'. This status also appears if the device component's Dynamically Paired property is set to 'Yes', pairing has not been assigned in Core Manager, and the device component's Is Required property is set to 'Yes'. See Dynamic Pairing.
- **Unknown (3)**: This status appears during a Core reboot (for example, during a firmware update), or when a design is being uploaded to the Core and before it has started running.
- **Missing (4)**: The device cannot be discovered.
- **Initializing (5)**: The device is in the process of a firmware, patch, or configuration update, or the design is starting.

#### UTC

Displays current UTC time in HH;MM;SS format.

#### Date

Displays the current UTC date. Reads as **Day**, **Month**, **Year**.

#### Latitude

Latitude read by GPS in the form of 37° 41' 22.68" N.

#### Longitude

Longitude read by GPS. In the form 106° 55' 22.30" W.

#### Speed

Speed read by GPS.

#### Course

Course read by GPS.

#### Satellite Count

Current number of satellites GPS is locked to.

#### Control Pins

| Pin Name | Value | String | Position | Pins Available |
|---|---|---|---|---|
| Course | Float (text) | Float (text) | Float (text) | Input / Output |
| Day | Integer (text) | Integer (text) | Integer (text) | Input / Output |
| Latitude | String : n° n' n.nn" N\|S | String : n° n' n.nn" N\|S | String : n° n' n.nn" N\|S | Output |
| Longitude | String : n° n' n.nn" W\|E | String : n° n' n.nn" W\|E | String : n° n' n.nn" W\|E | Output |
| Month | Integer (text) | Integer (text) | Integer (text) | Input / Output |
| Satellite Count | Integer (text) | Integer (text) | Integer (text) | Input / Output |
| Speed | Float (text) | Float (text) | Float (text) | Input / Output |
| Status | 0 1 2 3 4 5 | OK (Green) Compromised (Orange) Fault (Red) Not Present (Gray) Missing (Red) Initializing (Blue) | - | Output |
| UTC | Time Control (text) | Time Control (text) | Time Control (text) | Input / Output |
| Year | Integer (20XX - i.e. 23 for 2023) | Integer (20XX - i.e. 23 for 2023) | Integer (20XX - i.e. 23 for 2023) | Input / Output |
