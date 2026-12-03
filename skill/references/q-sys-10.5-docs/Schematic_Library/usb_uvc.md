# USB Video Bridge

> 来源：https://help.qsys.com/Content/Schematic_Library/usb_uvc.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

The USB Video Bridge receives Q-SYS Mediacast streams from Q-SYS Mediacast-capable devices (cameras) and bridges the streams to USB, enabling you to view camera video on a connected computer. Q-SYS devices supporting video bridging emulate webcam video drivers.

#### Q-SYS Devices that Support Video Bridging

These devices support USB video bridging from Q-SYS Mediacast-capable devices to a connected PC:

- Core 8 Flex
- Core 24f
- Core Nano
- Core 110f1
- Core 110c1,2
- NV-21-HU Network Video Endpoint
- NV-32-H (Core Capable) Network Video Endpoint
- NVM-302E Network Video Encoder
- NVM-302D Network Video Decoder
- I/O-USB Bridge
- TSC-70-G33
- TSC-101-G33

###### 1. These devices require a USB 3.0 connection between the device and the host PC for high resolution video streaming. See Video Formats for more information.

###### 2. Video Bridge is not supported for the Core 110c after version 9.5.

###### 3. To learn more about TSC-G3 Series video bridging, see the TSC-70-G3 or TSC-101-G3 topics.

#### Supported Formats for Video Bridging

The following table shows video format support as exposed in Q-SYS Designer Software through the USB Video Bridge's Video Formats property. The properties provide video format options based on both the hardware's technical capabilities and best user experience.

**Tip:** USB 3.0 connections allow for HD YUY2 formats, which use less compression and therefore have a higher quality image.

**Note:** Video formats that are exposed to the PC are also dynamically filtered at runtime based on the USB connection speed. Notice that HD YUY2 formats are automatically removed when the connection speed is USB 2.0. For example: In a BYOD scenario, a USB 3.0 capable laptop can connect to a Core Nano with a maximum format of 1920x1080p30 YUY2. Using the same USB cable, a different USB 2.0 capable laptop can connect with a maximum format of 1920x1080p30 MJPEG. This feature offers flexibility without the need to redeploy.

| Device | USB Version | UC&C Formats | HD Formats | UC&C YUY2 Formats | HD YUY2 Formats |
|---|---|---|---|---|---|
| NVM-302E | USB 3.0 | 640×360p30 MJPEG 320×180p30 MJPEG 640×360p15 YUY2 | 1920×1080p30 MJPEG 1280×720p30 MJPEG 640×360p30 MJPEG 320×180p30 MJPEG 640×360p15 YUY2 | 640×360p30 YUY2 320×180p30 YUY2 640×360p15 YUY2 | 1920×1080p30 YUY2 1280×720p30 YUY2 640×360p30 YUY2 320×180p30 YUY2 640×360p15 YUY2 |
| NVM-302D | USB 3.0 | 640×360p30 MJPEG 320×180p30 MJPEG 640×360p15 YUY2 | 1920×1080p30 MJPEG 1280×720p30 MJPEG 640×360p30 MJPEG 320×180p30 MJPEG 640×360p15 YUY2 | 640×360p30 YUY2 320×180p30 YUY2 640×360p15 YUY2 | 1920×1080p30 YUY2 1280×720p30 YUY2 640×360p30 YUY2 320×180p30 YUY2 640×360p15 YUY2 |
| Core Nano Core 8 Flex NV-32-H Core 24f I/O-Core 24f | USB 2.0 | 640x360p15 YUY2 640x360p30 YUY2 1280x720p15 MJPEG 1280x720p30 MJPEG 1920x1080p15 MJPEG 1920x1080p30 MJPEG | 1280x720p15 MJPEG 1280x720p30 MJPEG 1920x1080p15 MJPEG 1920x1080p30 MJPEG | 640x360p15 YUY2 640x360p30 YUY2 | None (USB Video Bridge will not work.) |
| Core Nano Core 8 Flex NV-32-H Core 24f I/O-Core 24f | USB 3.0 | 640x360p15 YUY2 640x360p30 YUY2 1280x720p15 YUY2 1280x720p30 YUY2 1920x1080p15 YUY2 1920x1080p30 YUY2 1280x720p15 MJPEG 1280x720p30 MJPEG 1920x1080p15 MJPEG 1920x1080p30 MJPEG | 1280x720p15 YUY2 1280x720p30 YUY2 1920x1080p15 YUY2 1920x1080p30 YUY2 1280x720p15 MJPEG 1280x720p30 MJPEG 1920x1080p15 MJPEG 1920x1080p30 MJPEG | 640x360p15 YUY2 640x360p30 YUY2 1280x720p15 YUY2 1280x720p30 YUY2 1920x1080p15 YUY2 1920x1080p30 YUY2 | 1280x720p15 YUY2 1280x720p30 YUY2 1920x1080p15 YUY2 1920x1080p30 YUY2 |
| Core-110f 4 Core-110c 4 | USB 2.0 | Not Supported | Not Supported | 640x360p15 YUY2 640x360p30 YUY2 848x480p15 YUY2 5 848x480p30 YUY2 5 960x540p15 YUY2 5 | None (USB Video Bridge will not work.) |
| Core-110f 4 Core-110c 4 | USB 3.0 | Not Supported | Not Supported | 640x360p15 YUY2 640x360p30 YUY2 1280x720p15 YUY2 1280x720p30 YUY2 1920x1080p15 YUY2 1920x1080p30 YUY2 | 1280x720p15 YUY2 1280x720p30 YUY2 1920x1080p15 YUY2 1920x1080p30 YUY2 |
| TSC-70-G3 TSC-101-G3 | USB 2.0 | Not Supported | Not Supported | 640x360p15 YUY2 640x360p30 YUY2 | None (USB Video Bridge will not work.) |
| TSC-70-G3 TSC-101-G3 | USB 3.0 | Not Supported | Not Supported | 640x360p15 YUY2 640x360p30 YUY2 1280x720p15 YUY2 1280x720p30 YUY2 1920x1080p15 YUY2 1920x1080p30 YUY2 | 1280x720p15 YUY2 1280x720p30 YUY2 1920x1080p15 YUY2 1920x1080p30 YUY2 |
| I/O USB Bridge 6 | USB 2.0 | 640x360p15 YUY2 640x360p30 YUY2 1280x720p15 MJPEG 1280x720p30 MJPEG 1920x1080p15 MJPEG 1920x1080p30 MJPEG | 1280x720p15 MJPEG 1280x720p30 MJPEG 1920x1080p15 MJPEG 1920x1080p30 MJPEG | 640x360p15 YUY2 640x360p30 YUY2 | None (USB Video Bridge will not work.) |
| NV-21-HU | USB 2.0 | Not Supported | Not Supported | 640x360p15 YUY2 640x360p30 YUY2 | None (USB Video Bridge will not work.) |
| NV-21-HU | USB 3.0 | Not Supported | Not Supported | 640x360p15 YUY2 640x360p30 YUY2 1280x720p15 YUY2 1280x720p30 YUY2 1920x1080p15 YUY2 1920x1080p30 YUY2 | 1280x720p15 YUY2 1280x720p30 YUY2 1920x1080p15 YUY2 1920x1080p30 YUY2 |
|  |  |  |  |  |  |
|  |  |  |  |  |  |

###### 4. The Q-SYS Core 110f and Core 110c processors supports YUY2 formats only and are therefore limited to a maximum format of 960x540p15 with a USB 2.0 connection; USB 3.0 connections are highly recommended. MJPEG formats are unavailable for USB 2.0 and USB 3.0 connections from Core 110f processors. Video Bridging on the Core 110c is not supported after version 9.5.

###### 5. 960x540p15 is the maximum format supported for Core 110f with USB 2.0 connection; however, most host applications will choose the next best, higher frame rate format 848x480p30. These formats are not available for TSC Generation 3.

###### 6. See I/O USB Bridge Support for details.

### I/O USB Bridge Support

- While the I/O USB Bridge supports YUY2 formats, it is optimized for low-resolution, YUY2 formats (e.g., 640x360) and does not support HD YUY2 formats (720p,1080p).
- Since the I/O USB Bridge does not support HD YUY2 formats, the HD YUY2 Formats is not an option in the I/O USB Bridge's Video Format property. Additionally, the UC&C YUY2 Formats are not exposed for I/O USB Bridge, as this property would only expose the supported YUY2 formats (640x360).
- Only exposing a low-resolution format will lead to poor user experience, as Microsoft Teams, Zoom, and other UC&C applications will scale up the small format into large windows. This results in compromised image quality. Generally, low resolution formats such as 640x360 are used for small preview windows or small cells, while HD resolution formats are used for large windows. To support the above use case, the I/O USB Bridge only exposes the low resolution YUY2 format in combination with HD MJPEG formats and does not allow only exposing low resolution formats.

#### USB Connection Requirements

- For most Q-SYS hardware, connect your PC or Mac host to the Q-SYS Core or peripheral's USB-B port or, if supported, the USB-C port.
- For NVM-302E and NVM-302D endpoints, connect to the USB-C port using a USB 3.0 or higher (SuperSpeed) cable. USB 2.0 cables / connections are not supported for USB bridging on NVM Series devices.
- A USB 3.0 or USB-C cable must be 6 feet in length or less. Cables longer than 6 feet may have undetermined results.
- A USB 3.0 or USB-C cable must be 6 feet in length or less. Cables longer than 6 feet may have undetermined results.
- If the Q-SYS device has both USB-B and USB-C ports, only one can be used at a time to connect to a PC or Mac host. If both are connected to hosts, the USB-B port takes priority.
- QSC supports the direct connection between a Q-SYS peripheral and a host device. USB extenders, hubs, and docks are not supported.

**Note:** By default, USB 2.0 connections are not supported for TSC Series Gen 3 USB video bridging. There are two possible orientations for the TSC side of a USB-C cable and currently only one orientation is supported for USB 3.0 connections. The supported orientation for USB 3.0 depends on the type of USB cable and/or adapter used. The simplest method to quickly determine the correct USB cable orientation is to deploy a video bridging design with USB 2.0 disabled (set the TSC’s USB 2.0 Support property to “Disabled”) then connect a USB 3.0 capable Host device to the TSC through the USB 3.0 cable and/or adapter that will be used. If the TSC status indicates it is “Compromised”, flip the cable connection at the TSC connector. Once the TSC is not in a Compromised state, USB 2.0 can be re-enabled (set the TSC’s USB 2.0 Support property to “Enabled”). For more information, see the USB Video Bridge topic.

**Tip:** For most USB-C cables, orientation 1 is seen while the cable is connected with the logo side facing the RJ45 connection. QSC recommends using a USB-C to USB-A cable for most host PCs. USB-C only hosts should then use a common USB-C to USB-A adapter.

![](https://help.qsys.com/Content/Resources/Images/TSC-Series_AV-Bridiging-USB-connections.png)

**Tip:** If a long distance USB bridging solution is required, we recommend the I/O-USB Bridge, which can easily be extended to the desired location via network cabling.

#### Configuration Overview

The USB Video Bridge is a component within the inventory tree of a supported Q-SYS device.

1. Add a Q-SYS device that supports video bridging to your inventory.
2. From the Q-SYS device's properties, set the USB Video Bridge property to 'Enabled'.
3. From the Q-SYS device's inventory tree, drag the USB Video Bridge component into your schematic.
4. Add a Q-SYS  camera to your inventory and drag the Status/Control (Cameras) component into your schematic.
5. Wire the Status/Control (Camera) component to the USB Video Bridge component.

![](https://help.qsys.com/Content/Resources/Images/USB_Bridge/VideoBridgeExample1.png)

**Tip:** You can also route multiple camera streams to one or more USB Video Bridges using a Mediacast Router component. For more information, see Camera Router.

#### Control Panel Behavior by Wiring

The USB Video Bridge displays different control panels depending on what it is wired to. The control panel determines which camera controls are available and how Auto-Privacy operates.

| Wiring Scenario | Control Panel | Description |
|---|---|---|
| Wired to a Camera Router | Legacy control panel | The control panel does not change from previous versions. The USB Video Bridge can proxy most NC-Gen1 camera controls (NC-12x80, NC-20x60, NC-110, NC-90-G2) and a limited subset of NC-Pro15x controls. All camera controls appear in a single panel. |
| Wired to a Mediacast Router | New control panel | The control panel is organized into three tabs: Camera Controls, Bridge Controls, and Status. Only the core set of camera controls are proxied. The Bridge Controls tab provides new Auto-Privacy configuration controls. See Bridge Controls below. |
| Wired directly to a Camera | Determined by the Bridging UI property | The control panel used depends on whether the USB Video Bridge component is new or migrated from a pre-10.4 design. See Bridging UI Behavior below for details. |

**Note:** When a USB Video Bridge is wired to a Camera Router, the legacy control panel is always used regardless of any other property setting. The Camera Router wiring overrides the Bridging UI property.

**Tip:** Both control panels support the same cameras (NC-12x80, NC-20x60, NC-110, NC-90-G2, NC-Pro15x). The difference is in which camera controls are proxied and how Auto-Privacy is configured.

#### Properties

**Tip:** For additional properties that are not listed, refer to the Properties Panel help topic for more information.

### USB Bridging – Video Bridge Properties

These properties are available when the USB Video Bridge property is set to 'Enabled'.

#### UVC Camera Control

When this is enabled (disabled by default), the camera can be controlled by far-end third party applications which support Relative Movement Commands. When disabled, the cameras cannot be controlled by the applications.

#### Mediacast to HDMI Camera Control

As an expansion to Mediacast to HDMI you can provide basic camera control at the NV-32-H endpoint. Each NV-32-H will have a new Mediacast Input tab if at least 1 Mediacast Input is enabled. To see schematic examples of Mediacast and HDMI Video Source, or to see what Properties are available with Auto Privacy, see HDMI I/O (NV-32-H).

#### Video Formats

Select what video formats are allowed to pass from the Q-SYS device to the host application based on the capabilities of your USB infrastructure – USB 2.0 or USB 3.0. See Supported Formats for Video Bridging.

#### USB 2.0 Support

- Core 110f / Core 110c: When set to Enabled, the USB Video Bridge allows video formats compatible with USB 2.0 and 3.0 connections. When set to Disabled, the USB Video Bridge only allows USB 3.0 connections. To force support for USB 3.0 and HD formats exclusively, set this property to Disabled and set the Video Formats property to HD YUY2 Formats. The default is Enabled. Video Bridging on the Core 110c is not supported after version 9.5.
- TSC-70-G3 / TSC-101-G3: When set to Enabled, the USB-C orientation check is bypassed and the USB Video Bridge allows USB 2.0 and 3.0 connections. When set to Disabled, the USB Video Bridge only allows USB 3.0 connections and bridging will only function in USB-C orientation 1. To force support for USB 3.0 and HD formats exclusively, set this property to Disabled and set the Video Formats property to HD YUY2 Formats. The default is Disabled.

### Bridging UI Behavior - Direct Camera Wiring

When a USB Video Bridge is wired directly to a camera (without a router in between), the control panel used is determined by the Bridging UI property. This property controls whether the USB Video Bridge uses the legacy control panel or the new control panel.

#### New USB Video Bridge Components

Components that are freshly created and dragged into a design in Q-SYS Designer 10.4 or later default to the new control panel. The Bridging UI property is automatically set to use the new panel.

#### Existing USB Video Bridge Components

Components that already exist in a design created in a version prior to 10.4 default to the legacy control panel when the design is opened in 10.4. The Bridging UI property is automatically set to use the legacy panel to avoid breaking existing designs. This ensures that migrated designs continue to operate exactly as they did before the upgrade.

#### Camera Router Override

If a USB Video Bridge is wired to a Camera Router, the legacy control panel is always used regardless of the Bridging UI property setting. The Camera Router wiring takes precedence.

#### Camera Architecture Compatibility

| Camera Architecture | Legacy Control Panel | New Control Panel |
|---|---|---|
| NC-Gen1 cameras (NC-12x80, NC-20x60, NC-110, NC-90-G2). | Supported — full NC-Gen1 camera control proxying. | Supported — core camera controls only. |
| NC-Pro15x | Supported — only the subset of controls from the new panel are available; unsupported controls are grayed-out. | Supported — full new panel control set. |

**Note:** NC-Gen1 cameras support both the legacy and new control panels. NC-Pro15x cameras support the new control panel natively. When an NC-Pro15x is used with the legacy control panel (via Camera Router or migrated design), only the controls that also exist in the new panel are functional.

#### Controls

#### Control Tab

Not all controls are supported by all camera models. When a design is running, controls are either not visible (Status/Control component) or grayed-out (Video Bridge component) if not supported by your camera model.

**Note:** Due to the wide variety of Q-SYS camera models and differing default values for camera controls, those default values are not indicated here. Use the Reset all Camera settings (Imaging, PTZ, and Focus) control in the Imaging tab to reveal the defaults for your camera model.

**Note:** NC-Pro15x cameras are supported by the USB Video Bridge. The NC-Pro15x is supported by both the legacy and new control panels. However, when the NC-Pro15x is wired through a Camera Router (which uses the legacy control panel), only the subset of controls that exist in the new control panel are available. Controls that are exclusive to the legacy panel's extended NC-Gen1 camera proxying are not supported for the NC-Pro15x and will appear grayed-out. In other words, any control that is not present in the new control panel will not be available for the NC-Pro15x in the legacy control panel.

### Pan / Tilt / Zoom

#### Pan, Tilt

![](https://help.qsys.com/Content/Resources/Images/Camera_pan_left.png)
![](https://help.qsys.com/Content/Resources/Images/camera_pan_right.png)
![](https://help.qsys.com/Content/Resources/Images/Camera_tilt_up.png)
![](https://help.qsys.com/Content/Resources/Images/camera_tilt_down.png)

Pan left or right (allows for 360° pan), tilt upward or downward. Click and release for small increments, or click and hold to tilt continually until the camera reaches the mechanical limits.

#### Pan/Tilt

![](https://help.qsys.com/Content/Resources/Images/camera_pan_left_tilt_up.png)
![](https://help.qsys.com/Content/Resources/Images/camera_pan_right_tilt_up.png)
![](https://help.qsys.com/Content/Resources/Images/camera_pan_left_tilt_down.png)
![](https://help.qsys.com/Content/Resources/Images/camera_pan_right_tilt_down.png)

(NC Series cameras only) Combination pan and tilt. Click and release for small increments, or click and hold to tilt continually until the camera reaches the mechanical limits.

#### Zoom

![](https://help.qsys.com/Content/Resources/Images/Camera_zoom_out.png)
![](https://help.qsys.com/Content/Resources/Images/Camera_zoom_in.png)

Zooms out or zooms in, giving you a wider or smaller angle of view. Click and release for small increments, or click and hold to zoom continually.

#### Coordinates

![](https://help.qsys.com/Content/Resources/Images/camera_coordinates.png)

Positional coordinates are P T Z F: P=Pan, T=Tilt, Z= Zoom, and F=Focus, with Focus being optional. Each coordinate is separated by a space. A set of coordinates of 0 0 0 (default) puts the camera level, facing front, and zoomed fully out. Appending a fourth value for Focus forces the camera into Manual focus mode. Without a Focus value, Auto Focus (AF) is engaged. Refer to the Control Pins table for valid coordinate value ranges.

**Tip:**  Copy and paste these coordinates into a Q-SYS Snapshot to create camera presets. In addition, you can select the coordinates and type in the desired position if you know it.

**Note:** The Focus coordinate is not supported by NC-110 cameras.

#### Speed by Zoom

When engaged, the speed of the pan, tilt and zoom decreases as you zoom closer to give you more control. The speed of the pan, tilt and zoom increases as the angle of view gets wider. The default is 'On'.

#### Recalibrate PTZ

Recalibrates the camera's PTZ stepper motor locations (Pan, Tilt and Zoom) and returns the cameras to the Privacy position.

**Note:** When cameras are properly configured with the VisionSuite plugins, the Seervision cameras will recall their default position containers 30 seconds after recalibration is complete. ACPR cameras will not recall any default position after recalibration is complete and will remain in their privacy position until a preset is fully loaded.

#### Ceiling Mount

Engaging this button flips the picture upside down to accommodate mounting the camera on the ceiling. The up and down Tilt controls are flipped as well. The default is 'Off'.

#### Is Moving

(NC Series cameras only) This LED control indicates when the camera is actively panning, tilting, or zooming. (Focusing does not affect this control.)

#### Move Completed

(NC Series cameras only) This LED control indicates when the camera has stopped moving. (Focusing does not affect this control.)

#### Home

![](https://help.qsys.com/Content/Resources/Images/Camera_Home_button.png)

The Home button returns the camera to the default Home position, or the position that was saved by the Save Home button.

#### Save Home

![](https://help.qsys.com/Content/Resources/Images/Camera_Save_Home_button.png)

The Save Home button saves the current camera position (PTZ Coordinates) as the Home position.

#### Preset Save

The Preset Save control saves the current PTZ position as a numbered preset, from 1 to *n*. Use this control to store frequently used camera positions for quick recall.

#### Preset Load

The Preset Load control recalls a previously saved numbered PTZ preset, from 1 to *n*. Loading a preset moves the camera to the saved Pan, Tilt, and Zoom position.

#### Load Privacy

![](https://help.qsys.com/Content/Resources/Images/Camera_privacy.png)

When engaged, the Load Privacy button recalls the privacy preset position as captured when the Save Privacy button was clicked. By default the camera is facing backwards and outputs a black video stream. When the button is disengaged, the camera returns to the position it was when the Load Privacy button was engaged. The Load Privacy button is disengaged when a coordinate is entered in the Coordinates field, or if a Q-SYS Snapshot is evoked.

#### Save Privacy

![](https://help.qsys.com/Content/Resources/Images/camera_Save_Privacy.png)

The Save Privacy sets the privacy preset position. This is the location to which the camera returns when the Load Privacy button is clicked, and when the camera first powers up. By default, this location is pointed towards the back of the camera.

#### Auto Privacy

![](https://help.qsys.com/Content/Resources/Images/camera_Auto_Privacy.png)

**Tip:** Auto privacy will not work with un-wired outputs on the Mediacast Router.

- When on, cameras connected to the video bridge automatically enter privacy mode until video is requested (USB connected to a computer and an application viewing the video), at which point the camera exits privacy mode and moves to the home position. When video is no longer requested, the camera returns to privacy mode by recalibrating PTZ and recalling the specified privacy coordinates.
- When off, cameras do not automatically enter privacy mode when no video is requested. When manually entering privacy mode, the PTZ is not recalibrated.

**Note:** If the USB Video Bridge is connected to a Camera Router, the router automatically switches to the Camera 1 input. This is by design, and allows the room to be left in a known good configuration. Connect your room's "default" camera to the router's Camera 1 input.

### Auto-Privacy Scope with Mediacast Router

#### Auto-Privacy Scope

When using the new Mediacast Router, Auto-Privacy only affects cameras that are wired directly to the Mediacast Router that is directly wired to the USB Video Bridge. Cameras connected through cascaded Mediacast Routers are not affected by Auto-Privacy.

For example, if USB Video Bridge 1 is wired to Mediacast Router A, and Mediacast Router A has three cameras wired to it plus a cascaded connection from Mediacast Router B (which has two additional cameras), Auto-Privacy on USB Video Bridge 1 will only control the three cameras on Mediacast Router A. The two cameras on Mediacast Router B are not affected.

**Note:** While Auto-Privacy does not extend through cascaded routers, the USB Video Bridge's proxied camera controls (Camera Controls tab) can control cameras through cascaded Mediacast Routers. This means you can still manually control upstream cameras — Auto-Privacy simply does not automate privacy for them.

**Note:** This scoping behavior provides the same Auto-Privacy functionality as designs using a Camera Router, where Auto-Privacy only affects cameras wired to the single router connected to the bridge.

#### Pan Speed, Tilt Speed, Zoom Speed

Adjust the speed of motor movements for panning, tilting, or zooming the camera, from 0 to 1.00 (default .750). Use your mouse to drag the slider or enter a number.

#### Recall Speed

Adjust the speed of motor movements when recalling PTZ coordinates, such as when loading a saved Snapshot, from 0 to 1.00 (default is 1.00). Use your mouse to drag the slider or enter a number.

### Focus

**Note:** Focus controls are not applicable to NC-110 cameras.

#### Auto Focus

![](https://help.qsys.com/Content/Resources/Images/Camera_auto_focus_on.png)

Toggles Auto Focus on or off (default is 'On'). Auto Focus is turned off when one of the Manual focus buttons is clicked.

#### Focus In, Focus Out

![](https://help.qsys.com/Content/Resources/Images/Camera_Focus_In.png)
![](https://help.qsys.com/Content/Resources/Images/Camera_focus_Out.png)

The Focus In button changes the focus mode to Manual and pushes the focal point toward the background of the shot. Objects in the foreground are less likely to be in focus, objects in the background are more likely to be in focus.

The Focus Out button changes the focus mode to Manual and pushes the focal point toward the foreground in the shot. Objects in the foreground are more likely to be in focus, objects in the background are less like to be in focus.

**Note:** When you first press Focus In or Focus Out, the camera transitions from Auto Focus mode to Manual Focus mode. After this transition, a subsequent press of Focus In or Focus Out affects the focus value. If you wish to adjust focus immediately when coming from Auto Focus mode, then double-click the Focus In or Focus Out buttons.

#### Manual Speed

The Focus Speed slider adjusts the speed at which the Focus In and Focus Out buttons operate, from .001 to .100 . Does not apply to the Auto Focus mode. Use your mouse to drag the slider or enter a number.

#### AF Sensitivity

The Sensitivity drop-down menu controls how aggressive the Auto Focus algorithm operates to keep the camera in focus. Setting this too low can create a semi-blurry image, while setting this too high can create focus-hunting. Does not apply to the Manual Focus mode. Choices are Low, Normal, and High (default).

#### AF Zone

Select an area of the image for the Auto Focus algorithm to prioritize: Center (default), Bottom, or Top. For example, if the camera's view includes a conference table in the bottom of the image but conference participants are seated more toward the top of the image (as in the case of a long conference table), you would set this control to 'Top' to avoid the table being a focus point.

While in emulation or runtime modes, selecting Face enables the Face Focus option for NC-PTZ cameras. This option uses AI to detect faces within the camera's field of view and maintain precise focus on a single person while moving within the frame. When enabled, the system automatically disables HDMI/SDI outputs to allow the camera's AI to deliver the best focus performance. All other Auto-Framing controls will continue to function as usual.

**Note:** Face Focus is not recommended when multiple faces are present, as the camera may focus on a region that does not keep all faces in focus, especially with increased zoom.

### Preview

The Preview screen shows the camera's current view and updates once per second. The screen includes controls for Pan, Tilt, and Zoom as documented in Pan / Tilt / Zoom.

**Note:** TSC Series touch screens can accommodate two or three Preview images on an single UCI before its operation and controls become sluggish.

**Note:** When any of the Auto Framing controls (Enable, Face Count, or Outline Faces) are enabled, the JPEG previews in Q-SYS Designer and on TSC UCIs will only show full FoV. These preview types cannot show the auto framed FoV. Live previews available on devices such as TSC-G3 series will show auto framed FoV, just like the primary Mediacast stream.

#### Imaging Tab

Not all controls are supported by all camera models. When a design is running, controls are either not visible (Status/Control component) or grayed-out (Video Bridge component) if not supported by your camera model.

**Note:** Due to the wide variety of Q-SYS camera models and differing default values for camera imaging controls, those default values are not indicated here. Use the Reset all Camera settings (Imaging, PTZ, and Focus) control to reveal the defaults for your camera model.

#### Reset all Camera settings (Imaging, PTZ, and Focus)

This button resets all of the camera's Control and Imaging tab settings back to their default values, excluding SDI/HDMI Enable and SDI/HDMI Format. Values that are reset to default include:

- All Pan / Tilt / Zoom controls, including the Home and Privacy positions.
- All Focus controls.
- All Imaging, Exposure, White Balance, and Noise Reduction controls.

**Tip:** This is a quick and easy way to go back to Auto mode on all of the settings.

### Imaging

#### Brightness

The general intensity of light in an image, from 0 to 14. Increasing this number makes the image brighter. Decreasing this number and the image will appear darker.

#### Saturation

Amount of total color (chroma) in the image, from 0 to 14. Reducing this number will result in the image displaying dull or muted colors. Increasing this will result in the images colors being more vivid.

#### Sharpness

The boundaries between different tones or colors, from 0 to 14. Increasing this number will improve definition between objects. Decreasing this number will reduce definition, creating blurred lines between objects.

#### Contrast

The separation between the darkest and brightest parts of an image, from 0 to 14. Increasing this number will make the separation grow, decreasing this number will reduce the separation.

### Exposure

#### Mode

Toggles between Auto and Manual. In Auto Mode (default), Aperture, Shutter, and Gain values are set automatically.

#### Backlight Comp

With this mode selected, a dark subject against a bright background (or a bright light in a dark image) will be compensated for by allowing more light in to brighten the image. With this mode selected in normal lighting conditions, the image will be overexposed. The default is 'Off'.

#### Anti-Flicker

Toggles whether to reduce the "beating" pattern created by the camera's exposure time and frequency of the lighting source. When on (default), the shutter's exposure time is increased to reduce the image "flicker" artifacts in the image. For very bright scenes, turn this off to allow the camera to reduces the exposure time and prevent the image from being overexposed.

> #### HDR Mode
>
> HDR improves image quality in rooms with both bright and dark areas. For example, details are preserved when people are presenting in front of a screen or sitting in a conference room with large windows. This makes faces and background details clearer and more balanced. HDR is enabled by default.
>
> **Note:** This applies to NC-90-G2 cameras only.

#### Compensation

Increase this value to make the image brighter reduce it to make it darker, from -7 to 7. This is the best adjustment to compensate for changes made by the Auto Exposure Mode.

#### Gain Limit

The camera increases the gain in its image sensor up to this limit to get the best image exposure, from 0 to 15. Too high of a gain shows more noise, while too low can create a darker image.

#### Dynamic Range

The range in which a camera can successfully capture the lightest and darkest area of an image, from 0 to 8. Increasing the range can lead to blurring and loss of detail. Too little dynamic range and there will not be separation of color or contrast between light and dark components in an image. This field is available in both Auto and Manual Modes.

#### Aperture

This controls the iris in the lens of the camera. Moving the slider to right increases the f-stop and makes the iris smaller, reducing the amount of light and extending the field of view. Moving the slider to the left does just the opposite. You can select from f/1.8 , f/2.0, f/2.4, f/2.8, f/3.4, f/4.0, f/4.8, f/5.6, f/6.8, f/8.0, f/9.6, f/11.0, and Close.

#### Shutter

This controls the camera's exposure time, in fractions of a second. The longer the exposure time, more light is allowed into the camera, which makes the image brighter. You can select from 1/30, 1/60, 1/90, 1/100, 1/125, 1/180, 1/250, 1/350, 1/500, 1/725, 1/1000, 1/1500, 1/2000, 1/3000, 1/4000, 1/6000, or 1/10000.

#### Gain

Often referred to as 'iris gain', this adjustment brightens or darkens the image sensor's output, from 0 to 7. Video with high gain is likely to be very 'noisy' or 'grainy'.

### White Balance

#### Mode

White balance adjusts the camera's color settings to compensate for the ambient lighting conditions. To our eyes, white looks white regardless of the ambient lighting. However, if you take a picture under fluorescent light, it looks greenish. You can adjust the camera settings to make the white appear white under these and other lighting conditions.

Select from these options:

- Auto: (Default) Full automatic mode for White Balance.
- Indoor/3000K: (PTZ-IP Series cameras only) Preset for indoor lighting with color temperatures around 3000° Kelvin
- Outdoor/5000K: (PTZ-IP Series cameras only) Preset for outdoor lighting with color temperatures around 5000° Kelvin
- Manual: Full manual mode for White Balance. Manual mode activates the Manual Red Gain and Manual Blue Gain controls.
- One Push:The functionality depends on the camera series:
  - NC Series: This mode is recommended for difficult lighting situations where each camera in a room experiences different lighting. Simply aim the camera at a 18% gray card (that occupies the entire image), press the One Push button, and the camera will self-calibrate. During the calibration period (approximately 5 seconds), all White Balance controls are disabled. Once the calibration is complete, the White Balance controls are re-enabled and the camera then transitions to Manual mode.
  - PTZ-IP Series: When selected, the camera uses its Auto White Balance algorithm once and then does not adjust the white balance again unless you click the One Push button again.

**Tip:** When you toggle an NC Series camera's White Balance Mode from 'Auto' to 'Manual', the current White Balance values are retained from the camera itself, not from the camera's Status/Control component or USB Video Bridge component. This means that you can "lock in" the current White Balance 'Auto' values simply by switching to 'Manual', and then adjust the White Balance controls as needed.

#### AWB Sensitivity

Sensitivity setting for Auto White Balance mode – Low (default), Medium, or High. Adjusting this will adjust the threshold for the AWB algorithm to recalculate.

#### AWB One Push

Momentary button to toggle the One Push functionality as described in **Mode** above. If you press the AWB One Push button while in any other White Balance mode, it causes the camera to enter One Push mode.

#### Hue

If the you believe the camera's white balance algorithm isn't quite right, or the display isn't showing whites as white, manually adjust the Hue setting to achieve the desired white – from 0 to 14.

#### Auto Red, Blue Gain

In 'Auto' white balance Mode, this sets the target value for the amount of red or blue in an image, from 1 to 255. For NC Series cameras, set these values to better support challenging lighting conditions.

#### Manual Red, Blue Gain

In 'Manual' white balance Mode, this adjusts the amount of red or blue in an image, from 1 to 5000.

### Noise Reduction

**Note:** 2D NR and Hot Pixel controls are not supported by NC Series cameras.

#### 2D NR Mode

Select the type of 2D (spatial) noise reduction:

- Off: Disable 2D noise reduction.
- Auto: (Default) The camera will attempt to eliminate spatial noise in the image.
- Manual: Enables the 2D NR control.

#### 3D NR Enable

Temporal noise in the image can be effectively reduced by enabling 3D Noise Reduction. The amount of 3D NR reduction applied to the image is determined by the 3D NR control. The higher the value, the more temporal / 3D noise is removed. Set too high, the image will create "ghosting" artifacts behind moving images. 3D NR is enabled by default.

#### Hot Pixel Enable

Toggle whether to allow the camera to compensate for bad pixels in the camera's image sensor. Often seen as bright or "hot" pixels, these can be effectively eliminated by enabling this Hot Pixel compensation setting. This control is disabled by default.

#### 2D NR

In 'Manual' 2D NR mode, select how much to spatially adjust the image, from 1 to 5. The higher the value, the more the image is softened / blurred.

#### 3D NR

When 3D NR is enabled, select how much to temporally filter the image, from 1 to 11. The higher the value, the more 3D noise is filtered.

#### Hot Pixel

When Hot Pixel is enabled, select how much to compensate for bad pixels, from 1 to 5. The higher the value, the more consecutive bad pixels can be compensated for / filtered out.

### SDI/HDMI Format

**Note:** This section is not applicable to NC-110 cameras.

#### Imaging Frame Rate (Hz)

Select the camera's frame rate. Available choices are determined by the camera model:

NC-Pro15x: 30Hz or 60Hz

NC-12x80 and NC-20x60: 50Hz, 59.94Hz, or 60Hz

#### Apply

Applies chosen frame rate to NC-Pro15x camera. This will reboot the camera.

#### SDI/HDMI Enable

When enabled, the SDI and HDMI outputs are active, otherwise they are turned off (default is off). The SDI/HDMI outputs are turned on whenever the OSD is turned on (ID Mode is on).

**Note:** After a Factory Reset of NC-12x80 and NC-20x60 cameras, the HDMI output and OSD (ID Mode) remain enabled if the camera is not connected to a Q-SYS Core processor in a design.

#### SDI/HDMI Mode

For NC-12x80 and NC-20x60 camera models only, this control toggles between SDI mode ('on') and HDMI mode ('off', default) when the SDI/HDMI Enable control is on.

**Note:** NC Series PTZ cameras support the usage of either HDMI or SDI, but not both simultaneously.

#### SDI/HDMI Format

Select the video format for the SDI and HDMI camera outputs. Selections depend on the camera model, selected SDI/HDMI Mode, and selected Imaging Frame Rate (Hz).

**Note:** Same video format required for SDI and HDMI (cannot select different formats for SDI and HDMI).

**Note:** When 3840x2160 (4K) is selected for HDMI, video will not be outputted to SDI.

| Camera Model and Frame Rate | HDMI Mode | SDI Mode | HDMI/SDI Mode |
|---|---|---|---|
| NC-Pro15x @ 60Hz | 2160p30 1080p60 1080p30 1080i60 720p60 720p30 | 1080p60 1080p30 1080i60 720p60 | Yes |
| NC-Pro15x @ 59.94Hz | 2160p29.97 1080p59.94 1080p29.97 1080i59.94 720p59.94 720p29.97 | 1080p59.94 1080p29.97 1080i59.94 720p59.94 | Yes |
| NC-Pro15x @ 50Hz | 2160p25 1080p50 1080p25 1080i50 720p50 720p25 | 1080p50 1080p25 1080i50 720p50 | Yes |
| NC-Pro15x @ 30Hz | 2160p30 1080p30 720p30 | 1080p30 | Yes |
| NC-Pro15x @ 29.97Hz | 2160p29.97 1080p29.97 720p29.97 | 1080p29.97 | Yes |
| NC-Pro15x @ 25Hz | 2160p25 1080p25 720p25 | 1080p25 | Yes |
| NC-Pro15x @ 23.98Hz | 2160p23.98 1080p23.98 720p23.98 | 1080p23.98 | Yes |
| NC-12x80 and NC-20x60 @ 60Hz 1 | 2160p30 1080p60 1080p30 1080i60 720p60 720p30 | 1080p60 1080p30 1080i60 720p60 | N/A |
| NC-12x80 and NC-20x60 @ 59.94Hz | 2160p29.97 1080p59.94 1080p29.97 1080i59.94 720p59.94 720p29.97 | 1080p59.94 1080p29.97 1080i59.94 720p59.94 | N/A |
| NC-12x80 and NC-20x60 @ 50Hz | 2160p25 1080p50 1080p25 1080i50 720p50 720p25 | 1080p50 1080p25 1080i50 720p50 | N/A |

###### 1. NC-12x80 and NC-20x60 cameras reset to 1080p60 HDMI during a Factory Reset.

#### SDI Level A/B

For NC-12x80 and NC-20x60 camera models only, select whether the SDI output is Level A (most common) or Level B (interleaved). This control is applicable when a 3G-SDI format is selected (formats 1080p50 and higher). For HD-SDI formats (lower than 1080p50), this control is not applicable.

#### IP Streams Tab

### Preview Stream

The Preview Stream is disabled by default. The Preview Stream is a lower resolution (360p maximum) H.264 stream that can be viewed by third-party applications and hardware decoders.

**Note:** The Preview Stream is always multicast, no matter how many devices on the network request it. If your network doesn't support multicasting or you want to prevent third-party device access to the Preview Stream, it can easily be disabled with the Preview Stream Enable toggle.

#### Preview Stream Enable

The Preview Stream is disabled by default. Use this control to toggle it on or off. When enabled, the camera multicasts the Preview Stream to any clients (Q-SYS devices or third-party devices) that request a stream from the RTSP URL.

**Tip:** For NC Series cameras running in a Q-SYS Secure Mode design, preview stream encryption can be toggled on or off at runtime in Core Manager under Video > Cameras > Privacy.

#### RTSP URL

When the Preview Stream is enabled, this control displays the camera's RTSP server URL for the stream. The control is empty if Preview Stream is disabled.

**Tip:** USB Bridging devices also display this control, allowing third-party RTSP clients to follow the USB Bridge's sources as they change.

#### RTP Address

This control shows the actual RTP address the camera uses to multicast the Preview Stream. Use Q-SYS Core Manager to configure multicast addressing.

#### Streaming Mode

Select the resolution for the Preview Stream. Normally, you should leave this set to 'Auto', which allows Q-SYS to automatically set the resolution and frames per second (fps) based on the capabilities of the hardware. However, you can manually choose a resolution based on your needs.

- Auto (default)
- h.264 640x360
- h.264 480x270
- h.264 320x180

**Note:** Changing the Streaming Mode may disrupt IP streams and HDMI/SDI outputs.

#### Streaming Mode > fps

When Streaming Mode is set to 'Auto', the frames per second (fps) value is automatically adjusted for the Preview Stream. When a manual resolution is selected, you can choose an fps value from 1 to 30 (15 is default).

#### Video Format

This read-only control shows the current, actively streaming format of the Preview Stream.

#### Max Bitrate (Mbps)

The Preview Stream's bitrate will not exceed the value specified here, from .500 to 2.00.

### Mediacast Stream

The Mediacast Stream is a high resolution H.264-only stream for output to Q-SYS USB Bridging devices for playback on a USB host device, such as PC with conference software. The USB Video Bridge decompresses the H.264 stream and locally scales the resolution and frame rate to match format that the USB host requests.

#### RTP Address

This read-only control indicates the RTP address being used by the Mediacast stream, whether multicasting or unicasting.

#### Video Format

This read-only control shows the current, actively streaming format of the Mediacast stream.

#### Max Bitrate

The average Mediacast Stream bitrate will not exceed the value specified here, from 1.00 to 25.0.

**Note:** Instantaneous bitrate can exceed this value up to the limitations of the network.

#### Peak Frame Bitrate

This control defaults to 60 Mbps and limits each frame’s network bitrate, as averaged over the entire frame’s period. When set to 60Mbps, a gigabit Ethernet uplink port can support 1000/60 = 16 cameras. Users should reserve this bitrate setting for NV Decoders that also receive camera streams for USB Bridging or HDMI outputs (meaning, reduce the Encoder bitrates for each simultaneous camera stream that a NV Decoder will receive).

### NDI (NC-Pro15x)

The NC-Pro15x supports NDI (Network Device Interface) streaming, allowing the camera to deliver low-latecy, IP-based video to NDI-compatible production environments over standard Ethernet. The NC-Pro15x implements NDI|HX2.

NDI video is not routed, processed, or distributed through Q-SYS; it is sent directly from the camera to NDI receivers on the network. Q-SYS continues to provide camera control, monitoring, and automation while NDI handles the video transport for production workflows.

#### NDI Enable

Enables the NDI stream on the NC-Pro15x. When NDI is enabled alongside Mediacast, both streams share the same IP stream, and the resolution is limited to 1920×1080p29.97 or 1080p25, depending on the Imaging Frame Rate. Mediacast and USB Video Bridging continue to function normally.

#### NDI Only

Enables NDI Only mode, which disables Mediacast streaming and USB Video Bridges. Downstream USB Video Bridges will display an offline screen while NDI Only is active.

Use NDI Only mode when your production workflow requires formats that are not compatible with Mediacast, such as 4K resolution, H.265 codec, or embedded audio.

**Note:** NDI Enable and NDI Only are mutually managed. If NDI Only is active and you disable NDI Enable, NDI Only is automatically disabled first.

When NDI Only is enabled, the following additional controls become available:

#### Video Resolution and fps

Select the resolution and frame rate for the NDI stream. Available options are determined by the camera's Imaging Frame Rate (Hz) setting and are populated dynamically by the camera firmware.

#### Video Codec

Select the video codec for the NDI stream (e.g., H.264, H.265). Available options are determined by the camera firmware. H.265 offers better compression efficiency at higher resolutions such as 4K but requires NDI receivers that support H.265 decoding.

#### Video Format

Read-only. Displays the current, actively streaming format of the NDI stream.

#### I Frame Interval (sec)

Sets the interval, in seconds, between I-frames (keyframes) in the NDI stream. Available options are determined by the camera firmware. Shorter intervals improve seek performance and stream recovery at the cost of higher bitrate. Longer intervals improve compression efficiency.

#### Bit Rate Control

Select the bitrate control mode for the NDI stream (e.g., CBR, VBR). Available options are determined by the camera firmware. CBR provides a predictable, steady bitrate suitable for bandwidth-constrained networks. VBR allows the encoder to dynamically adjust bitrate based on scene complexity, which can improve image quality.

#### Target Bitrate (Mbps)

Sets the target bitrate for the NDI stream, in megabits per second. Higher values improve image quality but consume more network bandwidth.

**Note:** Preview Streams are not affected by NDI Only mode and continue to function.

**Note:** You can save NDI and NDI Only configurations in a Snapshot and recall them from a UCI or touch screen. For example, in a blended space that serves as both a meeting room and a live broadcast studio, you can create one Snapshot for the meeting configuration (NDI Only off, Mediacast active) and another for the broadcast configuration (NDI Only on), and switch between them with a button press. Embedded audio settings are not included in Snapshots. Those must be configured separately through the NC-Pro15x Advanced Web Pages.

#### Embedded Audio for NDI

The NC-Pro15x supports embedded audio in the NDI stream via its XLR audio inputs. This is intended for live production scenarios where audio needs to travel with the video over NDI.

**Note:** Mediacast and USB Video Bridging do not support embedded audio / video streams. Audio is forced off on RTSP / RTP streams. Enabling NDI audio does not impact Mediacast or Preview streams.

**Note:** Embedded audio configuration is not available from Q-SYS control panels. You must configure it through the NC-Pro15x Advanced Web Pages. Audio settings are stored on the camera itself and persist across design loads, but they are not included in Snapshots. If you need to switch between audio-on and audio-off configurations, you must change the setting manually in the Advanced Web Pages.

#### To Enable Embedded Audio for NDI

1. Navigate to the NC-Pro15x Advanced Web Pages. Click the gear icon in the top left of the web page, then click the gear icon on the sidebar to access the advanced settings.
2. Enable Audio Input. Go to Audio and set Audio Input to Enable. The XLR Left and Right ports correspond to "Input Terminal / MIC." Options include:

   - +48 - Enables phantom power for microphones that require it.
   - Attenuator - Adds an inline resistor to reduce signal level in noisy environments.
3. Enable NDI Audio Transmission. Go to Communication >External Connection (IP). Under NDI|HDX, select Enable. Under Audio Transmission, select Enable.

#### Status

The following information is available only when the USB Video Bridge is set to 'Enabled' in the properties and the USB Video Bridge component is in the schematic.

**Note:** In order to see the data in the fields listed below, you must have a network connection between the camera and the I/O USB Bridge, and a USB connection to an output device. The output device must be receiving and displaying the video. If there is no signal flow, there are no statistics.

### Input

#### Input LED

Indicates whether or not there is active input to the Q-SYS video input device.

#### Input Connection

The network name of the Q-SYS video input device.

#### Bitrate (Kb/s)

The current input video bitrate, in kilobits per second.

#### Frames per Sec

Number of frames per second being sent by the video device.

#### Frame Count

Total number of frames sent.

#### Packet Count

Total number of packets since the last reset.

#### Packets Lost

Number of packets lost since the last reset.

#### Packet Loss%

The percentage of packets lost based on Packets Lost and Packet Count.

#### Test Button

Test the network setup for the Q-SYS video streaming implementation without having a PC or any USB connection. This tests QoS and IGMP on multicast.

### USB

#### USB Active LED

Video Bridge USB Active: Indicates if the USB is active or not.

#### USB Bridge Name

The network name of the Q-SYS video bridging device.

#### Video Format

Displays the format of the video present on the USB – for example, "1920x1080p30".

#### Encoding

Displays the type of encoding used for the USB video stream - for example, "MJPEG".

#### USB Speed

Displays the detected USB speed capability of the connection – for example, "High Speed (2.0)".

#### Bitrate (Mb/s)

USB bitrate, in megabits per second.

#### Frames per Sec

USB frames per second

#### SRC-

The number of samples removed in order to match the USB clock with the Q-SYS PTP clock

#### SRC+

The number of samples added in order to match the USB clock with the Q-SYS PTP clock

### Reset

#### Reset Button

Clears the readings, and restarts monitoring.

#### Bridge Controls

The Bridge Controls tab is available when the USB Video Bridge is wired to a Mediacast Router, or when wired directly to a camera using the new control panel. These controls manage privacy behavior for the bridge and its connected cameras.

#### All Cameras Privacy

Puts all cameras connected to the Mediacast Router that is directly wired to this USB Video Bridge into privacy mode. This is the same button as the Privacy Mode button in previous versions, renamed to better reflect its behavior.

- When turned on: All cameras wired to the Mediacast Router that is directly wired to the USB Video Bridge enter their own privacy mode, just as if each camera's individual Privacy button had been pressed. While this button is on, the bridge enters its own Privacy Mode and will only output the system's Privacy Image. Even if someone manually takes the currently selected camera out of privacy mode, or switches the source to any other Mediacast source, the bridge will not show video. The All Cameras Privacy button must be turned off to resume bridging video.
- When turned off: All cameras wired to the Mediacast Router that is directly wired to the USB Video Bridge exit their own privacy mode. The USB Video Bridge exits its own Privacy Mode and resumes bridging its video source, as long as that source is not independently in its own privacy mode.

**Note:** This button's state is not influenced by any upstream cameras or sources. It supersedes individual camera privacy operation. While All Cameras Privacy is on, the bridge will not output video regardless of individual camera states.

#### Camera's Privacy

Puts the currently selected camera into its own privacy mode. This is a proxy of the individual camera's Privacy control button, provided here on the Bridge Controls tab for convenience.

- When turned on: The currently selected camera enters its privacy mode and returns to its saved privacy position. Other cameras connected to the Mediacast Router are not affected.

- When turned off: The currently selected camera exits its privacy mode.

**Note:** This button controls only the currently selected camera. To put all cameras into privacy mode simultaneously, use the All Cameras Privacy button instead.

#### AP Calibrate

Controls whether cameras are re-calibrated when Auto-Privacy is triggered. This is a per-bridge setting.

- When on (default): After the Auto-Privacy delay expires, each camera connected to the bridge's Mediacast Router has its Recalibrate PTZ button pressed, recalibrating each camera's pan, tilt, and zoom stepper motor positions. Camera controls are disabled during recalibration. After recalibration completes, each camera returns to its privacy position and controls are re-enabled.
- When off: Cameras are not re-calibrated when Auto-Privacy is triggered. Cameras go directly to their privacy position without recalibrating.

**Note:** AP Calibrate and AP Reset Router are per-bridge settings — each USB Video Bridge has its own independent settings. These settings are not shared or synchronized with other USB Video Bridges, even if multiple bridges are wired to the same Mediacast Router.

#### AP Reset Router

Controls whether the Mediacast Router resets its source selection when Auto-Privacy is triggered. This is a per-bridge setting.

- When on (default): After the Auto-Privacy delay expires, the Mediacast Router resets its selection to input 1. This ensures the room returns to a known default camera when the next meeting begins.

- When off: The Mediacast Router selection is not changed when Auto-Privacy is triggered. The router remains on whichever input was last selected.

**Note:** AP Calibrate and AP Reset Router are per-bridge settings — each USB Video Bridge has its own independent settings. These settings are not shared or synchronized with other USB Video Bridges, even if multiple bridges are wired to the same Mediacast Router.

#### AP Delay

Sets the Auto-Privacy delay in seconds, from 1 to 600 (default is 60). After video is turned off (or USB is disconnected) and the AP Delay timeout period expires, connected cameras return to privacy mode.

#### Control Pins

### Bridge Controls

| Pin Name | Value | String | Position | Pins Available | Description |
|---|---|---|---|---|---|
| All Cameras Privacy | 0 1 | false true | 0.00 1.00 | Input / Output | Puts all cameras on the directly wired Mediacast Router into privacy mode. While on, the bridge only outputs the system's Privacy Image. |
| Auto Privacy (Camera Privacy) | 0 1 | false true | 0.00 1.00 | Input / Output | Proxy of the currently selected camera's individual Privacy control. |
| AP Recalibrate (AP Calibrate) | 0 1 | false true | 0.00 1.00 | Input / Output | When on, cameras recalibrate PTZ after Auto-Privacy triggers. Default: on. |
| AP Reset Router | 0 1 | false true | 0.00 1.00 | Input / Output | Resets the Mediacast Router source selection to Input 1 when Auto-Privacy is triggered. |
| AP Delay | 1.00 to 600 | 1.00s to 600s | 0.00 to 1.00 | Input / Output | Sets the Auto-Privacy delay in seconds, from 1 to 600 (default is 60). |

### Video Status

The following control pins are available when the Status component or the USB Video Bridge component is selected.

| Pin Name | Value | String | Position | Pins Available |
|---|---|---|---|---|
| IP Streams 1 and 2 | IP Streams 1 and 2 | IP Streams 1 and 2 | IP Streams 1 and 2 | IP Streams 1 and 2 |
| Bitrate | 0.0000 and up | 0.0000 and up | 0.00 to 1.00 | Output |
| FPS | 0 to 30 | 0 to 30 | 0.00 to 1.00 | Output |
| Frame Count | 0 and up | 0 and up | 0.00 to 1.00 | Output |
| Packet Count | 0 and up | 0 and up | 0.00 to 1.00 | Output |
| Packet Loss Percentage | 0.00 to 100 | 0.00% to 100% | 0.00 to 1.00 | Output |
| Packets Lost | 0 and up | 0 and up | 0.00 to 1.00 | Output |
| Test Stream 1, 2 | 0 1 | false true | 0 1.00 | Input / Output |
| USB | USB | USB | USB | USB |
| Active | 0 1 | false true | 0 1.00 | Output |
| Bitrate | 0.0000 and up | 0 and up | 0.00 to 1.00 | Output |
| Bridge Name | (text) | (text) | (text) | Output |
| Encoding | (text) | (text) | (text) | Output |
| FPS | 0 to 30 | 0 to 30 | 0.00 to 1.00 | Output |
| SRC- | 0 and up | 0 and up | 0.00 to 1.00 | Output |
| SRC+ | 0 and up | 0 and up | 0.00 to 1.00 | Output |
| USB Speed | (text) | (text) | (text) | Output |
| Video Format | (text) | (text) | (text) | Output |
| Input Active | 0 1 | false true | 0 1.00 | Output |
| Input Connection | (text) | (text) | (text) | Output |
| Reset | 0 1 | 0 or false 1 or true | 0.00 1.00 | Input / Output |

## Video Controls

### Exposure

| Pin Name | Value | String | Position | Direction |
|---|---|---|---|---|
| Anti-Flicker | 0 1 | off on | 0.00 1.00 | Input / Output |
| Aperture | 1 to 22 | f/1.8 , f/2.0, f/2.4, f/2.8, f/3.4, f/4.0, f/4.8, f/5.6, f/6.8, f/8.0, f/9.6, f/11.0, Close | 0, 0.083, 0.167, 0. 250, 0 .333, 0.417, 0.500, 0.583, 0 .667, 0.750, 0.833, 0.917, 1.00 | Input / Output |
| Backlight Comp | 0 1 | no yes | 0.00 1.00 | Input / Output |
| Compensation | -7 to +7 | -7 to 7 | 0, 0.071, 0.143, 0.214, 0 .286, 0.357, 0.429, 0.500, 0 .571, 0.643, 0.714, 0 .786, 0.857, 0.929, 1.0 | Input / Output |
| Dynamic Range | 0 to 8 | 0 to 8 | 0.125, 0.250, 0.375, 0.500, 0 .625, 0.750, 0.875, 1.00 | Input / Output |
| Gain | 0 to 7 | 0 to 7 | 0, 0.143, 0.286, 0.429, 0.571, 0.714, 0.857, 1.00 | Input / Output |
| Gain Limit | 0 to 15 | 0 to 15 | 0, 0.067, 0.133, 0.200, 0 .267, 0.333, 0.400, 0.467, 0 .533, 0.600, 0.667, 0.733, 0.800, 0.867, 0.933, 1.00 | Input / Output |
| Mode | N / A | off, auto, or manual | N / A | Input / Output |
| Shutter | 30, 60, 90, 100, 125, 180, 250, 350, 500, 725, 1000, 1500, 2000, 3000, 4000, 6000, 10000 | 1/30, 1/60, 1/90, 1/100, 1/125, 1/180, 1/250, 1/350, 1/500, 1/725, 1/1000, 1/1500, 1/2000, 1/3000, 1/4000, 1/6000, 1/10000 | 0, .083, 0.167, 0.250, 0.333, 0.417, 0.500, 0.583, 0.667, 0.750, 0.833, 0.917, 1.00 | Input / Output |

### Focus

| Pin Name | Value | String | Position | Direction |
|---|---|---|---|---|
| AF | 1 0 | true false | 1.00 0.00 | Input / Output |
| AF Zone | N / A | center, bottom, top, face | N / A | Input / Output |
| In | 0 or momentary 1 | 0 or momentary 1 | 0.00 momentary 1.00 | Input / Output |
| Manual Speed | 0.001 to 0.100 | 0.001 to 0.100 |  | Input / Output |
| Out | 0 or momentary 1 | 0 or momentary 1 | 0.00 momentary 1.00 | Input / Output |
| Sensitivity | N / A | Low, Normal, High | N / A | Input / Output |

### Imaging

| Pin Name | Value | String | Position | Direction |
|---|---|---|---|---|
| Brightness | 0 to 14 | 0 to 14 | 0, 0.071, 0.143, 0.214, 0.286, 0.357, 0.429, 0.500, 0.571,0.643, 0.714, 0.786, 0.857, 0.929, 1.00 | Input / Output |
| Contrast | 0 to 14 | 0 to 14 | 0, 0.071, 0.143, 0.214, 0.286, 0.357, 0.429, 0.500, 0.571, 0.643, 0.714, 0.786, 0.857, 0.929, 1.00 | Input / Output |
| Reset Cam Settings | 0 1 | 0 or false 1 or true | 0.00 1.00 | Input / Output |
| Saturation | 0 to 14 | 0 to 14 | 0, 0.071, 0.143, 0.214, 0.286, 0.357, 0.429, 0.500, 0.571, 0.643, 0.714, 0.786, 0.857, 0.929, 1.00 | Input / Output |
| Sharpness | 0 to 14 | 0 to 14 | 0, 0.071, 0.143, 0.214, 0.286, 0.357, 0.429, 0.500, 0.571, 0.643, 0.714, 0.786, 0.857, 0.929, 1.00 | Input / Output |

### IP Stream

#### Mediacast Stream

| Pin Name | Value | String | Position | Direction |
|---|---|---|---|---|
| Max Bitrate | 1.00 to 30.0 | 1.00 to 30.0 | 0.000 to 1.00 | Input / Output |
| RTP Address | text | text | text | Output |
| Video Format | text | text | text | Output |

#### Preview Stream

| Pin Name | Value | String | Position | Direction |
|---|---|---|---|---|
| Enable | 0 1 | no yes | 0.00 1.00 | Input / Output |
| Max Bitrate | 0.500 to 2.00 | 0.500 to 2.00 | 0.000 to 1.00 | Input / Output |
| RTP Address | text | text | text | Output |
| RTSP URL | text | text | text | Output |
| Streaming Mode Format | N/A | Auto h.264 640x360 h.264 480x270 h.264 320x180 | N/A | Input / Output |
| Streaming Mode Framing Rate | 1 to 30 | 1 to 30 | 0.000 to 1.00 | Input / Output |
| Video Format | text | text | text | Output |

#### Noise Reduction

| Pin Name | Value | String | Position | Direction |
|---|---|---|---|---|
| 2D NR | 1 to 5 | 1 to 5 | 0, 0.250, 0.500, 0.750, 1.00 | Input / Output |
| 2D NR Mode | N/A | Auto, Off, Manual | N/A | Input / Output |
| 3D NR | 1 to 8 |  |  | Input / Output |
| 3D NR Enable | 0 1 | no yes | 0.00 1.00 | Input / Output |
| Hot Pixel | 1 to 5 | 1 to 5 | 0, 0.250, 0.500, 0.750, 1.00 | Input / Output |
| Hot Pixel Enable | 0 1 | no yes | 0.00 1.00 | Input / Output |

#### Pan-Tilt-Zoom

| Pin Name | Value | String | Position | Direction |
|---|---|---|---|---|
| Auto Privacy Mode | 0 1 | false true | 0.00 1.00 | Input / Output |
| Auto-Privacy Delay | 1.00 to 600 | 1.00s to 600s | 0.00 to 1.00 | Input / Output |
| Ceiling Mount | 0 1 | no yes | 0.00 1.00 | Input / Output |
| Coordinates | N/A | Pan= -0.9936 to 0 to +0.9936 Tilt = -0.9936 to 2.9808 Zoom = 0.000000 to 1 Focus = 0.00000 to 1 The coordinates are entered in above order, separated by a space. | N/A | Input / Output |
| Home | 0 1 | 0 or false 1 or true | 0.00 1.00 | Input / Output |
| Is Moving | 0 1 | false true | 0.00 1.00 | Input / Output |
| Pan Left | 0 momentary 1 | false momentary true | 0.00 momentary 1.00 | Input / Output |
| Pan Left / Tilt Down | 0 momentary 1 | false momentary true | 0.00 momentary 1.00 | Input / Output |
| Pan Left / Tilt Up | 0 momentary 1 | false momentary true | 0.00 momentary 1.00 | Input / Output |
| Pan Right | 0 momentary 1 | false momentary true | 0.00 momentary 1.00 | Input / Output |
| Pan Right / Tilt Down | 0 momentary 1 | false momentary true | 0.00 momentary 1.00 | Input / Output |
| Pan Right / Tilt Up | 0 momentary 1 | false momentary true | 0.00 momentary 1.00 | Input / Output |
| Pan Speed | 0.000 to 1 | 0 to 1.00 | 0 to 1.00 | Input / Output |
| Preset Load | 1 to n | 1 to n | 0.00 to 1.00 | Input / Output |
| Preset Save | 1 to n | 1 to n | 0.00 to 1.00 | Input / Output |
| Privacy Mode | 0 1 | 0 or false 1 or true | 0.00 1.00 | Input / Output |
| Recalibrate PTZ | 0 1 | 0 or false 1 or true | 0.00 1.00 | Input / Output |
| Recall Speed | 0 to 1.00 | 0 to 1.00 | 0.00 to 1.00 | Input / Output |
| Save Home | 0 1 | 0 or false 1 or true | 0.00 1.00 | Input / Output |
| Save Privacy | 0 1 | 0 or false 1 or true | 0.00 1.00 | Input / Output |
| Speed By Zoom | 0 to 1.00 | 0 to 1.00 | 0.00 to 1.00 | Input / Output |
| Tilt Down | 0 momentary 1 | false momentary true | 0.00 momentary 1.00 | Input / Output |
| Tilt Speed | 0 to 1.00 | 0 to 1.00 | 0.00 to1.00 | Input / Output |
| Tilt Up | 0 momentary 1 | false momentary true | 0.00 momentary 1.00 | Input / Output |
| Zoom In | 0 momentary 1 | false momentary true | 0.00 momentary 1.00 | Input / Output |
| Zoom Out | 0 momentary 1 | false momentary true | 0.00 momentary 1.00 | Input / Output |
| Zoom Speed | 0 to 1.00 | 0 to 1.00 | 0.00 to 1.00 | Input / Output |

#### Video Format

| Pin Name | Value | String | Position | Direction |
|---|---|---|---|---|
| Imaging Frame Rate (Hz) | N/A | Camera model-dependent. See "Controls" section for valid choices. | N/A | Input / Output |
| SDI Level A/B | 0 1 | no yes | 0.00 1.00 | Input / Output |
| SDI/HDMI Enable | 0 1 | no yes | 0.00 1.00 | Input / Output |
| SDI/HDMI Format | N/A | Camera model-dependent. See "Controls" section for valid choices. | N/A | Input / Output |
| SDI/HDMI Mode | 0 1 | no yes | 0.00 1.00 | Input / Output |

#### White Balance

| Pin Name | Value | String | Position | Direction |
|---|---|---|---|---|
| Auto Blue Gain | 1 to 255 | 1 to 255 | 0.00 to 1.00 | Input / Output |
| Auto Red Gain | 1 to 255 | 1 to 255 | 0.00 to 1.00 | Input / Output |
| AWB One Push | 0 1 | 0 or false 1 or true | 0.00 1.00 | Input / Output |
| AWB Sensitivity | N/A | Low, Mid, High | N/A | Input / Output |
| Hue | 0 to 14 | 0 to 14 | 0, 0.071, 0.143, 0.214, 0.286, 0.357, 0.429, 0.500, 0.571, 0.643, 0.714, 0.786, 0.857, 0.929, 1.00 | Input / Output |
| Manual Blue Gain | 1 to 5000 | 1 to 5000 | 0.00 to 1.00 | Input / Output |
| Manual Red Gain | 1 to 5000 | 1 to 5000 | 0.00 to 1.00 | Input / Output |
| Mode | N/A | Auto, Manual, Indoor/3000K, Outdoor/5000K, One Push | N/A | Input / Output |

#### Scripting the USB Video Bridge

When writing Lua scripts that interact with USB Video Bridge control pins, observe the following best practices.

1. Enumerate controls dynamically.

   Use `Component.New()`to inspect and confirm available controls on your bridge instance at runtime:

   ```
   bridge = Component.New("USB_Video_Bridge")
   ```

   ```
   for name, ctl in pairs(bridge) do
   ```

   ```
   print(name)
   ```

   ```
   end
   ```
2. Use bracket notation for pin names with spaces or slashes.

   Control names containing special characters or spaces, such as `Pan Left / Tilt Up` must use bracket notation rather than dot notation:

   ```
   bridge["Pan Left / Tilt Up"].Boolean = true
   ```
3. Check IsDisabled before writing to Auto Privacy pins.

   Auto Privacy controls dynamically enable or disable based on connected Mediacast wiring. Always check IsDisabled before sending commands.

   ```
   if not bridge["Auto Privacy"].IsDisabled then
   ```

   ```
   bridge["Auto Privacy"].Boolean = true
   ```

   ```
   end
   ```
4. Explicitly release momentary PTZ pins.

   ```
   bridge["Zoom In"].Boolean = true
   ```

   ```
   Timer.CallAfter(function() bridge["Zoom In"].Boolean = false end, 0.5)
   ```
5. Prefer Coordinates for absolute positioning.

   For precise, repeatable positioning, set the Coordinates string formatted as `P T Z [F]` rather than timing momentary pins. Omitting the Focus value engages Auto Focus.

   ```
   -- Pan center, Tilt center, Zoom out, Auto Focus
   ```

   ```
   bridge["Coordinates"].String = "0 0 0"
   ```

   ```
   -- Pan center, Tilt center, Zoom out, Manual Focus
   ```

   ```
   bridge["Coordinates"].String = "0 0 0 0.5"
   ```

#### Troubleshooting

### "USB Device Not Recognized"

If you see this Windows pop-up message, it means that you've connected a TSC-G3 Series touch screen to the host PC but do not have the TSC-G3 USB Video Bridge or USB Audio Bridge enabled and included in a running design. To resolve, follow the steps in the Configuration Overview section.

### No video or distorted video

If you have changed the Video Formats property to a YUY2-only format and video is either no longer being received by the host application or is distorted, try reverting to the default UC&C Formats option. If the video begins working again, there might be an issue with the USB connection.

**Note:** YUY2-only formats require a USB 3.0 connection for all formats greater than 360p. The USB cable and host USB port must be USB 3.0 capable. See USB Connection Requirements for other requirements.

### Camera Controls in UCIs

When creating a User Control Interface (UCI) for camera control, if you drag the camera controls from the USB Video Bridge into the UCI, those controls will control ONLY the currently active camera on the USB Video Bridge. If you drag the controls from a camera into a UCI, those controls will ONLY control that camera regardless if it is active or not.
