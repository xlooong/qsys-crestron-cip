# Q-SYS Connect

> 来源：https://help.qsys.com/Content/Connect/Connect_Overview.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

Q-SYS Connect is a Windows-based software application that enables multiple use cases for the integration of Q-SYS systems with third-party products and notably Windows-based UC room systems.

**Note:** Before adjusting component properties and controls, read the Q-SYS Connect for Zoom Rooms Quick Start Guide or Q-SYS Connect for Microsoft Teams Rooms Quick Start Guide at the Q-SYS Knowledge Base.

#### Release Notes

See Q-SYS Connect Release Notes.

#### Supported Integrations

**Note:** To learn about the Q-SYS Connect integration with RoomSuite Modular System, see RoomSuite Modular System & Q-SYS Connect .

#### About Zoom Rooms Integration

For Windows-based Zoom Room systems, Q-SYS Connect enables the Q-SYS TSC-101-G3 touch screen controller to operate as a native, certified Zoom Room controller.

#### Q-SYS Connect Behavior When the Virtual Display is Not Active

#### Device ID Toggle

The Device ID toggle for Q-SYS Connect only has an effect when a virtual display session is active on the supported Q-SYS TSC‑101‑G3 for Windows‑based Zoom Rooms systems. If no virtual display is active, the toggle remains visible in Q‑SYS Designer, but changing it has no visible effect until the virtual display is active on the TSC.

The full setup workflow—including enabling the TSC, configuring the Windows room compute, and presenting the Zoom Rooms interface is documented in the Q-SYS Connect for Zoom Rooms Quick Start Guide in the Q‑SYS Knowledge Base.

#### About Microsoft Teams Rooms (MTR) Integration

For Windows-based Microsoft Teams Rooms, Q-SYS Connect allows system designers and AV / IT administrators to enable Q-SYS Control integration. This replaces the legacy Q-SYS Control for MTR application and introduces new features such as built-in device discovery for more seamless integration into Q-SYS designs.

**Note:** As of Q-SYS Designer 10.3.0, Q-SYS Control for Microsoft Teams Rooms has been moved to Discontinued status. New system designs should use Q-SYS Connect and its Microsoft Teams Rooms control integration features.

#### Security Considerations and Best Practices

Use Q-SYS Connect with Secure Communication enabled. Q-SYS Connect is designed to support Secure Communication to maintain end-to-end encrypted and trusted communication paths across the Q-SYS system. Q-SYS recommends enabling Secure Communication on supported components so that the introduction of Q-SYS Connect does not require customers to reduce their existing security posture.

When integrating Q-SYS Connect with Windows-based UC meeting platforms such as Zoom Rooms or Microsoft Teams Rooms (MTR), Q-SYS strongly recommends following each vendor's published best-practice guidance for securing meeting environments, system access, and room compute devices.

### Secure the Windows Room Compute Environment

The Windows device hosting the UC platform and the Q-SYS Connect Taskbar application must be secured according to your IT policies. This includes:

- Keeping the OS updated with current security patches.
- Enforcing strong authentication and access policies.
- Limiting local administrator access.
- Ensuring antivirus / endpoint protection is active.

### Follow Zoom Rooms Security Guidance

For Zoom Rooms-based deployments, Zoom provides detailed guidance for protecting meeting environments, managing authentication, reducing disruption risks, and maintaining a secure room experience. Please follow Zoom's recommended practices for securing meetings and device configurations.

Zoom - Securing Your Meetings

### Follow Microsoft Teams Rooms (MTR) Security Guidance

For Microsoft Teams Rooms deployments, Microsoft provides comprehensive security guidance to help ensure that Teams Rooms on Windows and Teams Rooms on Android devices operate within a protected and well-managed environment. Be sure to review Microsoft's recommended practices for securing room compute devices, managing authentication, applying the appropriate security baselines, and controlling device-level access and meeting behavior.

These recommendations cover how Teams Rooms devices are secured by default, how to maintain compliance with organizational policies, and how to harden the environment against unauthorized access or misuse. For the most current information, refer to Microsoft's official security guidance.

Microsoft Teams Rooms on Windows and Teams Android Device Security

#### Network Requirements

The following ports and protocols must be open on the A/V LAN (LAN A) for Q-SYS Connect to operate correctly.

| Protocol | Type | Address / Port | Purpose |
|---|---|---|---|
| QDP (Q-SYS Discovery Protocol) | Multicast UDP | 224.0.23.175, Ports 2467–2470 | Q-SYS device discovery |
| QDP (Q-SYS Discovery Protocol) | Unicast UDP | Port 6504 | Q-SYS device discovery |
| UCI | TCP | Port 2112 | UCI communication |

**Note:** Current Q-SYS Connect support assumes that the Q-SYS Core LAN A interface and the UC compute device are connected to the same network when deployed with Microsoft Teams Rooms systems. This network alignment is required for device discovery and room control features.  
  
Additionally, when using Q-SYS Virtual UC Controller with Zoom Rooms, the Q-SYS TSC controller must be connected to the same network as the Q-SYS Core LAN A interface. Deployments that place these devices on different networks may result in discovery, control, or Virtual UC Controller functionality not operating as expected. For best results, all room-control related devices should be connected to the same A/V network segment.

#### Q-SYS Connect Taskbar Application

The Q-SYS Connect Taskbar application is a Windows-based application that runs on the room compute device and serves as the bridge to the Q-SYS ecosystem. It enables Q-SYS Designer to discover and associate the compute with the appropriate Q-SYS Connect component in the design, while also providing basic configuration tools for system administrators and designers.

### Taskbar Application Settings

#### Network Name

Text identifier used by Q-SYS Designer to associate a Virtual UC Controller subcomponent with the Q-SYS Connect instance running on the room compute.

#### Network Adapter

Network interface used for Q-SYS device discovery and communications with a Q-SYS design.

#### Q-SYS Connect Components

In Q-SYS Designer Software, Q-SYS Connect can be added to your Inventory from the Control > Other category.

- Q-SYS Connect: Status
- Q-SYS Connect: Virtual UC Controller (available when the Connect > Room Type property is set to Zoom Room.)
