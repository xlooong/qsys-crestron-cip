# Distributor Access

> 来源：https://help.qsys.com/Content/License_Portal/Distributor.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

The License Portal enables Distributors to centrally manage license inventory, partner relationships, and internal users from a single interface. It provides clear visibility into available and transferred licenses, supports controlled license distribution to integrators and customers, and maintains a complete audit trail of all key actions.

**Note:** When onboarding synchronization is in progress, recently added or updated records can take a few minutes to appear in the portal.

#### Dashboard

The Distributor Dashboard is the landing page for distributor users. It provides a high-level view of license inventory, integrator relationships, team size, and recent activity, along with quick access to commonly used actions.

The top banner displays high-level metrics:

- Available Licenses – Total licenses available for assignment.
- Transferred Licenses: Cumulative number of licenses that have been successfully transferred to integrators or customers.
- Total Members: Number of active members under the distributor account.
- Total Integrators: Number of active integrators associated with the distributor.
- Total Customers: Number of end-customers associated with the distributor.

These metrics are view-only and update automatically based on current system data.

#### Quick Actions

The second section provides direct access to frequently used actions.

- Manage Licenses: Navigates to the License Overview module to view and manage license inventory.
- Create Integrator: Opens the Integrator module to add a new integrator and enable license transfers.
- Create Customer: Opens the Customer module to add a new customer and enable license transfers.
- Invite My Team: Opens the Invite Member flow in the Members module to add internal users.

#### Recent Transactions

Displays the latest twenty license-related transactions by:

- Date & Time
- Product Name
- Integrator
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

“View All” redirects to the Audit & Event Log module.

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

#### License Overview

The Licensing Overview provides an entitlement-based view of the license inventory available to your Distributor organization.

Each row represents one entitlement, identified by its EID. The primary table displays:

- Order Date
- EID
- Expiration
- QSC Sales Order
- PO Number
- Total Available Licenses
- View Details
- Deployment Type is available as an optional Licensing Overview column.

#### Editing Order Information

Distributor Admins and Sales Representatives can edit QSC Sales Order and PO Number directly where supported. Other roles can view these values but cannot modify them.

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

The product list supports search and filtering by applicable product information, including Product and Deployment Type.

You can select one or multiple eligible products. Depending on the selected products and your permissions, Transfer and Activate actions are available.

#### Transfer Licenses

Distributor Admins and Sales Representatives can transfer eligible licenses to an Integrator or End Customer.

1. Open Licensing Overview.
2. Select View Details for the required EID.
3. Select one or more eligible products.
4. Select Transfer.
5. Choose whether the recipient is an Integrator or End Customer.
6. Search for and select the appropriate organization.
7. Review the selected products and recipient.
8. Confirm the transfer.

After a successful transfer, license availability is updated and the completed activity can be reviewed in Transactions.

#### Split License Quantity During Transfer

You do not need to transfer the entire quantity available of a product. Enter the number of licenses to transfer for each selected product. The quantity must be at least 1 and cannot exceed the currently available quantity.

For multiple selected products, enter and validate the quantity separately for each product. Before confirmation, the portal displays the quantity being transferred and the quantity that remains available.

#### Create a Recipient During Transfer

If the required downstream organization is not yet available, you can create a new Integrator or End Customer from the transfer workflow where supported. Enter the required organization and representative information and save. The selected entitlement and product context is retained while the recipient is created.

#### Activate Licenses

Distributor Admins and Sales Representatives can activate eligible, non-transferred licenses directly from Entitlement Details without first transferring them.

1. Open an entitlement from Licensing Overview.
2. Select one or more eligible products.
3. Select Activate.
4. Select the intended Integrator or End Customer.
5. Choose Offline Activation or Online Activation.

#### Offline Activation

Offline Activation is selected by default. Provide the required recipient and Locking ID information. An optional CC field can contain any valid email address.

On successful activation, a success message is shown, activation quantities are updated, and license availability is refreshed when the updated activation status is received.

If activation fails, the entered recipient, Locking ID, and CC information remain available so that the issue can be corrected without restarting the workflow.

#### Online Activation

Select Online Activation to view guidance for completing an online activation using the supported Q-SYS activation workflow. Activation is not submitted from this modal when Online Activation is selected.

**Note:** Once licenses have been activated, applicable transfer and organization reclassification restrictions apply.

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

In addition to the standard transaction information, the Columns selector can expose applicable downstream information such as:

- Integrator
- Customer
- Notification Recipient Email
- CC End Customer Email

A value is left blank when it does not apply to that transaction.

Notification Recipient Email identifies the primary recipient notified during a transfer or split. CC End Customer Email identifies the End Customer email copied on the transaction, when provided.

Open a transaction to view additional details. Recipient email values can be copied when available.

#### Failed Activation Transactions

For eligible failed activation transactions, a Retry action is available so the activation can be attempted again.

#### Export

Authorized users can export transaction information to CSV. Exported data follows the applicable filters and selected export fields.

#### Activations

The Activations module provides a centralized view of license activation activity visible to your Distributor organization.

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
| Admin | View, filter, export, and download license files. |
| Sales Representative | View, filter, export, and download license files. |
| Viewer | View activation information; license-file download is unavailable. |
| Auditor | View activation information; license-file download is unavailable. |

### Users

#### Members

Use Members to review users associated with the Distributor organization and manage member access according to your permissions.

Distributor roles are used to control the actions available in the Licensing Portal.

The Members module contains Active and Invited user views.

#### Invite Member

Integrator Admins can invite members to the organization.

1. Select Invite Member.

2. Enter the member email address and optional phone number.

3. Select the appropriate role.

4. Send the invitation.

Available roles include:

| Role | Distributor Access |
|---|---|
| Admin | Full Distributor licensing and organization-management access, including member management. |
| Sales Representative | Performs permitted license distribution, activation, and downstream organization workflows. |
| Viewer | Read-only access to permitted Distributor licensing information. |
| Auditor | Read-only access to applicable audit and operational records. |

#### Active Members

The Active view displays users who have completed the invitation and onboarding process. Use the Role filter to narrow the list and Search to locate users by First Name, Last Name, Email, or Phone.

#### Member Details

Select an active member to review First Name, Last Name, Email, Phone, Role, Assigned Projects, and recent Activity. Authorized users can perform applicable member-management actions from Member Details.

#### Invited Members

The Invited view displays invitations that have not yet been activated. Invitation information includes Added On, Email, and Role.

Select an invitation to review details. Available actions can include Resend Invitation and Delete Invitation.

#### Integrators

The Integrators module allows Distributor users to view and manage Integrator organizations associated with the Distributor.

#### Create an Integrator

Authorized users can create an Integrator. Required organization information is:

- Company Name
- Email Domain
- Country

Other information, including address and Tax/VAT ID, is optional where presented. Required contact information includes representative name and email.

#### Turn an Integrator into a Customer

Distributor Admins and Sales Representatives can change an eligible Integrator relationship to an End Customer relationship when the organization was classified incorrectly. The existing organization is reused; a duplicate organization is not created.

Reclassification is blocked when the Integrator has recorded any of the following:

- License transfer or split activity
- Project creation, project management, or license-assignment activity
- End Customer creation or linking activity
- Organization member invitation or member-management activity
- License activation activity
- The Integrator has been archived for the Distributor

**Note:** Logging into the Licensing Portal by itself does not make an Integrator ineligible for reclassification.

When the Integrator is eligible:

1. Open the Integrator.
2. Select Turn Into Customer.
3. Review the confirmation.
4. Confirm the change.

Licenses remain associated with the same organization and are subsequently treated as End Customer-owned licenses.

Historical Transactions are not rewritten. They continue to represent the relationship that existed when the transaction was recorded.

The relationship change is recorded in the Audit & Event Log.

#### Disabled Action

When reclassification is blocked, Turn Into Customer remains visible but disabled. Tooltip: "This integrator can't be turned into a Customer because activity has already been recorded for this organization in the Licensing Portal.

#### Customers

The Customers module provides a centralized view of End Customers associated with the Distributor.

The customer list includes:

- Company Name
- Email Domain
- Address
- Country
- Added On

Additional columns can include:

- Added By
- Default Customer
- First Name
- Last Name
- Email

Use Search to find a customer by Company Name and use the Country filter to narrow the list. Select a Customer to open Customer Details.

#### Customer Details

Customer Details includes organization, address, representative, and activity information.

| Section | Information |
|---|---|
| General | Company Name, Email Domain, Tax/VAT ID, Company Phone |
| Address | Address Line 1, Address Line 2, Country, State, City, Postal Code |
| Customer Representatives | First Name, Last Name, Email, Notes; the default representative appears first |
| Activity | Added On, Added By, Last Updated On, Last Updated By |

#### Create a Customer

Distributor Admins can create an End Customer. Required organization information includes Company Name, Email Domain, and Country.

The customer must have at least one valid representative. Up to five representatives can be added in the create/edit workflow. The first representative is initially designated as the default, and the default representative can be changed.

After creation, the customer becomes available for applicable license transfer workflows.

#### Edit a Customer

Distributor Admins can update customer organization and representative information from Customer Details. Existing licensing relationships remain associated with the customer.

#### Delete a Customer

Distributor Admins can remove an eligible Customer from the active list. A confirmation is required before deletion.

Customer deletion follows the implemented soft-delete lifecycle, with the customer retained for 60 days before permanent deletion.

#### Turn a Customer Into an Integrator

Distributor Admins and Sales Representatives can change an eligible End Customer relationship to an Integrator relationship. The existing organization is reused; a duplicate organization is not created.

Reclassification is blocked when:

- License activation activity has been recorded for the Customer.
- Any member has been invited to the Customer organization.

**Note:** Logging into the Licensing Portal by itself does not make an End Customer ineligible for reclassification.

#### After reclassification:

- Existing licenses remain with the organization and are treated as Integrator-owned licenses.
- Historical Transactions are not rewritten.
- The relationship change is recorded in the Audit & Event Log.
- The organization's next Licensing Portal experience is based on its current Integrator classification.

#### Disabled action:

When reclassification is blocked, Turn Into Integrator remains visible but disabled. Tooltip: "This Customer can't be turned to an Integrator because activity has already been recorded for this organization in the Licensing Portal"
