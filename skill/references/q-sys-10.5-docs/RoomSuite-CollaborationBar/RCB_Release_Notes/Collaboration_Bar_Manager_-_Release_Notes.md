# Release Notes - Collaboration Bar Manager

> 来源：https://help.qsys.com/Content/RoomSuite-CollaborationBar/RCB_Release_Notes/Collaboration_Bar_Manager_-_Release_Notes.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

This topic covers release information for Q-SYS RoomSuite Collaboration Bar Manager.

#### v1.1.5

Version 1.1.5 adds support for Bring Your Own Device (BYOD) workflows on RoomSuite Collaboration Bars. For more information about setting up BYOD Mode for the RoomSuite Collaboration Bar see the Getting Started article here: Getting Started | Q-SYS RoomSuite Collaboration Bar BYOD.

It was released on November 16, 2026.

### New Features and Enhancements

- **BYOD Mode:** Added support for BYOD Mode on RoomSuite Collaboration Bars, allowing users to connect a personal device over USB-C and use the room display, camera, microphone, and speakers for supported meeting workflows.
- **Flexible BYOD meetings:** Users can use room peripherals with a personal device to run meetings in their preferred meeting application.
- **Meeting controls:** During BYOD sessions, supported camera and audio controls are available.

**Note:** Requires RoomSuite Collaboration Bar Windows Update package v1.0.1.24

### Resolved Known Issues

#### Camera Modes

- Active Speaker Framing: Updated to use a fixed activation level, removing the user-adjustable activation-level control to improve end user experience.
- Tile View: Fixed an issue that could reset the participant count to one when saving settings. The default and minimum participant count are now four, with support for up to eight participants.

### Known Issues

#### Collaboration Bar

- Stale display entries persist on Display page when displays are connected.
- Wi-Fi tab - Device forgets stored Wi-Fi credentials after toggling Wi-Fi off and back on.

#### Reflect

- "LAN link lost/connected" events visible in local Collaboration Bar Manager but not captured in Reflect connectivity timeline.

#### v1.0.4

RoomSuite Collaboration Bar v1.0.4 is a maintenance release focused on audio processing fixes, session security, browser navigation, and user interface improvements in RoomSuite Collaboration Bar Manager.

Version 1.0.4 improves audio configuration behavior, strengthens post-logout access handling, and provides more accurate navigation, onboarding, and help experiences.

It was released on September 7, 2026.

### New Features and Enhancements

#### Enhancements

- EQ band parameter identification: Enhanced the EQ configuration interface to clearly identify and display bandwidth and Q-factor parameters across EQ bands.
- Targeted Help link: Updated the in-product Help link in RCB Manager to direct users to the RoomSuite Collaboration Bar documentation: https://help.qsys.com/#RoomSuite-CollaborationBar/CollaborationBar\_Overview.htm.
- Wi-Fi Settings dialog header: Corrected the title bar on the Wi-Fi configuration modal in Network Settings, which previously displayed “Hostname” instead of “Wi-Fi Settings.”
- Reflect registration wording: Updated authorization screen copy during Q-SYS Reflect device onboarding to reference “Device” rather than “Core.”

### Resolved Known Issues

#### Audio and Acoustic Processing

- Audio Fence angle calibration: Resolved an issue where Audio Fencing did not properly isolate speaker audio or suppress background noise when configured with non-default rotation angles.
- Microphone and speaker EQ application: Fixed an issue where changes to input microphone and output speaker EQ settings did not apply frequency gain adjustments.

#### RCB Manager

- Deep linking and bookmark redirection: Resolved an issue where opening a bookmarked RCB Manager URL redirected users to the Status page after authentication. Users are now routed directly to the requested destination page.
- Event Log navigation history: Fixed a browser history issue that could disrupt forward navigation when repeatedly moving backward and forward through the Event Log page.

#### Security and Session Management

- Sign-out session termination: Fixed an issue where using the browser Back button after signing out of RCB Manager could display cached administrative pages. Post-logout navigation now requires authentication.

### Known Issues

#### Camera Modes

- Tile View – Room View toggle state not saved and behavior ignores setting.
- Tile View (Beta) – "Number of People Shown" setting not respected, displays more tiles than configured.
- Tile View (Beta) – Active speaker tile replacement fails when expansion microphone is connected.
- Active Speaker Framing: The Cross talk switch time does not affect speaker switching. Users cannot delay the time it takes to switch to another speaker.

#### Collaboration Bar

- Stale display entries persist on Display page when displays are connected.
- Wi-Fi tab - Device forgets stored Wi-Fi credentials after toggling Wi-Fi off and back on.
- Audio output not functional after connecting HDMI port while meeting was active.

#### Reflect

- "LAN link lost/connected" events visible in local Collaboration Bar Manager but not captured in Reflect connectivity timeline.
- Peripheral tracking stops working.

#### Updates

- Intermittent failures of the RoomSuite-Bar-Control and/or QAIO Service updates during Windows Update on the Collaboration Bar for some devices.

#### v1.0.2

This is the initial release for the RoomSuite Collaboration Bar Manager. It was released on August 12, 2026.

The RoomSuite Collaboration Bar and expansion devices provide a scalable AV solution for standard small-to-large meeting spaces. The system can be configured through the local web application, RoomSuite Collaboration Bar Manager, which provides device status and connectivity to Q-SYS cloud management services.

### Features

#### Local System Management

RoomSuite Collaboration Bar Manager provides a local web interface for configuring and monitoring the RoomSuite Collaboration Bar.

#### System and Peripheral Status

View device status and connected peripheral information from the Manager interface. Version information for the camera ISP, bar microphone DSP, touch console, and table microphones is available in the relevant Manager pages.

#### Q-SYS Reflect Connectivity

Connect the Collaboration Bar to Q-SYS Reflect from the Manager interface by generating a pairing code on the Reflect page and entering it when adding the system to a Reflect domain.

#### Over-the-Air Updates

RoomSuite Collaboration Bar Manager supports Q-SYS OTA updates for the Manager application. Windows-based software, drivers, and firmware are updated through Windows Update.

### Known Issues

#### Collaboration Bar

- Stale display entries persist on Display page when displays are connected.
- Wi-Fi tab - Device forgets stored Wi-Fi credentials after toggling Wi-Fi off and back on.
- Audio output not functional after connecting HDMI port while meeting was active.

#### Audio Fence

- Audio Fencing does not work as expected for non-default rotation angles.

#### Camera Modes

- Tile View – Room View toggle state not saved and behavior ignores setting.
- Tile View (Beta) – "Number of People Shown" setting not respected, displays more tiles than configured.
- Tile View (Beta) – Active speaker tile replacement fails when expansion microphone is connected.
- Active Speaker Framing: The Cross talk switch time does not affect speaker switching. Users cannot delay the time it takes to switch to another speaker.

#### Reflect

- "LAN link lost/connected" events visible in local Collaboration Bar Manager but not captured in Reflect connectivity timeline.
- Peripheral tracking stops working.

#### Updates

- Intermittent failures of the RoomSuite-Bar-Control and/or QAIO Service updates during Windows Update on the Collaboration Bar for some devices.

### Resolved Known Issues

Resolved Known Issues will be documented in future versions as issues are fixed or solved.
