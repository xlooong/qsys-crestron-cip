# System Reliability

> 来源：https://help.qsys.com/Content/Reflect/System_Reliability.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

The System Reliability module in Q-SYS Reflect helps you monitor and analyze system performance trends over time. It is designed to pinpoint systems with recurring issues, prioritize support and preventive maintenance, and build confidence in overall operational stability.

## Interface Overview

System Reliability provides two key views:

1. **System Reliability View** – Explore performance and issue trends for individual systems.
2. **Reliability Report View** – Compare systems across your organization to identify the most and least reliable.

## System Reliability View

The System Reliability View displays detailed performance data for selected systems. It is divided into multiple sections for filtering and exploration:

### Organization

- Displays the currently selected organization.
- If you have access to multiple organizations, you can toggle between them.

### Filters

Filters allow you to refine which systems and issue types are displayed.

#### Issue Type

- **Only Faults** - When On, only systems with a Fault status are displayed.
- When disabled, the following statuses may be selected:

  - **OK** - Normal operation
  - **Fault** - Critical issues
  - **Warning** - Minor issues or risks
  - **Initializing** - Starting up
  - **Offline** - Not connected or powered on
  - **Idle** - Inactive

#### Systems

- **All** – Shows all systems in the organization.
- **Assigned Systems** – Only systems assigned to a space in Space Manager.
- **Unassigned Systems** – Systems without an associated space.

#### Spaces

- **Only Spaces with Systems** – Shows only spaces that contain at least one system.
- **Search** – Type a space name to quickly locate it.
- **Listed Spaces** – Displays available spaces based on filters or search.

### Center Display Options

- **Date Range** – Select a date range to display reliability data.
- **Time Range** – Choose a specific time window within the selected date range.
- **Sort By** – Sort systems based on:

  - **System Name** (ascending/descending)
  - **Fault Duration** (ascending/descending)
- **Search** – Search for systems by their assigned names

## Reliability Report View

The Reliability Report View provides a high-level overview of reliability across the entire organization. It is especially useful for identifying which systems require attention or investment.

### Key Features

- **Organization-Level Report** – Displays the most and least reliable systems to help prioritize maintenance and improve uptime.
- **Date Range** – Select the period of analysis.
- **Sort By** – Order systems by fault duration or reliability scores.
- **Export CSV** – Download a CSV of the report for external analysis or record keeping.

### Systems

Lists all systems in the organization, ranked based on reliability metrics.

- Time / Percentage spent in
- Toggle between time spent or percentage spent in each system state.
- Available statuses include:

  - Fault
  - Warning
  - Offline
  - Idle
  - OK
  - Initializing

### Bucketing Strategy for Historical Data

To make historical reliability easier to interpret, the module uses a bucketing strategy to summarize system states over time.

- **Time Buckets** – When viewing data (e.g., past 24 hours, 7 days), system states are grouped into time intervals.
- **Impact-Based Display** – Each bucket highlights the most impactful state during that period, based on severity and duration.
- **Severity Ranking** – A fallback severity hierarchy ensures that the most critical state is shown when multiple statuses occur.
- **Drill-Down** – Users can click into a bucket for a more detailed view of events during that time.

This approach allows you to quickly assess long-term reliability trends while still being able to drill into specifics when needed.
