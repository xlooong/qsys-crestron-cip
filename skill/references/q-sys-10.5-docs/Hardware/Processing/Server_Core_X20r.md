# Server Core X20r

> 来源：https://help.qsys.com/Content/Hardware/Processing/Server_Core_X20r.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

The Q-SYS Server Core X20r represents the next-generation of Q-SYS processing, pairing the Q-SYS OS with enterprise-grade Dell COTS server hardware to deliver a flexible and scalable audio, video and control solution for a vast range of larger scale applications. It is a fully networked AV&C processor, letting you distribute network I/O where it’s most convenient. The Server Core X20r is equally suited for centralized processing for multiple meeting rooms in enterprise applications, as well as handling larger spaces or venues in hospitality, entertainment, or transit hubs.

**Note:** This topic provides an overview of the Server Core X20r. To see a list of related documentation and specifications, see the Specifications section.

#### Features

| Feature | Server Core X20r |
|---|---|
| Total network I/O channels | 384 x 384 |
| Total network I/O streams | 192 x 192 |
| Onboard I/O | N/A |
| Dante Channels | 8 x 8 included (licensable up to 256 x 256) |
| Media/WAN Stream channel capacity | 96 x 96 |
| USB audio channels | N/A |
| AEC Channels (200ms) | ✓128 |
| VoIP Softphones | ✓64 |
| Local HDMI switching | No |
| Integrated USB Audio/Video Bridging | No |
| Multi-track Recording/Playback Channels | 4 ch recording/16 ch playback (expandable to 256 ch) |
| Onboard GPIO | N/A |
| Onboard RS232 Control Ports | ✓1 |
| Q-SYS peripheral limit | 256+ |
| Size | 1RU |

#### Design Components

The following Q-SYS Designer Software components are available for the Server Core X20r:

- Status (Core)
- Loudspeaker Monitor
- Serial Port (Core and I/O Devices)

#### Connections and Callouts

### Front Panel

![](https://help.qsys.com/Content/Resources/Images/CoreX20r/Front-Panel.png)

1. **Status and ID indicator** – Enabled via Q-SYS Designer Software
2. **Bezel lock**
3. **Removable active bezel**
4. **LCD navigation buttons**
5. **LCD** – Displays Q-SYS Core processor name, status, and health alerts.
6. **Power button**
7. **USB port** – Not supported
8. **Information tag** – Includes the product serial number and Q-SYS Support contact information
9. **Q-SYS Media Drive** – (Behind bezel) One 2.5-inch, 480 GB, SATA SSD drive. Additional drives not supported.

### Rear Panel

![](https://help.qsys.com/Content/Resources/Images/CoreX20r/Rear-Panel.png)

1. **Serial communications RS232 (male DE-9)** – For connection to serial devices
2. **On-board LAN ports** – Not supported
3. **Q-SYS LAN ports (RJ45, 1000 Mbps)** – From left to right: LAN A, LAN B, AUX A, AUX B
4. **Dual redundant power supply units (PSUs)** – 600W each
5. **ID indicator** – Enabled via Q-SYS Designer Software
6. **USB ports** – Not supported
7. **iDRAC dedicated port (RJ45)** – For remote iDRAC access: Default IP = 192.168.0.120, Default username = root, Default password = calvin
8. **VGA video output (female HD15)** – Not supported

#### Configuring and Using iDRAC

The Core X20r comes with Integrated Dell Remote Access (iDRAC). Refer to the Dell Server documentation.

### Configuring iDRAC

1. Connect the dedicated management Ethernet port to the Ethernet switch.
2. During boot hit F10 to enter Lifecycle Controller setup.
3. Under "Things to do" select "Configure server for remote access (iDRAC)".
4. Select Network.
5. Under "IPv4 settings" enable IPv4, DHCP and "Use DHCP to obtain DNS server address".
6. Select Back, Finish and Exit.

### Using iDRAC

1. Using the front panel LCD navigation buttons and display, obtain the iDRAC IP address.
2. Launch a web browser and enter the iDRAC IP address as the URL.
3. Log in with default user name "root" and password "calvin".

**Tip:** The Dell EMC OpenManage Mobile smartphone app can also be used to access iDRAC.

#### Specifications

- For complete product specs, refer to the Specifications Sheet on the Server Core X20r product page at qsys.com.
- Refer to the Dell Specification Sheet and Technical Guide for detailed information from Dell.
- For additional information regarding hardware specifications, regulatory compliance, or iDRAC, go to the Dell server website at: dell.com/servers.
- The Server Core X20r comes with the static ReadyRails (A4) kit for square hole racks (EIA-310-E compliant).

**Note:** Refer to the Server Rack Rails – Information and Resources page and the Dell Enterprise Systems Rail Sizing and Rack Compatibility Matrix on the Dell website for detailed information on rack-mounting combinations and adapters.
