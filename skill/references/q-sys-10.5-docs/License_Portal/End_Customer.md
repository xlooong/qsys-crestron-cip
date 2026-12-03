# End Customer Access

> 来源：https://help.qsys.com/Content/License_Portal/End_Customer.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

The End Customer experience in the Licensing Portal provides a centralized location for managing Q-SYS software license entitlements, activating licenses, reviewing activation activity, and managing internal access for the End Customer organization.

**Note:** When onboarding synchronization is in progress, recently added or updated records can take a few minutes to appear in the portal.

#### Dashboard

The Dashboard provides an overview of license usage and organizational activity for the End Customer account.

#### Summary Metrics

The top section displays high-level licensing and organizational metrics:

- Available Licenses - Total licenses transferred to the end customer organization.
- Activated Licenses - Total licenses that have been activated.
- Unactivated Licenses - Automatically calculated as:
- Total Members - Count of active users within the end customer organization.

  **Note:** This metric is not visible to Viewer role.

All metrics are dynamically calculated based on the end customer’s entitlement and activation data.

#### Quick Actions

Depending on your permissions, Quick Actions provide access to:

Invite My Team

**Note:** Invite My Team is available only to users with Admin access.

#### Recent Activations

The Recent Activations section displays recent activation activity for the organization, including:

- Product Name
- Quantity
- Activation Date
- Activated By

Select View All to open the Activations module.

#### Recent Audit & Event Activity

The Recent Audit & Event Log section displays recent activity performed by users or the system.

Select View All to open the full Audit & Event Log.

#### Search

Use the Search module to find licensing information across the End Customer account without navigating individually through Licensing Overview or Activations.

Search contains two tabs: Orders and Activations. Orders is selected by default.

#### Orders

You can search using one or more of the following fields:

- Entitlement ID
- Product Name
- Sales Order Number
- Purchase Order Number
- Order Date From
- Order Date To

Expand additional to choose an Assets Scope:

- All Assets
- Only Assets with Available Activations

**Note:** Search supports partial matching for supported text and identifier fields. Select Search to perform the search or Clear All to reset the criteria.

Results are displayed by:

- Order Date
- EID
- Expiration
- QSC Sales Order
- PO Number
- Total Available Licenses
- View Details

Select View Details to open the corresponding entitlement.

#### Activations

Select the Activations tab to search activation history using:

- Entitlement ID
- Product Name
- Sales Order Number
- Purchase Order Number
- Activations
- Activation Date From
- Activation Date To

Activation results include:

- Activation Date
- Product Name
- EID
- Sales Order
- Purchase Order
- Activated By
- Download License File

**Note:** The Download License File action follows the permissions of the logged-in Distributor user.

### Management

#### Licensing Overview

The Licensing Overview provides an entitlement-based view of the license inventory available to the End Customer organization.

Each row represents one entitlement, identified by its EID. Project-level EIDs are also visible where applicable. The primary table displays:

- Order Date
- EID
- Expiration
- QSC Sales Order
- PO Number
- Total Available Licenses
- View Details

#### Editing Order Information

End Customer Admins can edit QSC Sales Order and PO Number directly where supported. Viewer users can view these values but cannot modify them.

#### Show Unavailable

By default, unavailable entitlements and products are hidden. Enable Show Unavailable to include records whose available license quantity is 0. View Details remains available for an entitlement even when its Total Available Licenses is 0.

#### Entitlement Details

Select View Details for an entitlement to review its order information and the products included in it.

Entitlement information includes:

- Order Date
- EID
- Expiration
- QSC Sales Order
- PO Number
- Total Available Licenses
- Project Name, when applicable

The product list supports search across Product and Description and can be filtered by Product and Deployment Type.

You can select one or multiple eligible products.

End Customer users see the Activate action for eligible selected products. Transfer is not available from the End Customer experience.

#### Activate Licenses

End Customer Admins can activate eligible licenses directly from Entitlement Details. Viewer users cannot initiate activation.

1. Open an entitlement from Licensing Overview.

2. Select one or more eligible products.

3. Select Activate.

4. Select the intended End Customer.

5. Choose Offline Activation or Online Activation.

#### Offline Activation

Offline Activation is selected by default.

Provide the required:

- Recipient Email
- Locking ID

The Recipient Email field accepts any valid email address.

The activation cannot be submitted until a valid Recipient Email and Locking ID have been entered.

On successful activation, the activation modal closes, a success message is displayed, the activation count is updated, and entitlement availability is refreshed when updated activation data is received.

If activation fails, the Recipient Email and Locking ID values remain available so that the issue can be corrected without restarting the workflow.

#### Online Activation

Select Online Activation to view guidance for completing an online activation using the supported Q-SYS activation workflow. Activation is not submitted from this modal when Online Activation is selected.

**Note:** Activation count reflects both online and offline activations once updated activation information is reported by the licensing system.

### Monitoring

#### Audit & Event Log

The Audit & Event Log provides centralized visibility into license-management and member-related activity within the End Customer organization.

#### Filters & Search

#### Start/End Date Field

Use the dropdown calendar to choose a specific date range to display.

#### Search Filter

Choose based on access type or specific user.

#### Search

Use text-based search to locate matching audit activity.

#### Export CSV

Authorized users can export applicable Audit & Event Log information to CSV.

**Note:** This option is only accessible to users with Admin role access.

#### Activations

The Activations module provides a centralized view of license activation activity associated with the End Customer organization.

Use the available controls to:

- Search by Product Name.
- Filter by activation date.
- Apply applicable additional filters.
- Configure table columns.
- Export activation metadata to CSV.

The Activations table includes activation information such as:

- Activation Date
- Activated By
- Product Name
- Entitlement ID
- Serial Number
- Project Name, where applicable

**Note:** The Activated By column is displayed for End Customer users so the organization can identify who performed the activation.

#### Download a License File

For roles with download permission, select Download License File on an activation record to download its associated license file.

Downloaded license files use the following naming format:

MM-DD-YYYY\_Product-Name\_EID

#### Download Multiple License Files

Select multiple activation records and select Download Selected. The selected license files are downloaded in a ZIP archive named using the download date:

activation\_license\_files\_YYYYMMDD.zip

Download Selected remains unavailable until at least one eligible activation record is selected.

Downloading license files is separate from Export as CSV: Download Selected downloads license files, while Export as CSV exports activation metadata.

The same license file can be downloaded more than once.

#### Permissions

| Role | Activations Access |
|---|---|
| Admin | Can view, filter, export, and download license files available to the Integrator organization. |
| Viewer | Can view applicable activation information; license-file download is unavailable. |

### Users

#### Members

The Members module enables the End Customer organization to manage internal user access to the Licensing Portal.

The Members module contains Active and Invited user views.

#### Invite Member

Integrator Admins can invite members to the organization.

1. Select Invite Member.

2. Enter the member email address and optional phone number.

3. Select the appropriate role.

4. Send the invitation.

Available roles include:

| Role | Integrator Access |
|---|---|
| Admin | Full access to applicable Integrator features and organization management. |
| Viewer | View-only access to applicable projects, licenses, and transactions. |

#### Active

The Active view displays users who have completed the invitation and onboarding process.

Use the Role filter to narrow members by Admin or Viewer.

Search can be used to locate members using applicable information such as:

- First Name
- Last Name
- Email
- Phone

#### Invited

The Invited view displays invitations that have not yet been activated.

Use the Role filter to narrow invitations by Admin or Viewer.

Search can be used to locate an invitation by email.

The invitation table displays:

- Added On - Date the invitation was sent.
- Email - Invitation email address.
- Role - Invited role.
