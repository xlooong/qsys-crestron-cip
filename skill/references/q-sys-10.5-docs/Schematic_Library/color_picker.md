# Color Picker

> 来源：https://help.qsys.com/Content/Schematic_Library/color_picker.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

Use the Color Picker to easily select a color – either visually with a control surface or manually with numeric values – for use by a downstream component that can receive a color hex code, such as the Lightbar component.

#### Inputs and Outputs

### Inputs and Outputs

Control components do not have traditional input and output pins. If a Control Pin is available for the component, an input or output will appear.

Control Pins represent the controls available in the component's Control Panel. Control Pins are used to link controls between Schematic Elements, and link to / from Control Scripts. Control Pin signal pins are represented by a ![](https://help.qsys.com/Content/Resources/Images/Control_Connection.png) square, and the wiring is represented by a thick blue / white line.

#### Schematic Example

In this example, Color Picker is used to send a very specific color to display on the TSC-70-G3 touch screen controller's light bar.

**Note:** Refer to the Lightbar (TSC-G3, PS-TSCG3 Series) topic to learn about how to use the Lightbar component for TSC-70-G3 and TSC-101-G3 touch screen controllers.

![](https://help.qsys.com/Content/Resources/Images/TSC-G3/Lightbar_color_picker_example.png)

#### Properties

**Tip:** For additional properties that are not listed, refer to the Properties Panel help topic for more information.

### Color Picker Properties

#### Color Picker Size

Select a size for the color picker surface area, from 160 to 512 (default is 256).

#### Controls

#### Color

Read-only. Indicates the corresponding hex code of the selected color.

#### Red, Green, Blue

These controls display the red, green, and blue component values of the selected color. You can also manually enter values for each, from 0 to 255.

#### Hue

Manually enter a hue value for the selected color, from 0 to 360 (default is 0).

#### Saturation

This control displays the saturation component value of the selected color. You can also manually enter a value, from 0 to 100.

#### Value

This control displays the color value of the selected color. You can also manually enter a value, from 0 to 100.

#### Control Pins

| Pin Name | Value | String | Position | Pins Available |
|---|---|---|---|---|
| Blue | 0 to 255 | 0 to 255 | 0 to 1.00 | Output |
| Color | - | # nnnnnn | - | Output |
| Green | 0 to 255 | 0 to 255 | 0 to 1.00 | Output |
| Hue | 0 to 360 | 0 to 360 | 0 to 1.00 | Input / Output |
| Red | 0 to 255 | 0 to 255 | 0 to 1.00 | Output |
| Saturation | 0 to 100 | 0 to 100 | 0 to 1.00 | Input / Output |
| Value | 0 to 100 | 0 to 100 | 0 to 1.00 | Input / Output |
