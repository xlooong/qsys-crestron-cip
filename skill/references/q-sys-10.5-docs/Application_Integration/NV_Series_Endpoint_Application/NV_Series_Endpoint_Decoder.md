# NV Series Endpoint as a Decoder

> 来源：https://help.qsys.com/Content/Application_Integration/NV_Series_Endpoint_Application/NV_Series_Endpoint_Decoder.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

The NV-32-H and the NV-21-HU Video Endpoints can be configured as Decoders in Q-SYS Software. Decoding is the process of decoding or un-compressing encoded video in real-time. A video decoder converts an encoded video stream to HDMI for display on a screen.

#### Configuring NV Series Endpoint as Decoder

1. In Q-SYS Designer Software, you can place your NV Series device into the design like any other Q-SYS Component, located in the Video category under Audio-Video I/O.
   - **v9.8.2 and later**: Add an NV-21-HU to the design.
   - **v8.1 and later**: Add an NV-32-H to the design.

![](https://help.qsys.com/Content/Resources/Images/QDS-Video-NV.png)

2. Under Properties, configure the parameters as needed. In the examples portrayed in this topic, the only configuration necessary in most cases is selecting Encoder or Decoder.
3. You can set up multiple NV Series Endpoints devices in the design as needed to accommodate additional sources, displays, and locations.

#### NV-32-H Peripheral Mode vs Core Mode

The NV-32-H (Core Capable) is shipped with Peripheral Mode active by default. The following sections describe the operation and applications surrounding the use of the product when operated in Peripheral Mode. Refer to Switching Modes for further applications information about how to configure and utilize the NV-32-H (Core Capable) in Core Mode.

**Note:** Only the NV-32-H (Core Capable) is available for both Peripheral Mode and Core Mode. The NV-21-HU is considered a Peripheral only.

#### NV-32-H as a Decoder

As a decoder, the NV-32-H can receive a single 4K60 AV stream from the network and deliver it to HDMI Out 1. The HDMI output will automatically scale to the resolution of the connected display.

![](https://help.qsys.com/Content/Resources/Images/NV-32-H/nv-32-h_decoder_4K60.png)

When set as a single-output decoder, the NV-32-H can select from AV streams as well as locally connected HDMI sources.

![](https://help.qsys.com/Content/Resources/Images/NV-32-H/nv-32-h-decoder-choose-streaming.png)

![](https://help.qsys.com/Content/Resources/Images/NV-32-H/nv-32-h_decoder-simultaneously-decode.png)

With both outputs HDMI 1 and HDMI 2 enabled, the NV-32-H can select any two content sources from among network AV streams and the local HDMI inputs. It will scale the output content to match the resolution of the displays.

![](https://help.qsys.com/Content/Resources/Images/NV-32-H/nv-32-h_decoder_simultaneously-stream.png)

#### NV-21-HU as a Decoder

The NV-21-HU as a Decoder can support both HDMI Mode and USB-C Mode.

#### HDMI Mode

The HDMI output can show network content, or local content coming from the HDMI input. The USB-C connector bridges the Q-SYS camera and audio feeds and charges the connected device.

![](https://help.qsys.com/Content/Resources/Images/NV-21-HU/nv-21-hu_decoder-hdmi-mode.png)

#### USB-C Mode

The HDMI output can show network content, or local content coming from the HDMI input. The USB-C connector bridges the Q-SYS camera and audio feeds and charges the connected device.

![](https://help.qsys.com/Content/Resources/Images/NV-21-HU/nv-21-hu_decoder-usbc-mode.png)
