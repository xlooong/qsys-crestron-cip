# Signal Probe Component

> 来源：https://help.qsys.com/Content/Schematic_Library/probe.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

The Signal Probe is a tool you can attach to any audio output and measure the signal at that point using various other components such as a True Peak/RMS Meter, Responsalyzer, RTA - Band-Pass, and so on.

#### Inputs and Outputs

### Input Pins

This component does not have any input pins available.

### Output Pins

#### Output

Audio signal pins are represented by a (![](https://help.qsys.com/Content/Resources/Images/Pins/Audio.png)) circle, and traditional wiring is represented by a thin black line. You can use Signal Names on audio signal pins.

By default, the Signal Probe component only has one output pin available.

#### Properties

**Tip:** For additional properties that are not listed, refer to the Properties Panel help topic for more information.

### Signal Probe Properties

This component has no configurable properties.

#### Controls

#### Valid

Indicates if the connector the Signal Probe is connected to has a valid signal present or not.

#### Probe

In the Signal Probe Control Panel, click the Probe one time, then move it to the connector where you want to connect it and click that connector. The Probe is attached to that connector. To remove or move it, simply click the Probe and click in a blank area of the Schematic, or in the Signal Probe Control Panel, or a different connector.

#### Mute

Mutes the output signal of the Probe.

#### Gain (dB)

Sets the output Gain of the Probe.

#### Control Pins

| Pin Name | Value | String | Position | Pins Available |
|---|---|---|---|---|
| Gain | -100 to 20 | -100 dB to 20 dB | 0.000 to 1.00 | Input / Output |
| Mute | 0 1 | unmute mute | 0 1 | Input / Output |
| Valid | 0 1 | unmute mute | 0 1 | Output |
