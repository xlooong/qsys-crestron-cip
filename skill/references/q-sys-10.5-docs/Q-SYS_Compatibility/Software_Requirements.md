# Software Requirements

> 来源：https://help.qsys.com/Content/Q-SYS_Compatibility/Software_Requirements.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

For software and firmware updates, see the QSC Software and Firmware page.

**Note:** Designs that include hardware, features, or properties introduced in a newer Q-SYS Designer Software (QDS) release might not open in older versions of QDS.

#### Host Operating System

**Note:** Before installing Q-SYS apps, ensure that your Windows operating system is fully updated via Windows Update. This step is crucial to ensure compatibility and optimal performance.

- Windows 11 Pro
- Windows 11 Home (version 21H2) x64

#### Display

If you are using a high DPI monitor resolution, such as 4K60, you might need to adjust the Windows Compatibility settings so that Q-SYS Designer Software displays properly:

1. Right-click the Designer shortcut on the desktop and select Properties.
2. In the Compatibility tab, click the "Change high DPI settings" button.
3. In the DPI settings window, select the following:
   - Select "Use this setting to fix scaling problems...".
   - In the "Use the DPI..." drop-down menu, select "I open this program".
   - Select "Override high DPI scaling behavior".
   - In the "Scaling performed by" drop-down menu, select "Application".

#### Virtual Environment

Q-SYS Designer Software (QDS) has been tested to work when running in a virtual Windows 11 environment via the Parallels Desktop for Mac hypervisor. Use the following test environment and settings as a guideline for your setup.

#### Windows 11

### Mac Hardware

- MacBook Pro with M3 Chip
- 8 GB RAM
- MacOS Version: Sonoma 14.1
- Parallels Desktop 19.3

### Windows Virtual Environment

- Windows 11 (64 bit)
- Processor: 3.2 GHz x 4 Cores
- RAM: 4 GB (Dynamic allocation)

### Other Notes

- For full functionality of QDS features, the hypervisor must have native support for WebGL.
- For complex designs or those requiring more resources, allocating 8 GB of RAM is functional but may result in slower performance with large designs. It is recommended to allocate 16 GB of RAM for smoother operation.
- Ensure sleep settings are disabled in the Windows virtual environment to preserve RDP access.
- If there is no intention to use RDP, default sleep/Energy Saver settings may be left as is.
- After any network setting changes, such as switching network NICs, a restart of Parallels is required.
- Hard Links functionality has been tested and confirmed to work in the Windows 11 virtual environment.
- MacOS Big Sur (11.1) has not been tested by QSC as a host MacOS version for a virtual Windows installation.

#### Installation Dependencies

The Q-SYS Designer and Q-SYS Administrator installation programs automatically install the following components if not currently installed on the Windows PC. Internet access is required to download these dependencies.

- Microsoft .NET Framework 10
- Microsoft Visual C++ Runtime 14.40 (2015-2024)

#### Web Browser

These web browsers are tested to work with Q-SYS Core Manager and Q-SYS Reflect on Windows, MacOS, and Linux:

- Microsoft Edge
- Mozilla Firefox
- Google Chrome
- Apple Safari

**Note:** Internet Explorer is not supported.
