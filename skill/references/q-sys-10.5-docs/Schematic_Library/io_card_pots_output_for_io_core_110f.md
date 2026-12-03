# POTS Out (I/O-Core 110f)

> 来源：https://help.qsys.com/Content/Schematic_Library/io_card_pots_output_for_io_core_110f.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

The POTS Out component converts the processed digital signal to analog and provides software controls before and after the convertor. The output is sent to the POTS telephone system servicing the call.

#### Properties

**Tip:** For additional properties that are not listed, refer to the Properties Panel help topic for more information.

#### Controls

#### Line

#### Peak Line Level (dBm @600Ω)

Measures Peak Output level to the RJ11 output.

#### Digital

#### Peak Output Level (dBFS)

Measures the Digital Signal level prior to the D/A converter.

#### Clip

Red LED indicating if the signal is being clipped.

#### Clip Hold

Holds the clip indication until manually cleared.

#### Invert

Inverts the audio signal.

#### Mute

Mutes the digital audio signal.

**Note:** Note: Dialing is enabled regardless of the Mute state.

#### Gain

Controls the gain of the digital audio signal prior to the D/A converter.

#### Status

#### Status LED

This LED changes color to indicate the current status of the Core. See Status for the meanings of the various colors.

#### Status

Component status is conveyed with the Status LED and Status box, which uses both color and text to indicate the current condition:

- **OK (0)**: The device is functioning normally.
- **Compromised (1)**: The device is functioning, but a non-fatal problem exists. Refer to the Status box for details.
- **Fault (2)**: The device is malfunctioning or is not properly configured. Refer to the Status box for details.
- **Not Present (3)**: If applicable to the device, this status appears when the device is not connected to the network and its Is Required component property is set to 'No'. This status also appears if the device component's Dynamically Paired property is set to 'Yes', pairing has not been assigned in Core Manager, and the device component's Is Required property is set to 'Yes'. See Dynamic Pairing.
- **Unknown (3)**: This status appears during a Core reboot (for example, during a firmware update), or when a design is being uploaded to the Core and before it has started running.
- **Missing (4)**: The device cannot be discovered.
- **Initializing (5)**: The device is in the process of a firmware, patch, or configuration update, or the design is starting.

#### Control Pins

| Pin Name | Value | String | Position | Pins Available |
|---|---|---|---|---|
| Channel n | Channel n | Channel n | Channel n | Channel n |
| Clip | 0 1 | false true | 0 1 | Output |
| Clip Hold | 0 1 | false true | 0 1 | Input / Output |
| Gain | -100 to 20 | -100 dB to 20 dB | 0.000 to 1.00 | Input / Output |
| Invert | 0 1 | normal invert | 0 1 | Input / Output |
| Level (dBFS) | -100 to 20 | -100 dB to 20 dB | 0.000 to 1.00 | Output |
| Mute | 0 1 | unmute mute | 0 1 | Input / Output |
| Peak Line Level (dBm @ 600Ω) | -120 to 27 | -120 dB to 27 dB | 0.000 to 1.00 | Output |
| Status | Text | Text | Text | Output |
