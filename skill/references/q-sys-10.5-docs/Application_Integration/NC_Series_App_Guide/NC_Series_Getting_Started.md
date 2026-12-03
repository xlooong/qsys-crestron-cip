# Getting Started

> 来源：https://help.qsys.com/Content/Application_Integration/NC_Series_App_Guide/NC_Series_Getting_Started.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

Now that you're familiar with the NC Series cameras, you're ready to get one installed and integrated with your Q-SYS system.

#### 1. Install the camera

Use the NC Series Hardware User Manual, available from the NC Series product page on the QSC website, to mount and connect the camera.

#### 2. Add the camera to your design

- Using Q-SYS Designer Software, add an NC Series camera model to your design from the Inventory > Video tab. Repeat for any additional cameras you have.
- Drag the camera's Status/Control component into your design.

#### 3. Configure the camera's network settings and password

Use Q-SYS Configurator (Tools > Show Configurator) to find and select the discovered NC camera in the list. From there, click Open Peripheral Manager. Use Q-SYS Peripheral Manager to configure the camera's hostname, IP address, 802.1X settings, device certificates, and password.

#### 4. Set the camera's design properties

Select the camera's Status/Control component in your design, and then configure the camera's Properties, including its name in the design and IP streaming setting. To learn about these properties, see the Status/Control (Cameras) topic.

#### 5. Add a Video Bridge

The Video Bridge component serves as the software link between the Q-SYS device that supports USB bridging and the host PC. Refer to the USB Video Bridge topic to see what Q-SYS devices support USB bridging.

- For Q-SYS Core processors, select the Core in your Inventory list and then toggle the USB Video Bridge property to 'Enabled'.
- For Q-SYS peripherals, add the peripheral to your Inventory first, and then set its USB Video Bridge property to 'Enabled'.
- Drag the Video Bridge peripheral from the device's Inventory tree into your design.

#### 6. Wire the camera

You can wire the camera's Status/Control component directly to the Video Bridge component or, in cases where you want to connect multiple cameras to multiple video bridges, you can use the Mediacast Router. Refer to the USB Video Bridge and Camera Router topics to learn more.

#### 7. Run the design and adjust camera controls

Press F5 to save the design to the Core and run it. Double-click the camera's Status/Control component to open the control panel, and then adjust the camera's controls as desired. Refer to the Status/Control (Cameras) topic for control information.
