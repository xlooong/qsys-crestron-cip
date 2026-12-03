# System

> 来源：https://help.qsys.com/Content/Control_Scripting/Using_Lua_in_Q-Sys/System.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

Use the System functions to return Q-SYS environment information.

#### System.BuildVersion Returns the build version number of Q-SYS environment.

### Syntax

System.BuildVersion

### Example

If the current Q-SYS environment version is 7.1.0:

Copy

```
print (System.BuildVersion)
```

#### Debug Output

```
0
```

#### System.LockingId Returns the Q-SYS Core's Locking ID, which is used for Q-SYS feature license activation. For more information, see Licensing .

### Syntax

System.LockingId

### Example

Copy

```
print (System.LockingId)
```

#### Debug Output

```
*1AB2CDEFG3HI4J5
```

#### System.IsEmulating Returns a Boolean indicating whether the design is emulating or running on a Core.

### Syntax

System.IsEmulating

### Example

Copy

```
if System.IsEmulating  
then print("System is emulating.")  
end  
  
print(System.IsEmulating)
```

#### Debug Output

```
System is emulating.
true
```

#### System.MajorVersion Returns the major version number of Q-SYS environment.

### Syntax

System.MajorVersion

### Example

If the current Q-SYS environment version is 7.1.0:

Copy

```
print (System.MajorVersion)
```

#### Debug Output

```
7
```

#### System.MinorVersion Returns the minor version number of Q-SYS environment.

### Syntax

System.MinorVersion

### Example

If the current Q-SYS environment version is 7.1.0:

Copy

```
print (System.MinorVersion)
```

#### Debug Output

```
1
```

#### System.Version Returns the complete version number of Q-SYS environment.

### Syntax

System.Version

### Example

If the current Q-SYS environment version is 7.1.0:

Copy

```
print (System.Version)
```

#### Debug Output

```
7.1.0
```
