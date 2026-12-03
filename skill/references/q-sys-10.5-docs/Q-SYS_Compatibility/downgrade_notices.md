# Downgrade Notices

> 来源：https://help.qsys.com/Content/Q-SYS_Compatibility/downgrade_notices.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

To ensure a smooth firmware downgrade, follow the specified downgrade path until the desired firmware version is reached. Skipping steps may cause errors or loss of functionality. See the Downgrading Paths section below.

**Note:** Designs that include hardware, features, or properties introduced in a newer Q-SYS Designer Software (QDS) release might not open in older versions of QDS.

#### Downgrade Notice for Core X50r Units (Updated SATA SSD)

Core X50r units equipped with the updated internal SATA SSD storage require v10.5.1 or later and cannot be downgraded below v10.5.1.

- Attempting to downgrade these units to v10.5.0 or v10.4.1 will trigger an unsupported-hardware error message.

- Attempting to downgrade to versions prior to v10.4.1 will fail with a 406 – Package Validation Failed or 406 - Not Accepted error. This is expected behavior.

For details, see the Knowledge Base article: Error / Status | 406 - Package Validation Failed.

#### Downgrade Notice for Core 8 Flex and Core Nano Units

Core 8 Flex and Core Nano units with the i226-LM LAN controller cannot be downgraded below v9.12.

#### Downgrade Notice for Core 24f Units (Updated Audio Board)

Core 24f units with the updated audio board cannot be downgraded below v10.4.1.

**Note:** If a downgrade is attempted, the process will fail and the design will be wiped. To recover, re-upload firmware v10.4.1 or later from Q-SYS Designer.

#### Downgrade Notice for NC Series Cameras (Firmware 10.1+)

When downgrading from firmware version 10.1+ to a pre-10.0 version, you must first downgrade to firmware version 10.0.3 as a bridge. Do not use versions 10.0.0, 10.0.1, or 10.0.2 as the bridge since this can cause the NC Series camera to become stuck in a firmware upgrade loop.

**Note:** If you run into this problem, upgrade back to 10.1+ to recover, and then use 10.0.3 as the downgrade bridge.

Required Downgrade Path for NC Series Cameras:

10.1+ → 10.0.3 → pre-10.0

## Downgrading Paths

#### Step 1: Downgrading from Version 10.5.x to Another 10.x Version or 9.13.1

Version 10.5 can downgrade directly to another 10.x version or to 9.13.1. After the initial firmware package is transferred and the Core reboots, manually re-push the design to finish the downgrade process.

#### Downgrading from Version 10.x to 9.13.2.

Use this path when downgrading from 10.x to 9.13.2.

10.x → 9.13.1 → 9.13.2

**Note:** If the failure occurs, restore the Core to 10.x. A manual device reboot may be required if the Core is unreachable.

#### Step 2: Downgrading from Version 9.13.x to 9.10.x

To downgrade from 9.13.x to 9.10.x, it is essential to check the "Allow old authentication method for Q-SYS Designer" box in Core Manager. This ensures compatibility with version 9.10.x.

#### Step 3: Downgrading from Version 9.10.x to 9.4.x

Proceed with the downgrade to version 9.4.x without additional requirements. Access Control will be disabled and User Accounts will be lost.

**Note:**  Core 8 Flex or Core Nano units with serial numbers starting with 21TW2419400001 or 21MX2420300117 (or blue network ports) use an upgraded LAN controller. To avoid network communication problems or instability with Q-LAN, Dante, or AES67, do not downgrade these upgraded units to a version earlier than v9.10.x. If you have already downgraded, we recommend upgrading the firmware back to version 9.10 or later.

#### Step 4: Downgrading from Version 9.4.x to 9.0.x

When downgrading to version 9.0.x, it is essential to check the "Allow Legacy Unsigned Firmware (9.0.1 or lower)" box in Core Manager to ensure the system functions correctly.

#### Step 5: Downgrading to Versions Prior to 9.0.x

Follow the standard downgrade procedures for versions earlier than 9.0.x.
