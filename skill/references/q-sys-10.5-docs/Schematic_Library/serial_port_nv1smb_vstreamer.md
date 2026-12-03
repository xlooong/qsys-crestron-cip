# Serial Port (NV-21-HU)

> 来源：https://help.qsys.com/Content/Schematic_Library/serial_port_nv1smb_vstreamer.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

The NV-21-HU includes an RS-232 connection for extension of Q-SYS Control to third-party devices, such as projectors, TVs, and A/V receivers. You can control and read from these devices using Lua script from a Q-SYS scripting component.

**Tip:** To learn about scripting in Q-SYS, see Control Scripting.

#### RS-232 Connection

The Serial Port component represents the RS-232 serial connection pins on the rear of the NV-21-HU.

**Note:** On the NV-21-HU, the RS-232 uses the black 3-pin Euro connector.

![](https://help.qsys.com/Content/Resources/Images/NV-21-HU/NV-21-HU_Rs232_Pins.png)

| Pin | Description |
|---|---|
| TX | Transmit pin. Connect this pin to the RX (receive) pin on the other device. |
| RX | Receive pin. Connect this pin to the TX (transmit) pin on the other device. |
| Ground | Earth ground reference for GPIO input and RS-232 connections. |

#### Inputs and Outputs

The Serial Port component represents the **RS 232** connector on the rear of the NV-21-HU.

### Input Pins

This component has no input pins.

### Output Pins

#### Serial Port

Connect this pin to the Serial Input pin of a Q-SYS scripting component, such as Block Controller, Text Controller, or Control Script. You must configure these components for serial communication.

#### Properties

**Tip:** For additional properties that are not listed, refer to the Properties Panel help topic for more information.

The Serial Port has no unique Properties. See the AV I/O (NV-21-HU) for Network Video Endpoint Properties.

#### Controls

#### TX Bytes

Displays a running total of the number of transmitted bytes of data.

#### RX Bytes

Displays a running total of the number of received bytes of data.

#### Reset

Click to reset the TX Bytes and RX Bytes counters to zero.

#### Control Pins

| Pin Name | Value | String | Position | Pins Available |
|---|---|---|---|---|
| Receive Bytes | (text) | (text) | (text) | Output |
| Reset | (trigger) | (trigger) | (trigger) | Input/Output |
| Transmit Bytes | (text) | (text) | (text) | Output |
