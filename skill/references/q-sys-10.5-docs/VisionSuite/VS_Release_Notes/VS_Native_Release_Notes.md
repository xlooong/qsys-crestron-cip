# VisionSuite Native Release Notes

> 来源：https://help.qsys.com/Content/VisionSuite/VS_Release_Notes/VS_Native_Release_Notes.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

## VisionSuite Native Release Notes

This topic covers release information for the Q-SYS VisionSuite Native software.

### Requirements

#### VSA-100

- VSA-100 is compatible with VisionSuite Designer and VisionSuite Native.
- Q-SYS Core 24f or larger is required.
- Core Nano, Core 8 Flex, NV- 32 (Core Mode) and Core 110f are not supported.

#### SVS1/4

- VisionSuite Native is not compatible with SVS1/4 hardware.

#### v120.1.0

Q-SYS VisionSuite Patch v120.1.0 was released November xx, 2026 with the following updates and resolved issues.

### New Features

#### Room Health Reporting

Room Health is reported into Q-SYS, so Core Manager, UCI and Reflect all show the same state.

#### NC-Pro15x Support

NC-Pro15x camera support is complete, including streams that recover by themselves after a redeploy.

### Updated Features

#### Q-SYS Compatibility Update

- This update provides VSA-100 support with Q-SYS 10.5.1.
- The upgrade paths are as follows:

  - Q-SYS 10.4.1 (119.1.0) to 10.5.1 (120.1.0) - All information transfers.
  - Q-SYS 10.5.1 (120.1.0) to 10.4.1 (119.1.0) - VS Designer configuration does not migrate.

#### Camera Tracking & Framing

- Ceiling-mounted cameras now report the correct position, appear correctly in the 3D view and aim at the right part of the room; including when validating calibration markers.
- Speaker Spotlight cameras no longer stop moving and switching after a few minutes while the system still reports everything is OK.
- Person detection now works with non-square camera resolutions, and processing is shared more evenly across multiple camera streams.

#### Audio & Speaker Tracking

- Round microphone calibration no longer produces rotation errors (including a roughly 45° offset on Shure MXA round microphones and errors at certain camera angles).
- The VisionSuite appliance reconnects to your microphones after it restarts.

The microphone detection indicator clears as soon as a talker stops speaking.

#### Designer Experience

- Cameras can be added to rules while working in emulation mode, and zone overlays are shown again on the annotated camera view.
- VisionSuite components created in older Designer versions are wired correctly, and unused component pins are hidden.
- The add-furniture dialog shows a short, curated list first, with everything else under "Other".
- The VisionSuite Designer build is shown in Advanced Settings, and presenter-zone event names are clearer and consistently capitalized.

#### Health & Reliability

- Cameras initialize after a Core boot, after a redeploy, and when VisionSuite is on LAN A while Designer connects through another network port. Camera status stays correct when you change a camera's role after a Core restart.
- VisionSuite recovers from network and power problems: it no longer crashes when the Core loses its network completely, reconnects cleanly after the appliance loses power, and keeps Designer showing the correct settings after the back end restarts.
- The appliance buttons stay usable when any device status turns red.

- Bug reporting: video recording can be enabled after start-up, and bug reports download correctly when access control is enabled on the Core.

#### VisionSuite Designer

Improvements in VisionSuite Designer.

### Software Download

- v120.1.0 (.vspatch file)

#### v119.1.0

Q-SYS VisionSuite Patch v119.1.0 was released July 30, 2026 with the following updates and resolved issues.

### Updated Features

#### Q-SYS Compatibility Update

This update provides VSA-100 support with Q-SYS 10.4.

### New Features

#### VisionSuite Designer

This is the initial release of VisionSuite Designer Native delivering dynamic, real-time camera switching without creating camera presets. Elevate the presentation experience with autonomous full-body presenter tracking driven by advanced computer vision. Tie it all together to automate the full-room experience with the power of Q-SYS. For more information, see Getting Started with VisionSuite Designer (Native).

#### Speaker Spotlight

Dynamic real-time camera automation that removes the need for pre-configured presets leveraging both audio location data to locate the active talker and vision-assisted framing to ensure the optimal framing is always seen by the far-end.

#### Presenter Spotlight

Dynamic, cinematic camera framing for the presenter based on advanced computer vision.

### Software Download

**Note:** If you are looking to update your VSA-100 to enable Speaker Spotlight and other new features, the latest VSA-100 firmware patch will require a recommissioning of your VisionSuite system. Please reach out to your local Q-SYS Sales representative to discuss your installation and obtain the firmware.
