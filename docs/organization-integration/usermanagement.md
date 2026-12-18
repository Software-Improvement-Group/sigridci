User management in Sigrid
===========================================

This documentation covers cloud-based Sigrid. On-premise Sigrid requires integration with your identity provider, which is explained in the section about [on-premise integration](../organization-integration/onpremise-integration.md).
{: .attention }

When managing user access to Sigrid we need to consider both Authentication (verifying identity) and Authorization (the permissions of that identity). 
- Authentication is performed when users log in. This step compares the user with what is known about them, for example whether the user exists and whether the user is active.
- Authorization takes place after authentication is successful. It determines what that user can see and do.

Sigrid offers two ways of managing Authentication and one type of Authorization. 

This page describes the options and the technical setup.

# Authentication mechanisms

## 1. Using the Sigrid user management module
With this module, a Sigrid administrator can perform all the basic authentication tasks out of the box.

### Note
- That your users will need to set a password.
- Sigrid support can make the use of MFA (multi-factor authentication) mandatory for your users.
- MFA is based on time-based one-time passwords (TOTP), not SMS or email.
- You will need to actively revoke access for users that have left your company by deleting them from user management.

### Sigrid administrator tasks
- Create users based on their email, first and last name.
- Resend lost and temporary passwords.
- Check the last login and MFA status.
- Do authorization tasks to define who can see what in Sigrid.
- Delete users

### Setup customer side
- No setup is needed.


## 2. Using Single Sign On (SSO) with an Identity Provider (IdP)
When Sigrid is linked to your organization's SSO Identity Provider, the user provisioning in Sigrid is done automatically upon login. By default, new users don't see any systems and analysis results yet.
Sigrid supports both SAML or OpenID Connect protocols via a service-provider initiated authentication flow.

### Notes
- With the service-provider initiated authentication flow, users first navigate to `https://<customer>.sigrid-says.com`. They get redirected to their organization's Identity Provider, log in there, and then get redirected back to Sigrid.
- SSO improves the ease of use for your colleagues because there is no Sigrid password to remember. 
- SSO improves security because users are created and deleted centrally in your organization.
- Sigrid follows the password policy of your organization.
- SSO integration with Sigrid is **not allowed** when your Identity Provider allows public, self-service sign-up. In other words, all users in your Identity Provider must be associated directly with your organization.

### Sigrid administrator tasks
- Check the last login
- Perform authorization tasks to define who can see what in Sigrid

### Setup on client side

#### SAML Configuration
Create an Enterprise application 'app' in your IdP with the following details: 
- Audience or Identifier (Entity) ID: urn:amazon:cognito:sp:eu-central-1_hwh9zdyCY
- Reply URL: https://auth.sigrid-says.com/saml2/idpresponse

Attributes & Claims:

| Your user | Sigrid expects the long url as SAML attribute name |
| ---------- | ---------- |
| user email | `http://schemas.xmlsoap.org/ws/2005/05/identity/claims/emailaddress` |
| user last name | `http://schemas.xmlsoap.org/ws/2005/05/identity/claims/name` |
| user first name | `http://schemas.xmlsoap.org/ws/2005/05/identity/claims/given_name` |

_Note: if your IdP requires you to set a unique user identifier, please choose emailaddress_

Other Settings:
- Signature Algorithm: RSA_SHA256
- Digest Algorithm: SHA256
- Assertion Encryption: unencrypted (privacy is provided by using HTTPS)
- SAML Single Logout: disabled

Assign groups of users to your Authentication app.

#### OpenID Connect Configuration
Create an Enterprise application 'app' in your IdP with the following details:
- Application Type: Web
- Sign in Redirect URI: https://auth.sigrid-says.com/oauth2/idpresponse

Attributes & Claims:
- Okta includes the required claims by default, while Azure/Entra ID does not.
Please check your IdP’s documentation to see if the required claim is included by default or if it needs to be explicitly added.

| Claim | Description | Token Type |
| ---------- | ---------- | ---------- |
| email  | The addressable email for this user, if the user has one | ID |
| family_name | Provides the last name, surname, or family name of the user as defined in the user object | ID |
| given_name | Provides the first or "given" name of the user, as set on the user object | ID |

_Note: For Azure/Entra ID, please check the box "Turn on the Microsoft Graph email, profile permission (required for claims to appear in token)"_

Certificates & Secrets:
- Generate a secret

Other Settings:
- Default

Assign groups of users to your Authentication app.

### Info to provide to SIG
Please send an email to [SIG's support department](mailto:support@softwareimprovementgroup.com) with one of the following URLs and, if known to you, the relevant Sigrid name.

##### SAML Configuration
The `App federation MetadataURL` of your authentication app.
The information will include your app's identifier, redirectURL etc.

We recommend sending us a Metadata URL, if your SAML provider has a public endpoint. That way, SAML metadata can be refreshed automatically every 6 hours, and there is no need to send a new certificate when it rotates at your provider. If you cannot send us a Metadata URL, a file can be sent instead. However, this file contains an X.509 certificate which has an expiry date (typically several years after creation), so this should be replaced before the X.509 certificate expires, by sending us a new Metadata file.

| IdP | App federation MetadataURL |
| ---------- | ---------- |
| Azure/Entra ID | `https://login.microsoftonline.com/<tenant_id>/federationmetadata/2007-06/federationmetadata.xml?appid=<app_id>` |
| Okta  | `https://<myOktaOrg>.okta.com/app/<app_id>/sso/saml/metadata` |

##### OpenID Connect Configuration
The Application's `client_id`, `client_secret` and the `well-known URI`.
The information in the well-known URI will include your app's issuer, authorization_endpoint etc.

| IdP | Example well-known URI |
| ---------- | ---------- |
| Azure/Entra ID | `https://login.microsoftonline.com/<tenant_id>/v2.0/.well-known/openid-configuration` |
| Okta  | `https://<myOktaOrg>.okta.com/.well-known/openid-configuration` |

### SAML Examples
Please see the separate pages for SAML examples.

- [SAML Azure/Entra ID](usermanagement-example-saml-entraid.md)
- [SAML Google](usermanagement-example-saml-google.md)
- [SAML Okta](usermanagement-example-saml-okta.md)
- [SAML OneLogin](usermanagement-example-saml-onelogin.md)

### OIDC Examples
Please see the separate pages for OIDC examples.

- [OIDC Azure/Entra ID](usermanagement-example-oidc-entraid.md)
- [OIDC Okta](usermanagement-example-oidc-okta.md)

### Deliverables
SIG will set up Single Sign-On (SSO) for you, providing you with a unique, customer-specific URL for Sigrid.
https://customername.sigrid-says.com

# Authorization in Sigrid
While Sigrid requires minimal administration to gather insights in your software's quality, there are a number of tasks that must be performed to ensure your organization gets the most out of its Sigrid experience. The most important of these is the management of other users' access to system details, findings and source code within Sigrid. The following section describes the functions in place to provide this control.

### Types of users
Sigrid has two types of users:
- **Normal users:** Can see the systems they have been granted a role on through a system group, and can do what that role allows. See [roles and access](system-groups-access.md) for the roles.
- **Administrators:** Power users that can manage all users, user groups and system groups in the portfolio, have access to all systems, and can manage portfolio-level settings, such as objectives and metadata. Portfolio-level Owners can manage these settings as well, see [roles and access](system-groups-access.md).

**A user does not have a global role that determines portfolio permissions.** Access is defined by roles (Owner, Contributor or Viewer), which are granted on a specific system or [system group](system-groups.md), either directly to the user or through a [user group](#user-groups) the user is part of. A user without any role cannot see any systems. Administrator is the exception: this is a user type rather than a role, and it gives access to the entire portfolio.

Often organizations require a degree of control to prevent improper disclosure of sensitive information between users and teams. Sigrid does this by giving normal users access only to the systems they have been granted a role on. Because administrators can see every system, finding and piece of source code in the portfolio, we recommend keeping the number of administrators small, and using the owner role of a [system group](system-groups.md) to delegate the management of a part of the portfolio.

Other tasks administrators can do, beyond user management, include:
- [Setting and using Sigrid Objectives](../capabilities/objectives.md) (Portfolio-level Owners can set portfolio-level objectives too)
- [Adding business context to a system using metadata](metadata.md) (Portfolio-level Owners can edit portfolio-level metadata too)
- [Excluding security rules for the whole portfolio](../capabilities/portfolio-rules-management.md) (Portfolio-level Owners can too)
- [Setting up system groups](system-groups.md) for the whole portfolio (owners can manage the system groups they own)

### Authorized Actions based on User Type

For a full breakdown of what each role can do, see [roles and access](system-groups-access.md#authorized-actions-by-role). *Note:* These actions refer to both manual actions within the Sigrid web interface as well as actions allowed [via the Sigrid API](../integrations/sigrid-api-documentation.md#managing-user-permissions).

### User groups
A user group is a collection of users, for example a team or a department. Users are grouped together so that access can be set for them as a group: you grant the user group a role on a [system group](system-groups.md), and all members of the user group get that role. For a schematic overview of the difference and relation between user groups and system groups, see [user groups versus system groups](system-groups.md#user-groups-versus-system-groups).

#### Creating user groups

You can find the user group table on the User Management page by switching to the "User Groups" tab above the User Permissions table.

<img src="../images/um-user-group-table.png" alt="User Groups tab on the User Management page, showing a table of user groups with name, description and number of users, and an Add user group button" width="600" />

Creating a new user group is simple. From the "User Groups" tab, click the "Add user group" button, and a dialog appears.

From here you can input a descriptive name for the new user group as well as a description of the responsibility of this group.

<img src="../images/um-group-details-dialog.png" alt="User group dialog with the Details section open, showing the name and description fields and the Discard and Save buttons" width="600" />

After you save the group details, the user group is created. At this stage the group has no users and no access to any systems, but the group does exist and appears in the User Groups table.

At this point the user is free to delete the group (by clicking the red "X" icon to the right of the entry in the table) or edit the group (by clicking the pencil icon to the right of the entry in the table).

Switching to the Members section in the edit group dialog, the user can freely allocate group membership to other users within the portfolio. Important to note is that users are only added to the group when clicking "Save"; closing the dialog without saving results in no users being added to the group.

<img src="../images/um-groups-adding-users.png" alt="User group dialog with the Members section open, showing a list of users on the left and the users added to the group on the right" width="600" />

The user group does not give access to any system yet. For that, [grant the group a role on a system group](system-groups-access.md#granting-access).

Some key things to keep in mind when assigning access via user groups:
- A role that a user gets through a group is in addition to any role the user has directly. It does not overwrite it.
- Users can be part of multiple groups. A user gets the highest role of everything that applies to them, so overlapping access never causes a problem.
- Access that comes from a group cannot be revoked for a single member. To remove it, either remove the user from the group, or revoke the role of the group.

### User Management via Sigrid API

Apart from the web-based user interface of Sigrid, users and user groups can be managed via several endpoints available in the Sigrid API. Please see [how to manage user permissions via the API](../integrations/sigrid-api-documentation.md#managing-user-permissions) for more information. Access to systems is granted through [system groups](system-groups.md); see [managing system group permissions](../integrations/sigrid-api-documentation.md#managing-system-group-permissions).

### Passwords
The administrator can help users by resending a forgotten password or the initial temporary password.
When a user has confirmed their password, they can request a new password themselves.

## Contact and support

Feel free to contact [SIG's support team](mailto:support@softwareimprovementgroup.com) for any questions or issues you may have after reading this documentation or when using Sigrid.
