# Integrator Access

> 来源：https://help.qsys.com/Content/License_Portal/Integrator.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

The License Portal enables Integrators to centrally manage software entitlements, allocate licenses to projects, collaborate with internal teams, and transfer ownership to end customers in a structured and auditable manner.

**Note:** When onboarding synchronization is in progress, recently added or updated records can take a few minutes to appear in the portal.

#### Dashboard

The Dashboard provides an overview of your Integrator account and shortcuts to commonly used licensing and project-management activities.

The top banner displays high-level metrics:

- Active Projects – Total number of non-archived projects.
- Available Licenses – Total licenses available for assignment.
- Total Customers – Total number of active customers associated with the integrator.

These metrics are view-only and update automatically based on current system data.

#### Quick Actions

The second section provides direct access to frequently used actions.

- Create Project: Opens the Create Project form to set up a new project.
- Manage Projects: Redirects to the Projects module to view and manage all projects.
- Create Customer: Opens the Create Customer form to add a new customer.
- Invite My Team: Opens the Invite Member form to add internal members to the portal.

#### Recent Activations

Displays of the latest twenty activation events by:

- Product Name
- Quantity
- Activation Date
- Activated By

“View All” redirects to the Activations module.

#### Recent Transactions

Displays the latest twenty license-related transactions by:

- Date & Time
- Product Name
- Project Number
- Project Name
- License Quantity
- Entitlement ID
- PO Number

“View All” redirects to the Transactions module.

#### Recent Audits & Events

Displays the twenty most recent system and user activity.

- Date & Time
- Message
- Type
- User

#### Search

Use the Search module to find licensing information across the Distributor account without navigating individually through Licensing Overview or Activations.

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

#### Projects

#### Create Project

Authorized users can create a project. The Create Project form includes:

- Project Name
- Project Number
- Customer
- Project Manager

#### Archived Projects

Select Archive to view projects that have been archived and removed from the active project workspace.

#### Search and Project Segmentation

Use Search to locate projects by Project Name or Project Number.

Projects can be organized using:

- All - Displays all projects available to organization.
- Your - Displays projects where the logged-in user is assigned as Project Manager.
- Shared - Displays projects the user can access but does not manage directly. Shared projects are visually identified.

#### Project List

Each project row can display:

- Project Name
- Project Number
- License Count
- Shared Indicator, when applicable
- Status Badge - To Do, In Progress, or Done

To Do is the default state. In Progress and Done are used as project activity progresses.

#### Project Details

Select a project to open Project Details and review Details, Members, and Licenses. The project EID can also be viewed and copied from the project information area.

#### Edit Project

Authorized users can edit applicable project information, including Project Name, Project Number, and PO Number where supported.

**Note:** Editing and project transfer availability depends on the current project status.

#### Transfer Project

An Integrator Admin can transfer all eligible licenses under a project to the assigned End Customer in a single action. Licenses assigned to a project use a common project-level EID so the applicable licenses can be transferred together.

1. Open the required project.
2. Open the project actions menu.
3. Select Transfer Project.
4. Review the products and license quantities being transferred.
5. Confirm the End Customer and add Notes if required.
6. Select Transfer to complete the project handoff.

**Note:** Once a project is transferred, the transferred entitlements are moved to the End Customer and the project can no longer be edited or modified in the same manner.

#### Archive Project

Integrator Admins and permitted Project Managers can archive completed or inactive projects once the project meets the applicable archive requirements.

#### Details

Project Details includes Total Licenses, Project Number, and Created Date.

#### Members

The Members section displays users associated with the project. Project members can include the Customer, Project Manager, Technician, Support, and other permitted members. Select View All to review the complete project member list.

#### Licenses

The Licenses section displays all licenses assigned to the project. Licenses are displayed in expandable groups and can show Product Key IDs and available quantities.

#### Assign Licenses

Select Assign to assign eligible licenses to the project.

#### Move Licenses

Use Move to move assigned licenses from one project to another eligible project. The Move workflow displays the License EID, assigned license count, number of licenses to move, and destination project.

#### Unassign Licenses

Select Unassign to remove the current project assignment from eligible licenses.

#### Activate Licenses from a Project

Existing project-based activation remains available for authorized Integrator users. Activation from Licensing Overview provides an additional entry point and does not replace the project-based activation workflow.

#### License Overview

The Licensing Overview provides an entitlement-based view of the license inventory available to your Integrator organization.

Each row represents one entitlement, identified by its EID. Project-level EIDs are also visible where applicable. The primary table displays:

- Order Date
- EID
- Expiration
- QSC Sales Order
- PO Number
- Total Available Licenses
- View Details

Deployment Type and Project Name are available as optional Licensing Overview columns.

#### Editing Order Information

Integrator Admins and Project Managers can edit QSC Sales Order and PO Number directly where supported. Other roles can view these values but cannot modify them.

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

You can select one or multiple eligible products. Depending on the selected products and your permissions, Transfer and Activate actions are available.

#### Transfer Licenses

Integrator users can transfer eligible licenses from Entitlement Details to an End Customer.

1. Open Licensing Overview.
2. Select View Details for the required EID.
3. Select one or more eligible products.
4. Select Transfer.
5. Search for and select the End Customer.
6. Review the selected products, quantities, and customer.
7. Confirm the transfer.

Integrator license transfers can only be made to an End Customer.

If the entitlement is associated with a project, the project Customer is automatically populated where applicable and project license availability is updated after the transfer.

After a successful transfer, the entitlement and license availability are refreshed and the completed activity can be reviewed in Transactions.

#### Split License Quantity During Transfer

You do not need to transfer the entire quantity available for a selected product. Integrator users can split the available quantity and transfer only the required number of licenses to the selected End Customer.

The transfer quantity must:

- Be at least 1.
- Not exceed the currently available quantity.

For multiple selected products, enter and validate the transfer quantity separately for each product. Before confirmation, the portal displays the quantity being transferred and the quantity that will remain available.

After a successful split and transfer, the remaining quantity is reflected in Licensing Overview and, for project-level EIDs, the applicable project license availability is updated.

#### Create a Customer During Transfer

If the required End Customer is not yet available, you can create a new Customer from the transfer workflow where supported. Enter the required organization and representative information and save. The selected entitlement and product context is retained while the Customer is created.

#### Activate Licenses

Integrator Admins and Project Managers can activate eligible, untransferred licenses directly from Entitlement Details. Project Managers can use this workflow even when the entitlement is not attached to one of their projects.

1. Open an entitlement from Licensing Overview.

2. Select one or more eligible products.

3. Select Activate.

4. Select the intended End Customer.

5. Choose Offline Activation or Online Activation.

#### Offline Activation

Offline Activation is selected by default. Provide the required End Customer and Locking ID information. Customer Name and Customer Email are populated from the selected End Customer. An optional CC field can contain any valid email address.

On successful activation, a success message is shown, activation quantities are updated, and license availability is refreshed when the updated activation status is received.

If activation fails, the selected End Customer, Locking ID, and CC information remain available so the issue can be corrected without restarting the workflow.

#### Online Activation

Select Online Activation to view guidance for completing an online activation using the supported Q-SYS activation workflow. Activation is not submitted from this modal when Online Activation is selected.

**Note:** Existing project-based activation continues to work and is not replaced by Licensing Overview activation.

### Monitoring

#### Audit & Event Log

The Audit & Event Log provides a chronological record of applicable user and system activity in the Licensing Portal.

Use the available date range, filters, and search controls to locate events.

Events can include:

- License and account-management activity
- Member activity
- Organization changes
- Integrator or Customer relationship reclassification

For organization reclassification, the audit record preserves information about the organization, previous relationship type, new relationship type, initiating user, timestamp, and outcome.

Use Export as CSV where available to export the currently applicable audit data.

#### Transactions

The Transactions module provides a historical record of applicable Distributor licensing activity.

#### Search and Filters

Use Search to find transaction records across supported transaction data. Search supports partial, case-insensitive matching and is not limited to PO Number.

Use the available filters and date range to narrow the results.

#### Transaction Display

When a transaction contains multiple products, each product is displayed on a separate row.

Transaction information can include:

- Date & Time
- Project Name
- Project Number
- Product Name
- License Quantity
- Entitlement ID
- PO Number
- QSC Sales Order

In addition to the standard transaction information, the Columns selector can expose applicable downstream information such as:

- Customer
- Notification Recipient Email
- CC End Customer Email

A value is left blank when it does not apply to that transaction.

Notification Recipient Email identifies the primary recipient notified during the applicable transfer or split activity. CC End Customer Email identifies the End Customer email copied on the transaction, when provided.

#### Transaction Details

Select a transaction to open additional transaction information. Transaction Details can include project, product, entitlement, customer, and recipient information. Recipient email values can be copied when available.

#### Failed Activation Transactions

For eligible failed activation transactions, a Retry action is available so the activation can be attempted again.

#### Export

Authorized users can export transaction information to CSV. Exported data follows the applicable filters and selected export fields.

#### Activations

The Activations module provides a centralized view of license activation activity visible to your Integrator organization.

Use the available controls to:

- Search by Product Name.
- Filter by activation date.
- Apply applicable additional filters.
- Configure table columns.
- Export activation metadata to CSV.

The primary activation information includes Activation Date, Product Name, Activated By, and Download License File.

#### Download a License File

For roles with download permission, select Download License File on an activation record to download its associated license file.

Downloaded license files use the following naming format:

MM-DD-YYYY\_Product-Name\_EID

#### Download Multiple License Files

Select multiple activation records and select Download Selected. The files are downloaded in a ZIP archive named using the download date:

activation\_license\_files\_YYYYMMDD.zip

Download Selected remains unavailable until at least one eligible record is selected.

Downloading license files is separate from Export as CSV: Download Selected downloads license files, while Export as CSV exports activation metadata.

#### Permissions

| Role | Activations Access |
|---|---|
| Admin | Can view, filter, export, and download license files available to the Integrator organization. |
| Project Manager | Can download license files according to applicable project access. |
| Technician | Can view applicable activation information; license-file download is unavailable. |
| Support | Can view applicable activation information; license-file download is unavailable. |
| Auditor | Can view applicable activation information; license-file download is unavailable. |
| Viewer | Can view applicable activation information; license-file download is unavailable. |

### Users

#### Members

Use Members to review users associated with the Integrator organization and manage member access according to your permissions.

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
| Project Manager | Project creation and project-management capabilities with applicable licensing permissions. |
| Technician | Access to applicable projects and license information with limited modification permissions. |
| Support | Access to applicable projects and license information with limited modification permissions. |
| Auditor | View-only access to applicable projects, licenses, users, and audit information. |
| Viewer | View-only access to applicable projects, licenses, and transactions. |

#### Active Members

The Active view displays users who have completed the invitation and onboarding process. Use the Role filter to narrow the list and Search to locate users by First Name, Last Name, Email, or Phone.

#### Member Details

Select an active member to review First Name, Last Name, Email, Phone, Role, Assigned Projects, and recent Activity. Authorized users can perform applicable member-management actions from Member Details.

#### Invited Members

The Invited view displays invitations that have not yet been activated. Invitation information includes Added On, Email, and Role.

Select an invitation to review details. Available actions can include Resend Invitation and Delete Invitation.

#### Customers

The Customers module provides Integrators with a centralized view of End Customers associated with their organization. End Customers can be used for project assignment, license activation, and license transfer workflows.

#### Customer List

The customer list includes:

- Company Name
- Email Domain
- Address
- Country
- Assigned Projects
- Added On

Additional columns can include:

- Added By
- Contact Name
- Contact Email

Use Search to find a customer by Company Name and use the Country filter to narrow the list. Select a Customer to open Customer Details.

#### Create a Customer

Authorized users can create an End Customer. Required organization information includes:

- Company Name
- Email Domain
- Country

Other information, including address and Tax/VAT ID, is optional where presented. Required representative information includes Name and Email.

Up to five representatives can be added. The first representative is initially designated as the default, the default can be changed, duplicate representative email addresses are blocked, and at least one valid representative is required.

After creation, the Customer becomes available for applicable project, activation, and license-transfer workflows.

#### Customer Details

Customer Details includes organization, address, representative, project, and activity information.

| Section | Information |
|---|---|
| General | Company Name, Email Domain, Tax/VAT ID, Company Phone |
| Address | Address Line 1, Address Line 2, Country, State, City, Postal Code |
| Customer Representatives | First Name, Last Name, Email, Notes; the default representative appears first |
| Activity | Added On, Added By, Last Updated On, Last Updated By |

#### Edit a Customer

Authorized users can update applicable Customer organization and representative information. Existing project and licensing relationships remain associated with the Customer.

#### Delete a Customer

Authorized users can remove an eligible Customer according to the available Customer-management controls. A confirmation is required before deletion, and existing project and license relationships are preserved according to the implemented deletion rules.
