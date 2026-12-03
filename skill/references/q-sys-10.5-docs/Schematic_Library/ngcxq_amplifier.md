# Amp Output (MPA-Q)

> 来源：https://help.qsys.com/Content/Schematic_Library/ngcxq_amplifier.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

Use the Amp Output component to send digital audio over Q-LAN to the MPA-Q output channels, where it is converted to analog audio and then amplified. This component provides the inputs to the output stage of the amplifier.

The analog audio input to the Line Inputs on the rear of the amplifier is converted to digital audio and sent to the Mic/Line Input (CX-Q, CXD-Q, DPA-Q Series) component via Q‑LAN. Use the Amp Output control panel for telemetry, as well as amplifier control of On / Standby, Mute, and Gain. The same controls are available on the amplifier's front panel.

#### Inputs and Outputs

### Inputs

The inputs are digital audio from any appropriate component within Q-SYS Designer. There can be from one to four inputs (four channel models) or two to eight inputs (eight channel models) and is dependent on the FAST configuration. The eight channel models have two sets of four channels.

### Outputs

The outputs are digital audio connecting to loudspeaker components.

#### 70V, 100V Mode

Network amplifiers are capable of supplying 70V or 100V outputs. To use this mode, you must connect an appropriate loudspeaker component to the Amp Output component. For QSC loudspeaker components capable of using 70V or 100V, set the Mode Property of the loudspeaker component to either 70V or 100V. Q-SYS sets the amplifier to this mode when the design is deployed.

In addition, when an amplifier is set to either 70V or 100V mode, a 50 Hz high-pass filter is automatically added in line to protect the loudspeakers.

#### Properties

Refer to the Status (MPA-Q) component topic.

#### Controls

## Amplifier Status

### Status

Component status is conveyed with the Status LED and Status box, which uses both color and text to indicate the current condition:

- **OK (0)**: The device is functioning normally.
- **Compromised (1)**: The device is functioning, but a non-fatal problem exists. Refer to the Status box for details.
- **Fault (2)**: The device is malfunctioning or is not properly configured. Refer to the Status box for details.
- **Not Present (3)**: If applicable to the device, this status appears when the device is not connected to the network and its Is Required component property is set to 'No'. This status also appears if the device component's Dynamically Paired property is set to 'Yes', pairing has not been assigned in Core Manager, and the device component's Is Required property is set to 'Yes'. See Dynamic Pairing.
- **Unknown (3)**: This status appears during a Core reboot (for example, during a firmware update), or when a design is being uploaded to the Core and before it has started running.
- **Missing (4)**: The device cannot be discovered.
- **Initializing (5)**: The device is in the process of a firmware, patch, or configuration update, or the design is starting.

#### On / Standby

Toggles the amplifier from Standby to Power On and back. See Amplifier Power Modes.

#### Mute All

Mutes all channels of the amplifier. Once Mute All is engaged, you must use the Mute All button to unmute the channels. The individual channel Mute is disabled while the Mute All is engaged. See Amplifier Power Modes.

#### Power Meters

This will either show or hide power meters depending if the button is enabled or disabled.

#### Front Panel

This is an inactive area. Instead, it is displaying the items associated to the front panel below it: Gain Lock, Mute Lock, and Disabled.

#### Gain Lock

Disables the gain control on the front panel of the amplifier. (The gain controls in the Q-SYS Designer Software component are not disabled.)

#### Mute Lock

Disables the mute controls on the front panel of the amplifier. (The mute controls in the Q-SYS Designer Software component are not disabled.)

#### Disabled

After choosing to Save to Core & Run, with this mode enabled, the front panel will not show any LED's operating and the LCD screen will not work. Additionally, all buttons and the gain knob will be disabled. When any button is pressed, the signal and power LED's will flash 5 times to indicate that this mode is engaged. When the front panel is disabled, the Factory Reset pinhole button is still active.

#### PSU Temp

Temperature of the amplifier's power supply. Thresholds:

- 70° C triggers the Compromised state
- 82° C mutes all audio

#### V Rail 1

Internal amplifier voltage monitor. 147VDC +/- 5V typical.

#### V Rail 2

Internal amplifier voltage monitor. -147VDC +/- 5V typical.

#### Fans RPM

The fan speed varies based on the temperatures.

#### Meter Select

Selects either RMS or Peak for the five meters in all channels. Changing the meter type changes the meter readings on the Amp Output component and on the amplifier output gain meters.

#### Standalone (test button)

This control is available only in Standalone mode. Press this button to simulate Standalone mode. You will hear the audio that is played when the amplifier is in the Standalone Mode.

### Power Management

**Tip:** Use the PowerSave controls to reduce amplifier energy usage when input signals drop below the desired threshold level. PowerSave monitoring occurs at the input of the amplifier block. See Amplifier Power Modes.

#### AC Voltage

The AC Mains voltage, from 100 VAC to 240 VAC.

#### AC Current

The AC Mains current being drawn by the amplifier.

#### PowerSave Threshold

Select the input dB threshold below which the PowerSave Timeout is triggered, from -99.0dB to -50.0dB (-80.0dB is default).

#### PowerSave Timeout

Once the PowerSave Threshold has been reached, a timer counts down from this value, between 1 and 99 minutes (default is 10). At the end of the countdown, the amplifier goes into a reduced power mode to save energy.

#### Disable PowerSave

When toggled on, the amplifier will not go into PowerSave mode. PowerSave is enabled by default.

### Channel (A, B, C, D), (and E, F, G, H for eight channel) Status

#### Channel

The channel letters change based on the Channel Configuration selection in the Properties:

- Single channels = A (or B, C, D) ( 8CH E, F, G, H)
- Bridged channels = A+B (or C+D) (8CH E+F or G+H)

The default is four separate channels – A, B, C, D (and E, F, G, H for 8-channel).

#### Temp

Displays the temperature, in Centigrade, of the associated channel.

#### PowerSave

LED will illuminate if PowerSave is enabled. PowerSave is enabled by default.

#### DAC Limit

Red LED indicating that signal to the D to A Converter is larger than can be reproduced and a limiter has been engaged to prevent clipping. This is an indication that the gain structure is not correct.

#### Short

Red LED indicating there is a short in the loudspeaker circuitry.

#### Gain

The Gain knob adjusts the digital gain of the associated output channels, from -100dB to 20dB (default is 0 dB).

#### Mute

Mutes the associated channel of the amplifier. This is linked to the Mute button on the amplifier itself.

#### Over Current

Red LED indicating an over current condition exists in the associated amplifier channel.

#### Protect

Red LED indicating that the channel is in Protect Mode. Usually due to attempting to drive too low an impedance for too long.

#### Limit

Red LED indicating that the amplifier is in the limiting mode. This occurs if the signal is driving the power, current, or voltage above the amplifier rated values or due to thermal limiting.

### Channel (A, B, C, D) Meter

These readings can be RMS or Peak depending on the Meter Select setting.

#### Input (dBFS)

Measures the digital input to the amplifier output channel, from -120 to 20.

#### Output (dBFS)

Measures the digital output to the amplifier output channel, from -120 to 20.

#### Voltage (V)

Measures the voltage of the amplifier / loudspeaker circuit, from 0 to 150.

#### Current (A)

Measures the current of the amplifier / loudspeaker circuit.

#### Power (W)

Measures the power of the amplifier / loudspeaker circuit.

#### Headroom (dB)

Measures the amount of headroom left before reaching the amplifier's maximum capabilities.

### Monitor

There is one Listen button and one Gain control for each channel.

#### Listen

The Listen button activates the Loudspeaker monitor for the associated channel.

#### Gain

The Gain knob controls the output gain to the Loudspeaker Monitor component, from -100 to 20dB.

### Standalone

Only visible when Standalone Mode is selected in the properties. There is one Mute button and one Gain control for each channel.

#### Mute

Mutes the output of the amplifier channel when in Standalone Mode.

#### Gain

Controls the Gain of the amplifier's output when in Standalone mode, from -100 to 20dB.

#### Control Pins

#### Amplifier

| Pin Name | Value | String | Position | Pins Available |
|---|---|---|---|---|
| AC Current | . nnn | . nnn A | - | Output |
| AC Main Voltage | 100 - 240 | 100V - 240V | 0V = 0 120V = .5 240V = 1.00 | Output |
| Disable Powersave | 0 1 | disabled enabled | 0 1 | Input / Output |
| Fan 1 Speed | nnnn | nnnn | - | Input / Output |
| Fan 2 Speed | nnnn | nnnn | - | Input / Output |
| Front Panel Disable | 0 1 | unmute mute | 0 1 | Input / Output |
| Mute All | 0 1 | unmute mute | 0 1 | Input / Output |
| On/Standby | 0 1 | Standby On | 0 1 | Input / Output |
| Peak/RMS Select | 0 1 | Peak RMS | 0 1 | Input / Output |
| PoE Active | 0 1 | false true | 0 1 | Input / Output |
| Power Supply Temperature | n | n °C | 0.000 1.000 | Output |
| Status | 0 1 2 3 4 | OK (green) Compromised (orange) Fault (red) Unknown (red) Updating (blue) | 0 0.250 0.500 0.750 1.00 | Output |
| V Rail 1 | 142 to 152 | 142V to 152V | 0.000 1.000 | Output |
| V Rail 2 | -142 to -152 | -142V to -152V | 0.000 1.000 | Output |

#### Channel (A, B, C, D) (and for 8-channel E, F, G, H)

| Pin Name | Value | String | Position | Pins Available |
|---|---|---|---|---|
| Amp Limiter Clipping | 0 1 | false true | 0 1 | Output |
| Amp Limiter Reduction | 0 to -40 | 0 dB to -40 dB | 0.000 1.000 | Output |
| Compromised | 0 1 | false true | 0 1 | Output |
| Current | 0 to 70 | 0 A to 70 A | 0.000 1.000 | Output |
| DAC Limit | 0 1 | false true | 0 1 | Output |
| Enable Signal Generator | 0 1 | disabled enabled | 0 1 | Input / Output |
| Fault | 0 1 | false true | 0 1 | Output |
| Gain | -100 to 20 | -100 dB to 20 dB | 0.000 1.000 | Input / Output |
| Input Clipping | 0 1 | false true | 0 1 | Output |
| Input Meter | -100 to 20 | -100 dB to 20 dB | 0.000 1.000 | Output |
| Listen Bus Active | 0 1 | disabled enabled | 0 1 | Input / Output |
| Listen Bus Gain | -100 to 20 | -100 dB to 20 dB | 0.000 1.000 | Input / Output |
| Mute | 0 1 | unmute mute | 0 1 | Input / Output |
| Output Clipping | 0 1 | false true | 0 1 | Output |
| Output Configuration | Text Field | Text Field | Text Field | Output |
| Output Meter | -100 to 20 | -100 dB to 20 dB | 0.000 1.000 | Output |
| Power | 0 to 10000 | 0 W to 10,000 W | 0.000 1.000 | Output |
| Power Clipping | 0 1 | false true | 0 1 | Output |
| Powersave Active | 0 1 | false true | 0 1 | Output |
| Short | 0 1 | false true | 0 1 | Output |
| Signal Generator Gain | -120 to 0 | -120 dB to 0 dB | 0.000 1.000 | Input / Output |
| Signal Generator Waveform | Text Field | Text Field | Text Field | Output |
| Sine Wave Frequency | 20.0 to 22,000 | 20.0 Hz to 22.0k Hz | 0.000 1.000 | Input / Output |
| Temperature | Text Field | Text Field | Text Field | Output |
| Voltage | 0 to 150 | V to 150 V | 0.000 1.000 | Output |
| Voltage Clipping | 0 1 | false true | 0 1 | Output |

#### Amplifier Power Modes

Consult this table to understand the behavior of the amplifier in each of its power modes.

| Mode | Amplifier Channel Switching | DSP | Main Power Supply | Description |
|---|---|---|---|---|
| On | Active | Active | Active | The amplifier is ready to deliver power. Amplifier output is actively switching. |
| POE | Not Active | Active | Not Active | The amplifier is powered only by POE. Amplifier output will be restored automatically when AC Mains power is restored. |
| PowerSave | Active (Individual Channel Basis) | Active | Active | This control stops individual amplifier outputs from switching. |
| Mute All | Not Active | Active | Active | This control stops all amplifier channels from switching. |
| Standby | Not Active | Not Active | Not Active | In this mode, some internal low voltage components are still powered. However, when the amplifier comes out of standby, a reboot of the DSP is required. |
| Off | Not Active | Not Active | Not Active | All components of the amplifier are off. |
