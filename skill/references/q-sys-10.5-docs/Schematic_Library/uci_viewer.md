# Status/Control (UCI Viewer)

> 来源：https://help.qsys.com/q-sys_10.5/Content/Schematic_Library/uci_viewer.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

The UCI Viewer component allows you to control various aspects and see the status of a UCI when a UCI Viewer client is associated with the UCI.

To use the UCI Viewer Status/Control component:

1. Create a UCI by Adding a UCI to the Design
2. From the Inventory Peripherals, place a UCI Viewer Status/Control component into your Inventory.
3. Drag the UCI Viewer Status/Control component into the Schematic.
4. Set the Properties as required. See the Properties table below.
5. Open a UCI Viewer client.
6. Select **UCI Viewers** (top left over the list of UCIs) Note: you can still run the UCI from the list of UCIs, but the UCI Viewer Status/Control component will be inactive.
7. Select the UCI Viewer (Status/Control component) you wish to use.
8. The Status field of the selected UCI Viewer turns to OK (Green).

#### Properties

**Tip:** For additional properties that are not listed, refer to the Properties Panel help topic for more information.

#### UCI Assignment

The choices are Static, only the specified UCI is used, and Dynamic you can select the UCI when the UCI is running.

#### UCI

This field displays only when the UCI Assignment is set to Static. Use the pull-down list to select the UCI assigned to this UCI Viewer component.

#### Media Display

Indicates whether the UCI Viewer client associated with this component supports live video preview from Q-SYS cameras within the UCI.

- The Q-SYS UCI Viewer (Windows) and Q-SYS Control for MTR / Q-SYS Connect support live video preview, with support for up to two unique simultaneous camera live preview video streams by default.
- All other UCI Viewer clients (iOS, Android, Google Meet, Zoom, Core Manager, and Reflect) support camera preview images at 1 fps.

For more information, see Media Display.

#### Controls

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

#### Log Off

If a user is required to log on to the UCI, this button can log them off.

#### UCI

Displays the name of the UCI currently running on the UCI Viewer. You can change the currently running UCI if the **UCI Assignment** is set to Dynamic.

#### Page

Displays the name of the currently selected page in the UCI. You can click this field and change the viewed page.

#### Control Pins

| Pin Name | Value | String | Position | Pins Available |
|---|---|---|---|---|
| Current Page | Text Field | Text Field | Text Field | Input/Output |
| Current UCI | Text Field | Text Field | Text Field | Output |
| Log Off | Trigger | Trigger | Trigger | Input/Output |
| Status | N / A | Status information | 0.00 = Good 1.00 = Error | Output |
