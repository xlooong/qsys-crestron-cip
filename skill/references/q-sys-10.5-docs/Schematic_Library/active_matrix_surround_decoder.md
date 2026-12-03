# Active Matrix Surround Decoder

> 来源：https://help.qsys.com/Content/Schematic_Library/active_matrix_surround_decoder.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

Use the Active Matrix Surround Decoder to create a 4 channel output with Center and Surround for use with Lt / Rt encoded stereo surround content.

#### Schematic Example

In this example, an Active Matrix Surround Decoder is outputting the Lt / Rt / Center / Surround channels into the Amplifiers.

**Tip:** From top to bottom, the Active Matrix Surround Decoder reads: Left, Right, Center, Surround.

![](https://help.qsys.com/Content/Resources/Images/Cinema_Active-Matrix-Surround_Schematic.png)

#### Properties

**Tip:** For additional properties that are not listed, refer to the Properties Panel help topic for more information.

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

#### Processing

**Bypass**  When engaged, the processing of the Active Matrix Surround Decoder is bypassed.

#### Autobalance

**Enable** When enabled, the sound will be autobalanced .

**Current Balance** This field is not definable; instead, it is meant to inform you the Center Channel is being balanced depending on the input level of the Lt and Rt inputs.

#### Surround

**7 kHz LPF** When enabled, the Low-Pass Filter amplifies frequencies below 7 kHz and attenuates the frequencies above that set frequency.

**Modified B-Type NR** When enabled, Noise Reduction will be provided.

#### Control Pins

| Pin Name | Value | String | Position | Pins Available |
|---|---|---|---|---|
| Autobalance Enable | 0 1 | disabled enabled | 0 1 | Input / Output |
| Autobalance Level | N/A | text - lists C as Center Channel is balanced | N/A | Output |
| Bypass All Processing | 0 1 | disabled enabled | 0 1 | Input / Output |
| Status | N / A | text - lists status of decoder | N / A | Output |
| Surround B-Type NR Enable | 0 1 | disabled enabled | 0 1 | Input / Output |
| Surround LPF Enable | 0 1 | disabled enabled | 0 1 | Input / Output |
