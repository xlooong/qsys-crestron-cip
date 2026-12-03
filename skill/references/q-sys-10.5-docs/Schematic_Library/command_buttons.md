# Command Buttons

> 来源：https://help.qsys.com/Content/Schematic_Library/command_buttons.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

The Command Buttons component gives you up to 64 buttons to which you can assign a command string that is sent when the button is pressed. You can send the commands via TCP, UDP, or Serial (RS-232).

#### Inputs and Outputs

### Inputs and Outputs

Control components do not have traditional input and output pins. If a Control Pin is available for the component, an input or output will appear.

Control Pins represent the controls available in the component's Control Panel. Control Pins are used to link controls between Schematic Elements, and link to / from Control Scripts. Control Pin signal pins are represented by a ![](https://help.qsys.com/Content/Resources/Images/Control_Connection.png) square, and the wiring is represented by a thick blue / white line.

#### Schematic Example

In this example, we are using the Command Button component to control the Projector's Power On and Power Off function.

![](https://help.qsys.com/Content/Resources/Images/CommandButton_PowerONandOFF.png)

#### Properties

**Tip:** For additional properties that are not listed, refer to the Properties Panel help topic for more information.

### Command Button Properties

#### Type

Select a communication method: TCP(default), UDP, or Serial.

#### Command Count

Select the number of command lines, from 1 to 64 (default is 8).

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

#### IP Address, Port

For TCP and UDP only, enter the IP address and port number of the device to which to send commands. The default port is 80.

**Note:** The IP field only accepts IP addresses; it does not support host names.

#### Config

For Serial only, specify the communication parameters as configured on the device:

- Baud Rate: Select from 50 to 230400 (default is 9600).
- Data Bits: Select 7 or 8 (default is 8).
- Parity: Select None, Odd, or Even (default is N or None).
- Stop Bits: Select 1 or 2 (default is 1).

#### Command String

Enter the command string based on the destination requirements.

#### Sending hex strings

To send a hexadecimal string, insert a "\x" before each pair. For example, "01 2f 00 01 01" followed by a carriage return would look like this:

\x01\x2f\x00\x01\x01\x0d

**Note:** For carriage return, you can replace \x0d with \r. For line feed, you can replace \x0a with \n.

#### Command *n* Trigger

Click to send the command.

#### Control Pins

| Pin Name | Value | String | Position | Pins Available |
|---|---|---|---|---|
| Status | (text) | (text) | (text) | Output |
| Command n | Command n | Command n | Command n | Command n |
| String | (text) | (text) | (text) | Input / Output |
| Trigger | (trigger) | (trigger) | (trigger) | Input / Output |
| Type = TCP, UDP | Type = TCP, UDP | Type = TCP, UDP | Type = TCP, UDP | Type = TCP, UDP |
| IP Address | (text) | (text) | (text) | Input / Output |
| Port | 0 to 100000 | text | - | Input / Output |
| Type = Serial | Type = Serial | Type = Serial | Type = Serial | Type = Serial |
| Baud Rate | 50 to 230400 1 | text | - | Input / Output |
| Data Bits | 7 or 8 | 7 or 8 | - | Input / Output |
| Parity | None, Odd, Even | None, Odd, Even | None, Odd, Even | Input / Output |
| Stop Bits | 1 or 2 | 1 or 2 | - | Input / Output |

###### 1. Refer to the Baud Rate control drop-down menu for valid values.
