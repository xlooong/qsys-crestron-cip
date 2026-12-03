# VSCode Script Editor

> 来源：https://help.qsys.com/Content/Control_Scripting/VSCode_Editor.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

The VSCode script editor offers powerful code completion (Intellisense), error highlighting, snippets (commonly used blocks of code), and hover help (in-script help) capabilities. The VSCode editor is selectable from the Q-SYS Designer Software > File > Preferences menu.

#### Code Completion

In addition to expanded code completion for standard Lua functions and Q-SYS Lua modules, the VSScript editor suggests controls that have been defined in scripting components such as Text Controller, as well as Named Controls and Named Components. These suggestions are updated whenever the Q-SYS design changes.

![](https://help.qsys.com/Content/Resources/Images/VSScript/code_completion_controls.png)

The VSCode editor also parses the script in real time and suggests functions as variables.

![](https://help.qsys.com/Content/Resources/Images/VSScript/code_completion_parser.png)

**Tip:** Platform-level horizontal scrolling is supported here to navigate layouts that extend beyond the visible workspace. You can scroll horizontally with touchpad gestures using two-finger swipes on supported trackpads; holding the shift key while scrolling vertically with a mouse wheel; using a native HID device with horizontal scroll wheels; dragging the scroll bar with a mouse or arrow keys.

#### Error Highlighting

The VSCode editor indicates any script parse errors.

![](https://help.qsys.com/Content/Resources/Images/VSScript/error_highlighting.png)

#### Snippets

Snippets are commonly used blocks of code. As you author code, suggested snippets appear.

### Example – For Loop

![](https://help.qsys.com/Content/Resources/Images/VSScript/snippets1.png)

Selecting "for loop" inserts this block of code:

![](https://help.qsys.com/Content/Resources/Images/VSScript/snippets2.png)

### Example – TCP Socket

![](https://help.qsys.com/Content/Resources/Images/VSScript/snippets3.png)

![](https://help.qsys.com/Content/Resources/Images/VSScript/snippets4.png)

#### Hover Help

Simply hover over a method to view its syntax and purpose.

![](https://help.qsys.com/Content/Resources/Images/VSScript/hover_help1.png)

![](https://help.qsys.com/Content/Resources/Images/VSScript/hover_help2.png)
