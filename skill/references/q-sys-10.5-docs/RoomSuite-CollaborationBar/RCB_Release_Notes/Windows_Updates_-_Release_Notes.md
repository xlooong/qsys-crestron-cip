# Release Notes - Windows Updates

> 来源：https://help.qsys.com/Content/RoomSuite-CollaborationBar/RCB_Release_Notes/Windows_Updates_-_Release_Notes.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

This topic covers release information for Q-SYS RoomSuite Collaboration Bar Windows Updates.

#### v1.0.1.24

**Release Date:** November 16, 2026

**Product:** RoomSuite Collaboration Bar

**Summary:** This release adds BYOD support and improves camera behavior, intelligent video operation, privacy-state handling, audio control reporting, controller usability, API reporting, and Windows Update packaging for RoomSuite Collaboration devices.

### What's improved?

#### BYOD and USB-C

- **BYOD mode support:** Added support for BYOD mode on RoomSuite Collaboration Bar devices.
- **Improved BYOD reliability and usability:** Improved BYOD mode activation, USB-C behavior, device availability, exit flow, and controller interactions.
- For more info about BYOD for the RoomSuite Collaboration Bar, see the Getting Started article here: Getting Started | Q-SYS RoomSuite Collaboration Bar BYOD.

#### Camera and intelligent video

- **Improved Tile View and Active Speaker Tiling:** Fixed an issue that could cause duplicated participants to appear in Tile View or Active Speaker Tiling.
- **Improved camera recovery after cable reconnects:** Fixed an issue that could affect camera recovery after certain CTL-B cable reconnect scenarios.
- **Consistent privacy cover reporting:** Fixed an issue where the reported privacy cover state could become inconsistent with the hardware behavior.
- **Reliable blackstream behavior during privacy states:** Restored and improved blackstream control during privacy states and related UI behavior.
- **Reliable auto-framing during BYOD:** Fixed an issue where auto-framing and active-speaker framing might not operate properly while BYOD was active.

#### Audio, API, and system behavior

- **Improved mute and volume control consistency:** Fixed issues affecting mute and volume reporting and control consistency.
- **Accurate NTP state reporting:** Fixed an issue where the NTP enabled state was reported incorrectly by default on new setups.
- **Reduced camera preview logging:** Reduced unnecessary verbose logging from the camera preview endpoint.

#### Controller and user interface

- **Improved brightness save feedback:** Fixed a controller issue where brightness save could appear stuck even though the value was applied.
- **UI refinements:** Improved wording, splash and initialization screens, slider behavior, and controller page behavior.

#### Deployment and packaging

- **Windows Update packaging cleanup:** Removed an unexpected background process and improved cleanup of legacy components during updates.

### Known Issues

#### Updates

- Occasional failures of the RoomSuite-Bar-Control and/or QAIO Service updates during Windows Update on the Collaboration Bar for some devices
- Updates will fail if expansion microphones are connected when applying the update. Ensure mics are disconnected then apply update. After update has finished, reconnect mics and wait for the blue flashing LED to change to white. Then reboot the system to complete the update process.

#### Collaboration Bar

- Audio output not functional after connecting HDMI port while meeting was active.

#### v1.0.0.17

**Release Date:** September 7, 2026

**Firmware Version:** 1.0.0.17

**Applicable Device:** RoomSuite Collaboration Bar

**Summary:** This release improves intelligent framing, multi-participant video handling, and meeting stability for supported unified communications platforms, including Microsoft Teams Rooms.

### What's improved?

#### Intelligent video and framing

- **Improved multi-participant tile view:** Updated framing logic helps prevent room views and participants from being cropped incorrectly when four or more people are visible.
- **Removed duplicate participant tiles:** Fixed an issue where people sitting close together could appear more than once in Tile View or Active Speaker framing modes.
- **Smoother lens transitions:** Resolved intermittent black bars that could briefly appear while the camera changed lenses during automatic framing.
- **More accurate frame padding:** Corrected the Tight and Wide framing options so they apply the expected margins around participants.
- **More natural speaker switching:** Fine-tuned cross-talk delay handling to improve camera transitions between active speakers.

#### Stability and reliability

- **Improved Microsoft Teams meeting stability:** Fixed a rare issue where changing participant layout settings in Tile View during an active meeting could freeze the video feed or display a black screen.
- **Settings now persist correctly:** Resolved an issue where Room View intelligent video configuration changes did not persist between sessions.

### Included components

| Component | Version |
|---|---|
| Firmware package | v1.0.0.63 |
| Windows update package | 1.0.0.17 |
| Camera ISP | V100-20260828-174818 |
| DSP audio and microphone array | V100-20260828-174818 |
| MCU | V100-20260828-174818 |
| Controller | DT11PA_RV1126B_20260423_174940_V1.0.2387 |

#### v1.0.0.18

**Release Date:** September 15, 2026

**Product:** RoomSuite Collaboration Bar

**Summary:** This release improves Windows Update deployment reliability, device recovery, camera mode synchronization, controller status reporting, and time zone configuration for RoomSuite Collaboration devices.

### What's improved?

#### Deployment and recovery

- **More reliable Windows Update installation:** Fixed an issue that could cause RoomSuite Bar Control or QAIO Service installation to stop unexpectedly or fail to complete during automated deployment.
- **Improved Windows reset recovery:** Fixed an issue where using Windows “Reset this PC” could leave internal backend services unavailable to network and management connections after the reset completed.

#### Camera and video controls

- **Reliable camera mode switching:** Fixed issues that could prevent camera mode changes from saving, display “Intelligent Video update timed out” errors, or cause camera modes to cycle unexpectedly in RCB Manager.

#### Device and peripheral management

- **Accurate controller connection status:** Fixed an intermittent issue where disconnecting a room controller was not consistently reported to the management API.

#### System configuration

- **Consistent time zone handling:** Fixed an issue where the system could return inconsistent time zone identifiers, preventing subsequent time zone changes from being applied successfully.

### Included component versions

| Component | Version |
|---|---|
| QAIO Service | 1001.0.2.79 |
| RoomSuite Plugin / Bar Control | 8.12.3-Release.20 |
