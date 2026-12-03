# User Control Interfaces

> 来源：https://help.qsys.com/Content/Reflect/System_Management/User_Control_Interfaces.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

View UCIs directly from Q-SYS Reflect (with a Q-SYS Reflect Plus subscription), as well as manage access to the UCIs contained in the design running on the Q-SYS Core processor.

**CAUTION:** By default, there is open access to the UCIs in the design running on the Core. To secure access to UCIs, create user PINs.

## Viewing a UCI

To view a UCI directly from Q-SYS Reflect (with a Q-SYS Reflect Plus subscription):

1. From the left pane, select a UCI in your design. If your design contains many UCIs, click the ![](https://help.qsys.com/Content/Reflect/Resources/Images/Icons/filter.png) button to filter by panel type or use the Search box.
2. Click the UCI View tab. If the UCI is protected with a PIN, enter the PIN to log in. (Administrator users can open pin-protected UCIs without entering a PIN.)

**Tip:** Click Open UCI in New Window if you prefer to open the UCI outside of the Q-SYS Reflect window. Or, right-click and select to open the UCI in a new tab.

## Creating User PINs

The first step to establishing UCI access control is to create user and PIN credentials. These credentials are used exclusively for UCI access. You can create up to 100 PINs.

1. From the top-right corner, click Edit PINs.
2. Click + New PIN.
3. Enter credentials for the new user:
   - Name: A descriptive name for the UCI user. For example, this could describe an individual, group, or location.
   - PIN: A code containing a maximum of eight numbers the user must enter to gain access to the UCI.
4. Click +New PIN for each additional PIN you require. When finished, click Save.

## Configuring UCI Access

Once you have created user PINs for UCI access, you can then associate those users with specific UCIs.

1. From the left pane, select a UCI in your design. If your design contains many UCIs, click the ![](https://help.qsys.com/Content/Reflect/Resources/Images/Icons/filter.png) button to filter by panel type or use the Search box.
2. Click the PIN Protection tab.
3. Click Edit.
4. Use the check boxes to select the users to grant access to the UCI.
5. Click Save. In the list of UCIs, the ![](https://help.qsys.com/Content/Reflect/Resources/Images/Icons/padlock-locked.png) icon indicates access control is now enabled for the UCI.
