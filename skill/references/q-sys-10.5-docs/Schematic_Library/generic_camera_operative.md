# Status/Control (Cameras)

> 来源：https://help.qsys.com/Content/Schematic_Library/generic_camera_operative.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

The Q-SYS NC Series cameras (NC-12x80, NC-20x60, NC-110, NC-90-G2, NC-Pro15x) are part of the Q-SYS Audio Video Conferencing solution. This topic covers the controls for the Camera component in Q-SYS Designer Software.

#### Properties

**Tip:** For additional properties that are not listed, refer to the Properties Panel help topic for more information.

### NC Properties

#### IP Streaming

This property determines the network streaming method for Q-SYS camera Mediacast Streams:

- Compiler Choice: (Default) Select this option to allow Q-SYS Designer Software to determine whether unicast (point-to-point) or multicast (one-to-many) is best for your configuration. This is the recommended option.
- Unicast Only: Select this option when your design contains point-to-point camera video routing, meaning that each camera output pin can be connected to no more than two bridging peripherals in your design.
- Multicast Only: Select this option when your design contains one-to-many camera video routing, meaning that a camera video output pin is connected to more than two bridging peripherals in your design.

**Note:** Multicast streaming requires that the network switch infrastructure be correctly configured to support IGMPv2. For all networking requirements, see the Q-SYS Networking Requirements section. Configure camera multicast address assignment in Q-SYS Core Manager. By default, Q-SYS automatically provisions multicast streaming addresses for Cameras, AES67 Transmitters, and Video Endpoints. For more information, see the Core Manager > Network > Multicast topic.

#### Max ePTZ Zoom (NC-110 & NC-90-G2)

As with any digital zoom device, increased zoom results in a noisier image due to the cropping and scaling involved in the processing. Use this control to set a maximum digital zoom used by the connected camera. Based on the model, the set value must be between:

- NC-110: 3 and 8 with a default of 4.
- NC-90-G2: 3-5 with a default of 4.

**Note:** The default of 4 affects old and new design files. For previously saved projects, either update your snapshots with the new Max ePTZ Zoom setting, or set it to 8 to retain the saved functionality.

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

#### Status Tab

### Status

#### IP Streaming

This LED illuminates if the camera is actively streaming video over the network.

#### ID

Press to identify the camera. The Status LED on the camera's front panel blinks green when in ID mode. Press again to turn off.

#### Status

Component status is conveyed with the Status LED and Status box, which uses both color and text to indicate the current condition:

- **OK (0)**: The device is functioning normally.
- **Compromised (1)**: The device is functioning, but a non-fatal problem exists. Refer to the Status box for details.
- **Fault (2)**: The device is malfunctioning or is not properly configured. Refer to the Status box for details.
- **Not Present (3)**: If applicable to the device, this status appears when the device is not connected to the network and its Is Required component property is set to 'No'. This status also appears if the device component's Dynamically Paired property is set to 'Yes', pairing has not been assigned in Core Manager, and the device component's Is Required property is set to 'Yes'. See Dynamic Pairing.
- **Unknown (3)**: This status appears during a Core reboot (for example, during a firmware update), or when a design is being uploaded to the Core and before it has started running.
- **Missing (4)**: The device cannot be discovered.
- **Initializing (5)**: The device is in the process of a firmware, patch, or configuration update, or the design is starting.

### Network

#### IP Address

This displays the IP Address of the camera.

#### Flow Control

Ethernet Flow Control can be enabled for each NC Camera in its Status tab. When enabled, and the camera is connected to an Ethernet Switch port that has Flow Control Auto-Negotiation enabled, the camera will enable transmit and receive Flow Control to help reduce buffer overruns.

#### Traffic Shaping

*(For NC cameras only)* When this button is turned on, the camera’s network traffic is spread out over the duration of the video frame reducing buffer overruns in network switches.

### Hardware Details

These controls are all read-only.

#### Model

The Q-SYS camera model number – for example, NC-110.

#### MAC Address

The camera's MAC address, as shown on the product label – for example, 00:60:74:00:00:99.

#### Serial Number

The camera's serial number, as shown on the product label – for example, H4021QXXX.

#### Camera FW Version

This is the firmware version running on a PTZ-IP Series camera. This control is not applicable to NC Series cameras.

**Note:** The following sections apply to the NC-Pro15x cameras.

### Tally Light

The tally LEDs are lights located on both the front and rear of the lens of the camera, and can be controlled to light up when the camera is actively “on air” or recording/streaming live. The tally LED is designed to give a clear, visible indication to performers, presenters, or production crew so everyone knows which camera is live (or will become live).

#### Strength

Changes the brightness of the LED. Options are Weak, Medium, Strong.

#### Preview

Changes the LED to Green. This indicates the camera is queued up to go live next.

This helps camera operators frame, focus, and prepare without rushing.

#### Program

Changes the LED to Red. This indicates the camera is currently live/on-air.

This ensures presenters know where to look and operators avoid adjusting a shot that’s on air.

**Note:** If both Preview and Program are enabled, the Program state takes priority and the LED is red.

### Firmware

**Note:** The NC-Pro-15x does not support Q-SYS Designer automatic firmware updates. Instead, firmware updates must be performed manually through the NC-Pro15x firmware upgrade controls.

#### Needs Upgrade

Indicates if a firmware update is available for the NC-Pro15x camera.

#### Firmware Version

Indicates the currently installed firmware version on the camera.

#### Force Downgrade

Enabling allows firmware to be downgraded on the camera.

**CAUTION:** Force Downgrade will Reset All Camera Settings. Data Migration for downgrading is not supported, so user settings are reset to defaults.

#### Program Firmware

Pressing begins the available firmware update.

**WARNING:** Do not disconnect power while updating. This will interrupt the update and damage the camera.

**Note:** For detailed Canon Firmware upgrade instructions, see the [Q-SYS Knowledge Base] article.

#### Auto Framing Tab

Auto-Framing is a feature that runs on the actual NC-110 and NC-PTZ camera CPUs. When enabled, video analytics in the cameras are used to more tightly “frame” the faces found within the camera’s actual field of view (FoV).

On NC-110 cameras, the entire camera FoV is analyzed, whereas on the NC-PTZ cameras, the current mechanical FoV is analyzed. As such, QDS preview images will only show the entire FoV instead of a zoomed view for the NC-110.

**Note:** When any of the Auto Framing controls (Enable, Face Count, or Outline Faces) are enabled, the JPEG previews in Q-SYS Designer and on TSC UCIs will only show full FoV. These preview types cannot show the auto framed FoV. Live previews available on devices such as TSC-G3 series will show auto framed FoV, just like the primary Mediacast stream.

### Auto Framing

**Note:** This tab is not visible on downstream Bridges or Controls, it is only visible on the individual camera control tabs.

**Tip:** Any time the **Auto-Framing Enable button**, **Face Count Button**, or **Outline Faces button** is enabled, *HDMI/SDI* get disabled on NC-PTZ cameras. Likewise, when you enable *HDMI/SDI*, all three buttons will be disabled.

#### Enable

When set to enable, this function controls the ePTZ Auto-Framing functionality. The default is disabled.

#### Frame Padding

This allows you to select the space left around the faces detected in the camera's field of view (FoV). This integer knob offers a range of sizes 1 to 15. A lower value results in tighter crop, higher value results in looser crop.

#### Deadband

This allows you to tune the tolerance for reframing when faces change position in the current cropped frame. This integer knob offers a range of sizes 1 to 15. A lower value results in lower tolerance, higher value results in higher tolerance.

**Note:** Deadband and Frame Padding should be used as relative tuning controls for personal preference. Deadband region is bound with respect the to Frame Padding. Variations in camera model max FoV introduce some error in the region calculation when a given frame is cropped.

**Tip:**  A smaller deadband region paired with a smaller frame padding is useful when you want tight tracking on a single face. A larger deadband region paired with a larger frame padding is useful when you want simple framing of multiple faces.

![](https://help.qsys.com/Content/Resources/Images/Camera/nc_autoframing.gif)

#### Transition Speed

Sets the transition speed for moving the image when new faces are added or faces are dropped. This dropdown offers **Instant**, **Slow**, **Medium**, and **Fast**. The default option is **Medium**.

- **Instant**: No transition time, the image is immediately updated to reflect the faces found in the camera FoV.
- **Slow**, **Medium**, **Fast**: Sets the transition speed to a new FoV is gradually changed based on this setting.

#### Face Count Button

This button allows you to turn **On** or **Off** the button. The default is **Off**.

- When it is set to **On**: Face Count control is enabled and active. The camera's analytics are enabled. The camera's face count is polled. When turned on, this turns off the NC-PTZ *HDMI/SDI Enable* button, disabling the camera's HDMI/SDI output.
- When it is set to **Off**: Face count control is grayed out and disabled. Camera's face count is not polled.

**Note:** The Face Count control has been deprecated and replaced by the Face Count control in the AI Tab. The deprecation of this control applies only to NC-90-G2 cameras. The control is grayed out for backwards compatibility. If you currently have it wired to a control script, it will remain functional and its value will stay in sync with the new Face Count control in the AI Tab. This legacy control will be removed in a future release. For NC-PTZ and NC-110 cameras, this control remains and is fully functional.

Previously, this button enabled or disabled Face Count polling within Auto Framing mode. Face Count functionality is now available across all modes of the camera, including normal operation, via the AI Tab. See AI Tab > Auto Framing > Face Count Button

#### Face Count (Integer read-only status)

This is a read-only field. This value is grayed out / disabled when **Face Count Enable** button is **Off**. The default is **Off**. This value stays in sync with the Face Count status in the AI Tab. See AI Tab for the primary Face Count controls.

#### Outline Faces (Beta)

This button allows you to turn **On** or **Off** the button. The default is **Off**.

When it is set to **On**: Faces detected in the camera's FoV will be outlined in a green box to aid in finding issues in the scene or its Auto-Framing operation.

When it is set to **Off**: Face will not be detected and the feature is disabled.

**Note:** This control has been deprecated and replaced by the Outline Body control available in Tile View and Active Speaker Framing modes. It is grayed out for backwards compatibility. If you currently have it wired to a control script, it will remain functional. It will be removed in a future release.

Previously, when set to On, faces detected in the camera's FoV were outlined in a green box to aid in finding issues in the scene or its Auto-Framing operation. See Tile View > Outline Body and Active Speaker Framing > Outline Body for the current controls.

#### AI Tab

This tab is available on the NC-90-G2.

### Auto Framing

#### Enable

When set to enable, this function controls the ePTZ Auto-Framing functionality. The default is disabled.

#### Frame Padding

This allows you to select the space left around the faces detected in the camera's field of view (FoV). This integer knob offers a range of sizes 1 to 15. A lower value results in tighter crop, higher value results in looser crop.

#### Deadband

This allows you to tune the tolerance for reframing when faces change position in the current cropped frame. This integer knob offers a range of sizes 1 to 15. A lower value results in lower tolerance, higher value results in higher tolerance.

**Note:** Deadband and Frame Padding should be used as relative tuning controls for personal preference. Deadband region is bound with respect the to Frame Padding. Variations in camera model max FoV introduce some error in the region calculation when a given frame is cropped.

**Tip:**  A smaller deadband region paired with a smaller frame padding is useful when you want tight tracking on a single face. A larger deadband region paired with a larger frame padding is useful when you want simple framing of multiple faces.

![](https://help.qsys.com/Content/Resources/Images/Camera/nc_autoframing.gif)

#### Transition Speed

Sets the transition speed for moving the image when new faces are added or faces are dropped. This dropdown offers **Instant**, **Slow**, **Medium**, and **Fast**. The default option is **Medium**.

- **Instant**: No transition time, the image is immediately updated to reflect the faces found in the camera FoV.
- **Slow**, **Medium**, **Fast**: Sets the transition speed to a new FoV is gradually changed based on this setting.

#### Face Count Button

This button allows you to turn **On** or **Off** the button. The default is **Off**.

- When it is set to **On**: Face Count control is enabled and active. The camera's analytics are enabled. The camera's face count is polled. When turned on, this turns off the NC-PTZ *HDMI/SDI Enable* button, disabling the camera's HDMI/SDI output.
- When it is set to **Off**: Face count control is grayed out and disabled. Camera's face count is not polled.

#### Face Count Button

This button allows you to turn Face Count On or Off. The default is Off.

When set to On: Face Count control is enabled and active. The camera's analytics are enabled, and the camera's face count is polled. Face Count operates independently of Auto Framing Enable — you can enable Face Count polling without enabling the ePTZ Auto Framing crop / re-frame behavior, making it usable purely as a people-counting sensor. Face Count works across all modes of the camera, including normal operation when no framing or AI modes are enabled, as well as Auto Framing, Active Speaker Framing, and Tile View. When turned on, this turns off the NC-PTZ HDMI/SDI Enable button, disabling the camera's HDMI / SDI output.

This control replaces the legacy Face Count Button in the Auto Framing tab. The legacy control is grayed out for backwards compatibility. If you currently have it wired to a control script, it will remain functional and stay in sync with the new Face Count control. The legacy control will be removed in a future release.

#### Face Count (Integer read-only status)

This is a read-only field. This value is grayed out / disabled when **Face Count Enable** button is **Off**. The default is **Off**.

#### Outline Faces (Beta)

This button allows you to turn **On** or **Off** the button. The default is **Off**.

When it is set to **On**: Faces detected in the camera's FoV will be outlined in a green box to aid in finding issues in the scene or its Auto-Framing operation.

When it is set to **Off**: Face will not be detected and the feature is disabled.

**Note:** This control has been deprecated and replaced by the Outline Body control available in Tile View and Active Speaker Framing modes. It is grayed out for backwards compatibility. If you currently have it wired to a control script, it will remain functional. It will be removed in a future release.

Previously, when set to On, faces detected in the camera's FoV were outlined in a green box to aid in finding issues in the scene or its Auto-Framing operation. See Tile View > Outline Body and Active Speaker Framing > Outline Body for the current controls.

### Active Speaker Framing

#### Enable

When enabled, the camera automatically frames the person speaking in the room. When no one is speaking, it defaults back to a wide room view so remote participants can see the full space. If multiple people speak at once, both are framed.

#### Hold Time

Use to set how long the camera holds the current in-room talker before framing the new talker.

#### Transition Speed

Sets how quickly the camera pans / tilts to a new talker or back to the wide view.

#### Frame Padding

Sets the framing tightness around the active speaker. Choose from the following presets:

- Head – Tightest crop, framing the speaker's head only.
- Head & Shoulders – Frames the speaker's head and shoulders.
- Half Body – Frames the speaker from the waist up.
- Full Body – Widest framing, capturing the speaker's full body.

A tighter setting is recommended for most meeting rooms to give remote participants a closer view of the speaker.

#### Deadband

Controls the reactivity of the camera’s re-framing response to speaker movement. A higher deadband (slower reactivity) reduces unnecessary re-frames caused by minor movement, resulting in a more stable image. A lower deadband (faster reactivity) makes the camera more responsive to movement.

- Very Fast – Camera re-frames with minimal movement (most responsive, most frequent re-frames).
- Fast – Moderately responsive sensitivity.
- Slow – Balanced sensitivity.
- Very Slow – Camera only re-frames for significant movement (most stable, fewest re-frames).

For Active Speaker Framing, a larger deadband paired with a slow transition speed is recommended to minimize distracting re-frames during conversation.

#### Far End Audio Detect

Indicates when far end audio is detected.

#### In-Room Release Time

The release time is used to set how long the camera holds the last in-room talker while the far end audio detect led is high (far end person is speaking) before falling back to room view.

#### Face Count

When Face Count is enabled (via the Auto Framing section above), the face count value continues to be polled and reported while Active Speaker Framing is active. This allows integrators to use face/people counting data for room analytics, occupancy monitoring, or control logic while the camera is in Active Speaker Framing mode. The Face Count read-only display reflects the current number of detected faces in the camera's field of view.

When Face Count is enabled (via the AI Tab > Auto Framing > Face Count Button), the face count value continues to be polled and reported while Active Speaker Framing is active, or in any other mode of operation, including normal operation with no AI modes enabled. This allows you to use face / people counting data for room analytics, occupancy monitoring, or control logic regardless of which camera mode is in use. The Face Count read-only display reflects the current number of detected faces in the camera's field of view.

#### Outline Body

This button allows you to turn the body outline On or Off. The default is Off. When set to On, the active speaker's detected body is outlined in the framed view, aiding in troubleshooting framing behavior or verifying that the correct speaker is being tracked. When set to Off, no body outline is displayed.

This control replaces the legacy Outline Faces control in Auto Framing mode.

### Tile View

**Note:** Tile View is applied to the USB bridge output only and is not reflected in camera preview streams. When Tile View is enabled, preview streams (such as those embedded on UCIs) will continue to display a panoramic full field-of-view (FoV) live preview rather than the tiled layout.

#### Enable

When activated, Tile View displays every person in the room in their own box (cell), making it easy to see all participants. The active speaker’s tile is outlined so remote attendees know who is talking.

#### Room View

- Room View Enabled : Up to 7 participants + room view (8 total cells)
- Room View Disabled : Up to 9 participants without room view

**Note:** Expected Behavior if number of in-room participants is over the max : The NC-90-G2 falls back to room view.

#### Face Count

When Face Count is enabled (via the Auto Framing section above), the face count value continues to be polled and reported while Tile View is active. This allows integrators to use face / people counting data alongside the tiled composition — for example, to trigger a fallback to room view via scripting when occupancy exceeds the tile cell maximum, or to feed room analytics systems.

When Face Count is enabled (via the AI Tab > Auto Framing > Face Count Button), the face count value continues to be polled and reported while Tile View is active, or in any other mode of operation, including normal operation with no AI modes enabled. This allows you to use face / people counting data alongside the tiled composition.

#### Frame Padding

Sets the framing tightness around the active speaker. Choose from the following presets:

- Head – Tightest crop, framing the speaker's head only.
- Head & Shoulders – Frames the speaker's head and shoulders.
- Half Body – Frames the speaker from the waist up.
- Full Body – Widest framing, capturing the speaker's full body.

The selected preset is applied consistently across all tiles, so participants at different distances from the camera are framed at a uniform size.

#### Deadband

Controls reactivity of the crop adjustment within each tile. A slower reactivity reduces unnecessary re-frames, resulting in a more stable tiled layout.

- Very Fast – Reframes with minimal movement.
- Fast – Moderately responsive.
- Slow – Balanced sensitivity.
- Very Slow – Only reframes for significant movement.

#### Outline Body

This button allows you to turn the body outline On or Off. The default is Off. When set to On, the active speaker's detected body is outlined in the framed view, aiding in troubleshooting framing behavior or verifying that the correct speaker is being tracked. When set to Off, no body outline is displayed.

This control replaces the legacy Outline Faces control in Auto Framing mode.

#### Control Pins

| Pin Name | Value | String | Position | Pins Available |
|---|---|---|---|---|
| Coordinates | (text) | (text) | (text) | Output |
| Firmware Build | (text) | (text) | (text) | Output |
| Firmware Selector |  |  |  | Input / Output |
| Firmware Version | (text) | (text) | (text) | Output |
| Active Speaker Framing | Active Speaker Framing | Active Speaker Framing | Active Speaker Framing | Active Speaker Framing |
| Frame Padding | N/A | Head, Head & Shoulders, Half Body, Full Body | N/A | Input / Output |
| Deadband | N/A | Very Fast, Fast, Slow, Very Slow | N/A | Input / Output |
| Outline Body Enable | 0 1 | false true | 0.00 1.00 | Input / Output |
| Auto Framing | Auto Framing | Auto Framing | Auto Framing | Auto Framing |
| Deadband | 0 1 | off on | 0.00 1.00 | Input / Output |
| Enable | 0 1 | no yes | 0.00 1.00 | Input / Output |
| Face Count | 0 1 | off on | 0.00 1.00 | Output Read-only output reporting the current number of detected faces. |
| Face Count Enable | 0 1 | off on | 0.00 1.00 | Input / Output Enables or disables Face Count polling on the NC-90-G2. When enabled, camera analytics are activated and HDMI/SDI outputs are disabled. Face Count operates independently of the active AI mode — it remains active during Auto Framing, Active Speaker Framing, and Tile View. This control and the deprecation of the legacy Auto Framing tab Face Count Enable pin apply to NC-90-G2 cameras only; the legacy pin remains available (grayed out) for backwards compatibility and stays in sync with this control, but will be removed in a future release. NC-PTZ and NC-110 cameras are not affected and continue to use the Face Count control in the Auto Framing tab. |
| Frame Padding | 0 1 | off on | 0.00 1.00 | Input / Output |
| Outline Faces Enable | 0 1 | no yes | 0.00 1.00 | Input / Output Deprecated. Grayed out for backwards compatibility and stays in sync with Outline Body Enable. Will be removed in a future release. |
| Transition Speed | (text) | (text) | (text) | Input / Output |
| Camera | Camera | Camera | Camera | Camera |
| Camera Reset | 0 momentary 1 | false momentary true | 0.00 momentary 1.00 | Input / Output |
| Exposure | Exposure | Exposure | Exposure | Exposure |
| Anti-Flicker | 0 1 | off on | 0.00 1.00 | Input / Output |
| Backlight Comp | 0 1 | no yes | 0.00 1.00 | Input / Output |
| Compensation | -7 to +7 | -7 to 7 | 0, .071, .143, .214, .286, .357, .429, .500, .571, .643, .714, .786, .857, .929, 1.0 | Input / Output |
| Dynamic Range | 0 to 8 | 0 to 8 | .125, .250, .375, .500, .625, .750, .875, 1.00 | Input / Output |
| Gain | 0 to 7 | 0 to 7 | 0, .143, .286, .429, .571, .714, .857, 1.00 | Input / Output |
| Gain Limit | 0 to 15 | 0 to 15 | 0, .067, .133, .200, .267, .333, .400,. 467, .533, .600, .667, .733, .800, .867, .933, 1.00 | Input / Output |
| Mode | N / A | off, auto, or manual | N / A | Input / Output |
| Shutter | 30, 60, 90, 100, 125, 180, 250, 350, 500, 725, 1000, 1500, 2000, 3000, 4000, 6000, 10000 | 1/30, 1/60, 1/90, 1/100, 1/125, 1/180, 1/250, 1/350, 1/500, 1/725, 1/1000, 1/1500, 1/2000, 1/3000, 1/4000, 1/6000, 1/10000 | 0, .083, .167, .250, .333, .417, .500, .583, .667, .750, .833, .917, 1.00 | Input / Output |
| Firmware | Firmware | Firmware | Firmware | Firmware |
| Firmware Version | (text) | (text) | (text) | Output |
| Force Downgrade | 0 1 | false true | 0.00 1.00 | Input / Output |
| Needs Upgrade | 0 1 | false true | 0.00 1.00 | Output |
| Program Firmware | 0 1 | false true | 0.00 1.00 | Input / Output |
| Upload | 0 1 | false true | 0.00 1.00 | Input / Output |
| Focus | Focus | Focus | Focus | Focus |
| AF | 0 1 | false true | 0.00 1.00 | Input / Output |
| AF Zone | N / A | center, bottom, top, face | N / A | Input / Output |
| In | 0 1 | false true | 0.00 1.00 | Input / Output |
| Manual Speed | 0.001 to 0.100 | .001 to .100 | 0.001 to 0.100 | Input / Output |
| Out | 0 1 | false true | 0.00 1.00 | Input / Output |
| Sensitivity | N / A | Low, Normal, High | N / A | Input / Output |
| FreeD | FreeD | FreeD | FreeD | FreeD |
| FreeD Status | 0 1 2 3 4 5 | OK (Green) Compromised (Orange) Fault (Red) Not Present (Gray) Missing (Red) Initializing (Blue) | - | Output |
| FreeD Toggle | 0 1 | false true | 0.00 1.00 | Input / Output |
| Imaging | Imaging | Imaging | Imaging | Imaging |
| Brightness | 0 to 14 | 0 to 14 | 0, .071, .143, .214, .286, .357, .429, .500, .571, .643, .714, .786, .857, .929, 1.00 | Input / Output |
| Contrast | 0 to 14 | 0 to 14 | 0, .071, .143, .214, .286, .357, .429, .500, .571, .643, .714, .786, .857, .929, 1.00 | Input / Output |
| Reset Cam Settings | 0 1 | 0 or false 1 or true | 0.00 1.00 | Input / Output |
| Saturation | 0 to 14 | 0 to 14 | 0, .071, .143, .214, .286, .357, .429, .500, .571, .643, .714, .786, .857, .929, 1.00 | Input / Output |
| Sharpness | 0 to 14 | 0 to 14 | 0, .071, .143, .214, .286, .357, .429, .500, .571, .643, .714, .786, .857, .929, 1.00 | Input / Output |
| IP Stream | IP Stream | IP Stream | IP Stream | IP Stream |
| Mediacast Stream | Mediacast Stream | Mediacast Stream | Mediacast Stream | Mediacast Stream |
| Max Bitrate | 1.00 to 30.0 | 1.00 to 30.0 | 0.000 to 1.00 | Input / Output |
| RTP Address | (text) | (text) | (text) | Output |
| Video Format | (text) | (text) | (text) | Output |
| Preview Stream | Preview Stream | Preview Stream | Preview Stream | Preview Stream |
| Enable | 0 1 | no yes | 0.00 1.00 | Input / Output |
| Max Bitrate | .500 to 2.00 | .500 to 2.00 | 0.000 to 1.00 | Input / Output |
| RTP Address | (text) | (text) | (text) | Output |
| RTSP URL | (text) | (text) | (text) | Output |
| Streaming Mode Format | N / A | Auto h.264 640x360 h.264 480x270 h.264 320x180 | N / A | Input / Output |
| Streaming Mode Frame Rate | 1 to 30 | 1 to 30 | 0.000 to 1.00 | Input / Output |
| Video Format | (text) | (text) | (text) | Output |
| NDI | NDI | NDI | NDI | NDI |
| NDI Enable | 0 1 | no yes | 0.00 1.00 | Input / Output |
| NDI Only | 0 1 | no yes | 0.00 1.00 | Input / Output |
| Bit Rate Control | - | camera determined options | - | Input / Output |
| I Frame Interval | - | camera determined options | - | Input / Output |
| Target Bitrate | - | - | 0.00 to 1.00 | Input / Output |
| Video Codec | - | camera determined options | - | Input / Output |
| Video Format | - | text | - | Output |
| Network | Network | Network | Network | Network |
| Flow Control | 0 1 | off on | 0 1 | Input / Output |
| IP Address | (text) | (text) | (text) | Output |
| Traffic Shaping | 0 1 | off on | 0 1 | Input / Output |
| Noise Reduction | Noise Reduction | Noise Reduction | Noise Reduction | Noise Reduction |
| 3D NR | 0 1 | off on | 0.00 1.00 | Input / Output |
| 3D NR Enable | 0 1 | no yes | 0.00 1.00 | Input / Output |
| Pan-Tilt-Zoom | Pan-Tilt-Zoom | Pan-Tilt-Zoom | Pan-Tilt-Zoom | Pan-Tilt-Zoom |
| Ceiling Mount | 0 1 | no yes | 0.00 1.00 | Input / Output |
| Coordinates | N / A | P an = -0.9936 to 0 to +0.9936 T ilt = -0.9936 to 2.9808 Z oom = 0.000000 to 1 F ocus = 0.00000 to 1 The coordinates are entered in the above order, separated by a space. | N / A | Input / Output |
| Home | 0 1 | 0 or false 1 or true | 0.00 1.00 | Input / Output |
| Is Moving | 0 1 | false true | 0.00 1.00 | Output |
| Move Completed | 0 1 | false true | 0.00 1.00 | Output |
| Pan Left | 0 momentary 1 | false momentary true | 0.00 momentary 1.00 | Input / Output |
| Pan Left / Tilt Down | 0 momentary 1 | false momentary true | 0.00 momentary 1.00 | Input / Output |
| Pan Left / Tilt Up | 0 momentary 1 | false momentary true | 0.00 momentary 1.00 | Input / Output |
| Pan Right | 0 momentary 1 | false momentary true | 0.00 momentary 1.00 | Input / Output |
| Pan Right / Tilt Down | 0 momentary 1 | false momentary true | 0.00 momentary 1.00 | Input / Output |
| Pan Right / Tilt Up | 0 momentary 1 | false momentary true | 0.00 momentary 1.00 | Input / Output |
| Pan Speed | 0 . 000 to 1 | 0 to 1.00 | 0 to 1.00 | Input / Output |
| Privacy Mode | 0 1 | 0 or false 1 or true | 0.00 1.00 | Input / Output |
| Recalibrate PTZ | 0 1 | o or false 1 or true | 0.00 1.00 | Input / Output |
| Recall Speed | 0 to 1.00 | 0 to 1.00 | 0.00 to 1.00 | Input / Output |
| Save Home | 0 1 | 0 or false 1 or true | 0.00 1.00 | Input / Output |
| Save Privacy | 0 1 | 0 or false 1 or true | 0.00 1.00 | Input / Output |
| Speed By Zoom | 0 to 1.00 | 0 to 1.00 | 0.00 to 1.00 | Input / Output |
| Tilt Down | 0 momentary 1 | false momentary true | 0.00 momentary 1.00 | Input / Output |
| Tilt Speed | 0 to 1.00 | 0 to 1.00 | 0.00 to 1.00 | Input / Output |
| Tilt Up | 0 momentary 1 | false momentary true | 0.00 momentary 1.00 | Input / Output |
| Zoom In | 0 momentary 1 | false momentary true | 0.00 momentary 1.00 | Input / Output |
| Zoom Out | 0 momentary 1 | false momentary true | 0.00 momentary 1.00 | Input / Output |
| Zoom Speed | 0 to 1.00 | 0 to 1.00 | 0.00 to 1.00 | Input / Output |
| Standby | Standby | Standby | Standby | Standby |
| Mode | 0 1 | 0 or false 1 or true | 0.00 1.00 | Input / Output |
| Status | Status | Status | Status | Status |
| HW | HW | HW | HW | HW |
| MAC Address | (text) | (text) | (text) | Output |
| Model | (text) | (text) | (text) | Output |
| S/N | (text) | (text) | (text) | Output |
| Identify | 0 1 | 0 or false 1 or true | 0.00 1.00 | Input / Output |
| IP Streaming | 0 1 | 0 or false 1 or true | 0.00 1.00 | Output |
| Status Bar | 0 1 2 3 4 5 | OK (Green) Compromised (Orange) Fault (Red) Not Present (Gray) Missing (Red) Initializing (Blue) | - | Output |
| Tally | Tally | Tally | Tally | Tally |
| Preview | 0 1 | 0 or false 1 or true | 0.00 1.00 | Input / Output |
| Program | 0 1 | 0 or false 1 or true | 0.00 1.00 | Input / Output |
| Strength | N/A | Weak Medium Strong | N/A | Input / Output |
| Tile View | Tile View | Tile View | Tile View | Tile View |
| Enable | 0 1 | 0 or false 1 or true | 0.00 1.00 | Input / Output |
| Room View Enable | 0 1 | 0 or false 1 or true | 0.00 1.00 | Input / Output |
| Frame Padding | N/A | Head, Head & Shoulders, Half Body, Full Body | N/A | Input / Output |
| Deadband | N/A | Very Fast, Fast, Slow, Very Slow | N/A | Input / Output |
| Outline Body Enable | 0 1 | false true | 0.00 1.00 | Input / Output |
| Video Format | Video Format | Video Format | Video Format | Video Format |
| Apply Frame Rate | 0 1 | no yes | 0.00 1.00 | Input / Output |
| Imaging Frame Rate | N / A | Camera model-dependent. See "Controls" section for valid choices. | N / A | Input / Output |
| SDI Level A/B | 0 1 | no yes | 0.00 1.00 | Input / Output |
| SDI/HDMI Enable | 0 1 | no yes | 0.00 1.00 | Input / Output |
| SDI/HDMI Format | N / A | Camera model-dependent. See "Controls" section for valid choices. | N / A | Input / Output |
| SDI/HDMI Mode | 0 1 | no yes | 0.00 1.00 | Input / Output |
| White Balance | White Balance | White Balance | White Balance | White Balance |
| Auto Blue Gain | 1 to 255 | 1 to 255 | 0.00 to 1.00 | Input / Output |
| Auto Red Gain | 1 to 255 | 1 to 255 | 0.00 to 1.00 | Input / Output |
| AWB One Push | 0 1 | 0 or false 1 or true | 0.00 1.00 | Input / Output |
| Hue | 0 to 14 | 0 to 14 | 0, .071, .143, .214, .286, .357, .429, .500, .571, .643, .714, .786, .857, .929, 1.00 | Input / Output |
| Manual Blue Gain | 1 to 5000 | 1 to 5000 | 0.00 to 1.00 | Input / Output |
| Manual Red Gain | 1 to 5000 | 1 to 5000 | 0.00 to 1.00 | Input / Output |
| Mode | N / A | Auto, Manual, Indoor/3000K, Outdoor/5000K, One Push | N / A | Input / Output |
