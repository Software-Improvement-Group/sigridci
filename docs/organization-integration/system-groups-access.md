# Roles and access for system groups

Access in Sigrid is always a combination of three things:

1. **Who:** a user or a user group
2. **What:** a system or a system group
3. **Role:** Owner, Contributor or Viewer

With the introduction of [system groups](system-groups.md), the management of roles and access has moved from user-level to system-group-level. That means that users can still be organized into user groups, but the action of appointing access permissions (for individual users or for user groups) is configured on system groups – a user's access will be solely determined based on the access configured on a system group for the individual user or a user group that the user is part of.

The only exception to this is Admin users. Since Admin permissions are always portfolio-wide and involve permissions that exceed system groups level, Admin permissions are set on the user level.

Access is assigned in **Portfolio settings > Structure and access**, not in [User management](usermanagement.md). In User management you only decide who is an Admin.
{: .attention }

## Roles

| **Role** | **Level** | **Description** |
| --- | --- | --- |
| **Admin** | Formally not a group role, but an elevated user level. Always applies on Portfolio level. | Can do everything: all user management, portfolio-level settings and all system group actions. Admin applies to the entire portfolio, and can only be assigned to individual users, not user groups. |
| **Owner** | System group | Manages membership and settings of their group and the groups below it. Does not have portfolio-level admin capabilities, except for a few portfolio-level settings that Portfolio-level Owners (Owners of the top-level group) can manage, see the table below. This role is similar to the former Maintainer role. |
| **Contributor** | System group | Works with Sigrid in the standard way, including editing findings. Formerly called *User*. |
| **Viewer** | System group | Read-only. Can see everything a Contributor can see (no information is hidden), but cannot make changes such as editing findings. |

## Authorized actions by role

Owner rights apply within the group the Owner owns (and below it). Admin rights apply to the whole portfolio. A few portfolio-level actions are also available to Portfolio-level Owners, see (2). Admins always have access to all systems in the portfolio, regardless of system groups, and do not need a role on any group.

| **Action** | **Admin** | **Owner** | **Contributor** | **Viewer** |
| --- | --- | --- | --- | --- |
| **Portfolio Overview** |   |   |   |  |
| View Dashboard | ✅✅ | ✅ | ✅ | ✅ |
| View Systems | ✅✅ | ✅ | ✅ | ✅ |
| **Capability Specific Overviews** |   |   |   |  |
| View Dashboards | ✅✅ | ✅ | ✅ | ✅ |
| View Ratings | ✅✅ | ✅ | ✅ | ✅ |
| Favorite Systems | ✅✅ | ✅ | ✅ | ✅ |
| **Findings and Refactoring Candidates** |   |   |   |  |
| View Findings | ✅✅ | ✅ | ✅ | ✅ |
| Edit Findings | ✅✅ | ✅ | ✅ |  |
| View Finding Audit Trails | ✅✅ | ✅ | ✅ | ✅ |
| Create Manual Findings | ✅✅ | ✅ |   |  |
| **Source Code** |   |   |   |  |
| View Source Code | ✅✅ | ✅ | ✅ | ✅ |
| **Meta-data** |   |   |   |  |
| View metadata | ✅✅ | ✅ | ✅ | ✅ |
| Configure system metadata | ✅✅ | ✅ |  |  |
| Configure portfolio-level metadata | ✅✅ | ✅ (2) |  |  |
| **Objectives** |   |   |   |  |
| View objectives | ✅✅ | ✅ | ✅ | ✅ |
| Configure system-level objectives | ✅✅ | ✅ |   |  |
| Configure portfolio-level objectives | ✅✅ | ✅ (2) |   |  |
| **Security Rules** |   |   |   |  |
| Exclude/re-activate security rules across the portfolio | ✅✅ | ✅ (2) |   |  |
| **User Management** |   |   |   |  |
| View Users | ✅✅ | ✅ | ✅ | ✅ |
| Create/Delete User accounts | ✅✅ |  |   |  |
| Edit User Details (other than self) | ✅✅ |   |   |  |
| View User Status Details | ✅✅ |   |   |  |
| Enable/disable Admin role for users | ✅✅ |   |   |  |
| Reset User Password / MFA | ✅✅ |   |   |  |
| Create/Edit/Delete User Groups | ✅✅ |   |   |  |
| **System Group Management** |  |  |  |  |
| Create/Edit/Delete System Groups | ✅✅ | ✅ (1) |  |  |
| Manage System Group Membership | ✅✅ | ✅ (1) |  |  |
| Edit System Group Members | ✅✅ | ✅ (1) |   |  |
| Edit System Group Details | ✅✅ | ✅ (1) |   |  |
| Manage group-level tokens\* | ✅✅ | ✅ (1) |  |  |

✅ **Limited Scope:** User is only able to perform this action on systems that are explicitly accessible to the user  
✅✅ **Global Scope**: User is able to perform this action across any system in the portfolio  
(1) Only for Groups the user is Owner of, or groups nested inside the group that the user is Owner of  
(2) Only for Portfolio-level Owners (Owners of the top-level group), not for Owners of subgroups  
\* Group-level tokens are available from 2 January 2027. A group-level token has a role, which works like a user's role: it applies to the group (or system) the token was created for and everything below it, and never beyond. See [authentication tokens](authentication-tokens.md#group-level-tokens).

## Inheritance of access

Roles cascade down the hierarchy:

- A role on a group applies to all groups and systems below it.
- A role **cannot be lowered** further down. If you are an Owner of *Retail*, you are at least an Owner of *Online shop* and *Stores* (the groups inside *Retail*). You cannot be made a Contributor on *Online shop*.
- A role **can be raised** further down. A Contributor on *Retail* can be made an Owner of *Online shop*. They are then a Contributor on the rest of *Retail* and an Owner of *Online shop*.
- Someone can have different roles in different branches of the hierarchy.

Example: Sam gets Contributor on *Retail* and Owner on *Online shop*.

| **Group / system** | **Sam's role** | **Why** |
| --- | --- | --- |
| Retail | Contributor | Direct assignment on system group |
| Stores | Contributor | Inherited from Retail |
| pos-terminal | Contributor | Inherited from Retail |
| Online shop | Owner | Direct assignment (raised) on system sub-group |
| webshop-backend | Owner | Inherited from Online shop |
| Corporate | No access | Not part of Retail |

## Access through multiple routes

You can receive access to the same system through several routes, for example directly, through one or more user groups, or through a parent group. **The highest access wins.** Access is never reduced by another route.

## Where to grant access

Grant access as high up in the hierarchy as makes sense, and let inheritance do the rest. Some examples:

- **A team needs access to all of its systems:** Create a system group for the team, put the team's systems in it, and give the team's user group a role on that group. When a system is added to the group later, the team can see it without any further changes.
- **A user needs access to one system:** Grant that user a role on the system itself. This is also how you change the access of a single user.
- **A user needs to manage access for part of the portfolio:** Make that user Owner of the system group for that part of the portfolio.

## User groups

A user group is a simple collection of users. A user group has no system access of its own. The same result can be achieved by giving a user group a role in a system group, via **Structure and access**. Every member of the user group then has that role on that group (and, through inheritance, below it).

Individual users can also be given a role on a system group directly. If a user receives access through several routes, the highest role applies.

Only Admins can create, edit and delete user groups, in [User management](usermanagement.md).

### Granting access

Admins can grant access on any group. Owners can grant access only within the groups they own. An Owner can never grant access (to themselves or others) outside their own group scope.

1. Go to **Portfolio settings > Structure and access** and open the system group you want to grant access for.
2. Open the [Access] section and choose [+ Grant Access].
3. Select a user or user group, and choose a role.
4. Click [Grant] to save.

<img src="../images/system-groups-grant-access.png" width="500" />

### Changing a role

You cannot edit a role in place. To change someone's role:

1. Delete their existing access entry on the group.
2. Create a new entry with the new role.
