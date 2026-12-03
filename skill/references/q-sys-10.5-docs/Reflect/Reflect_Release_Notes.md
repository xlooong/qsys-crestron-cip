# Reflect Release Notes

> 来源：https://help.qsys.com/Content/Reflect/Reflect_Release_Notes.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

This topic covers release information for Reflect.

#### October 2026

### Management

#### Space Management

#### Revamped Space Management

Space Manager has been redesigned to make it easier to organize physical spaces, understand hierarchy relationships, and manage the systems associated with those spaces from a centralized experience.

- **Space Hierarchy Management:** Create, find, rename, move, and remove spaces while maintaining relationships across Regions, Sites, Buildings, Outdoor Spaces, Levels, Rooms, and Zones.
- **System-to-Space Management:** View and manage system associations from Space Manager, making it easier to keep deployed systems aligned with the physical environment.
- **Business Hours:** Configure Business Hours for supported spaces and use inherited schedules with space-specific overrides where needed.
- **Location Management:** Configure location information for Buildings and Outdoor Spaces to support location-aware space management.

### Reports

#### Space Usage

#### Space Usage Dashboard

The Space Usage Dashboard has been enhanced with Space Collection filtering and updated Bookings vs Usage and People Count visualizations, making it easier to analyze room usage across selected spaces and collections.

#### Space Usage Enablement

Space Usage can now be enabled directly from Reflect for supported RMS and RoomSuite Collab Bar systems, removing the need to raise a separate support ticket.

**Note:** Q-SYS Cores are currently not supported for Space Usage.

#### Occupancy Ranking

Space Usage occupancy ranking provide insights into how meeting spaces are booked and occupied. Use the Space Utilization Summary and Gap Analysis Report to compare room utilization, identify planned and unplanned usage, and understand peak usage periods.

- **Summary Cards:** Quickly identify the Lowest Booked Room, Lowest Planned Usage, and Highest Unplanned Usage.
- **Space Utilization Summary:** Compare booked and occupied hours, planned utilization, business hours, and peak usage across rooms.
- **Gap Analysis:** Compare selected rooms to identify booked and occupied, booked but unused, unbooked occupancy, and unused periods.
- **Filtering & Export:** Analyze reports by organization, date range, space hierarchy, and Space Collections, with CSV export for further analysis.
- **Dashboard Enhancements:** Use Space Collection filtering and improved Bookings vs Usage and People Count visualizations for clearer utilization insights.

### Updated Features

#### RoomsSuite Collaboration Bar

#### RoomSuite Collaboration Bar Management

Collaboration Bar management has been updated to help protect configuration changes. Reflect now warns users before leaving a page with unsaved changes, and the Unregister System action is protected by the edit workflow.

#### Presets for RoomSuite Collaboration Bars

Reflect now supports Presets for RoomSuite Collaboration Bars, allowing administrators to configure supported device settings once and apply them consistently across compatible Collaboration Bar systems. Presets support Network, Date & Time, Camera, Audio, Controller, and Display settings.

#### Preset Enhancements

The Presets experience has been enhanced to support Collaboration Bars, including system-type-aware Preset creation, linked-system visibility, search, and management of Preset-controlled settings.

#### System Links Enhancements

System Links now supports Collaboration Bar Preset assignment, system-type filtering, and synchronization status visibility, making it easier to apply compatible Presets and confirm that settings are synchronized with linked systems.

#### BYOD Mode

RoomSuite Collaboration Bars now support BYOD Mode, allowing users to connect a personal device over USB-C and use the room display, camera, microphone, and speakers for supported meeting workflows.

- **Flexible BYOD Meetings:** Use room peripherals with a personal device so users can run meetings with their preferred meeting application.
- **Meeting Controls:** Use supported camera and audio controls during BYOD sessions.

#### Q-SYS Devices

#### QSP-11 Scheduling Panels

Reflect now supports QSP-11 Scheduling Panels through the Q-SYS Devices experience, allowing administrators to onboard and view QSP-11 devices directly in Reflect.

- **Centralized Device Visibility:** View QSP-11 devices and their status from the Reflect domain experience alongside the wider Q-SYS deployment.
- **Device Onboarding:** Add QSP-11 devices through the dedicated Q-SYS Devices onboarding workflow.

For more information, see the Edge Devices topic.

#### August 2026

### New Feature Support

#### Regional Data Hosting

Reflect Regional Data Hosting introduces separate instances of the Reflect platform, enabling customers to store their Q-SYS device application data within a selected geographic region.

### Frequently Asked Questions

For more information, see FAQ | What is Regional Data Hosting for Q-SYS Reflect?

#### May 2026

### Updated Features

#### Business Hours Configuration

Introduced business hours configuration capability in both the Hierarchy Manager and Map View, enabling more accurate operational analysis aligned with defined working schedules.

#### State Retention in System Explorer & Space Manager

- Improved user experience by persisting filter selections for systems, spaces, and space collections when navigating between views.
- Space collection selections are now retained across sessions in Space Manager, minimizing repetitive configuration and enhancing workflow continuity.

#### RoomSuite Modular System Improvements

- Limit Concurrent RMS Firmware Updates via Queuing
- Extend Public API with RMS firmware info
- Extend Admin API with firmware update queue management endpoints

#### March 2026

Q-SYS Reflect was updated on April 6, 2026 adding the new features below.

### New Feature Support

#### Microsoft 365 Integration

The Microsoft 365 integration allows Reflect to automatically capture room capacity and booking data from your Microsoft 365 tenant and use it for space utilization analytics in Space Manager and Reports.

To learn more, visit Microsoft 365 Integration.

#### Automatic Calendar Integration

Sync Spaces from Microsoft 365 Calendar directly to Space Manager without having to manually create spaces in Space Manager.

To learn more, visit Microsoft 365 Integration.

#### Usage Analytics Dashboard

The Usage Analytics Dashboard provides a consolidated view of how meeting spaces are booked and occupied across the organization.

To learn more, visit Space Usage.

### Updated Features

#### Improved Space Collection

Access Space Collections from System Explorer and System Reliability to filter systems based on utility based collection of spaces.

#### December 2025

Q-SYS Reflect was updated on December 18, 2025 adding the new features below.

### New Feature Support

#### Space Collections

Create custom groups of spaces to monitor system health, simplify navigation, and organize environments based on your operational needs.

- Add Buildings, Outdoor Spaces, Levels, Rooms, and Zones into a single collection
- View system rollups, faults, and status summaries at a glance
- Rename, update, and manage collections directly from Space Manager
- Includes full audit logging for transparency

To learn more, visit Space Collections.

#### Drag-and-Drop Space Reorganization

Rearrange your hierarchy instantly using simple drag-and-drop.

- Move spaces to valid parents without opening dialogs
- Auto-scroll, collapsed-parent support, and visual invalid-move rules
- All child spaces, system links, and collections stay intact
- Fully permission-controlled and audit-tracked

To learn more, visit Space Manager

### Updated Features

#### System Reliability Enhancements

#### Improved Timeline & Reporting

System Reliability now provides more accurate historical insights, especially when systems are unregistered or reset.

#### Clear Visualization for Unregistered Systems (New!)

Periods when a system is unregistered or deleted now appear as a distinct timeline segment with an info tooltip—no more misleading flat lines.

#### Smarter Reliability Reports

- Systems show an info icon when they were unregistered during the selected range
- Tooltips display the exact duration or percentage
- Systems unregistered for the entire period are automatically excluded
- No new state added — historical data remains clean and uninterrupted

These improvements provide deeper accuracy, reduce confusion, and create a continuous, trustworthy view of system health.

#### November 2025

Q-SYS Reflect was updated on November 3, 2025 adding the new features below.

### New Feature Support

#### System Explorer

Detailed, system-centric view that allows you to navigate organizations, domains, and systems. To learn more, visit System Explorer.

### Updated Features

#### Space Manager

This release introduces Drag and Drop re-parenting in Space Manager, allowing admins and managers to quickly reorganize space hierarchies directly from the left-hand tree view—without needing to open a dialog or form.

The new drag-and-drop capability simplifies maintaining accurate organizational hierarchies and improves navigation efficiency, especially in large space trees.

#### September 2025

Q-SYS Reflect was updated on September 16, 2025 adding the new features below.

### New Feature Support

#### Organization Member Roles

Enhanced list of roles for organization members has been added for better governance and security. To learn more, visit Reflect Users and Roles.

#### System Reliability

System Reliability status and Reliability Reports have been added for improved visibility into system performance and reliability metrics. To learn more, visit System Reliability.

#### July 2025

Q-SYS Reflect is moving to a versioned system for maintenance and new feature releases. The update was launched on August 27, 2025 adding the new features below.

### New Feature Support

#### Space Manager

Space Manager is a feature within the Q-SYS Reflect platform that allows users to organize and monitor AV systems based on their physical locations, such as buildings, floors, and rooms. It provides a flexible hierarchy structure for visualizing and managing system deployments geographically. To learn more, visit Space Manager.
