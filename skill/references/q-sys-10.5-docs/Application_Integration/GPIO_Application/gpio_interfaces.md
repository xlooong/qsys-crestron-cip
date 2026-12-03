# GPIO Interface

> 来源：https://help.qsys.com/Content/Application_Integration/GPIO_Application/gpio_interfaces.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

The General Purpose Input Output (GPIO) interface is used to integrate Q-SYS with custom or third-party controls. The GPIO allows you to control external hardware and certain aspects of Q-SYS using external hardware.

## Relay and Dry-Contact Outputs

In addition to logic-level GPIO pins, several Q SYS devices provide isolated dry-contact relay outputs for controlling external equipment that expects a simple contact closure. These relays are voltage-free contacts (NO / C / NC) and do not supply power; they are intended to switch external low-voltage control circuits (for example, screen, blind, power sequencer, or other contact closure inputs).

Dry-contact relay outputs are available on:

- Core510i – GPIO relay pins: RNO / RNC / RC, 30 V, 1 A.
- DCIO / DCIO-H – 4 relay outputs.
- CX-Q, CXD-Q, DPA-Q – amplifier GPIO relay block: RELAY NO / COM /NC.
- MPA-Q – amplifier 4 GPIs and 2 relay outputs on a 12-pin Euro connector: NO, C, NC per relay.
- QIO-LVR4 – 4 relay outputs on a 12-pin Euro connector: NO, C, NC per relay.

Use these relay contacts when you need a voltage-free contact closure interface, rather than a powered or logic-level GPIO output.

#### GPIO (Core 510i)

#### GPIO DA-15 Connector Pinout

![](https://help.qsys.com/Content/Resources/Images/DA15_connector.png)

| DB-15 Pin # | Signal Name | Signal Type | Description |
|---|---|---|---|
| ✓1 | RNO | Relay Contact | Relay Normally Open 1 |
| ✓2 | RNC | Relay Contact | Relay Normally Closed 1 |
| ✓3 | GPIO-1 | Normal Current | Configurable 2 |
| ✓4 | GPIO-3 | Normal Current | Configurable |
| ✓5 | Power | Power | +12 VDC |
| ✓6 | GPIO-5 | High Current | Configurable |
| ✓7 | GPIO-7 | High Current | Configurable |
| ✓8 | GND | Ground | Ground |
| ✓9 | RC | Relay Common | Relay Common 1 |
| ✓10 | GND | Ground | Ground |
| ✓11 | GPIO-2 | Normal Current | Configurable |
| ✓12 | GPIO-4 | Normal Current | Configurable |
| ✓13 | Power | Power | +12 VDC |
| ✓14 | GPIO-6 | High Current | Configurable |
| ✓15 | GPIO-8 | High Current | Configurable |
| 1. The GPIO Relay is controlled in a Q-SYS Design. 2. When Using a Word Clock. The GPIO input impedance is much higher than what would normally be required to terminate a word clock signal. QSC recommends using a termination resistor between pin 3 and ground (pin 8 or 10). The resistor value should match the cable impedance. If the cable impedance is unknown, use 75 Ohm. Refer to the GPIO component for more information about external clocks. | 1. The GPIO Relay is controlled in a Q-SYS Design. 2. When Using a Word Clock. The GPIO input impedance is much higher than what would normally be required to terminate a word clock signal. QSC recommends using a termination resistor between pin 3 and ground (pin 8 or 10). The resistor value should match the cable impedance. If the cable impedance is unknown, use 75 Ohm. Refer to the GPIO component for more information about external clocks. | 1. The GPIO Relay is controlled in a Q-SYS Design. 2. When Using a Word Clock. The GPIO input impedance is much higher than what would normally be required to terminate a word clock signal. QSC recommends using a termination resistor between pin 3 and ground (pin 8 or 10). The resistor value should match the cable impedance. If the cable impedance is unknown, use 75 Ohm. Refer to the GPIO component for more information about external clocks. | 1. The GPIO Relay is controlled in a Q-SYS Design. 2. When Using a Word Clock. The GPIO input impedance is much higher than what would normally be required to terminate a word clock signal. QSC recommends using a termination resistor between pin 3 and ground (pin 8 or 10). The resistor value should match the cable impedance. If the cable impedance is unknown, use 75 Ohm. Refer to the GPIO component for more information about external clocks. |

#### Specifications

| Name | Normal Current Pins | High Current Pins |
|---|---|---|
| Maximum Input Range | 0 V to 32 V | 0 V to 32 V |
| Analog Input Range | 0 V to 24 V | 0 V to 24 V |
| Digital Input, Low | 0.8 V maximum | 0.8 V maximum |
| Digital Input, High | 2.0 V minimum | 2.0 V minimum |
| Digital Output, Low | 0.4 V maximum | 0.4 V maximum |
| Digital Output, High | 2.4 V minimum, 3.3 V maximum | 2.4 V minimum, 3.3 V maximum |
| Digital Output Impedance | 1 k ohm | 1 k ohm |
| High Current Output, Low | N / A | 0.4 V maximum |
| High Current Output, High | N / A | 11 V minimum, 13 V maximum |
| High Current Output sink | 280 mA | 280 mA |
| High Current Output source | N / A | 280 mA |

| Specifications | Specifications | Specifications |
|---|---|---|
| Relay Pins | Maximum Voltage, relative to Ground | 30 V |
| Relay Pins | Maximum Current through Relay | 1 Amp |
| Power Pins | Output Voltage | 11 V min 13 V max |
| Power Pins | Maximum Output Current | 400 mA |
| All Power and High Current pins combined | Maximum Source Current | 400 mA |
| All GPIO Pins 1 through 8 combined | Maximum Sink Current | 1 A using 1 GND pin 2 A using 2 GND pins |

For more information on its properties, please visit GPIO (Core 510i).

#### GPIO (CX-Q, CXD-Q, DPA-Q Series)

| Connector Pin | GPIO# and Function | Specification | 16-pin Euro Style Connector |
|---|---|---|---|
| ✓1 | 3.3 V | 100 mA max (power cycle to reset current limiting IC) | [图](https://help.qsys.com/Content/Resources/Images/GPIO_Connector_16_pin_Euro.png) |
| ✓2 | GPIO 1 | 5mA in/out, 3.3V max, 127 Ohm resistor in series | [图](https://help.qsys.com/Content/Resources/Images/GPIO_Connector_16_pin_Euro.png) |
| ✓3 | GPIO 2 | 5mA in/out, 3.3V max, 127 Ohm resistor in series | [图](https://help.qsys.com/Content/Resources/Images/GPIO_Connector_16_pin_Euro.png) |
| ✓4 | GND | Ground | [图](https://help.qsys.com/Content/Resources/Images/GPIO_Connector_16_pin_Euro.png) |
| ✓5 | GPIO 3 | 5mA in/out, 3.3V max, 127 Ohm resistor in series | [图](https://help.qsys.com/Content/Resources/Images/GPIO_Connector_16_pin_Euro.png) |
| ✓6 | GPIO 4 | 5mA in/out, 3.3V max, 127 Ohm resistor in series | [图](https://help.qsys.com/Content/Resources/Images/GPIO_Connector_16_pin_Euro.png) |
| ✓7 | GND | Ground | [图](https://help.qsys.com/Content/Resources/Images/GPIO_Connector_16_pin_Euro.png) |
| ✓8 | GPIO 5 | 18mA in/out max, 3.3V max, 127 Ohm resistor in series | [图](https://help.qsys.com/Content/Resources/Images/GPIO_Connector_16_pin_Euro.png) |
| ✓9 | RELAY NO | Relay Normally Open | [图](https://help.qsys.com/Content/Resources/Images/GPIO_Connector_16_pin_Euro.png) |
| ✓10 | RELAY COM | Relay Common | [图](https://help.qsys.com/Content/Resources/Images/GPIO_Connector_16_pin_Euro.png) |
| ✓11 | RELAY NC | Relay Normally Closed | [图](https://help.qsys.com/Content/Resources/Images/GPIO_Connector_16_pin_Euro.png) |
| ✓12 | GND | Ground | [图](https://help.qsys.com/Content/Resources/Images/GPIO_Connector_16_pin_Euro.png) |
| ✓13 | GPIO 6 | 18mA in/out max, 3.3V max, 127 Ohm resistor in series | [图](https://help.qsys.com/Content/Resources/Images/GPIO_Connector_16_pin_Euro.png) |
| ✓14 | GPIO 7 | 18mA in/out max, 3.3V max, 127 Ohm resistor in series | [图](https://help.qsys.com/Content/Resources/Images/GPIO_Connector_16_pin_Euro.png) |
| ✓15 | GND | Ground | [图](https://help.qsys.com/Content/Resources/Images/GPIO_Connector_16_pin_Euro.png) |
| ✓16 | GPIO 8 | 18mA in/out max, 3.3V max, 127 Ohm resistor in series | [图](https://help.qsys.com/Content/Resources/Images/GPIO_Connector_16_pin_Euro.png) |

For more information on its properties, please visit GPIO (CX-Q, CXD-Q, and DPA-Q Series).

#### GPIO (MPA-Q Series)

| Connector Pin | GPIs and Relays | Specification | 12-pin Euro Style Connector |
|---|---|---|---|
| [图](https://help.qsys.com/Content/Application_Integration/GPIO_Application/Resources/Images/MPA-Q_GPI_and_Relay_image_arrow.png) | GND | Ground | [图](https://help.qsys.com/Content/Application_Integration/GPIO_Application/Resources/Images/Pin_Connections.png) |
| ✓1 | GPI 1 | 3.3V max, 127Ω resistor in series | [图](https://help.qsys.com/Content/Application_Integration/GPIO_Application/Resources/Images/Pin_Connections.png) |
| ✓2 | GPI 2 | 3.3V max, 127Ω resistor in series | [图](https://help.qsys.com/Content/Application_Integration/GPIO_Application/Resources/Images/Pin_Connections.png) |
| ✓3 | GPI 3 | 3.3V max, 127Ω resistor in series | [图](https://help.qsys.com/Content/Application_Integration/GPIO_Application/Resources/Images/Pin_Connections.png) |
| ✓4 | GPI 4 | 3.3V max, 127Ω resistor in series | [图](https://help.qsys.com/Content/Application_Integration/GPIO_Application/Resources/Images/Pin_Connections.png) |
| [图](https://help.qsys.com/Content/Application_Integration/GPIO_Application/Resources/Images/MPA-Q_GPI_and_Relay_image_arrow.png) | GND | Ground | [图](https://help.qsys.com/Content/Application_Integration/GPIO_Application/Resources/Images/Pin_Connections.png) |
| ✓5 | NO | Relay Normally Open | [图](https://help.qsys.com/Content/Application_Integration/GPIO_Application/Resources/Images/Pin_Connections.png) |
| ✓5 | C | Relay Common | [图](https://help.qsys.com/Content/Application_Integration/GPIO_Application/Resources/Images/Pin_Connections.png) |
| ✓5 | NC | Relay Normally Closed | [图](https://help.qsys.com/Content/Application_Integration/GPIO_Application/Resources/Images/Pin_Connections.png) |
| ✓6 | NO | Relay Normally Open | [图](https://help.qsys.com/Content/Application_Integration/GPIO_Application/Resources/Images/Pin_Connections.png) |
| ✓6 | C | Relay Common | [图](https://help.qsys.com/Content/Application_Integration/GPIO_Application/Resources/Images/Pin_Connections.png) |
| ✓6 | NC | Relay Normally Closed | [图](https://help.qsys.com/Content/Application_Integration/GPIO_Application/Resources/Images/Pin_Connections.png) |

For more information on its properties, please visit GPIO (MPA-Q).

#### GPIO (SPA-Qf Series)

| Connector Pin | GPIO # and Function | Specification | 6-pin Euro Style Connector |
|---|---|---|---|
| [图](https://help.qsys.com/Content/Resources/Images/Hardware/Network_Amps/SPA-Qf_Series/SPA-Qf_GPIO_Power.png) | 3.3V | 100 mA max (power cycle to reset current limiting) | [图](https://help.qsys.com/Content/Resources/Images/Hardware/Network_Amps/SPA-Qf_Series/SPA-Qf_GPIO_Interface.png) |
| ✓1 | GPIO 1 | 5mA in/out, 3.3V max, 127Ω resistor in series | [图](https://help.qsys.com/Content/Resources/Images/Hardware/Network_Amps/SPA-Qf_Series/SPA-Qf_GPIO_Interface.png) |
| ✓2 | GPIO 2 | 5mA in/out, 3.3V max, 127Ω resistor in series | [图](https://help.qsys.com/Content/Resources/Images/Hardware/Network_Amps/SPA-Qf_Series/SPA-Qf_GPIO_Interface.png) |
| ✓3 | GPIO 3 | 5mA in/out, 3.3V max, 127Ω resistor in series | [图](https://help.qsys.com/Content/Resources/Images/Hardware/Network_Amps/SPA-Qf_Series/SPA-Qf_GPIO_Interface.png) |
| ✓4 | GPIO 4 | 5mA in/out, 3.3V max, 127Ω resistor in series | [图](https://help.qsys.com/Content/Resources/Images/Hardware/Network_Amps/SPA-Qf_Series/SPA-Qf_GPIO_Interface.png) |
| [图](https://help.qsys.com/Content/Resources/Images/Hardware/Network_Amps/SPA-Qf_Series/SPA-Qf_GPIO_Ground.png) | GND | Ground | [图](https://help.qsys.com/Content/Resources/Images/Hardware/Network_Amps/SPA-Qf_Series/SPA-Qf_GPIO_Interface.png) |

For more information on its properties, please visit GPIO (SPA-Qf Series).

#### GPIO (Core 24f, I/O-Core 24f, Core 8 Flex)

| Connector Pin | GPIO # and Function | Specification | 10-pin Euro Style Connector |
|---|---|---|---|
| [图](https://help.qsys.com/Content/Resources/Images/Hardware/Network_Amps/SPA-Qf_Series/SPA-Qf_GPIO_Power.png) | 12V | 200 mA max (power cycle to reset current limiting) | [图](https://help.qsys.com/Content/Resources/Images/Core8Flex/Core8Flex_GPIO_Pins.png) |
| ✓1 | GPIO 1 | 5mA in/out, 3.3V max, 127Ω resistor in series | [图](https://help.qsys.com/Content/Resources/Images/Core8Flex/Core8Flex_GPIO_Pins.png) |
| ✓2 | GPIO 2 | 5mA in/out, 3.3V max, 127Ω resistor in series | [图](https://help.qsys.com/Content/Resources/Images/Core8Flex/Core8Flex_GPIO_Pins.png) |
| ✓3 | GPIO 3 | 5mA in/out, 3.3V max, 127Ω resistor in series | [图](https://help.qsys.com/Content/Resources/Images/Core8Flex/Core8Flex_GPIO_Pins.png) |
| ✓4 | GPIO 4 | 5mA in/out, 3.3V max, 127Ω resistor in series | [图](https://help.qsys.com/Content/Resources/Images/Core8Flex/Core8Flex_GPIO_Pins.png) |
| ✓5 | GPIO 5 | 5mA in/out, 3.3V max, 127Ω resistor in series | [图](https://help.qsys.com/Content/Resources/Images/Core8Flex/Core8Flex_GPIO_Pins.png) |
| ✓6 | GPIO 6 | 5mA in/out, 3.3V max, 127Ω resistor in series | [图](https://help.qsys.com/Content/Resources/Images/Core8Flex/Core8Flex_GPIO_Pins.png) |
| ✓7 | GPIO 7 | 5mA in/out, 3.3V max, 127Ω resistor in series | [图](https://help.qsys.com/Content/Resources/Images/Core8Flex/Core8Flex_GPIO_Pins.png) |
| ✓8 | GPIO 8 | 5mA in/out, 3.3V max, 127Ω resistor in series | [图](https://help.qsys.com/Content/Resources/Images/Core8Flex/Core8Flex_GPIO_Pins.png) |
| [图](https://help.qsys.com/Content/Resources/Images/Hardware/Network_Amps/SPA-Qf_Series/SPA-Qf_GPIO_Ground.png) | GND | Ground | [图](https://help.qsys.com/Content/Resources/Images/Core8Flex/Core8Flex_GPIO_Pins.png) |

For more information on its properties, please visit GPIO In (Core 8 Flex , Core 24f, and I/O-Core 24f) and GPIO Out (Core 8 Flex , Core 24f, and I/O-Core 24f).

#### GPIO (Core 110f v1, I/O-Core 110f, Core 110c)

| Connector Pin | GPIO # and Function | Specification | 10-pin Euro Style Connector |
|---|---|---|---|
| [图](https://help.qsys.com/Content/Resources/Images/Hardware/Network_Amps/SPA-Qf_Series/SPA-Qf_GPIO_Power.png) | 12V | 200 mA max (power cycle to reset current limiting) | [图](https://help.qsys.com/Content/Resources/Images/Core110f/Core110f_GPIO_Pins.png) |
| ✓1 | GPIO 1 | Configurable: Inputs (potentiometers) or Outputs (relays, LEDs); 3.3V Logic | [图](https://help.qsys.com/Content/Resources/Images/Core110f/Core110f_GPIO_Pins.png) |
| ✓2 | GPIO 2 | Configurable: Inputs (potentiometers) or Outputs (relays, LEDs); 3.3V Logic | [图](https://help.qsys.com/Content/Resources/Images/Core110f/Core110f_GPIO_Pins.png) |
| ✓3 | GPIO 3 | Configurable: Inputs (potentiometers) or Outputs (relays, LEDs); 3.3V Logic | [图](https://help.qsys.com/Content/Resources/Images/Core110f/Core110f_GPIO_Pins.png) |
| ✓4 | GPIO 4 | Configurable: Inputs (potentiometers) or Outputs (relays, LEDs); 3.3V Logic | [图](https://help.qsys.com/Content/Resources/Images/Core110f/Core110f_GPIO_Pins.png) |
| ✓5 | GPIO 5 | Configurable: Inputs (potentiometers) or Outputs (relays, LEDs); 3.3V Logic | [图](https://help.qsys.com/Content/Resources/Images/Core110f/Core110f_GPIO_Pins.png) |
| ✓6 | GPIO 6 | Configurable: Inputs (potentiometers) or Outputs (relays, LEDs); 3.3V Logic | [图](https://help.qsys.com/Content/Resources/Images/Core110f/Core110f_GPIO_Pins.png) |
| ✓7 | GPIO 7 | Configurable: Inputs (potentiometers) or Outputs (relays, LEDs); 3.3V Logic | [图](https://help.qsys.com/Content/Resources/Images/Core110f/Core110f_GPIO_Pins.png) |
| ✓8 | GPIO 8 | Configurable: Inputs (potentiometers) or Outputs (relays, LEDs); 3.3V Logic | [图](https://help.qsys.com/Content/Resources/Images/Core110f/Core110f_GPIO_Pins.png) |
| [图](https://help.qsys.com/Content/Resources/Images/Hardware/Network_Amps/SPA-Qf_Series/SPA-Qf_GPIO_Ground.png) | GND | Ground | [图](https://help.qsys.com/Content/Resources/Images/Core110f/Core110f_GPIO_Pins.png) |

For more information on its properties, please visit GPIO In (Core 110f, I/O-Core 110f, Core 110c) and GPIO Out (Core 110f, I/O-Core 110f, Core 110c).

#### GPIO (NV-32-H)

**Note:** The RS-232 and GPIO IN pins share a 5-pin Euro connector. You can use both connection types simultaneously.

| Connector Pin | GPIO # and Function | Specification | RS-232 5-pin Euro Connector |
|---|---|---|---|
| ✓1 | GPIO 1 | Digital Input (TTL 3.3 V) | [图](https://help.qsys.com/Content/Resources/Images/NV-32-H/GPIO_IN_RS-232.png) |
| ✓2 | GPIO 2 | Digital Input (TTL 3.3 V) | [图](https://help.qsys.com/Content/Resources/Images/NV-32-H/GPIO_IN_RS-232.png) |
| ✓3 | TX | Digital Output (TTL 3.3 V) | [图](https://help.qsys.com/Content/Resources/Images/NV-32-H/GPIO_IN_RS-232.png) |
| ✓4 | RX | Digital Output (TTL 3.3 V) | [图](https://help.qsys.com/Content/Resources/Images/NV-32-H/GPIO_IN_RS-232.png) |
| [图](https://help.qsys.com/Content/Resources/Images/Hardware/Network_Amps/SPA-Qf_Series/SPA-Qf_GPIO_Ground.png) | GND | Ground | [图](https://help.qsys.com/Content/Resources/Images/NV-32-H/GPIO_IN_RS-232.png) |

The GPIO In component represents the GPIO IN connection pins on the rear of the NV-32-H. Use one of the included 5-pin Euro connectors. For more information on its properties, please visit GPIO In (NV-32-H) and GPIO Out (NV-32-H).

#### GPIO (QIO-GP8x8, QIO-FLEX4A, QIO-LVR4)

#### QIO-GP8x8

The GPIO In component represents the GPIO INPUTS connection pins on the rear of the QIO-GP8x8. Use one of the included 10-position black Euro connectors.

| Connector Pin | GPIO # and Function | Specification | 10-pin Euro Style Connector |
|---|---|---|---|
| [图](https://help.qsys.com/Content/Resources/Images/Hardware/Network_Amps/SPA-Qf_Series/SPA-Qf_GPIO_Power.png) | 12V | 200 mA max (power cycle to reset current limiting) | [图](https://help.qsys.com/Content/Resources/Images/QIO/QIO-GP8x8_GPIO_Pins.png) |
| ✓1 | GPIO 1 | 0-24 V analog input or contact | [图](https://help.qsys.com/Content/Resources/Images/QIO/QIO-GP8x8_GPIO_Pins.png) |
| ✓2 | GPIO 2 | 0-24 V analog input or contact | [图](https://help.qsys.com/Content/Resources/Images/QIO/QIO-GP8x8_GPIO_Pins.png) |
| ✓3 | GPIO 3 | 0-24 V analog input or contact | [图](https://help.qsys.com/Content/Resources/Images/QIO/QIO-GP8x8_GPIO_Pins.png) |
| ✓4 | GPIO 4 | 0-24 V analog input or contact | [图](https://help.qsys.com/Content/Resources/Images/QIO/QIO-GP8x8_GPIO_Pins.png) |
| ✓5 | GPIO 5 | 0-24 V analog input or contact | [图](https://help.qsys.com/Content/Resources/Images/QIO/QIO-GP8x8_GPIO_Pins.png) |
| ✓6 | GPIO 6 | 0-24 V analog input or contact | [图](https://help.qsys.com/Content/Resources/Images/QIO/QIO-GP8x8_GPIO_Pins.png) |
| ✓7 | GPIO 7 | 0-24 V analog input or contact | [图](https://help.qsys.com/Content/Resources/Images/QIO/QIO-GP8x8_GPIO_Pins.png) |
| ✓8 | GPIO 8 | 0-24 V analog input or contact | [图](https://help.qsys.com/Content/Resources/Images/QIO/QIO-GP8x8_GPIO_Pins.png) |
| [图](https://help.qsys.com/Content/Resources/Images/Hardware/Network_Amps/SPA-Qf_Series/SPA-Qf_GPIO_Ground.png) | GND | Ground | [图](https://help.qsys.com/Content/Resources/Images/QIO/QIO-GP8x8_GPIO_Pins.png) |

#### QIO-FLEX4A

The GPIO In component represents the GPIO INPUTS connection pins on the rear of the QIO-FLEX4A. Use one of the included 14-position black Euro connectors.

| Connector Pin | GPIO # and Function | Specification | 14-pin Euro Style Connector |
|---|---|---|---|
| [图](https://help.qsys.com/Content/Resources/Images/Hardware/Network_Amps/SPA-Qf_Series/SPA-Qf_GPIO_Power.png) | 12V | 200 mA max (power cycle to reset current limiting) | [图](https://help.qsys.com/Content/Resources/Images/FLEX4A-GPIO.png) |
| ✓1 | GPIO In 1 | Input, 0-24 V analog input or contact | [图](https://help.qsys.com/Content/Resources/Images/FLEX4A-GPIO.png) |
| ✓2 | GPIO In 2 | Input, 0-24 V analog input or contact | [图](https://help.qsys.com/Content/Resources/Images/FLEX4A-GPIO.png) |
| ✓3 | GPIO In 3 | Input, 0-24 V analog input or contact | [图](https://help.qsys.com/Content/Resources/Images/FLEX4A-GPIO.png) |
| ✓4 | GPIO In 4 | Input, 0-24 V analog input or contact | [图](https://help.qsys.com/Content/Resources/Images/FLEX4A-GPIO.png) |
| ✓1 | GPIO Out 1 | Digital Output (TTL 3.3V) | [图](https://help.qsys.com/Content/Resources/Images/FLEX4A-GPIO.png) |
| ✓2 | GPIO Out 2 | Digital Output (TTL 3.3V) | [图](https://help.qsys.com/Content/Resources/Images/FLEX4A-GPIO.png) |
| ✓3 | GPIO Out 3 | Digital Output (TTL 3.3V) | [图](https://help.qsys.com/Content/Resources/Images/FLEX4A-GPIO.png) |
| ✓4 | GPIO Out 4 | Digital Output (TTL 3.3V) | [图](https://help.qsys.com/Content/Resources/Images/FLEX4A-GPIO.png) |
| ✓5 | GPIO Out 5 | Digital Output (TTL 3.3V) | [图](https://help.qsys.com/Content/Resources/Images/FLEX4A-GPIO.png) |
| ✓6 | GPIO Out 6 | Digital Output (TTL 3.3V) | [图](https://help.qsys.com/Content/Resources/Images/FLEX4A-GPIO.png) |
| ✓7 | GPIO Out 7 | Digital Output (TTL 3.3V) | [图](https://help.qsys.com/Content/Resources/Images/FLEX4A-GPIO.png) |
| ✓8 | GPIO Out 8 | Digital Output (TTL 3.3V) | [图](https://help.qsys.com/Content/Resources/Images/FLEX4A-GPIO.png) |
| [图](https://help.qsys.com/Content/Resources/Images/Hardware/Network_Amps/SPA-Qf_Series/SPA-Qf_GPIO_Ground.png) | GND | Ground | [图](https://help.qsys.com/Content/Resources/Images/FLEX4A-GPIO.png) |

#### QIO-LVR4

| Connector Pin | Description | Specification | 12-pin, 3.5 mm Euro Connector |
|---|---|---|---|
| ✓1 | Relay 1 Normally Closed | 30 V AC/DC at 1A | [图](https://help.qsys.com/Content/Resources/Images/QIO/QIOLVR4.png) |
| ✓2 | Relay 1 Contact | 30 V AC/DC at 1 A | [图](https://help.qsys.com/Content/Resources/Images/QIO/QIOLVR4.png) |
| ✓3 | Relay 1 Normally Closed | 30 V AC/DC at 1 A | [图](https://help.qsys.com/Content/Resources/Images/QIO/QIOLVR4.png) |
| ✓4 | Relay 2 Normally Open | 30 V AC/DC at 1 A | [图](https://help.qsys.com/Content/Resources/Images/QIO/QIOLVR4.png) |
| ✓5 | Relay 2 Contact | 30 V AC/DC at 1 A | [图](https://help.qsys.com/Content/Resources/Images/QIO/QIOLVR4.png) |
| ✓6 | Relay 2 Normally Closed | 30 V AC/DC at 1 A | [图](https://help.qsys.com/Content/Resources/Images/QIO/QIOLVR4.png) |
| ✓7 | Relay 3 Normally Open | 30 V AC/DC at 1 A | [图](https://help.qsys.com/Content/Resources/Images/QIO/QIOLVR4.png) |
| ✓8 | Relay 3 Contact | 30 V AC/DC at 1 A | [图](https://help.qsys.com/Content/Resources/Images/QIO/QIOLVR4.png) |
| ✓9 | Relay 3 Normally Closed | 30 V AC/DC at 1 A | [图](https://help.qsys.com/Content/Resources/Images/QIO/QIOLVR4.png) |
| ✓10 | Relay 4 Normally Open | 30 V AC/DC at 1 A | [图](https://help.qsys.com/Content/Resources/Images/QIO/QIOLVR4.png) |
| ✓11 | Relay 4 Contact | 30 V AC/DC at 1 A | [图](https://help.qsys.com/Content/Resources/Images/QIO/QIOLVR4.png) |
| ✓12 | Relay 4 Normally Closed | 30 V AC/DC at 1 A | [图](https://help.qsys.com/Content/Resources/Images/QIO/QIOLVR4.png) |

For more information on its properties, please visit GPIO In (QIO Devices) and GPIO Out (QIO Series)
