# AV I/O (NV-1-H-WE)

> 来源：https://help.qsys.com/Content/Schematic_Library/vstreamer_nv1wp_av_io.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

Use the AV I/O Encoder component to configure AV video and audio routing in Q-SYS as a Shift Encoder or Mediacast Encoder.

#### Supported Q-SYS Hardware

### NV-1-H-WE as a Shift Encoder or Mediacast Encoder

For NV-1-H-WE Network Video Endpoints, the AV I/O component represents a single NV-1-H-WE device configured as a Shift Encoder or Mediacast Encoder in the Device Type property for sending or receiving AV signals over the network.

#### Q-SYS Shift Networked AV Streaming

A Shift Encoder takes source AV signals and places them on the network in streams. Shift Encoders can process a single stream up to 4K60.

#### Mediacast Encoder Streaming

- The NV-1-H-WE can now be configured as a Mediacast Encoder (Device Type = "Mediacast Encoder" in Properties), which ingests HDMI video input and distributes it as Mediacast streams to NVM-302D Decoders within the same Q-SYS design.
- Shift AV streaming is disabled in this mode.
- Mediacast Encoder uses multicast streaming automatically. The IP Streaming Mode property is hidden.
- The AV I/O component in Mediacast Encoder mode replaces Shift AV Output pins with Mediacast Output pins (up to 2 on NV-21-HU). Each Mediacast output is automatically associated with the corresponding HDMI source. No input selection buttons are exposed.

**Note:** Mediacast Streams are always multicast.

#### AV Connection Requirements

#### HDMI

- QSC supports the direct connection between NV Series Video Endpoints and HDMI sources and displays.
- The use of signal extension solutions (for example: HDBaseT extenders, HDMI distribution amps, and active/optical HDMI cables and keystones) and docking stations in-line with NV Series HDMI ports may introduce handshake issues or signal attenuation-related issues. QSC does not test any configurations with these products.
- To maximize HDMI signal reliability, use Premium or Ultra High Speed certified cables.

#### Inputs and Outputs

#### Shift Encoder

### Input Pins

#### HDMI AV Input

There is one HDMI input on the NV-1-H-W. Connect this pin to a Generic AV Source component HDMI AV Output pin.

### Output Pins

#### AV Output

The AV Output pins send combined video and audio signals over the Q-LAN network. The output correspond to a respective AV Input pin.

#### Mediacast Encoder

### Input Pins

#### HDMI AV Input 1

There is one HDMI input on the NV-1-H-W. Connect this pin to a Generic AV Source component HDMI AV Output pin.

### Output Pins

#### Mediacast Output 1

Primary encoded Mediacast stream output. This output correspond to a respective HDMI AV Input 1.

#### Schematic Examples

#### Example 1: Single Display Room

In this example, a single display is being used in a small conference room.

![](https://help.qsys.com/Content/Resources/Images/NV-1-H-WE/SE_Small_conf_room.png)

#### Example 2: Mediacast Encoder to NVM-302D Decoder

In this example, an NV-1-H-W is configured as a Mediacast Encoder. An HDMI source is connected to the NV-1-H-W, which encodes the video and sends it as a Mediacast stream to an NVM-302D Decoder. Set the NVM-302D's Properties > Mediacast > Input Count to at least "1".

![](https://help.qsys.com/Content/Resources/Images/NV-1-H-WE/NV-1-H-W_scehmatic_example.png)

#### Properties

**Tip:** For additional properties that are not listed, refer to the Properties Panel help topic for more information.

#### HDMI / Shift AV

#### Device Type

Can set the NV-1-H-W as a **Shift Encoder** or **Mediacast Encoder**. Doing so displays HDMI / Shift AV properties relevant only to that Device Type, detailed below.

- Shift Encoder: Reveals Shift AV Output 1 pin.
- Mediacast Encoder: Reveals Mediacast Output 1 pin.

#### AV IP Streaming

**Note:** Only available if **Shift Encoder** is selected under Device Type.

This property determines the network streaming method for Q-LAN AV streams:

- Compiler Choice: (Default) Select this option to allow Q-SYS Designer Software to determine whether unicast (one-to-one) or multicast (one-to-many) is best for your configuration. This is the recommended option.
- Unicast: Select this option when your design contains one-to-one AV routing, meaning that each AV output pin in your design is connected to a single AV input pin.
- Multicast: Select this option when your design contains one-to-many AV routing, meaning that an AV output pin is connected to multiple AV input pins.

#### Controls

#### Shift Encoder Network Settings

#### Source

Displays the AV Stream in which it is wired.

#### IP Streaming

LED indicates whether the Encoder is actively transmitting AV audio and video data to a Decoder via SRTP on the Q-LAN network. This applies to both unicast or multicast streams.

#### SRTP Address

Displays the IP address that the Encoder is using to send AV network audio and video streams directly to Decoders:

- For unicast streams, this is the Encoder's IP address.
- For multicast streams, this is the multicast address assigned in Core Manager.

#### Bitrate (Mbps)

Specify the maximum average network video bitrate the Encoder can use to send AV streams to Decoders, from 50 to 800. The default is 750.

Lower bitrates consume less network bandwidth, but at the expense of compromised video quality during fast motion and transitions. For acceptable video quality:

- 4K60 stream – set the bitrate to at least 650 Mbps.
- 1080p streams – set to the bitrate so that each stream can use at least 250 Mbps.

**Note:** The Bitrate value is shared across all AV streams. For example, if you set the Bitrate to 600, the first AV stream can use a maximum of 600 Mbps. If a second stream becomes active, both streams can use 300 Mbps. If a third stream becomes active, each stream can use 200 Mbps.

#### Ref Frame Interval

This value determines how often video artifacts introduced by network errors are eliminated in the video stream. The value, between 90 and 255, is the number of video frames before a complete refresh occurs. The default is 90. A longer interval results in a lower video bitrate (thus consuming less network bandwidth), but at the expense of video artifacts persisting during the interval.

#### Encoder Mode

This property determines the maximum allowed AV stream resolution and what happens when the Encoder video streaming capabilities are exceeded.

- 4K60 max - One Hot Plug Event: (Default) This option allows a maximum stream resolution of 4K60. However, because an Encoder is limited to processing a single stream at resolutions above 1080p60, a request from a Decoder to process an additional AV stream on another input triggers a "hot plug event": Any Encoder input EDID with a resolution greater than 1080p60 is automatically re-negotiated down to 1080p60 maximum, thus allowing the Encoder to provide up to three streams. When this occurs, there is a momentary disruption of video processing across all AV streams. (This negotiation and disruption mimics what occurs when unplugging and plugging back in an HDMI cable, hence the term.) When all AV inputs become idle, the source EDIDs then reset to allow resolutions greater than 1080p60 again.
- 1080p60 max - No Hot Plug Events: This option limits all streams to 1080p60 maximum. Because an Encoder can process three simultaneous streams up to 1080p60, there is no EDID re-negotiation when a Decoder requests subsequent streams.

#### Mediacast Encoder

#### Input Select HDMI

This enables or disables the NV-1-H-W HDMI input.

When set to **true**, HDMI source content is routed into a single AV stream and can also be selected on the Encoder's local HDMI output.

When set to **false**, USB-C source content is routed into a single AV stream and can also be selected on the encoder’s local HDMI output.

**Note:** Switching between USB-C and HDMI modes is not seamless. It is a hard switch that allows for USB-C content or HDMI content, not both simultaneously. It can take up to 5 seconds for connections to recover when changing the Input Select HDMI toggle button.

#### Source Selection (NVM-E1 with dual HDMI inputs only)

When the Mediacast Encoder has 2 HDMI inputs but only 1 Mediacast Output, input selector buttons appear:

- **Select Input 1:** Selects HDMI AV Input 1 as the encoding source.
- **Select Input 2:** Selects HDMI AV Input 2 as the encoding source.

### Mediacast Views - IP Streams

#### Mediacast Stream (LED)

LED indicates whether the Mediacast Encoder is actively transmitting Mediacast streams on the Q-LAN network.

#### RTP Address

Displays the IP address being used for the Mediacast streams. This is the multicast address assigned in Core Manager.

#### Max Format

Displays the highest resolution/frame rate video format that all connected Mediacast sinks (downstream decoders) can support. The stream's actual Video Format will never exceed the Max Format.

#### Video Format

Displays the current video format of the Mediacast stream (for example, "1080p30").

#### Max Bitrate (Mbps)

Specify the maximum average network video bitrate the Mediacast Encoder can use for its Mediacast streams.

#### HDMI Input Preview

Displays a low-resolution preview image of the HDMI input signal being encoded as a Mediacast stream. This preview updates periodically and is useful for confirming the correct source is connected and active.

#### Control Pins

| Pin Name | Value | String | Position | Pins Available |
|---|---|---|---|---|
| Network | Network | Network | Network | Network |
| Input 1 | Input 1 | Input 1 | Input 1 | Input 1 |
| Source | 0 n | 0 n | 0.000 to 1.00 | Output |
| SRTP Address | (text) | (text) | (text) | Output |
| Streaming | 0 1 | false true | 0 1 | Output |
| Encoder Mode | - | 4K60 max - One Hot Plug Event 1080p60 max - No Hot Plug Events | - | Input / Output |
| Ref Frame Interval | 5 to 255 | - | 0.000 to 1.00 | Input / Output |
| Video Bitrate | 50 to 800 | - | 0.000 to 1.00 | Input / Output |
