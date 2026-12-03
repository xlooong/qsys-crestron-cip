# Peripheral Manager

> 来源：https://help.qsys.com/Content/Peripheral_Manager/PeripheralManager_Overview.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

Q-SYS Peripheral Manager contains a set of tools for managing Q-SYS peripherals, including I/O devices, network video endpoints, amplifiers, touch screen controllers, and page stations. Beginning with Q-SYS version 9.0, Peripheral Manager replaces many of the configuration and management functions formerly found in Configurator.

**Note:** Q-SYS PTZ cameras are still managed directly within Configurator. Q-SYS Core processors are managed with Core Manager.

## Accessing Q-SYS Peripheral Manager

Peripheral Manager is accessible from Q-SYS Configurator (within Q-SYS Designer Software) or from a browser.

#### From Q-SYS Configurator

1. Open Q-SYS Designer Software.
2. Go to Tools > Show Configurator.
3. In the left pane, select a peripheral from the list of discovered devices.
4. In the right pane, click the link for Peripheral Manager.

#### From a Browser

If you already know the peripheral's IP address, use a browser to navigate to Peripheral Manager using that address. If you do not know the IP address, you can obtain it from the peripheral's front panel (if present). Press the Next button until you see the IP address. If the peripheral does not have a front panel, open Peripheral Manager from Q-SYS Configurator.

## Q-SYS Peripheral Manager Pages

#### Status

View basic information about the Q-SYS peripheral, including its device name and firmware version.

#### Network Settings

View and configure how the Q-SYS Core connects to the network.

#### Security

Enable and configure security policies.

#### 802.1X

Enable or disable 802.1X for each LAN interface to comply with network security requirements.

#### Certificates

Install device certificates on the Q-SYS peripheral to meet organization security requirements and allow web browsers to trust connections to the peripheral.

#### Utilities

Download the Q-SYS log archive (if requested by Q-SYS Support), change the operation mode (NV-32-H Core Capable and I/O-510i only), and reboot peripheral.

#### Device Password

Set, change, or clear the peripheral admin password.
