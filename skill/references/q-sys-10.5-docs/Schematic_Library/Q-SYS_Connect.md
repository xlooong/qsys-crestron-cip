# Q-SYS Connect: Status

> 来源：https://help.qsys.com/Content/Schematic_Library/Q-SYS_Connect.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

The Q-SYS Connect Status component provides real-time status, and with Microsoft Teams Room (MTR) connections, room system controls.

**Note:** See the Q-SYS Connect topic before integrating Q-SYS Connect in your design.

**Note:** The Q-SYS Connect version must match the Q-SYS OS firmware version. Refer to the compatibility table in the Q-SYS Connect Release Notes for correct pairing.

#### Secure Communication

Q-SYS communication between Cores and Peripherals can be secured by encryption and mutual authentication using X.509 certificates. Secure mode of communication applies to two types of connections:

• Control connections – Design controls and other control traffic between cores and peripherals.

• Device-to-device web connections – Operations such as design deploy, firmware update, device status, and other web/API based interactions.

#### Mutual Authentication and Trust Management Between Cores and Peripherals

#### Mutual Authentication

In secure mode, two devices can communicate securely only if they can mutually authenticate each other:

• Each device must find the peer’s certificate in its trusted list.

• The peer must prove ownership of the private key associated with the certificate it presents.

This mutual authentication is what ensures that both ends of the connection are who they claim to be.

#### Automatic and Manual Certificate Management

Q-SYS manages device trust using three lists: Trusted, Pending, and Declined certificates.

**Trusted**

In typical configurations, certificates can be added to the trusted list automatically. By default:

• The Core’s trusted list includes all peripheral certificates.

• Each Peripheral automatically trusts the Core’s certificate (or both certificates in a redundant core pair).

This allows cores and peripherals to establish secure communication seamlessly without user intervention.

**Pending**

If automatic trust is not possible—for example, because of a configuration or policy restriction—the peer’s certificate is placed on the Pending list for manual approval. Once a Peripheral’s trusted list includes at least one certificate, it switches to secure mode and restricts communication to only the associated core (or core pair).

**Declined Certificates**

Certificates that are on, or that chain to one on, the Declined list are denied communication entirely. They are not allowed onto the Pending list and cannot be used to establish secure communication.

In a redundant Core pairs:

• The two Cores must first establish mutual trust with each other.

• After that trust is in place, both Core certificates are shared with Peripherals.

• Peripherals then add both certificates to their trusted lists, allowing them to maintain secure communication if a failover occurs from the primary Core to the backup.

#### Prerequisites

1. Update the firmware on all Q-SYS devices to version 10.0 (or higher) to support secure communication.

2. Install the required certificates on the Core and Peripherals. If no new certificates are installed, the currently installed ones will be used. Refer to Network > Certificates for instructions on installing certificates.

3. Set up Access Control of all Cores and all Peripherals. For more details, see Access Management > Usersin Core Manager and Device Password in Peripheral Manager.

**Note:** Since primary and backup (redundant) Cores automatically sync, ensure Access Control is enabled on the backup Core.

#### Configure Trust Options

**Trust On First Usage (TOFU)**

• Peripheral

A Peripheral with TOFU enabled will automatically add a Core's certificate to its trusted list if the list is empty. Once secured, the Peripheral requires manual approval for any new Core certificates via Peripheral Manager.

• Core

The Core adds each Peripheral's certificate to its trusted list automatically. If a Peripheral device is swapped but retains the same name, manual approval for the new certificate is needed through Core Manager.

**Rollover**

Disabled in the Core by default. This option, enabled by default on Peripherals but not on the Core, facilitates automatic replacement of certificates, avoiding need for manual approvals when a certificate is updated.

#### Further Secure Your Q-SYS System

1. Disable Non-Authentication-Supporting Networking Services.

Navigate to Network > Services > Managementt and disable the following services:

• Q-SYS External Control Protocol - ASCII

• Q-SYS Remote Control Protocol - JSONRPC

**Note:** Consider certificate expiration by checking the 'Verify Validity Period' to block expired certificates from authenticating.

#### Enable Secure Communication

1. Click the Enable Secure Communication button on the Core to initiate secure mode.

#### Disable Secure Communication

1. To disable secure communication, click Disable Secure Communication on the Core. The core attempts to withdraw its certificate from the peripherals. By clearing a peripheral’s trusted list, the device reverts to non-secure mode of communication.

2. If some peripherals do not switch to non-secure mode automatically, manually clear their trusted lists. In scenarios where a peripheral trusts devices beyond the current core (or redundant core pair), the current core does not revoke those certificates. You may need to remove trust for that peripheral from other cores as well to maintain consistent security across different Q-SYS setups.

**Note:** If you plan to downgrade the Q-SYS system to firmware that does not support secure communication, ensure that secure mode is disabled on the core and that all peripheral trusted lists are cleared. A core running firmware that does not support secure communication will fail to connect to peripherals still operating in secure mode.

#### Verify Secure Connections

1. Ensure secure connections are established between Cores and Peripherals.

• If automatic trust does not apply, review pending certificates and verify their authenticity by comparing fingerprints. See Network > Certificates for more information.

• To ensure Cores and Peripherals engage in a trusted relationship, visit the Troubleshooting section below.

#### Advanced Secure Communication Behaviors and Best Practices

**Behavior in Special Scenarios**

• Once secure mode is activated, you cannot remove the device password without first disabling secure mode.

• Automatic rollover may fail if a device installs a new certificate while its peer is offline. When rollover fails, manual approval of the certificate is required.

• For inter-design communications, manual certificate exchanges are necessary to gain trust.

• In a setup with two Cores where Secure Communication is enabled on only one, if a Peripheral is added to both designs, the core with Secure Communication will establish a connection, while the other core will show Authentication failure.

• Security configuration options are synced between active and backup Cores: you can change the security configuration only on the active core. Trusted lists of certificates are also synced between active and backup cores; only the certificates of the currently running design are exchanged between the cores. At all times, the active Core ensures that trusted Peripherals also trust the backup Core.

**Security Best Practices**

• Disabling both TOFU and Rollover is advised if there is any perceived security threat during deployment.

#### Secure Communication Page

The Secure Communication page in the side navigation lets you configure these behaviors and manage certificate trust:

• The Security Options section controls how trust is established and maintained.

• The Trusted Certificates, Pending Certificates, and Declined Certificates tabs show the current trust state for connected devices and let you upload, approve, or decline certificates.

The following sections describe each security option and certificate list in more detail.

Enable Secure Communication Button

Allows administrators to enforce HTTPS and related secure protocols for management traffic.

Security Options

Defines how trust and certificate validation are handled.

• Trust On First Use

Automatically establishes trust with a remote device the first time it connects.

• Rollover

Enables automatic replacement of an existing trusted certificate with the new one.

• Verify Validity Period

Stop trusting devices with expired certificates.

• Control Server Authentication

Requires the client to provide a certificate and verify it against the trusted list.

Certificate Management

Below the security options, there are three tabs for managing certificates:

• Trusted Certificates

Displays certificates that have been accepted and are currently trusted.

• Pending Certificates

Shows certificates awaiting approval.

• Declined Certificates

Lists certificates that were explicitly rejected to communicate with this device.

Upload Certificate Button

Allows you to manually add a certificate to the trusted list. This is useful for preloading certificates before deployment.

Decline Button

Allows you to reject a pending certificate request.

#### Troubleshooting Authentication Failures

When devices do not trust each other, a control connection cannot be established. In this case, the device status shows Fault – Authentication Failure. You can examine the Core’s log for error messages that describe the cause of the authentication failure for each device.

Common causes and resolutions:

**Device password not set**

Secure mode is not available for devices without a user password.

• Ensure Access Control is enabled on both Cores in a redundant pair.

• Verify that all peripherals have a user password set.

**Certificate pending manual approval**

The offered certificate may be on the Pending list in the core or peripheral.

• In Core Manager and Peripheral Manager, review the list of pending certificates.

• Approve the certificate only after confirming that its fingerprint is correct.

**Certificate declined**

The offered certificate may be on the Declined list.

• In Core Manager and Peripheral Manager, review declined certificates.

• Remove any declined certificate that was added by mistake so it can move to Pending or Trusted.

**Certificate expired**

The offered certificate may have expired.

• Regenerate and install a new certificate on the device whose certificate has expired.

**Redundant cores not trusted by each other**

In a redundant system, the two Cores must first trust each other before Peripherals can fully establish trust.

• Verify that primary and backup Core certificates are on each other’s trusted lists.

• Once mutual trust is established between the Cores, trust establishment with peripherals is unblocked.

#### Properties

#### Name

The Name may contain ASCII letters 'a' through 'z' (case-insensitive), the digits '0' through '9', and the hyphen. Names cannot begin or end with a hyphen. No other symbols, punctuation characters, or blank spaces are permitted.

#### Location

User-defined name that groups the component with other components in the same physical location, or in the same organizational scheme.

#### Is Network Redundant

Select whether the device is connected to redundant networks.

#### Is Required

When enabled, and the device is not found on the network, the device is reported as 'Missing', which is an error condition. This is the default behavior. When disabled, and the device is not found on the network, the device is reported as 'Not Present', which is not an error condition.

#### Verbose

Enables additional diagnostic information in its Status component.

#### Room Type

Identifies the unified communications platform and room profile running on the Windows compute device that hosts Q-SYS Connect.

#### Enable UCI Control

Turns on or off the “Second Page Experience” / UCI integration for the selected Room Type.

#### UCI Assignment

Defines how a UCI is associated with the UC app, when Enable UCI Control is set to Yes.

#### UCI

Specifies which UCI from the design is presented on the UC platform’s controller interface when UCI integration is enabled.

#### Graphic Properties

#### Label

User-defined text that appears next to the component on the Schematic. Changing the label does not affect the component name or system behavior.

#### Position

Specifies the X and Y coordinates of the component on the Schematic. The values update automatically when you move the component, and can be edited to place the component at an exact location.

#### Fill

Sets the background color of the component block on the Schematic. This is for visual organization only and does not affect system operation.

#### Script Access

#### Code Name

Displays the currently assigned name for control access. You can use the auto-assigned name or customize it. Q-SYS will automatically check all Code Names in the design to ensure name is unique.

#### Script Access

Defines whether the component will be accessible by script and/or externally, or not at all. Choices include All, External, None (default), and Script.

- **None** (default) - Not accessible by any script, plugin, or by Q-SYS Remote Control Protocol (QRC).
- **Script** - Can be accessed by scripts, such as Text Controller, Block Controllers, and plugins only.
- **External** - Can only be accessed by 3rd party controls systems using component commands from the Q-SYS Remote Control Protocol (QRC).
- **All** - No restrictions, can be accessed by 3rd party control systems via Q-SYS Remote Control Protocol (QRC), or script objects or plugin objects.

**Tip:** Use Script Programmer Mode to quickly view the Script Access setting directly on the component in the design schematic without the need to disconnect from the Q-SYS Core processor.

#### Controls

### Status

Component status is conveyed with the Status LED and Status box, which uses both color and text to indicate the current condition:

- **OK (0)**: The device is functioning normally.
- **Compromised (1)**: The device is functioning, but a non-fatal problem exists. Refer to the Status box for details.
- **Fault (2)**: The device is malfunctioning or is not properly configured. Refer to the Status box for details.
- **Not Present (3)**: If applicable to the device, this status appears when the device is not connected to the network and its Is Required component property is set to 'No'. This status also appears if the device component's Dynamically Paired property is set to 'Yes', pairing has not been assigned in Core Manager, and the device component's Is Required property is set to 'Yes'. See Dynamic Pairing.
- **Unknown (3)**: This status appears during a Core reboot (for example, during a firmware update), or when a design is being uploaded to the Core and before it has started running.
- **Missing (4)**: The device cannot be discovered.
- **Initializing (5)**: The device is in the process of a firmware, patch, or configuration update, or the design is starting.

### Room System Info

#### Discovery Name

Read-only field that displays the discovery name advertised by the Q-SYS Connect Taskbar App on the Windows compute device, for Room Manager use. This value matches the component’s Name property in the design.

#### Room Type

Read-only field that displays the detected room system type for this device, for example, Zoom Room. Intended for Room Manager use. This value matches the Room Type property configured for the device.

#### Monitors Active (LED)

LED indicator that is lit when the Windows compute device is awake and its monitors are active. The LED is unlit when the compute is asleep or its monitors are inactive. Use this to confirm that the room system UI should be visible on the virtual display.

#### Identify Device Behavior

In Q‑SYS Designer / Q‑SYS Core Manager, the Identify Device toggle for a Q‑SYS Connect room compute remains visible even when no virtual display session is active on a supported Q-SYS TSC‑101‑G3 touch screen. In this state, turning the toggle on has no visible effect; on‑screen identification only occurs when a virtual display is running on the supported TSC.

#### Wake-up

LED indicator that indicates the state of the wake-up input pin on the Status component. When the pin is asserted, the LED lights show that an external control signal is requesting the compute to wake up.

### Room System Controls (MTR only)

#### IP Address / Host

Specify the IP address of the PC that is running the Microsoft Teams Rooms software.

#### UCI

- Properties - configuration settings, graphic properties, script access , and room system information.
- Status - real-time operational state of the component.
- Control Pins - input and output pins for scripting, automation, and UCI logic.

#### Page

Select the UCI page to display on the Teams Room console.

#### UCI Visible

LED indicates whether the Room Controls screen is active on the Microsoft Teams Room console.

#### Control Pins

| Pin Name | Value | String | Position | Pins Available |
|---|---|---|---|---|
| Wake-up | 0 1 | false true | 0 1 | Input |
| Current Discovery Name | N/A | Current discovery name shown by the Q-SYS Connect TaskBar app. | ✓0 | Input / Output |
| Current Page | ✓0 | Name of the currently selected page of the assigned UCI. | ✓0 | Output |
| Current Room Type | N/A | Current room type reported by the compute. | ✓0 | Output |
| Current UCI | ✓0 | Name of the UCI currently assigned to the room system control app. | ✓0 | Output |
| Display Active | 0 1 | false true | 0 1 | Output |
| Display Off | 0 1 | false true | 0 1 | Output |
| Display On | 0 1 | false true | 0 1 | Output |
| Hide UCI | 0 1 | false true | 0 1 | Input / Output |
| IP Address | Read-only | IP address or host of the Zoom Room compute discovered by Q-SYS Connect. | ✓0 | Output |
| Q-SYS Connect Status | 0 1 | 0 1 | 0 1 | Output |
| Remote Status | 0 1 | false true | 0 1 | Output |
| Show UCI | 0 1 | false true | 0 1 | Input / Output |
| UCI Visible | 0 1 | false true | 0 1 | Output |
