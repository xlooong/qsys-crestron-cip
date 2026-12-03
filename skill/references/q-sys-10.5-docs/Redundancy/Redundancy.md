# Q-SYS Redundancy

> 来源：https://help.qsys.com/Content/Redundancy/Redundancy.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

Well-designed products and proper installation is required to ensure basic reliability, but faults eventually occur. Assuming faults are rare, it is sufficient for the system to back up a single major fault if this condition is flagged for immediate service. In addition, fault-tolerant systems must be monitored and tested periodically to ensure that all parts, including the backup devices, are working. Q-SYS covers these needs automatically.

Fault tolerance in Q-SYS is achieved by redundancy. The Q-SYS Core, I/O peripherals, network, and amplifiers can be redundant, and will automatically failover if any of the components fail. In less critical applications, only the elements of most concern need be duplicated.

#### Configurations

Q-SYS is capable of several redundant configurations to ensure a high level of overall system reliability.

- 2N Core redundancy - Two Cores, primary and redundant, communicating with each other and peripherals to verify system health, and to synchronize control settings.
- 2N I/O redundancy - For each peripheral, you can have a backup peripheral.
- N1 Amplifier redundancy - One DataPort amplifier can back up from one to eight amplifiers with the Q-SYS DataPort Amplifier Backup Panel.
- 2N Network redundancy - Two separate networks - In this configuration, you can have each Q-SYS Core processor connected to both networks.

#### Network Redundancy

The Core has two network ports, LAN A (primary), and LAN B (backup). During operation, the Core routes audio and control signals to both ports, so if LAN A, or a part of LAN A fails, the Core switches to LAN B with no failover time.

To learn more, see Network Redundancy.

#### Q-SYS Hardware Redundancy

The Q-SYS Core processor and supported devices can have backups connected to the network. These are identified in Q-SYS Designer Software as being redundant. The backup Core communicates with the primary to ensure it is up to date with any changes made on the primary, and to monitor the primary Core's health.

To learn more about Q-SYS hardware redundancy, see:

- Q-SYS Core Redundancy
- I/O Hardware Redundancy
- DataPort Amplifier Redundancy
