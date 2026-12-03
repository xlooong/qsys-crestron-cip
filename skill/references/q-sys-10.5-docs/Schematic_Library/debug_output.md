# Debug Output

> 来源：https://help.qsys.com/Content/Schematic_Library/debug_output.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

The Debug Output window displays print output from the script, as well as any error messages from the Lua engine describing errors in the script.

#### Deleting, Copying, and Scrolling Output

- Click ![](https://help.qsys.com/Content/Resources/Images/Icons/Debug_Output_Delete.png) to delete all current output in the window.
- Click ![](https://help.qsys.com/Content/Resources/Images/Icons/Debug_Output_Copy.png) to copy the current output to your computer's clipboard. You can then paste it into a text program.
- If your script generates a high rate of output, click ![](https://help.qsys.com/Content/Resources/Images/Icons/Debug_Output_Pause.png) to stop the output from scrolling. Click ![](https://help.qsys.com/Content/Resources/Images/Icons/Debug_Output_Resume.png) to resume scrolling.

#### Viewing Output

You can view output in normal and hex format.

- Select Normal (default) to view all output as normal text.
- Select Normal + Hex to view output as normal text and translate any unprintable characters to hex. (Only unprintable characters are translated to hex.)
- Select Hex to translate all output to hex format. (Every character is shown as hex.)

#### Saving Output

- Select AutoSave to specify a text file name and location on your computer to continuously save the debug output when new data is written.
- Click ![](https://help.qsys.com/Content/Resources/Images/Icons/Debug_Output_Save.png) to select a new file name and location for the saved output.

**Note:** AutoSave is deactivated if you close the tab containing the script Debug Output window.

#### Troubleshooting

If you reference an input or output that has nothing connected to it, you'll see this error message or similar:

[string "cin\_speaker = Controls.Inputs[1]..."]:43: attempt to index global 'cin\_ramptime' (a nil value)
