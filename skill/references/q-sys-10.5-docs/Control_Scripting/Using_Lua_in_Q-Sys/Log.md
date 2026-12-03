# Log

> 来源：https://help.qsys.com/Content/Control_Scripting/Using_Lua_in_Q-Sys/Log.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

Use the Log object to write messages and errors to the Q-SYS Core processor's system log file.

#### Log.Message Write a log message to the Core's log file.

### Syntax

Log.Message("Your message here")

### Example

Copy

```
Log.Message("The user pressed the button")
```

#### Log.Error Write an error message to the Core's log file.

### Syntax

Log.Error("Error description here")

### Example

Copy

```
Log.Error("The user pressed an invalid page code")
```
