# HID Keyboard

> 来源：https://help.qsys.com/Content/Schematic_Library/usb_keyboard.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

Use the HID Keyboard component to trigger keystrokes on a remote PC or Mac computer connected to a Q-SYS device that supports the HID Keyboard.

#### Q-SYS Device Support

HID Keyboard, HID Media, and HID Conferencing are inventory components included with these Q-SYS devices:

- Core Nano
- Core 8 Flex
- Core 24f
- Core 110f and Core 110c
- NV-21-HU Network Video Endpoint
- NV-32-H (Core Capable) Network Video Endpoint
- NVM-302E Network Video Encoder
- NVM-302D Network Video Decoder
- I/O-USB Bridge
- TSC-70-G3
- TSC-101-G3

#### Requirements

- You need a USB A/B cable to connect a PC or Mac computer to the Q-SYS device.
- The HID Keyboard is designed to control a remote computer – connected to a Q-SYS device supporting the HID Keyboard – from another Q-LAN-connected device, such as a computer or touch screen controller. Do not use the component directly from the computer connected to the Q-SYS device, as unexpected behavior can occur.
- For devices with a USB-B port, connect a USB A / B cable between the computer and the Q-SYS devices' USB-B port.
- For devices with only a USB-C port (such as NVM-302E, NVM-302D, NV-21-HU and Core 24f), connect a USB-C cable between the computer and the Q-SYS device's USB-C port.

#### Configuration Overview

1. Connect the USB A / B cable's rectangular 'A' connector to a USB port on a PC or Mac computer.
2. Connect the other end of the cable, the square 'B' connector, to the **USB B** port on the rear panel of the Q-SYS Core 110f processor.

   **Note:** These steps use a Core 110f as an example. For NVM-302E or NVM-302D devices, connect the computer to the device's USB-C port using a USB-C cable. The remaining steps are the same — drag the HID Media component from the device's inventory tree into the schematic.
3. On another PC connected to the Q-SYS network, drag the HID Media component into your schematic from the Core 110f inventory tree.
4. Press F5 to save your design to the Core and run it.
5. Double-click the component to open the control panel. Use the buttons to remotely control playback within a Core-connected computer media application.

**Note:** The Core-connected computer's OS determines which media application is controlled.

#### Properties

**Tip:** For additional properties that are not listed, refer to the Properties Panel help topic for more information.

### HID Keyboard Properties

#### Keyboard Layout

Select a style for the HID keyboard: PC (default) or Mac.

**Note:** It is possible to control a Core-connected computer while using the opposite keyboard layout. However, some keys are interpreted differently. For example, if you are controlling a Mac computer while using the PC keyboard layout, pressing Print Screen, Scroll Lock, or Pause results in key presses for F13, F14, or F15, respectively.

#### Controls

The HID keyboard contains all the standard keys found on a PC or Mac keyboard. Num Lock, Caps Lock, and Scroll Lock LEDs indicate when these functions are enabled. The Connected LED indicates when the HID keyboard can communicate with the Core-connected computer.

### Key Combinations

To send a key combination command, select one or more special keys individually, and then press another key. A special key turns gray when it is active. Press the special key again to deselect it.

PC special keys are Ctrl, Alt, and Shift.

Mac special keys are Control, Option, Command (⌘), and Shift.

#### Control Pins

Only control pin categories are listed. The properties are the same for the individual pins within each category.

| Pin Name | Value | String | Position | Pins Available |
|---|---|---|---|---|
| Alpha Key | 0 1 | false true | 0 1 | Input / Output |
| Arrow Key | 0 1 | false true | 0 1 | Input / Output |
| Command Key | 0 1 | false true | 0 1 | Input / Output |
| Cursor Key | 0 1 | false true | 0 1 | Input / Output |
| Function Key | 0 1 | false true | 0 1 | Input / Output |
| Keypad | 0 1 | false true | 0 1 | Input / Output |
| LED | 0 1 | disabled enabled | 0 1 | Output |
| Modifier Key | 0 1 | false true | 0 1 | Input / Output |
| Number Key | 0 1 | false true | 0 1 | Input / Output |
| Punct. Key | 0 1 | false true | 0 1 | Input / Output |

#### Scripting Example

This example shows how you can use a scripting component (in this case, Text Controller) to send the key combination to lock the screen of a Core-connected Windows computer.

![](https://help.qsys.com/Content/Resources/Images/HID_Keyboard_Example.png)

Three button controls are used. 'Home' (Windows key) and 'L' output control pins are wired to their corresponding input pins of the HID Keyboard component. A 'Lock\_Screen' button control, when pushed, locks the screen of the Core-connected computer.

### Lua Script

Copy

```
Controls.Lock_Screen.EventHandler = function( ctl )  
  if ctl.Boolean then  
    print( "Locking the screen..." )  
    Controls.Home.Value = true  
    Controls.L.Value = true  
  else  
    Controls.L.Value = false  
    Controls.Home.Value = false  
  end  
end
```

#### Debug Output

```
Locking the screen...
```
