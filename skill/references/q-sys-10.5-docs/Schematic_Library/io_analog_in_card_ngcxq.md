# Analog Input (MPA-Q)

> 来源：https://help.qsys.com/Content/Schematic_Library/io_analog_in_card_ngcxq.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

This topic covers the Analog Input component for the MPA-Q and network amplifiers.

#### Properties

**Tip:** For additional properties that are not listed, refer to the Properties Panel help topic for more information.

### MPA-Q Amplifier Properties

#### Is Network Redundant

Selecting Yes allows a device to maintain network connectivity even if one network path fails. If a network problem occurs, the secondary network takes over automatically.

#### Channel Configuration

Select the configuration needed for your venue.

**Note:** Eight-channel models have two sets of four channels for configuration.

- 4 Channel, A B C D
- 3 Channel, A B C+D Bridged
- 3 Channel, A+B Bridged C D
- 2 Channel, A+B Bridged C+D Bridged

Channel configurations are as follows:

- Space between letters (A B C D) = single channels,
- "+" between letters (A+B) = bridged.

When you make your selection, then run the design, the configuration is made available to the amplifier. Follow the instructions on the amplifier display.

#### Standalone Mode

**Off** – Turns Standalone Mode off.

**One-to-one** – Each audio input is routed to its corresponding output Ch1 – Output A, Ch2 – Output B, Ch3 – Output C, Ch4 – Output D.

**One-to-all** – Input Channel 1 is routed to all outputs.

**Note:** See the Standalone section below for details.

#### Controls

The controls for the **Amplifier Status** component, listed below, are divided into sections to match the Control Panel sections.

### Analog

#### Peak Input Level (dBFS)

Meters for each channel indicating the peak analog input level. The measurement is taken after the A/D converter, but before the Digital Gain. Use this meter in conjunction with the Max Input Level to obtain an input signal as close to 0 dBFS as possible without actually clipping.

#### Clip

Red LED indicating if the signal is being clipped.

#### Clip Hold

Holds the clip indication until manually cleared.

#### Preamp Sensitivity (dBu)

The maximum analog level, coming into the Analog Input, that can be converted without clipping. This level is typically set slightly higher than the source's output level, so that the Peak Input Level reads about 0 dBFS without actually clipping.

You can select the field and enter the value you want, or click and drag the number to the value.

Also known as Analog Sensitivity or Line Level Sensitivity.

### Digital

#### Invert

Toggle button to invert the digital output of Analog Input.

#### Mute

Toggle button to mute and unmute the output signal.

#### Gain (dB)

Controls the Gain of the digital output signal. Range is between -100 and 20 dB.

### Status

#### Status LED

This LED changes color to indicate the current status of the amplifier. See Status for the meanings of the various colors.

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

#### Amplifier

| Pin Name | Value | String | Position | Pins Available |
|---|---|---|---|---|
| Level (dBFS) | -100 to 20 | -100 dB to 20 dB | 0.000 1.000 | Input / Output |
| Status | 0 1 2 3 4 | OK (green) Compromised (orange) Fault (red) Unknown (red) Updating (blue) | 0 0.250 0.500 0.750 1.00 | Output |

#### Channel (A, B, C, D) (and for 8-channel E, F, G, H)

| Pin Name | Value | String | Position | Pins Available |
|---|---|---|---|---|
| Clip | 0 1 | false true | 0 1 | Output |
| Clip Hold | 0 1 | false true | 0 1 | Input / Output |
| Gain | -100 to 20 | -100 dB to 20 dB | 0.000 1.000 | Input / Output |
| Invert | 0 1 | normal invert | 0 1 | Input / Output |
| Mute | 0 1 | unmute mute | 0 1 | Input / Output |
| Preamp Sensitivity | +4 or +24 | +4dBu or +24dBu | 1.00 to 0 | Input / Output |

#### Amplifier Power Modes

Consult this table to understand the behavior of the amplifier in each of its power modes.

| Mode | Amplifier Channel Switching | DSP | Main Power Supply | Description |
|---|---|---|---|---|
| On | Active | Active | Active | The amplifier is ready to deliver power. Amplifier output is actively switching. |
| POE | Not Active | Active | Not Active | The amplifier is powered only by POE. Amplifier output will be restored automatically when AC Mains power is restored. |
| PowerSave | Active (Individual Channel Basis) | Active | Active | This control stops individual amplifier outputs from switching. |
| Mute All | Not Active | Active | Active | This control stops all amplifier channels from switching. |
| Standby | Not Active | Not Active | Not Active | In this mode, some internal low voltage components are still powered. |
| Off | Not Active | Not Active | Not Active | All components of the amplifier are off. |
