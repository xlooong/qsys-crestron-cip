# System Explorer

> 来源：https://help.qsys.com/Content/Reflect/System_Explorer.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

System Explorer provides a detailed, system-centric view that allows you to navigate organizations, domains, and systems seamlessly. It helps you monitor overall system health, review logs, and drill down into individual systems for diagnostics and reliability insights.

## Interface Overview

System Explorer is divided into two panels:

- Left Pane – Navigation (Organizations, Equipment, and Spaces).
- Right Pane – Contextual details based on the selection in the left pane.

### Left Pane – Navigation

#### Organization

Select the active organization.

Create new domains under the selected organization.

Register new systems under the domain

#### Equipment

Navigate between Organization, Domain, and System.

Organization View – Overview of all systems and domains within an organization.

Domain View – Summary of all systems in a selected domain.

System View – Detailed insights for an individual system.

#### Spaces

- Displays organization-defined spaces (as configured in Space Manager).
- Allows navigation to a space details page showing system health summary, error log graph, and log list.
- Includes a hyperlink to open the full space details in Space Manager.

**Note:** This section only groups systems by space—it does not allow editing or creation of spaces.

### Right Pane – Contextual Views

The right pane updates based on your selection in the left pane.

#### Organization View

- **Overview** – Name, icon, and metadata.
- **Counts** – Number of domains and number of systems.
- **Error Log Graph** – 24-hour time-based graph showing counts of faults and warnings across all systems.

  - Tooltip shows alert count and timestamp.
- **Log List** – Expandable, scrollable list of logs (Severity, Message, Timestamp, System Name).
- **System State Summary Bar** – Color-coded graph aggregating all system statuses in the organization with counts and labels.

#### Domain View

- **Overview** – Domain name, icon, and metadata.
- **System Counts** – Total number of systems and count per status.
- **Error Log Graph** – 24-hour time-based graph showing faults and warnings.
- **Log List** – Expandable, paginated list with Severity, Message, Timestamp, and System Name.
- **System State Summary Bar** – Aggregated status view across all systems in the domain.

#### System View

- **System Details** – Logo, name, and static label “System.”
- **Status Section** – Current system status (always displayed), last update timestamp, and location (as defined in the system design file).

  - If the system is linked to a space, the associated building is shown.
  - If unlinked, the field remains blank.
- **System Notes** – Free-form notes visible to all Reflect users in the organization.
- **System Reliability Graph** – Displays system reliability data with a link to the System Reliability module (Reflect Plus required).
- **Error Log Graph & List** – 24-hour graph of faults and warnings with expandable log list (Severity, Message, Timestamp, System Name).
- **Inventory** – Overview of system inventory details (e.g., components, resources, configuration).

#### Space View

- Displays system health summary for all systems in the space.
- Includes an error log graph and expandable log list.
- Provides a link to view full details in Space Manager.

## Notes

- **Logs** – Always limited to the last 24 hours and include only faults and warnings.
- **Unassigned Systems** – Systems not linked to spaces still appear under their domain in the Equipment section.
- **Deleted Domains/Systems** – Instantly removed from System Explorer once deleted in Reflect.
- **Reflect Plus Requirement** – Accessing the System Reliability module via the reliability graph requires a Reflect Plus subscription.
