# Uci

> 来源：https://help.qsys.com/Content/Control_Scripting/Using_Lua_in_Q-Sys/Uci.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

Use the Uci API functions to programmatically control and modify user control interfaces in Q-SYS.

## UCI Script Overview

The UCI Script tab contains a familiar interface for authoring Lua code specific to the selected UCI. This makes it easy to duplicate a UCI and update the new one (i.e., modify the script) with different parameters. One use case, for example, is having multiple UCIs with differing Layer and Shared Layer visibility settings.

**Note:** Some Lua methods are not supported – see Unsupported Lua Methods for details. When referencing the Uci Lua methods in your UCI script, it will not work if you define the `UCI_Name` variable because the script is local to the UCI and its name.

#### Example: Setting UCI Layer Visibility

**Note:** When using the `Uci.SetLayerVisibility` within a UCI script, do not use the `UCI_Name` argument.

Here is a simple UCI script that sets layer visibility.

Copy

```
```
timer0 = Timer.New()
 
 
timer0.EventHandler = function()
  Uci.SetLayerVisibility('Page 1', 'Layer 1', false, 'fade')
  Timer.CallAfter(function()
      Uci.SetLayerVisibility('Page 1', 'Layer 1', true, 'fade')
    Uci.SetLayerVisibility('Page 1', 'Layer 2', false, 'left')
 
    Timer.CallAfter(function()
        Uci.SetLayerVisibility('Page 1', 'Layer 2', true, 'left')
    Uci.SetLayerVisibility('Page 1', 'Layer 3', false, 'right')
 
      Timer.CallAfter(function()
          Uci.SetLayerVisibility('Page 1', 'Layer 3', true, 'right')
    Uci.SetLayerVisibility('Page 1', 'Layer 4', false, 'top')
 
        Timer.CallAfter(function()
            Uci.SetLayerVisibility('Page 1', 'Layer 4', true, 'top')
    Uci.SetLayerVisibility('Page 1', 'Layer 5', false, 'bottom')
 
          Timer.CallAfter(function()
              Uci.SetLayerVisibility('Page 1', 'Layer 5', true, 'none')
 
          end,1)
        end,2)
      end,2)
    end,2)
  end,2)
end
 
 
timer0:Start(10)
```
```

#### Example: Setting UCI Shared Layer visibility

This line instructs the a Shared Layer in a UCI to become hidden with a fade transition.

Copy

```
```
Uci.SetSharedLayerVisibility('Shared Layer 1', false, 'fade')
```
```

#### Unsupported Lua Methods

Some Lua methods are not supported in UCI scripts, including methods from the following libraries. If you use these methods in the UCI Script tab, you will see this error in the Debug Output window: "This feature is unavailable in UCI Controller."

**Note:** These Lua methods are not supported in the UCI Scripts tab.

| Bonjour Curl dir Email http HttpClient icmp imap lua_reflect loop_player | Midi Ping Serial socket snmp Ssh TcpSocket udp usb UdpSocket |
|---|---|

## Uci.Get Methods

#### Uci.GetLayerVisibility If no argument is specified, returns a table of UCI, page, layer names, and layer visibility status. Optionally returns the visibility status for a specified layer within a UCI page.

### Syntax

Uci.GetLayerVisibility()

Uci.GetLayerVisibility( *UCI\_Name*, *Page\_Name*, *Layer\_Name*)

**Note:** When using `Uci.GetLayerVisibility` within a UCI script, do not use the `UCI_Name` argument.

### Arguments

*UCI\_Name* : String. The name of the UCI.

*Page\_Name* : String. The name of the UCI page.

*Layer\_Name* : String. The name of the UCI layer.

### Returns

A table of UCI, Page\_Name, Layer\_Name: true | false or an error if any argument is not found.

### Example

Copy

```
t = Uci.GetLayerVisibility()

for uci, pages in pairs(t) do
  print("UCI:", uci)

  for page, layers in pairs(pages) do
    print("  Page:", page)

    for layer, visible in pairs(layers) do
      print("    Layer:", layer, "Visible:", visible)
    end
  end
end
```
```

#### Debug Output

```
```
2026-06-09T18:10:50.733	Starting Script
2026-06-09T18:10:50.733	UCI:	MyUCI
2026-06-09T18:10:50.733	  Page:	AudioControls
2026-06-09T18:10:50.733	    Layer:	Layer 1	Visible:	false
2026-06-09T18:10:50.733	    Layer:	Layer 2	Visible:	true
2026-06-09T18:10:50.733	  Page:	VideoControls
2026-06-09T18:10:50.733	    Layer:	Layer 1	Visible:	false
2026-06-09T18:10:50.733	    Layer:	Layer 2	Visible:	true
```
```

#### Uci.GetUcis Returns an array of UCI name tables.

### Syntax

Uci.GetUcis()

### Arguments

None.

### Returns

An array of tables: { Name = <UCI\_Name> }

### Example

Copy

```
t = Uci.GetUcis()

for i, uci in ipairs(t) do
  print("UCI index:", i)

  for k, v in pairs(uci) do
    print("  ", k, v)
  end
end
```
```

#### Debug Output

```
```
2026-06-09T18:36:23.807	Starting Script
2026-06-09T18:36:23.807	UCI index:	1
2026-06-09T18:36:23.807	  	Name	MyAwesomeUCI
2026-06-09T18:36:23.807	UCI index:	2
2026-06-09T18:36:23.807	  	Name	MyCoolUCI
```
```

#### Uci.GetUciPages Returns an array of UCI page name tables in a specified UCI.

### Syntax

Uci.GetUciPages( *UCI\_Name* )

**Note:** When using `Uci.GetUciPages` within a UCI script, do not use the `UCI_Name` argument.

### Arguments

*UCI\_Name* : String. The name of the UCI.

### Returns

An array of tables: { Name = <Page\_Name> }

### Example

Copy

```
t = Uci.GetUciPages("MyCoolUCI")

for i, uci in ipairs(t) do
  print("Page index:", i)

  for k, v in pairs(uci) do
    print("  ", k, v)
  end
end
```
```

#### Debug Output

```
```
2026-06-09T19:30:59.013	Starting Script
2026-06-09T19:30:59.013	Page index:	1
2026-06-09T19:30:59.013	  	Name	AudioControls
2026-06-09T19:30:59.013	Page index:	2
2026-06-09T19:30:59.013	  	Name	VideoControls
```
```

#### Uci.GetUciPageLayers Returns an array of UCI page layer name tables in a specified UCI.

### Syntax

Uci.GetUciPageLayers( *UCI\_Name*, *Page\_Name*)

**Note:** When using `Uci.GetUciPageLayers` within a UCI script, do not use the `UCI_Name` argument.

### Returns

An array of tables: { Name = <LayerName>, Visibility = <true|false>, isShared = <true|false> }

### Arguments

*UCI\_Name* : String. The name of the UCI.

*Page\_Name* : String. The name of the UCI page.

### Example

In this example, we obtain the layer names from a UCI called "MyCoolUCI" and a page within that UCI called "VideoControls". Note that the layer names have been renamed compared to previous examples.

Copy

```
t = Uci.GetUciPageLayers("MyCoolUCI", "VideoControls")

for i, layer in ipairs(t) do
  print("Layer index:", i)

    for k, v in pairs(layer) do
      print("  ", k, v)
      end
    end
```
```

#### Debug Output

```
```
2026-06-09T20:33:37.980	Starting Script
2026-06-09T20:33:37.980	Layer index:	1
2026-06-09T20:33:37.980	  	Name	Another Layer
2026-06-09T20:33:37.980	  	isShared	false
2026-06-09T20:33:37.980	  	Visibility	false
2026-06-09T20:33:37.980	Layer index:	2
2026-06-09T20:33:37.980	  	Name	MySharedLayer
2026-06-09T20:33:37.980	  	isShared	true
2026-06-09T20:33:37.980	  	Visibility	true
2026-06-09T20:33:37.980	Layer index:	3
2026-06-09T20:33:37.980	  	Name	One Layer
2026-06-09T20:33:37.980	  	isShared	false
2026-06-09T20:33:37.980	  	Visibility	true
```
```

#### Uci.GetVariable Retrieves the value of a variable that has been set in the UCI.

### Syntax

Uci.GetVariable( *UCI\_Name*, *Variable\_Name* )

### Arguments

*UCI\_Name* : The UCI from which you want to retrieve the variable.

*Variable\_Name* : The name of the variable you want to retrieve from the specified UCI.

## Uci.LogOff Methods

#### Uci.LogOff Enable the ability to log off from a specified TSC touchscreen controller or UCI Viewer.

**Note:** Uci.LogOff can log out only if PIN security is enabled in Q-SYS Core Manager. For more information, see User Control Interfaces.

### Syntax

Uci.LogOff( *TSC\_Name* )

### Arguments

*TSC\_Name* : The name of the TSC touchscreen controller or UCI Viewer.

### Example

Copy

```
```
-- Control Alias
TSC = Controls.TSC_Name -- This textbox should contain the name of the TSC or UCI Viewer Inventory instance

-- UCI Log Off
Controls["Log Me Out"].EventHandler = function()
  print("Uci.LogOff() can only log out if PIN security is enabled on the panel")
  Uci.LogOff(TSC.String)
end
```
```

## Uci.Set Methods

#### Uci.SetLayerVisibility Set whether and how a layer is made visible within a specified UCI name and page.

**Note:** When using `Uci.SetLayerVisibility` within a UCI script, do not use the `UCI_Name` argument. For an example, see Setting UCI Layer Visibility.

### Syntax

Uci.SetLayerVisibility( *UCI\_Name*, *Page\_Name*, *Layer\_Name*, *Visibility*, *Transition\_Type* )

### Arguments

*UCI\_Name* : String. The name of the UCI.

*Page\_Name* : String. The name of the UCI page.

*Layer\_Name* : String. The name of the UCI layer.

*Visibility* : true | false

*Transition\_Type* : "none" | "fade" | "left" | "right" | "bottom" | "top"

### Example

Copy

```
```
--Set Layer Visibility
trans = Controls.Transition
trans.Choices = {"none","fade","left","right","bottom","top"}
if #trans.String==0 then trans.String = "none" end
for ix,layer in ipairs{"The Top Layer","The Middle Layer","The Bottom Layer"} do
  Controls[layer].EventHandler = function(ctl) 
    Uci.SetLayerVisibility( "Main UCI", "Page 1", layer, ctl.Boolean, trans.String )
  end
  Uci.SetLayerVisibility( "Main UCI", "Page 1", layer, Controls[layer].Boolean, trans.String )
end
```
```

#### Uci.SetPage Set which UCI page to display on a TSC touchscreen controller or UCI Viewer.

### Syntax

Uci.SetPage( *TSC\_Name*, *Page\_in\_UCI* )

### Arguments

*TSC\_Name* : The name of the TSC touchscreen controller or UCI Viewer.

*Page\_in\_UCI* : The UCI page to show.

### Example

Copy

```
```
-- Control Alias
TSC = Controls.TSC_Name -- This textbox should contain the name of the TSC or UCI Viewer Inventory instance

-- Set UCI Page
for key,ctl in ipairs(Controls.Page) do
  ctl.EventHandler = function()
    local TSC_Name = TSC.String
    Uci.SetPage(TSC_Name,"Page "..key)
  end
end
```
```

#### Uci.SetScreen Set the screen status of a TSC touchscreen controller or UCI Viewer.

### Syntax

Uci.SetScreen( *TSC\_Name*, *State* )

### Arguments

*TSC\_Name* : The name of the TSC touchscreen controller or UCI Viewer.

*State* : "On" | "Off" | "Dim"

### Example

Copy

```
```
-- Control Alias
TSC = Controls.TSC_Name -- This textbox should contain the name of the TSC or UCI Viewer Inventory instance

-- Set Screen
for _,state in pairs{"On","Off","Dim"} do
  Controls[state].EventHandler = function()
    local TSC_Name = TSC.String
    Uci.SetScreen(TSC_Name,state)
  end
end
```
```

#### Uci.SetSharedLayerVisibility Set whether and how a shared layer is made visible within a specified UCI name and page.

Uci.SetSharedLayerVisibility is similar to UciSetLayerVisibility, but because Shared Layers can exist on multiple UCI pages, there is no argument for Page\_Name. For more information about Shared Layers, see User Control Interface (UCI) Design Overview.

**Note:** When using `Uci.SetSharedLayerVisibility` within a UCI script, do not use the `UCI_Name` argument. For details and sample code, see Setting UCI Shared Layer Visibility.

### Syntax

Uci.SetSharedLayerVisibility( '*UCI\_Name*', '*Layer\_Name*', *Visibility*, *Transition\_Type* )

### Arguments

*UCI\_Name* : String. The name of the UCI.

*Layer\_Name* : String. The name of the UCI layer.

*Visibility* : true | false

*Transition\_Type* : "none" | "fade" | "left" | "right" | "bottom" | "top"

#### Uci.SetUCI Set which UCI to display on a TSC touchscreen controller or UCI Viewer.

**Note:** To avoid errors when using the Uci.SetUCI function, the UCI Assignment property for the TSC touchscreen controller or UCI Viewer must be set to "Dynamic". For more information, see Status/Control (Touch Screen) and Status/Control (UCI Viewer).

### Syntax

Uci.SetUCI( *TSC\_Name*, *UCI\_Name* )

### Arguments

*TSC\_Name* : The name of the TSC touchscreen controller or UCI Viewer.

*UCI\_Name* : String. The name of the UCI.

### Example

Copy

```
```
-- Control Alias
TSC = Controls.TSC_Name -- This textbox should contain the name of the TSC or UCI Viewer Inventory instance

-- Set UCI
Controls["Main UCI"].EventHandler = function() local
  TSC_Name = TSC.String 
  Uci.SetUCI(TSC_Name,"Main UCI")
end
Controls["Other UCI"].EventHandler = function()
  local TSC_Name = TSC.String
  Uci.SetUCI(TSC_Name,"Other UCI")
end
```
```

#### Uci.SetVariable Sets the Value of a Variable within a UCI.

### Syntax

Uci.SetVariable( *UCI\_Name*, *Variable\_Name*, *Value* )

### Arguments

*UCI\_Name* : The name of the UCI where the variable is defined.

*Variable\_Name* : The name of the variable you want to set.

*Value* : The value to assign to the variable.

## Uci.Show Methods

#### Uci.ShowDialog Display a dialog in a UCI that contains a title, message, and button selection list.

### Syntax

Uci.ShowDialog( *UCI\_Name*, *DialogTable* )

### Arguments

*UCI\_Name* : String. The name of the target UCI for which to display the dialog.

*DialogTable* : A table consisting of the following elements

Title = "*UCI dialog titlebar string*",

Message = "*Dialog message string*",

Buttons = { "*Button\_String*", "*Button\_String*", "*Button\_String*", "*etc.*" }

The button list is a table consisting of strings – one string per desired response button.

Handler = *EventHandler\_Function*

The EventHandler Function receives an integer index of which button was pressed. The EventHandler argument is zero-based, so add 1 to the integer to match a Lua table entry. See example.

### Example

In this example, the ShowDialog control and event handler activates the dialog. The UCIDialogHandler event handler function calls the WhichButton control to provide feedback of which button was pushed, defined by a list of strings (ButtonText).

Copy

```
```
ButtonText = {
  "Button 1 was pushed",
  "Button 2 was pushed",
  "Button 3 was pushed",
}

function UCIDialogHandler(choiceInt)
  print(choiceInt,ButtonText[choiceInt+1])
  Controls.WhichButton.String = ButtonText[choiceInt+1]
end

function ShowDialog()
  Uci.ShowDialog( 
    "Main UCI",
    {
      Title = "UCI Dialog Titlebar",
      Message = "Which button would you like to push?",
      Buttons = {
        "Button 1",
        "Button 2",
        "Button 3",
      },
      Handler = UCIDialogHandler,
    }
  )
end

Controls.ShowDialog.EventHandler = ShowDialog
```
```
