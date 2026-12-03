# GPIO (MPA-Q)

> 来源：https://help.qsys.com/Content/Schematic_Library/ngcxq_gpio.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

This topic describes how to configure and control the General Purpose Input Output (GPIO) hardware interface for MPA-Q amplifiers in Q-SYS Designer.

The GPIO Controller is used to integrate Q-SYS with custom or third-party controls. Using the GPIO, Q-SYS can control external hardware and certain aspects of Q-SYS can be controlled by external hardware.

The GPIO Interface is physical hardware, and is represented in Q-SYS Designer by the GPIO component. There are eight configurable GPIO pins on the GPIO component. You can configure these pins to be Digital Inputs, Digital Outputs, Analog Inputs, or PWM Output. Refer to the Properties section in this topic for details.

To see GPIO interface information, Example Applications, and Behavior During Boot-up and Redeploy for your device, visit General Purpose Input Output (GPIO) Application.

#### Properties

**Tip:** For additional properties that are not listed, refer to the Properties Panel help topic for more information.

### MPA-Q Amplifier Properties

What you select in the Properties determines the use of that GPIO pin, unused, input, output, or clock.

#### GPIO Pin Selections

Digital Input (TTL 3.3 VDC)

Contact Closure Input

#### Channel Configuration

Select the configuration needed for your venue.

**Note:**  Eight-channel models have two sets of four channels for configuration (A B C D) and (E F G H).

- 4 Channel, A B C D
- 3 Channel, A B C+D Bridged
- 3 Channel, A+B Bridged C D
- 2 Channel, A+B Bridged C+D Bridged

Space between letters (A B C D) = single channels, "+" between letters (A+B) = bridged. When you make your selection, then run the design, the configuration is made available to the amplifier. Follow the instructions on the amplifier display.

#### Standalone Mode

Standalone Mode provides the capability to connect the inputs of an amplifier to the outputs when connection to the Core is lost. In addition you can boot the amplifier without a connection to the Core.

- Off – Turns Standalone Mode off.
- One-to-one – Each audio input is routed to its corresponding output Ch1 – Output A, Ch2 – Output B, Ch3 – Output C, Ch4 – Output D.
- One-to-all – Input Channel 1 is routed to all outputs.

#### Controls

The Controls are displayed in GPIO Pin number order, 1 through 6, from left to right in the Control Panel. For each control the Euro-style connector pin number is listed under the GPIO pin numbers. Refer to the GPIO Interface section in this topic.

#### Digital In (Indicator)

This LED lights when there is a Digital input of 1 (3.3 V TTL) present.

#### Relay Out

This toggle button changes position of the internal relay.

#### Control Pins

There is one control pin for each GPIO pin that has either Digital Input, Analog Input or Digital Output selected in the Properties. The GPIO Pins that have Unused will not have a Control Pin associated with it. For PWM there is a Duty and Invert for each PWM selected in the Properties, and one PWM Frequency for all of the PWM Outputs are selected in the Properties.

| Pin Name | Value | String | Position | Pins Available |
|---|---|---|---|---|
| Digital Input | 0 1 | false true | 0 1 | Output |
| Relay Out | 0 1.00 | false (normal) true (activated) | 0 1.00 | Input / Output |
