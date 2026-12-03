# VisionSuite Legacy Release Notes

> 来源：https://help.qsys.com/Content/VisionSuite/VS_Release_Notes/VS_Legacy_Release_Notes.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

## VisionSuite Legacy Release Notes

This topic covers release information for the Q-SYS VisionSuite Legacy (Seervision Plugin) software using ACPR.

**Note:** VisionSuite Legacy (Seervision Plugin) cannot be used with VisionSuite Designer or VisionSuite Native.

### Requirements

#### VSA-100

- VSA-100 is compatible with VisionSuite Native v90.0.6 and newer software.
- Supports Q-SYS VisionSuite (ACPR + Seervision) Plugin.
- If downgrading a VSA-100 from VisionSuite Native to VisionSuite Legacy, you must perform a factory reset to start with a fresh database.

#### SVS1/4

**CAUTION:** v90.0.5 is the latest compatible firmware version. Do Not use later versions.

- Continue to use v90.0.5 with with the v90.5.1 plugins for these devices.
- SVS1/4 hardware will continue to work with the latest Q-SYS Designer version.
- SVS1/4 hardware using v90.5.2 and newer plugins must be on an isolated network or upgrade to VSA-100

#### v90.5.2

Q-SYS VisionSuite Patch v90.5.2 was released November 24, 2026 with the following updates and resolved issues.

**Note:** v90.5.2 is only compatible with the VSA-100 in systems running Q-SYS Designer Software 10.5.2.

### Updated Features

#### SV Suite Updates (VSA-100 only)

- Compatibility with Q-SYS Designer 10.5.2.

#### Security & Privacy

VisionSuite no longer trusts the eMudhra/emSign root certificates that major browser and operating-system vendors distrusted in October 2026 (CVE-2026-111943, CVE-2026-111944).

- VisionSuite services that make outbound secure connections now use one system certificate store, with these roots removed.
- No configuration change is required.
- The VisionSuite UI web server no longer checks online for software updates.

### Software Download

- v90.5.2 (.squash file) supports Q-SYS VisionSuite (ACPR + Seervision) Plugin running on the VSA-100

#### v90.5.1

Q-SYS VisionSuite Patch v90.5.1 was released November 10,2026 with the following updates and resolved issues.

**Note:** v90.5.1 is only compatible with the VSA-100 in systems running Q-SYS Designer Software 10.5.1.

### Updated Features

#### SV Suite Updates (VSA-100 only)

- Compatibility with Q-SYS Designer 10.5.1.

#### Security & Privacy

- VisionSuite now supports Access Control and Secure Communication. For setup information see the Peripheral Secure Communication, Core Access Management > Users, and Core Network > Secure Communication topics.

  - Access Control must be enabled on both the VSA-100 and the Core.
  - Secure Communication must also be enabled.
  - Enter the Core's credentials in the Seervision Control Plugin's Authentication section to connect.

    - If the Core credentials are entered into the plugin, the plugin will proxy all requests securely through the Core to the VSA-100.
    - If credentials are not entered into the plugin, the plugin will communicate from the Core directly to the VSA-100.
- VisionSuite now runs on an isolated internal network. Its services can be reached only through the secure web gateway, not directly.
- The legacy web interface is served over HTTPS through the VSA-100 web server, and the old unencrypted port 8123 is closed. For more information, see Legacy with Q-SYS OS v90.5.1 and later.
- Server responses no longer reveal software version details.
- Free-D camera position data now comes in on a single shared port and is routed to the correct camera automatically. This removes port conflicts between cameras. The multicast streaming component has also been updated.
- Instance shortcut buttons in the legacy web interface open the correct secure address.

#### Camera Tracking & Framing

- NC-Pro15x cameras zoom in at normal speed when acquiring a tracking shot.
- NC-Pro15x cameras use multicast streaming for steadier, faster shot acquisition.

#### Health & Reliability

- SeerVision legacy mode keeps running reliably. Built-in monitoring handles low memory and stuck background processes.
- Appliance status reporting works again.

#### Improvements & Fixes

- NC-Pro15x video now comes back after a system restart.
- Speaker Spotlight cameras keep moving and switching instead of stalling after a few minutes.
- The legacy web interface connects correctly over HTTPS.

### Software Download

- v90.5.1 (.squash file)

#### v90.5.0

Q-SYS VisionSuite Patch v90.5.0 was released September 29, 2026 with the following updates and resolved issues.

**Note:** v90.5.0 is only compatible with the VSA-100 in systems running Q-SYS Designer Software 10.5.0.

### Updated Features

#### SV Suite Updates (VSA-100 only)

- Compatibility with QDS 10.5.0

### Resolved Known Issues

- **Seervision Plugin:** Fixed an issue causing NC-Pro15x to remain in active tracking when stanby is activated.
- **Seervision Plugin:** Corrected an issue causing NC-Pro15x cameras to have the tilt bottom setting limited to -30° which is not enought for ceiling mounting.
- **Seervision Plugin:** Corrected an issue that occurs by selecting Invert Pan/Tilt when configuring NC-Pro15x that is ceiling mounted causes error message to display and changing settings is unresponsive.

### Software Download

- v90.5.0 (.squash file)

#### v90.4.1

Q-SYS VisionSuite Patch v90.4.1 was released August 13, 2026 with the following updates and resolved issues.

**Note:** v90.4.1 is only compatible with the VSA-100 in systems running Q-SYS Designer Software 10.4.1.

### Updated Features

#### SV Suite Updates (VSA-100 only)

- Compatibility with Q-SYS Designer 10.4.1
- VSA temperature spiking

#### Seervision Plugin Updates

- Dual support for new Mediacast Router and Camera Router
- Encrypted communication with https and wss for VSA-100s

  - Fully authenticated TLS with certificate on VSA-100 is not supported
  - Peripheral Manager access control on VSA-100 is not supported (no credentials in plugin)
- Core manager logs VSA reboots

### Resolved Known Issues

- **VisionSuite Plugin:** Resolved issue which would cause VisionSuite Plugin controls to revert on a redeploy.
- **SV Suite:** Fixed issue where occasional reboots corrupted PTU settings with default CALIBRATION values

### Software Download

- v90.4.1 (.squash file)

#### v90.3.0

Q-SYS VisionSuite Patch v90.3.0 was released July 7, 2026 with the following updates and resolved issues.

**Note:** v90.3.0 is only compatible with the VSA-100 in systems running Q-SYS Designer Software 10.3.0.

### Updated Features

#### ACPR Plugin Updates

- Shure MXA925 support
- Dual support for new Mediacast Router and Camera Router

#### SV Suite Updates (VSA-100 only)

- Compatibility with Q-SYS Designer 10.3

### Resolved Known Issues

- **Seervision Plugin:** Cameras that are in privacy mode are now properly excluded from recalibration.
- **ACPR Plugin:** ACPR no longer shows errors before receiving vertical angle from mic.
- **ACPR Plugin:** Fixed crash when AutoFramingWaitForFraming zone's mic input number exceeds camera count
- **ACPR Plugin:** Fixed issue with Nureva HDL310 that prevented Nureva internal mixer channel count from being applied correctly
- **ACPR Plugin:** Expert controls page now shows Outside Zone Home Position Trigger Time slider for MXA925, MXA901, Yamaha RM-CG, and Nureva HDL310/410
- **ACPR Plugin:** Reinforcement mics no longer use NM-T1-specific channel numbers for zone indexing; all modes now use linear mic numbering so correct zones trigger

### Software Download

- v90.3.0 (.squash file)

#### v90.2.0

Q-SYS VisionSuite Patch v90.2.0 was released February 26, 2026 with the following updates and resolved issues.

**Note:** v90.2.0 is only compatible with the VSA-100 in systems running Q-SYS Designer Software 10.2.x.

### Software Compatibility

v90.2.0 adds support for Q-SYS firmware v10.2.x.

### Software Download

- v90.2.0 (.patch file)

#### v90.1.0

Q-SYS VisionSuite Patch v90.1.0 was released February 10, 2026 with the following updates and resolved issues.

**Note:** v90.1.0 is only compatible with the VSA-100 in systems running Q-SYS Designer Software 10.1.0.

### Prerequisites

- If your VSA-100 is running v112.0.2, you must downgrade to 90.1.0 for improved stability.
- If your SVS1/4 is running v112.0.2, you must downgrade to 90.0.5 for improved stability. The downgrade process from 112.0.2 to 90.0.5 will result in the user not being able to add zones and position containers will be improperly configured. Please contact QSC support to downgrade SVS1/4 systems.

### New Features

#### Seervision Plugin Updates

Improved plugin property and component labeling to more clearly indicate SVS1/4 vs VSA-100 connection modes

#### SV Suite Updates (VSA-100 Only)

- Compatibility with Q-SYS Designer 10.1.0
- Support for NC-Pro15x, NC-90-G2, and NC-110 PTUs
- Support for presenter tracking using NC-Pro15x with RTSP alongside the camera’s external NDI-HX stream
- Improved detection frame rate on VSA-100 for smoother and more reliable presenter tracking
- Improved RTSP stream decode performance
- Removal of SDI option in SV Suite for VSA-100

### Resolved Known Issues

- Video Experience: Resolved issue where NC-Pro15x will randomly move to an unexpected position while tracking.
- **Seervision Plugin**: Error in Seervision Plugin when static camera has MCR Output set to <None> and system is recalibrated
- **Seervision Plugin**: "SVS1 / SVS4 Mode" property has been renamed to "VSA model" in SV Plugin.

  **Note:** Freshly installed plugins will be configured with VSA model = SVS1/4. Any existing Seervision plugins that were configured for VSA-100 with Legacy Property = No, must be manually reconfigured with VSA model = VSA-100. VSA-100 will not connect if VSA model = SVS1/4.
- **SV Suite**: RTSP stream intermittently drops out under certain stressful network conditions
- **SV Suite**: RTSP video is extremely delayed after several hours of use, resulting in poor presenter tracking

### Software Compatibility

v90.1.0 adds support for Q-SYS firmware v10.1.x.

### Software Download

- v90.1.0 (.patch file)

#### v90.0.6

Q-SYS VisionSuite v90.0.6 was released on December 9, 2025 with the following updates and resolved issues.

**Note:** v90.0.6 is only compatible with the VSA-100 in systems running Q-SYS Designer Software 10.0.x.

### Prerequisites

- If your VSA-100 is running v112.0.2, you must downgrade to 90.0.6 for improved stability.
- If your SVS1/4 is running v112.0.2, you must downgrade to 90.0.5 for improved stability. The downgrade process from 112.0.2 to 90.0.5 will result in the user not being able to add zones and position containers will be improperly configured. Please contact QSC support to downgrade SVS1/4 systems.

### New Features

#### Seervision Plugin Updates

- Write Protect improved to function as both a read and write protect.
- New plugin Lock property that protects against plugin configuration corruption and tampering.

### Resolved Known Issues

- **Seervision Plugin:** The issue with zones drifting after placement has been resolved.
- **Seervision Plugin:** The issue with Is Managed property missing from Seervision plugin has been corrected.
- **VisionSuite:** "Legacy Connection" property has been renamed to "SVS1 / SVS4 Mode" in SV Plugin.

  **Note:** Freshly installed plugins will be configured with SVS1/SVS4 Mode = Yes. Any existing Seervision plugins that were configured for VSA-100 with Legacy Property = No, must be manually reconfigured with SVS1/SVS4 Mode = No. VSA-100 will not connect if SVS1/SVS4 Mode = Yes.
- **ACPR:** The issue causing the graphic layout of ACPR MXA920 rotation in the wrong direction has been resolved.
- **ACPR:** The issue causing the graphic layout of crossover zones to be incorrect if the mic orientation is rotated has been resolved.
- **VisionSuite:** VSA-100 is stuck “finishing patching processing” has been resolved.
- **VisionSuite:** Resolve issue causing slow presenter tracking performance and frequent loss of VIP
- **VisionSuite:** The issue where tracking exclusion zone sometimes affects tracked subject causing a loss of VIP has been resolved.

### Software Compatibility

v90.0.6 requires Q-SYS firmware v10.0.x.

### Software Download

- v90.0.6 (.squash file)

#### v90.0.5.2

Q-SYS VisionSuite v90.0.5.2 was released March 25, 2025 with the following updates.

### Resolved Known Issues

- VisionSuite Plugin: ACPR connectivity issues with MXA920 fixed in bypassed state.

#### v90.0.5.1

Q-SYS VisionSuite v90.0.5.1 was released February 25, 2025 with the following updates.

### Resolved Known Issues

- VisionSuite Plugin: Fixed connectivity Issues with Shure MXA920.

#### v90.0.5

Q-SYS VisionSuite v90.0.5 was released February 4, 2025 with the following updates.

### Resolved Known Issues

- VisionSuite: The issue with the zone states not persisting after a server reboot when set via the public websocket API has been resolved.
- VisionSuite: The issue with tracking getting stuck has been resolved.
- VisionSuite Plugin: The issue where the mediacast router does not switch between Seervision cameras when in ACPR mode and an SV zone is active has been resolved.
- VisionSuite Plugin: The issue where reboot controls revert on redeploy if the room configuration is not saved before redeploying has been resolved.

#### v90.0.4

Q-SYS VisionSuite v90.0.4 was released October 15, 2024 with the following updates.

**Note:** While it may appear that certain versions are missing, note that versions 90.0.2 and 90.0.3 were released exclusively for internal use.

### Improvements

- Release notes in VisionSuite package in Asset Manager now point to Q-SYS help
- VisionSuite Plugin now has the ability to schedule rebooting all connected Seervision Servers (SVs), either daily, or on a specific day of the week. This can be used to mitigate issues with an SVs becoming sluggish or unresponsive after some time.

**Tip:** We recommend using v90.0.4 with firmware v2.0.1 and QDS 9.10.2 (or later) for all new installs. See VisionSuite Installation/Upgrade (Legacy SV).

### Resolved Known Issues

- VisionSuite: Fixed multiple bugs which caused tracking to be interrupted or computer vision to fail.
- VisionSuite: Fixed a bug which caused the computer vision health to incorrectly show error when RTSP stream is not selected on factory fresh boot.
- VisionSuite: Fixed an issue with interference errors on fresh booth with no RTSP streams.
- VisionSuite Plugin: Fixed an issue where pressing F1 in Q-SYS Designer did not load the Seervision or ACPR help file.
- VisionSuite Plugin: Fixed a bug which allowed Manual Recall button to bypass the ACPR / SV Plugin's Video Auto Switch.
- VisionSuite Plugin: Fixed a bug so Exclusion Zone and Tracking Zone dropdowns are initialized to "<None>" on initial plugin load.
- VisionSuite Plugin: Fixed a bug which caused room configuration controls to not save their values/states between multiple room configurations.
- VisionSuite Plugin: Fixed TCCM's in ACPR caused by mismatched controls.
- VisionSuite Plugin: Fixed a bug that caused the privacy button not to be turned off when a USB video bridge left its privacy position in all cases.

#### v90.0.1

Q-SYS VisionSuite v90.0.1 was released August 28, 2024 with the following updates.

### Resolved Known Issues

- VisionSuite: Fixed an issue that caused tracking to be stuck in 'enable' state, which prevented position containers from being recalled manually.

#### v90.0.0

Q-SYS VisionSuite v90.0.0 was released August 19, 2024 with the following updates.

### New Features

#### Offline updates for Q-SYS AI Accelerator

Allows you to update firmware on your AI accelerator without an internet connection.

#### mDNS server discovery

Enables the Seervision control plugin to discover the Seervision server using Q-SYS Designer Software, replacing the manual IP address discovery process.

#### Privacy Mode for Divisible Rooms

Enables a single press to rotate PTZ cameras to a privacy position, switch to a user configurable privacy graphic, and stop all camera automation.

#### Q-SYS Reflect Ready

New global microphone status for ACPR enables seamless remote status monitoring from Q-SYS Reflect.

#### Yamaha RM-CG Support

Added support for the Yamaha RM-CG network ceiling microphone.

#### Asset Manager Update

Automatic Camera Preset Recall (ACPR) plugin (v3.1.0.0) has been deprecated. To deploy the latest ACPR functionality, you should continue to leverage the new Q-SYS VisionSuite plugin, which is now inclusive of both ACPR and Seervision intelligent presenter tracking control plugins.

### Improvements

- New user consent dialogue for recording video
- Improvements for ACPR RX/TX logging/debugging
- Improvements for perception / computer vision logs
- Seervision Control plugin's event log provides an easy way to trace events and actions.

### Resolved Known Issues

#### VisionSuite

- Significant improvements to RTSP robustness
- Owner ID no longer changes after provisioning
- Resolved the issue with link local VisionSuite firmware upgrades
- Resolved the issue with DNS service failures/instability
- Updates to manage UI snack bars while tracking with multiple tracking zones. When a trackable person is outside of all tracking zones, a snackbar is displayed and provides an option to disable all tracking zones.
- Resolved the issue with valid licenses displayed as expired licenses

#### SV Plugin

- Fix for intermittent disconnections between plugin and VisionSuite
- On/off functionality for Video Auto Switch with Mediacast Router now works as intended. Also, Video Auto Switch now properly waits for camera movement to complete before switching the video feed.
- Fix for recalling static camera containers with NC-110 cameras
- Fix static camera control pins for privacy opt-out
- NC-110 static camera position container does not complete because IsMoving doesn't illuminate during coordinate recalls.
- Fix for deleted containers showing in the containers drop down
