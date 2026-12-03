# Video > Cameras

> 来源：https://help.qsys.com/Content/Core_Manager/System_Management/Cameras.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

Use the Cameras page to view and set Privacy and Offline images for all Q-SYS cameras in your design. At least one Q-SYS camera must be present in the running design for these settings to appear.

**Note:** Q-SYS Designer Software versions 9.7.0 and later include high resolution default images for Privacy, Exiting Privacy, and Offline, as well as support for high resolution uploaded images. If your pre-9.7.0 design currently uses default images, they will be updated automatically in 9.7.0 and later. Custom, uploaded images are retained when upgrading to 9.7.0 and later. However, in most cases, re-uploading custom images will greatly improve quality.

**Tip:** Camera image files are stored and updated within the running design file. Load and save the design in Q-SYS Designer Software to capture any updates to image files.

## Privacy

Camera Privacy Mode helps protect privacy by controlling whether camera preview streams can be viewed through MediaCast.

#### Allow preview stream (Toggle)

- On – Camera preview streams are available to authorized viewers. Live camera preview video is transmitted normally to connected control touchscreens, decoders, and authorized network clients. Leave this set to On for standard room operations and monitoring.
- Off – Camera preview streams are replaced with a privacy image and live camera content is not displayed. Live camera preview streams are blocked and replaced with a static privacy image. Set this to Off when camera preview images should not be visible outside the room or when confidentiality is required.

When Allow preview stream is set to Off, you can upload a custom privacy image, such as company branding or a "Privacy Active" notice to display in place of the live feed. If no custom image is uploaded, the default Q-SYS privacy graphic is displayed automatically.

## Images

Configure the JPG images to appear during various camera states. Click the ![](https://help.qsys.com/Content/Core_Manager/Resources/Images/Icons/file_upload.png) icon to select a JPG file with a maximum size of 3 MB. Images with a 16:9 aspect ratio are recommended.

#### Privacy Image

This image appears when the camera is in Privacy Mode.

#### Exiting Privacy Image

This image appears when the camera is transitioning out of Privacy Mode.

#### Offline Image

This image appears when the camera is offline.

## Camera Firmware Upgrade

When a new firmware version is available for a camera, you can upgrade it from this page. For most peripherals, firmware is upgraded automatically when a design is pushed to the Core. However, some devices require a manual upgrade.

**Note:** The NC-Pro15x must be present in the running design file on the Core, to appear in the camera list and receive firmware updates.

**Note:** The NC-Pro15x does not support automatic firmware upgrades on design push. You must upgrade NC-Pro15x firmware manually using the Program Selected Cameras button.

#### To Manually Upgrade Camera Firmware

1. In Core Manager, navigate to the Cameras page
2. Locate your camera in the list and verify the Needs Upgraded indicator is lit.
3. Select the checkbox next to the target camera(s) and click Program Selected Cameras.
4. Read the power warning and click OK to proceed.
5. Programming begins. A status message and progress indicator cycles through the update stages:

   - Preparing & Initializing: The camera briefly shows a status of Missing / Initializing.
   - Uploading Firmware: The firmware package is transferred to the camera.
   - Installing Firmware: The camera performs integrity checks and writes the new image.
   - Rebooting: The camera reboots into operational camera mode.

   **CAUTION:** Do not power off or disconnect network cables from the camera or Core during this process. The entire update process can take up to 10 minutes to complete.
6. Once the reboot finishes, verify that the camera Status returns to OK, the updated version appears under Firmware Version, and the Needs Upgrade indicator is cleared.

**Tip:** For detailed step-by-step instructions, refer to the Q-SYS Knowledge Base article.

### Force Downgrade

Force Downgrade reprograms a camera with an older firmware version. When Force Downgrade is enabled:

- All camera settings are reset, including camera name, network configuration, device configuration, and image settings.
- Settings cannot be preserved or restored automatically. There is no data migration.

**CAUTION:** Force Downgrade erases all camera settings with no option for recovery. Verify you have documented the camera's configuration before proceeding.

#### To Force a Firmware Downgrade

1. Select the camera(s) and enable the Firmware Downgrade selector.
2. Click Program Selected Cameras.
3. A dialog warns that cameras will lose their settings. Click OK to proceed or Cancel to exit.
4. Read the power warning and click OK to confirm.

   **Note:** Do not power off or disconnect the camera during the process.
