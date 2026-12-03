# Loop Player

> 来源：https://help.qsys.com/Content/Schematic_Library/loop_player.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

Use the Loop Player component to queue groups of audio files for playback and optionally synchronize playback to a time source. Loop Player is controlled via a Lua script (using a scripting component, such as Scriptable Controls or Text Controller), or externally via Q-SYS Remote Control Protocol (QRC), which uses JSON-RPC.

#### Configuration Overview

### Set properties

In your schematic, select the component to configure its properties, including the number of playback outputs, and whether playback is synchronized to a selected time source. See Properties.

### Configure a control script

Loop Player can only be controlled with a Lua script or externally via Q-SYS QRC using JSON-RPC. See Schematic Examples for Lua examples and visit Loop Player Control Methods for additional JASON-RPC scripting examples.

### Connect inputs and outputs

See Inputs and Outputs for further detail.

### Run your design and configure controls

1. Press F5 to save your design to the Core and run it.
2. Using your configured script and controls, start playback.
3. Double-click the Loop Player component to open its control panel.
4. Output status, elapsed time, and remaining time are shown. You can also adjust the output gain. See Controls.

#### Inputs and Outputs

### Input Pins

There are no input pins except when the Time Source property is set to 'LTC'. In this mode, connect the pin, represented by a (![](https://help.qsys.com/Content/Resources/Images/Pins/Audio.png)) circle, to an upstream external Linear Timecode (LTC) source, such as the SMPTE LTC Generator component.

### Output Pins

#### Audio Output 1-*n*

Connect the right side pins, represented by a (![](https://help.qsys.com/Content/Resources/Images/Pins/Audio.png)) circle, to a downstream audio components. Set the number of outputs using the Output Count property. Outputs correspond to the respective player tracks.

#### Schematic Examples

#### Loop Player with Time Synchronization

In this example, we are using a SMPTE LTC Reader to synchronize the Loop Player's `Start`, `Stop`, and `Cancel` according to a specific time.

![](https://help.qsys.com/Content/Resources/Images/Loop_Player_Examples/Loop_Player_with_time_Sycnchronization_schematic_example.png)

#### LoopPlayer.Start

### Syntax

LoopPlayer.Start

### Arguments

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| Name | string | ✅ | — | Loop Player component name as designated in “Code Name” property |
| StartTime | number | ❌ | 0.0 | -1: Starts immediately -2: Queues audio at the end of the current playing audio track. Replaces currently queued track if there is one. 0 or greater: Absolute time-of-day start time in seconds (UTC/GPS). Note: when Loop Player Time source is ”None”, 0 will play audio immediately and other values >0 have no affect. |
| "Seek | number | ❌ | 0.0 | Offset into file to start playback (seconds) |
| Loop | boolean | ❌ | false | If true, audio will playback will continuously loop |
| Log | boolean | ❌ | false | If true, start message and errors will be added to the Q-SYS Core event log. |
| Files | table (array) | ✅ | — | Table of file objects |
| Name | string | ✅ | — | Path and filename of file to play on Core. |
| Output | number | ✅ | — | Output to play audio on |
| RefID | string | ❌ | — | If provided, a notification will be sent when a job has failed in some way. The error will be visible in the Event Log to make sense of what job failed. Additionally, the error will also be shown in the Q-SYS Remote Control Protocol (QRC) . |

### Example

Copy

```
Controls.go.EventHandler = function()  
  local currentTime = Controls.time.Value  
  print(string.format("time is %f", currentTime ))  
  
  LoopPlayer.Start {  
    Name = "loop",  
    StartTime = currentTime + 1,    -- playback will start one second after the button is pushed  
    Files     = {  
      { Name = "Audio/chime.wav",  Output = 1 },  
      { Name = "Audio/music.wav",  Output = 2 },  
    }  
    Log = true,  
  }  
end
```

#### LoopPlayer.Stop

### Syntax

LoopPlayer.Stop

### Arguments

| Field | Type | Required | Description |
|---|---|---|---|
| Name | string | ✅ | Loop Player component name as designated in “Code Name” property |
| Outputs | table of integers | ✅ | Output(s) on which to stop playback |
| Log | boolean | ❌ | If true, stop message will be added to the Q-SYS Core event log. |

### Example

Copy

```
Controls.stop.EventHandler = function()  
  LoopPlayer.Stop {  
    Name = "loop",  
    Outputs = { 1, 2, 3  },  
    Log = true  
  }  
end 
```

#### LoopPlayer.Cancel

### Syntax

LoopPlayer.Cancel

### Arguments

| Field | Type | Required | Description |
|---|---|---|---|
| Name | string | ✅ | Loop Player component name as designated in “Code Name” property |
| Outputs | table of integers | ✅ | Loop Player component name as designated in "Code Name" property |
| Log | boolean | ❌ | If true, cancel message will be added to the Q-SYS Core event log. |

### Example

Copy

```
Controls.cancel.EventHandler = function()  
  LoopPlayer.Cancel {  
    Name = "loop",  
    Outputs = { 1, 2, 3  },  
    Log = true,  
  }  
end
```

#### Loop Player without Time Synchronization

In this example, we are not using time synchronization, so the components are only the Loop Player and the Text Controller.

![](https://help.qsys.com/Content/Resources/Images/LoopPlayer-NO-TimeSync.png)

#### LoopPlayer.Start

### Syntax

LoopPlayer.Start

### Arguments

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| Name | string | ✅ | — | Loop Player component name as designated in “Code Name” property |
| Seek | number | ❌ | 0.0 | Offset into file to start playback (seconds) |
| Loop | boolean | ❌ | false | If true, audio will playback will continuously loop |
| Log | boolean | ❌ | false | If true, start message and errors will be added to the Q-SYS Core event log. |
| Files | table (array) | ✅ | — | Table of file objects |
| Name | string | ✅ | — | Path and filename of file to play on Core. |
| Output | number | ✅ | — | Output to play audio on |

### Example

Copy

```
Controls.go.EventHandler = function()  
  LoopPlayer.Start {  
    Name = "loop",  
    Files     = {  
      { Name = "Audio/chime.wav",  Output = 1 },  
      { Name = "Audio/music.wav",  Output = 2 },  
    }  
    Log = true,  
  }  
end
```

#### LoopPlayer.Stop

### Syntax

LoopPlayer.Stop

### Arguments

| Field | Type | Required | Description |
|---|---|---|---|
| Name | string | ✅ | Loop Player component name as designated in “Code Name” property |
| Outputs | table of integers | ✅ | Output(s) on which to stop playback |
| Log | boolean | ❌ | If true, stop message will be added to the Q-SYS Core event log. |

### Example

Copy

```
Controls.stop.EventHandler = function()  
  LoopPlayer.Stop {  
    Name = "loop",  
    Outputs = { 1, 2, 3  },  
    Log = true  
  }  
end 
```

#### LoopPlayer.Cancel

### Syntax

LoopPlayer.Cancel

### Arguments

| Field | Type | Required | Description |
|---|---|---|---|
| Name | string | ✅ | Loop Player component name as designated in “Code Name” property |
| Outputs | table of integers | ✅ | Output(s) on which to stop playback |
| Log | boolean | ❌ | If true, cancel message will be added to the Q-SYS Core event log. |

### Example

Copy

```
Controls.cancel.EventHandler = function()  
  LoopPlayer.Cancel {  
    Name = "loop",  
    Outputs = { 1, 2, 3  },  
    Log = true,  
  }  
end
```

#### Properties

**Tip:** For additional properties that are not listed, refer to the Properties Panel help topic for more information.

### Loop Player Properties

#### Time Source

Select whether the Loop Player synchronizes to a time source. Additional Properties will appear depending upon the Time Source selected.

#### GPS

Requires a locally-connected GPS receiver, and the Core must be its own PTP Grandmaster. The time is in Universal Coordinated Time (UTC) and is bound to the GMT time source. Your offset depends on your relative time zone from GMT. The time specified for Start commands can be in floating point increments of 1ms – for example, adding .456 to the integer of the second results in playback beginning 456ms into the program.

#### Output Count

Specify the number of outputs.

#### Buffer Adjustment

Specify how far into the future Loop Player pre-buffers audio for playback. Lowering this value results in less audio buffering, which may enable you to schedule playback with a sooner start time.

**Note:** Reducing this value may cause audio playback artifacts on heavily-loaded systems.

#### LTC

When enabled, a single audio input (left side) pin is exposed for the reception of SMPTE Linear Timecode (LTC) encoded audio from an external LTC source, such as the SMPTE LTC Generator component. The Time value sent in the Start command specifies the hours, minutes, seconds, and frames as floating point seconds. The decimal portion rounds to the nearest frame and varies depending on the Frame Rate (fps) property.

#### Frame Rate (fps)

For LTC mode only, this sets the frames per second of incoming SMPTE LTC encoded audio.

#### Output Count

Specify the number of outputs.

#### Buffer Adjustment

Specify how far into the future Loop Player pre-buffers audio for playback. Lowering this value results in less audio buffering, which may enable you to schedule playback with a sooner start time.

**Note:** Reducing this value may cause audio playback artifacts on heavily-loaded systems.

#### GPS External

Similar to GPS mode, but the Core is a PTP slave to another Grandmaster for audio clock synchronization. UTC time from the Grandmaster Core is forwarded to the slave Core via the Control Link component, which is configured as a server on the Grandmaster Core and client on the slave core. Configure the Control Link client for the "Time knob" type, as this uses the proper range of 0 to 86399 by default. The time specified for Start commands can be in floating point increments of 1ms – for example, adding .456 to the integer of the second results in playback beginning 456ms into the program.

**Note:** GPS External mode requires the PTP Force On property to be enabled in Design Properties if your design does not already use PTP clock synchronization. For more information, see Design Properties.

![](https://help.qsys.com/Content/Resources/Images/Loop_Player_Examples/GPS_example.png)

#### Output Count

Specify the number of outputs.

#### Buffer Adjustment

Specify how far into the future Loop Player pre-buffers audio for playback. Lowering this value results in less audio buffering, which may enable you to schedule playback with a sooner start time.

**Note:** Reducing this value may cause audio playback artifacts on heavily-loaded systems.

#### PTP

In this mode, the Core is a slave to a PTP Grandmaster time source (for example, a Evertz master time clock or Meinberg Grandmaster). The PTP packets contain the time of day in atomic time format, omitting leap seconds.

#### Output Count

Specify the number of outputs.

#### Buffer Adjustment

Specify how far into the future Loop Player pre-buffers audio for playback. Lowering this value results in less audio buffering, which may enable you to schedule playback with a sooner start time.

**Note:** Reducing this value may cause audio playback artifacts on heavily-loaded systems.

#### User UTC Offset

For PTP mode only, specify whether to enable the UTC offset based on your time zone. Your offset will depend on your relative time zone from GMT.

#### None

No time source is used. The Loop Player functions as a real-time multi-track player. In this mode, the Start command starts playing audio for each track as soon as possible – there is no guarantee of absolute sample sync among tracks started with the same command. If sample-accurate track playback is required, use one of the other modes.

**Note:** The Cancel command has no purpose in this mode, as nothing in the queue can be canceled. Playback can only be started or stopped.

#### Output Count

Specify the number of outputs.

#### Buffer Adjustment

Specify how far into the future Loop Player pre-buffers audio for playback. Lowering this value results in less audio buffering, which may enable you to schedule playback with a sooner start time.

**Note:** Reducing this value may cause audio playback artifacts on heavily-loaded systems.

#### Controls

The available controls depend on the Time Source set in Properties.

#### UTC

Indicates the UTC time value.

#### Offset

Indicates the UTC offset value.

#### LTC

Indicates the LTC time value.

#### Output *n* File

Indicates the audio file playing on the output.

#### Output *n* Elapsed

Indicates the elapsed time since the audio file started playback.

#### Output *n* Remaining

Indicates the remaining time for playback of the audio file.

#### Output *n* Next

Indicates the next audio file in the queue for this output.

#### Output *n* Gain

Adjusts the gain of the output.

#### Control Pins

| Pin Name | Value | String | Position | Pins Available |
|---|---|---|---|---|
| Output n Elapsed | – | HH:MM:SS | – | Input / Output |
| Output n Gain | -100 to 20 | -100dB to 20dB | 0 to 1.00 | Input / Output |
| Output n Next | (text) | (text) | (text) | Output |
| Output n Remaining | – | HH:MM:SS | – | Input / Output |
| Output n Status | (text) | (text) | (text) | Output |
| UTC | – | HH:MM:SS | – | Input / Output |
| UTC Offset | (text) | (text) | (text) | Input / Output |
| LTC | – | HH:MM:SS | – | Output |

#### Troubleshooting

### File Not Playing at Correct Spot

If the GPS recommended minimum (RMC) received by the serial port too close to the pulse per second (PPS) coming in, the Loop Player may not start playing at the correct spot of the file. Lowering the baud rate, which effectively delays the reception of the RMC message will resolve the issue.

**Tip:** Check your GPS system's default baud rate and set it to 19.2k.

### Multi-Channel files not playing through Loop Player

Only mono (single channel) audio files are supported through the Loop Player. If multichannel files are used, only the first channel will play.
