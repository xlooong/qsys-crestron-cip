# Display Options

> 来源：https://help.qsys.com/Content/RoomSuite-CollaborationBar/Display_Options.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

The Display Options page provides information about connected displays, screen standby configuration, and CEC power controls for troubleshooting.

#### CEC Power Controls

CEC (Consumer Electronics Control) power on and power off commands are available as troubleshooting tools. Use these controls to remotely power cycle a display that is unresponsive or in an unexpected state.

**Note:** CEC power controls are intended for troubleshooting. Routine display power management should rely on Screen Standby or native MTR standby.

#### Screen Standby

Screen Standby provides display power timeout control in addition to native Microsoft Teams Rooms standby behavior.

- In most cases, relying on MTR's native standby behavior is appropriate.
- Use the Manager setting when a shorter timeout or additional control is required for your environment.

#### Expected Number of Displays

This read-only field is populated during initial device detection. If the expected display count is not met (e.g., a display is disconnected), the system reports a warning condition that rolls up into the overall system status on the Monitoring > Status page.

#### Connected Display Information

| Field | Description |
|---|---|
| Model | The model name reported by the connected display. |
| Display ID | Unique identifier for the display connection. |
| Resolution | Current output resolution. |
| Connection Status | Whether the display is actively connected. |
