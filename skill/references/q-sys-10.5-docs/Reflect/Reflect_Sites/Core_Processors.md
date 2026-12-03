# Q-SYS Core Processors

> 来源：https://help.qsys.com/Content/Reflect/Reflect_Sites/Core_Processors.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

A Core typically represents a particular space within the Domain. For example, a hotel could have a Core for each public space within the building – lobby, bar, outdoor patio, individual conference rooms, and so forth. The design file defines the connections to Q-SYS peripherals, such as amplifiers, cameras, touch screens, and network video endpoints.

**Note:** Refer to the Overview topic to understand the relationship between Organizations, Domains, Systems, and Peripherals.

## Add a Core to a Domain

It's easy to register a Q-SYS Core with Q-SYS Reflect and add it to your Domain.

1. In Q-SYS Core Manager, obtain an Authorization Code from the Reflect page.
2. On the Q-SYS Reflect > Systems page, click + Add Core.
3. Paste the Authorization Code, and then click Add.

## Viewing and Pausing System Status

The table provides a list of all Q-SYS Cores registered within this Domain and their associated names.

- The Status column indicates whether a Core is initializing, running, or offline. Click a Core name to open the Q-SYS Core's Status page to investigate any indicated warnings or alerts.
- Click Pause to disallow the Core from reporting its status to the Alerts table and generating Notification emails. This is useful, for example, when commissioning a System or recognizing a recurring issue that is already under investigation. For more information, see Alerts & Notifications.

  **Tip:** You can also pause individual Inventory components within a System. Click the System name to open the Core's Status page, and then click Pause for an Inventory item. For more information, see Status.

## Manage a Core

From the table, click a Core name to remotely manage the Q-SYS Core from Q-SYS Reflect. The available Core Management and System Management pages depend on the purchased subscription tier.

**Note:** For more information about licenses, see Q-SYS Reflect Subscriptions.

| Feature / Page | Q-SYS Reflect | Q-SYS Reflect Plus |
|---|---|---|
| Status | ✓ | ✓ |
| Network > Basic | ✓ | ✓ |
| Network > Date & Time | ✓ | ✓ |
| Licensing | ✓ | ✓ |
| Event Log | ✓ | ✓ |
| Access Management > Users | ✓ | ✓ |
| Access Management > Roles | ✓ | ✓ |
| Access Management > Security | ✓ | ✓ |
| Access Management > Access Tokens | ✓ | ✓ |
| Network > Services | x | ✓ |
| Files | x | ✓ |
| Utilities | x | ✓ |
| User Control Interfaces | x | ✓ |
| Telephony > Softphones | x | ✓ |
| Telephony > Contacts | x | ✓ |
| Video > Cameras | x | ✓ |
| Video > Video Endpoints | x | ✓ |
| Dynamic Pairing | x | ✓ |
| Design Backup and Restore (Beta) 1 | x | ✓ |
| Presets | x | ✓ |
| Remote UCIs 2 | x | ✓ |
| Remote Q-SYS Designer 3 | x | ✓ |

###### 1. Any Q-SYS Core processor registered with Reflect will regularly back up its running design. A Q-SYS Reflect Plus subscription is required to export a backup or restore from a backup. To learn more, see Design Backup and Restore (Beta).

###### 2. Access and control a UCI remotely from Q-SYS Reflect. See User Control Interfaces.

###### 3. From Q-SYS Designer Software, remotely load from and save to Reflect-connected Cores. See the Loading and Saving Designs topic for more information. The ability to remotely update Core firmware via Q-SYS Reflect is not yet available, so the Core firmware version and Q-SYS Designer Software version must match.
