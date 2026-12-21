# Authentication tokens

Using Sigrid CI or the Sigrid API requires an *authentication token*. Sigrid has two types of tokens: **personal tokens**, which belong to a user, and **group-level tokens**, which belong to a [system group](system-groups.md) or to a single system. This page explains how to create and manage both, and how to choose between them.

## Personal tokens versus group-level tokens

|  | **Personal token** | **Group-level token** |
| --- | --- | --- |
| Belongs to | The user who created it | A system group, or a single system |
| Access | The access of that user, as configured through their roles in system groups | The group it was created for. Tokens have associated roles, so the exact permissions depend on the role that is associated to the token. |
| If the creator leaves | Stops working | Keeps working |
| Managed by | The creator | The Admins and Owners of the group |
| Best for | Sigrid's IDE integrations, Sigrid MCP, personal scripts and experiments | Pipelines, shared automation |

Personal tokens stay available. They follow the access of their user: if the user's access changes, so does what the token can reach. Only the Admin role is portfolio-wide; all other roles are tied to system groups.

## Personal tokens

A personal token acts on behalf of the Sigrid user who created it, and can access the same systems as that user. Any Sigrid user can create a personal token. If you do not have a Sigrid user account, contact your organization's Sigrid administrator, or contact SIG support at [support@softwareimprovementgroup.com](mailto:support@softwareimprovementgroup.com).

### Create a personal token

First, sign into [sigrid-says.com](https://sigrid-says.com) using your regular Sigrid user account. Then navigate to your user settings page using the menu in the bottom-left.

<img src="../images/token-account-settings.png" width="300" />

This page lists all personal tokens for your Sigrid account. If you are creating a token for the first time, the list will be empty. You can create a new token using the [Create new token] button.

<img src="../images/token-create-button.png" width="300" />

The dialog requires you to enter a name for the token. This name acts as a textual description, which is helpful when managing multiple tokens. The name is only for information purposes, it does not influence what the token can or cannot do. The dialog also shows an expiration date, which is one year from now by default. You can choose a different date, or clear the date to create a token that never expires. After entering a name, choose [Create].

<img src="../images/token-name.png" width="450" />

The next dialog shows the created token. For security reasons, the token is only shown once, so you need to copy/paste or save it right away. If you lose the token after this point, you need to create a new one. This is similar to how e.g. GitHub API tokens are managed.

Choose [Close] once you have stored the token.

<img src="../images/token-shown.png" width="450" />

After you have created the token it will be shown in the user settings page, together with when it was created, when it was last used, its status, and until when it is valid.

<img src="../images/token-overview.png" width="700" />

### Revoke, expiry and permissions

- **Revoke:** the list of tokens on your user settings page contains a [Revoke] button that immediately revokes the token's access to Sigrid.
- **Expiry:** unless you chose another date or cleared it when creating the token, tokens expire automatically after one year. Before the expiration date, you as the creator will get multiple notification emails asking you to create a new token. If your token has expired, create a new one.
- **Permissions:** the systems your token can access are inherited from your Sigrid account's permissions, which are configured through your [roles on system groups](system-groups-access.md). If your access changes, so does the access of your token.
- **Onboarding new systems:** every Sigrid user is able to on-board new systems. However, you might need to ask your administrator for the right permissions to access "your" system's analysis results in Sigrid itself.

## Group-level tokens

**Upcoming:** group-level tokens will be available from **2 January 2027**. A group-level token is an authentication token that belongs to a [system group](system-groups.md), or to a single system, instead of to a person. Use it for automation that should keep working regardless of who set it up: Sigrid CI in your pipelines and your own scripts using the Sigrid API. *The documentation in this section is preliminary, intended for facilitating preparation prior to release of this feature, and may change before release.*
{: .attention }

### Who can create group-level tokens

Admins and Owners of the group. Contributors and Viewers cannot.

### Create a group-level token

1. Go to **Portfolio settings > Structure and access** and open the system group, or the system, you want to create a token for. Tokens on a system work exactly the same as tokens on a group.
2. Expand the [Access tokens] section and choose [Grant access].
3. Enter a name that describes what the token is used for.
4. Choose an expiry date. You can clear the date to create a token that never expires.
5. Choose [Create].

Sigrid shows the created token **once**. Copy it and store it securely, for example in your CI system's secret store. If you lose it, you cannot retrieve it. Create a new token instead. Sigrid stores only a hashed version of the token and never writes the token to its logs.

<!-- TODO: add a screenshot of the Grant access feature. -->

### What a group-level token can access

The token can access the group it was created for, including all groups and systems below it. A token created on a single system can only access that system. Group-level tokens have an associated role, so the exact permissions depend on the role that was configured for the group-level token. The system group and role associated with a group-level token are determined when the token is created and cannot be changed. Consequently, the system group and role stay the same during its entire lifetime. The actual systems and subgroups the token gives access to is dynamic. For instance, if after a token is created, a system is moved into the group associated with this token, the token gives access to that system. A token created on the **portfolio** has access to the entire portfolio. Treat these tokens with extra care, and prefer a token on the smallest group that fits the purpose.

### Using a group-level token

Use a group-level token wherever you would use a personal token, such as in Sigrid CI and the Sigrid REST API.

### Manage and revoke group-level tokens

The [Access tokens] section of a group lists the tokens of that group.

- **Revoke:** choose [x] on the right side within a token row to revoke it. It stops working immediately.
- **Expiry:** tokens stop working on their expiry date.
- **If the creator leaves:** nothing happens to the token. Any Admin or Owner of the group can manage or revoke it.
- **If the group is deleted:** this can currently not be done until tokens have been removed from the group first.

## Good practice

- Create one token per purpose (for example one per pipeline), so you can revoke one without affecting others.
- Set the shortest expiry that is practical, and rotate tokens before they expire. Avoid tokens that never expire.
- Never commit tokens to source code.

## Contact and support

Feel free to contact [SIG's support team](mailto:support@softwareimprovementgroup.com) for any questions or issues you may have after reading this documentation or when using Sigrid.
