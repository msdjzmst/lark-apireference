---
title: Scope list
url: https://open.larksuite.com/document/server-docs/getting-started/scope-list
section: server-api
last_updated: Last updated on 2022-03-04
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

Search content

API Call Guide

Calling Process

[Adjusting API call limits for custom apps](/document/uAjLw4CM/ukTMukTMukTM/api-call-guide/api-billing)

[Server API list](/document/server-docs/getting-started/server-api-list)

[Scope list](/document/server-docs/getting-started/scope-list)

[Server SDK](/document/ukTMukTMukTM/uETO1YjLxkTN24SM5UjN)

[Rate limits](/document/server-docs/getting-started/frequency-control)

[General parameters](/document/server-docs/getting-started/terminology)

[Server Error Codes](/document/server-docs/getting-started/server-error-codes)

Events and callbacks

Authenticate and Authorize

Contacts

Organization

Messaging

Group Chat

Lark Card

Feed

Docs

Calendar

Video Conferencing

Minutes

Attendance

Approval

Bot

Tasks v2

Email

App Information

Company Information

Personal Settings

AI

Admin

Moments

OKR

Security and Compliance

Workplace

Feishu Master Data Management

Deprecated Version (Not Recommended)

[Server API](/document/server-docs/getting-started/getting-started)[API Call Guide](/document/server-docs/getting-started/getting-started)

Scope list

# Scope list

Last updated on 2022-03-04

# Scope list

For scope definitions and instructions on adding scopes, please refer to: [How to add a scope](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN?lang=en-US)

Scope name/description

Business domain: All

Scope level: All

Supported app type: All

Scope name| Scope description| Custom app| Store app| Related APIs/events  
---|---|---|---|---  
  
![](//lf-package-sg.larksuitecdn.com/obj/lark-static-sgsaas/lark/open/doc/frontend/images/31dafaca1b39955beda5239fff26f1eb.svg)

No data  
  
Contacts

| 

|  |  |   
---|---|---|---|---  
  
Update Contacts

Advanced

contact:contact

| 

Obtain permissions of the following APIs: 1\. Update user: including create user, modify part of user information, modify all user information, and delete user 2\. Update department: including create department, modify part of department information, modify all department information, and delete department 3\. Update workforce type: including add, update, and delete workforce type Note: Additional scopes may be required to use certain fields of the APIs. For more information, please refer to relevant documentation.

| | | 

[[API] Modify department information in part](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/patch)[[API] Delete a User](/document/ukTMukTMukTM/uUzNz4SN3MjL1czM)[[API] Batch Add Departments](/document/ukTMukTMukTM/uMDOwUjLzgDM14yM4ATN)

View All  
  
Get basic information in contacts

Basic

contact:contact.base:readonly

| 

This scope grants an app the following API permissions: 1\. Get member information, get department member list, and get member change 2\. Get department information, get department list, get parent department path, and get department change 3\. Get custom fields in an organization 4\. Get changes in the range of contacts data to access Additionally, the available data scope of members and departments depends on the range of contacts data the app can access, and additional scopes may be required for certain data fields.

| | | 

[[API] Obtain parent department information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/parent)[[API] Obtain single user's information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/get)[[API] Obtain single department information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/get)

View All  
  
Update department ID

Advanced

contact:contact:update_department_id

| 

This scope allows an app to update department IDs.

| | | 

[[API] Update DepartmentID](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/update_department_id)  
  
Update user ID

Advanced

contact:contact:update_user_id

| 

This scope allows an app to update user IDs.

| | | 

[[API] Update UserID](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/update_user_id)  
  
Obtain department's basic information

Basic

contact:department.base:readonly

| 

When an app, with this scope added, requests to obtain department information, the basic department information will be returned, including: id: Department ID name: Department name chat_id: Department group ID status: Department status i18n_name: Department name in languages other than Chinese

| | | 

[[API] Obtain parent department information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/parent)[[API] Modify department information in part](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/patch)[[API] Obtain Department Details](/document/ukTMukTMukTM/uAzNz4CM3MjLwczM)

View All  
  
View department HRBP info

Advanced

contact:department.hrbp:readonly

| 

With this scope added, an app can view the HRBP information of a department.

| | | 

[[API] Obtain parent department information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/parent)[[API] Modify department information in part](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/patch)[[API] Obtain single department information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/get)

View All  
  
Obtain department's organizational structure in contacts

Advanced

contact:department.organize:readonly

| 

When an app, with this scope added, requests to access department information, the organizational structure information of a department can be returned, including: parent_department_id: Parent department ID leader_user_id: Department supervisor ID member_count: Number of members in the department order: Order of the department among peer departments

| | | 

[[API] Obtain parent department information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/parent)[[API] Modify department information in part](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/patch)[[API] Obtain Department User Details](/document/ukTMukTMukTM/uYzN3QjL2czN04iN3cDN)

View All  
  
View, create, update, delete role and role members

Advanced

contact:functional_role

| 

This scope allows an app to view, create, update, and delete roles and their members.

| | | 

[[API] Delete members from roles](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/functional_role-member/batch_delete)[[API] Batch update role members scopes](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/functional_role-member/scopes)[[API] The administrative scope of a member under a query role](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/functional_role-member/get)

View All  
  
Query role and role members

Advanced

contact:functional_role:readonly

| 

This scope allows an app to retrieve role information and member details.

| | | 

[[API] The administrative scope of a member under a query role](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/functional_role-member/get)[[API] Query all member information under the role](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/functional_role-member/list)  
  
Update user groups information

Advanced

contact:group

| 

This scope allows an app to update user groups for creating, updating, and deleting user groups, and adding and removing user group members.

| | | 

[[API] Add User Group](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group/create)[[API] Update User Group](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group/patch)[[API] Remove User Group Member](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group-member/remove)

View All  
  
Obtain user groups information

Advanced

contact:group:readonly

| 

This scope allows an app to read user groups. It can query a single user group, company's user group list, and user group member list.

| | | 

[[API] List User Group Member](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group-member/simplelist)[[API] List User Group](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group/simplelist)[[API] Get User Group](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group/get)  
  
Create, update, and delete job family in a tenant

Advanced

contact:job_family

| 

With this scope added, an app can create, update, and delete the job family information in a tenant within the range of contacts data it can access, including: Job family name Job family description Upper level job family ID Enabled or not Multilingual settings

| | |   
  
View job family details in a tenant

Advanced

contact:job_family:readonly

| 

With this scope added, an app can view the job family details in a tenant within the range of contacts data it can access, including querying the job family list by page and accessing details of a single job family. Job family information includes: Job family name Job family description Upper level job family ID Enabled or not Multilingual settings

| | |   
  
Create, update, and delete job level

Advanced

contact:job_level

| 

With this scope added, an app can create, update, and delete job level information within the range of contacts data it can access, including: Job level name Job level description Job level ranking Enabled or not Multilingual settings

| | |   
  
View job level list

Advanced

contact:job_level:readonly

| 

With this scope added, an app can view the job level list within the range of contacts data it can access, including: Job level name Job level description Job level ranking Enabled or not Multilingual settings

| | |   
  
Get job list

Advanced

contact:job_title:readonly

| 

This scope allows an app to access the job list in an organization.

| | |   
  
Obtain role information

Advanced

contact:role:readonly

| 

This scope allows an app to query roles. The app can obtain the organization's role list and role member list.

| | | 

[[API] Obtain a List of Role Members](/document/ukTMukTMukTM/uczMwUjL3MDM14yNzATN)[[API] Obtain a Role List](/document/ukTMukTMukTM/uYzMwUjL2MDM14iNzATN)  
  
Update unit information

Advanced

contact:unit

| 

Create, delete, and modify unit information or modify the binding relationship between a unit and a department. With this scope added, an app can create and modify unit, delete unit information, or modify the binding relationship between a department and a unit.

| | |   
  
Obtain unit information

Advanced

contact:unit:readonly

| 

Obtain unit information or the binding relationship between a unit and a department. With this scope added, an app can obtain the unit information, and the binding relationship between a department and a unit.

| | |   
  
Get user's seat information

Advanced

contact:user.assign_info:read

| 

This scope allows an app to query the information of seat assigned to a specified member, including: subscription_id: seat ID license_plan_key: seat value product_name: seat name i18n_name: seat name in other languages start_time: start time of seat validity end_time: end time of seat validity

| | | 

[[API] Obtain single user's information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/get)[[API] Get User List](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/list)[[API] Obtain multiple users' information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/batch)

View All  
  
Obtain user's basic information

Basic

contact:user.base:readonly

| 

This scope allows an app to access user's basic information. When the app calls the APIs for accessing user's information, the following basic information can be returned: name: User name en_name: User's English name avatar: User's avatar 

| | | 

[[API] Obtain Department User Details](/document/ukTMukTMukTM/uYzN3QjL2czN04iN3cDN)[[API] Obtain single user's information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/get)[[API] Modify user information in part](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/patch)

View All  
  
Obtain user's organization information

Advanced

contact:user.department:readonly

| 

This scope allows an app to access user's organizational structure information. When the app calls the APIs for accessing user's information, the following basic information can be returned: department_ids: ID of the user's department leader_user_id: ID of the user's direct manager orders: Order of the user within the department and among multiple departments

| | | 

[[API] Obtain Department User Details](/document/ukTMukTMukTM/uYzN3QjL2czN04iN3cDN)[[API] Obtain single user's information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/get)[[API] Modify user information in part](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/patch)

View All  
  
Obtain member's department path

Advanced

contact:user.department_path:readonly

| 

A single member can exist in multiple departments, and the chain from a single department to its root department at the top is called the department path. This path includes multilingual names and department IDs, which may change according to the related configurations in the admin console. With this scope added, an app can obtain a member's department path.

| | | 

[[API] Obtain single user's information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/get)[[API] Modify user information in part](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/patch)[[API] Create a user](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/create)

View All  
  
View member's dotted-line leader ID

Advanced

contact:user.dotted_line_leader_info.read

| 

This scope allows an app to retrieve the dotted-line leader ID of members.

| | | 

[[API] Obtain single user's information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/get)[[API] Modify user information in part](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/patch)[[API] Create a user](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/create)

View All  
  
Obtain user's email information

Advanced

contact:user.email:readonly

| 

This scope allows an app to access user's email. The user's email will be returned when the app calls the APIs for accessing user's information.

| | | 

[[API] Obtain Department User Details](/document/ukTMukTMukTM/uYzN3QjL2czN04iN3cDN)[[API] Obtain single user's information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/get)[[API] Modify user information in part](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/patch)

View All  
  
Obtain user's employment information

Advanced

contact:user.employee:readonly

| 

This scope allows an app to access user's employment information. When the app calls the APIs for accessing user's information, the following information can be returned: employee_no: Employee ID employee_type: Workforce type status: Status is_tenant_manager: Whether user is the tenant administrator join_time: Date of onboarding country: Country/region city: City work_station: Seat ID custom_attrs: Custom field enterprise_email: Business email job_title: Job title

| | | 

[[API] Obtain Department User Details](/document/ukTMukTMukTM/uYzN3QjL2czN04iN3cDN)[[API] Obtain single user's information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/get)[[API] Modify user information in part](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/patch)

View All  
  
Obtain user ID

Advanced

contact:user.employee_id:readonly

| 

When an app, with this scope added, calls APIs for accessing user's information, the user_id/employee_id field can be returned.

| | | 

[[API] Obtain Department User Details](/document/ukTMukTMukTM/uYzN3QjL2czN04iN3cDN)[[API] Obtain single user's information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/get)[[API] Obtain Department Details](/document/ukTMukTMukTM/uAzNz4CM3MjLwczM)

View All  
  
View member's Employee Number

Advanced

contact:user.employee_number:read

| 

With this scope added, an app can retrieve the Employee Number information (employee_no) of members when calling APIs for accessing user information.

| | | 

[[API] Obtain single user's information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/get)[[API] Modify user information in part](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/patch)[[API] Create a user](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/create)

View All  
  
Obtain user's gender

Advanced

contact:user.gender:readonly

| 

When an app, with this scope added, calls APIs for accessing user's information, the user's gender information can be returned.

| | | 

[[API] Obtain Department User Details](/document/ukTMukTMukTM/uYzN3QjL2czN04iN3cDN)[[API] Obtain single user's information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/get)[[API] Modify user information in part](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/patch)

View All  
  
Obtain user ID via email or mobile number

Advanced

contact:user.id:readonly

| 

This scope allows an app to call the API for obtaining user ID via email or mobile number. The app can query a user's open_id and user_id using their email address or mobile number.

| | | 

[[API] Get User IDs Using Email Addresses or Mobile Numbers](/document/ukTMukTMukTM/uUzMyUjL1MjM14SNzITN)[[API] Obtain user ID via email or mobile number](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/batch_get_id)  
  
View user's job family

Advanced

contact:user.job_family:readonly

| 

With this scope added, an app can view a user's job family by calling user info-related APIs. Job family information includes: Job family name Job family description Upper level job family ID Enabled or not Multilingual settings

| | | 

[[API] Obtain single user's information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/get)[[API] Modify user information in part](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/patch)[[API] Create a user](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/create)

View All  
  
View user's job level

Advanced

contact:user.job_level:readonly

| 

With this scope added, an app can view a user's job level information within the range of contacts data it can access, including: Job level name Job level description Job level ranking Enabled or not Multilingual settings

| | | 

[[API] Obtain single user's information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/get)[[API] Modify user information in part](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/patch)[[API] Create a user](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/create)

View All  
  
Obtain user's mobile number

Advanced

contact:user.phone:readonly

| 

When an app, with this scope added, calls APIs for accessing user' information, the user's mobile number can be returned.

| | | 

[[API] Obtain Department User Details](/document/ukTMukTMukTM/uYzN3QjL2czN04iN3cDN)[[API] Obtain single user's information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/get)[[API] Modify user information in part](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/patch)

View All  
  
Assign seat for user

Advanced

contact:user.subscription_ids:write

| 

This scope allows an app to assign a seat for a user when creating a member or restoring a deleted member. The data includes: subscription_ids: seat IDs assigned to members

| | | 

[[API] Obtain multiple users' information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/batch)[[Event] Contact Scope Updated](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/scope/events/updated)  
  
View member's geo location

Advanced

contact:user.user_geo

| 

This scope allows an app to view member's geo location.

| | | 

[[API] Obtain single user's information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/get)[[API] Modify user information in part](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/patch)[[API] Create a user](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/create)

View All  
  
Search users

Advanced

contact:user:search

| 

This scope allows an app to call the API for searching users. The app can search for other users in the organization as a user.

| | | 

[[API] Search Users](/document/ukTMukTMukTM/uMTM4UjLzEDO14yMxgTN)  
  
Get job location list

Advanced

contact:work_city:readonly

| 

This scope allows an app to access the job location list in an organization.

| | |   
  
Get seats information in tenant

Advanced

tenant:tenant.product_assign_info:read

| 

This scope allows an app to query seats to assign in a tenant.

| | | 

[[API] Obtain company assign information](/document/uAjLw4CM/ukTMukTMukTM/tenant-v2/tenant-product_assign_info/query)  
  
Messenger

| 

|  |  |   
  
Create, update, and delete app feed card

Advanced

im:app_feed_card:write

| 

This scope allows an app to create, update, and delete app feed cards.

| | | 

[[API] Update feed card button](/document/uAjLw4CM/ukTMukTMukTM/group/im-v2/chat_button/update)[[API] Create app feed card](/document/uAjLw4CM/ukTMukTMukTM/group/im-v2/app_feed_card/create)[[API] Update app feed card](/document/uAjLw4CM/ukTMukTMukTM/group/im-v2/app_feed_card-batch/update)

View All  
  
Query association between entity and tag

Advanced

im:biz_entity_tag_relation:read

| 

With this scope, an app can access the assignment relationship between assign or entities and tags. This feature is currently available only for groups.

| | |   
  
Assign or remove tag from entity

Advanced

im:biz_entity_tag_relation:write

| 

With this scope, an app can assign or remove tags it created from entities. This feature is currently available only for groups.

| | |   
  
Obtain and update group information

Basic

im:chat

| 

This scope allows an app to obtain or update group information, including: group name, group description, group avatar, group owner ID, group mode and type, visibility of system message notifying joining or leaving a group, posting permission of group members, group joining approval, and Tenant Key. If "Only group owner and group admin can edit group info" is enabled, the scope of "im:chat:operate_as_owner" (Update the information of groups created by app) needs to be added to update all group information.

| | | 

[[API] Obtain group member list](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-members/get)[[API] Create a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/create)[[API] Remove users or bots from a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-members/delete)

View All  
  
Subscribe to events related to accessing bot chat

Basic

im:chat.access_event.bot_p2p_chat:read

| 

With this scope added, an app can subscribe to events related to users accessing their chat with its bot.

| | |   
  
View group announcement

Advanced

im:chat.announcement:read

| 

This scope allows an app to view the announcement in the groups it is in.

| | | 

[[API] Obtain group announcement information](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-announcement/get)[[API] Obtain all the child blocks](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/document-docx/docx-v1/chat-announcement-block-children/get)[[API] Obtain the basic information of a group announcement](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/document-docx/docx-v1/chat-announcement/get)

View All  
  
Update group announcement

Advanced

im:chat.announcement:write_only

| 

This scope allows an app to update the announcement in the groups it is in.

| | | 

[[API] Update group announcement info](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-announcement/patch)[[API] Create blocks in group announcement](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/document-docx/docx-v1/chat-announcement-block-children/create)[[API] Batch update blocks in group announcement](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/document-docx/docx-v1/chat-announcement-block/batch_update)

View All  
  
View new-version group pin

Advanced

im:chat.chat_pins:read

| 

This scope allows an app to access messages pinned using the new-version Group Pin feature in a group.

| | |   
  
Manage new-version group pin

Advanced

im:chat.chat_pins:write_only

| 

This scope allows an app to pin or unpin messages and rearrange pinned messages via the new-version Group Pin feature in a group.

| | |   
  
Query linking relationship between collaboration plugin and group

Advanced

im:chat.collab_plugins:read

| 

This scope allows an app to query the linking relationship between collaboration plugins and groups.

| | |   
  
Create and remove linking relationship between collaboration plugin and group

Advanced

im:chat.collab_plugins:write_only

| 

This scope allows an app to create and remove the linking relationship between collaboration plugins and groups.

| | |   
  
Add and remove group admin

Advanced

im:chat.managers:write_only

| 

With this scope added, an app can designate or remove group admins in groups where the operator is the group owner.

| | | 

[[API] Specify group administrators](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-managers/add_managers)[[API] Delete group administrators](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-managers/delete_managers)  
  
Subscribe to events of bot joining and leaving group

Basic

im:chat.members:bot_access

| 

This scope allows an app to subscribe to events of its bot joining or leaving a group.

| | | 

[[Event] Bots added to a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-member-bot/events/added)[[Event] Bots removed from a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-member-bot/events/deleted)  
  
View group members

Advanced

im:chat.members:read

| 

This scope allows an app to view the information of members of the groups it is in.

| | | 

[[API] Obtain group member list](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-members/get)[[API] Determine whether a user or bot is in a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-members/is_in_chat)[[Event] Users join a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-member-user/events/added)

View All  
  
Add and remove group member

Advanced

im:chat.members:write_only

| 

This scope allows an app to add users or bots to groups, as well as remove them from groups.

| | | 

[[API] Remove users or bots from a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-members/delete)[[API] Users or bots join a group voluntarily](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-members/me_join)[[API] Add users or bots to a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-members/create)  
  
View group menu

Advanced

im:chat.menu_tree:read

| 

With this scope added, an app can view the chat menu of the groups it is in.

| | | 

[[API] Get chat menus](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-menu_tree/get)  
  
Manage group menu

Advanced

im:chat.menu_tree:write_only

| 

With this scope added, an app can add, delete, and rearrange items in the chat menu of the groups it is in.

| | | 

[[API] Add chat menu](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-menu_tree/create)[[API] Delete chat menu](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-menu_tree/delete)[[API] Patch chat menu item info](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-menu_item/patch)

View All  
  
View group posting permissions

Advanced

im:chat.moderation:read

| 

With this scope added, an app can view the posting permission settings of the groups it is in.

| | | 

[[API] Obtains the group member speech scopes](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-moderation/get)  
  
View tabs in group

Advanced

im:chat.tabs:read

| 

With this scope added, an app can view tabs in the groups it is in.

| | | 

[[API] Pull chat tabs](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-tab/list_tabs)  
  
Manage tabs in group

Advanced

im:chat.tabs:write_only

| 

With this scope added, an app can add, delete, update, and rearrange tabs in the groups it is in.

| | | 

[[API] Add chat tab](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-tab/create)[[API] Delete chat tab](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-tab/delete_tabs)[[API] Update chat tab](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-tab/update_tabs)

View All  
  
Manage group pin

Advanced

im:chat.top_notice:write_only

| 

This scope allows an app to update or remove messages clipped to top in the groups it is in.

| | | 

[[API] Update group pinning](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-top_notice/put_top_notice)[[API] Revoke group pinning](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-top_notice/delete_top_notice)  
  
View group widgets

Advanced

im:chat.widgets:read

| 

This scope allows an app to view widgets in the groups it is in.

| | |   
  
Manage group widgets

Advanced

im:chat.widgets:write_only

| 

This scope allows an app to add and delete widgets in the groups it is in.

| | |   
  
Create group

Advanced

im:chat:create

| 

This scope allows an app to create new groups.

| | | 

[[API] Create a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/create)  
  
Disband group

Advanced

im:chat:delete

| 

This scope allows an app to disband groups where the operator is the group owner.

| | | 

[[API] Delete a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/delete)  
  
Manage group posting permissions

Advanced

im:chat:moderation:write_only

| 

With this scope added, an app can manage the posting permission settings of the groups it is in.

| | | 

[[API] Updates group speech scopes](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-moderation/update)  
  
Update the information of groups created by app

Advanced

im:chat:operate_as_owner

| 

Update the information of a group created by the app, including: group name, group description, group avatar, group owner ID, group mode and type, visibility of system message notifying joining or leaving a group, posting permission of group members, group joining approval, and Tenant Key.

| | | 

[[API] Remove users or bots from a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-members/delete)[[API] Delete a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/delete)[[API] Add users or bots to a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-members/create)

View All  
  
View group information

Advanced

im:chat:read

| 

With this scope added, an app can update group information, including the group name and avatar.

| | | 

[[API] Obtain group information](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/get)[[API] Obtain groups where the user or bot is a member](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/list)[[API] Search for groups visible to a user or bot](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/search)

View All  
  
Obtain group information

Basic

im:chat:readonly

| 

With this scope added, an app can get the following group information: group name, group description, group avatar, group owner ID, group mode and type, visibility of system message notifying joining or leaving a group, posting permission of group members, group joining approval, and Tenant Key.

| | | 

[[API] Obtain group member list](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-members/get)[[API] Determine whether a user or bot is in a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-members/is_in_chat)[[API] Obtain group announcement information](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-announcement/get)

View All  
  
Update group information

Advanced

im:chat:update

| 

With this scope added, an app can update group information, including the group name, avatar, and settings.

| | | 

[[API] Update group information](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/update)  
  
Activate instant notification capability

Advanced

im:datasync.feed_card.time_sensitive:write

| 

The instant notification capability is a feature provided by the client in the feed list that offers a strong reminder. With this scope added, an app can promptly reach users with important notifications or tasks. By invoking the instant notification feature, group or bot chats can be prioritized and displayed at the top of the feed list. Users can easily address important tasks by opening the homepage of the client software.

| | | 

[[API] Instant reminder](/document/uAjLw4CM/ukTMukTMukTM/group/im-v2/feed_card/patch)  
  
Read and send messages in private and group chats

Basic

im:message

| 

This scope allows a bot to: Send private messages to users within the app's availability range Send group messages to a group to which the bot has been added Receive all private messages sent by users to the bot Note: 1\. To obtain chat history of the group to which the bot has been added, please request to add the scope "im:message.group_msg" (Read all messages in associated group chat) 2\. To subscribe to message events where users @mention the bot in a group chat, please request the scope "im:message.group_at_msg" (Read group chat messages mentioning the bot)

| | | 

[[API] Update the message card sent by the app](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/patch)[[API] Obtain the content of the specified message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/get)[[API] Get chat history](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/list)

View All  
  
Obtain group messages mentioning the bot

Basic

im:message.group_at_msg:readonly

| 

Receive messages mentioning the bot by users in a group chat.

| | | 

[[Event] Receive message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/events/receive)  
  
Read all messages in associated group chat (sensitive scope)

Advanced

im:message.group_msg

| 

This scope allows an app to receive all message events in a group chat to which its bot has been added. For event types, view the developer documentation "Message received" on Feishu Open Platform.

| | | 

[[Event] Receive message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/events/receive)  
  
Obtain private messages sent to the bot

Basic

im:message.p2p_msg:readonly

| 

Receive messages sent to the bot by users in private chats.

| | | 

[[Event] Receive message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/events/receive)  
  
View pinned message

Basic

im:message.pins:read

| 

This scope allows an app to view pinned messages.

| | | 

[[API] Get pins in group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/pin/list)  
  
Pin and unpin message

Basic

im:message.pins:write_only

| 

This scope allows an app to pin and unpin messages.

| | | 

[[API] Unpin a message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/pin/delete)[[API] Pin a message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/pin/create)  
  
View message reaction

Basic

im:message.reactions:read

| 

This scope allows an app to read the emoji reactions on a message it can access.

| | | 

[[API] List message reactions](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message-reaction/list)[[Event] Delete a reaction for a message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message-reaction/events/deleted)[[Event] Add a reaction for a message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message-reaction/events/created)  
  
Send and delete message reaction

Basic

im:message.reactions:write_only

| 

This scope allows an app to send and delete emoji reactions on messages.

| | | 

[[API] Add a reaction for a message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message-reaction/create)[[API] Delete a reaction for a message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message-reaction/delete)  
  
Send Buzz in app

Advanced

im:message.urgent

| 

Send in-app Buzz. The buzzed user will receive a permanent strong reminder of the message in the app.

| | | 

[[API] Send buzz messages in apps](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/urgent_app)  
  
修改消息加急状态

Advanced

im:message.urgent.status:write

| 

修改消息加急状态

| | |   
  
Send Buzz by phone call

Advanced

im:message.urgent:phone

| 

Send Buzz by phone call. The buzzed user will receive a reminder via phone call. Urgent SMS and phone calls generated through the API will consume the Buzz quota of the company. Please call it with caution. The remaining quota can be viewed in "Feishu Admin > Billing > Equity".

| | |   
  
Send Buzz by SMS message

Advanced

im:message.urgent:sms

| 

Send Buzz by SMS message. The buzzed user will receive a reminder via SMS message. Urgent SMS and phone calls generated through the API will consume the Buzz quota of the company. Please call it with caution. The remaining quota can be viewed in "Feishu Admin > Billing > Equity".

| | |   
  
Read messages in private and group chats

Basic

im:message:readonly

| 

Obtain information about a message, including: message ID, root message ID, parent message ID, message type, timestamp of message generation, timestamp of message update, whether message is withdrawn, whether message is updated, group of the message, sender, message content, ID list of @mentioned users or bots, ID of upper-level messages of merged and forwarded messages, and resource type of messages.

| | | 

[[API] Obtain the content of the specified message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/get)[[API] Get chat history](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/list)[[API] Obtain resource files in messages](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message-resource/get)

View All  
  
Recall message

Basic

im:message:recall

| 

This scope allows an app to recall messages it has sent within a certain time period.

| | | 

[[API] Recall message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/delete)  
  
Send messages as an app

Basic

im:message:send_as_bot

| 

Use bot to send messages to users in private or group chats, and send messages in the form of text, rich text, image, file, interactive message card, video, audio, and emoji. For available message types, view the developer documentation "Send message content introduction" on Feishu Open Platform.

| | | 

[[API] Send Image Message](/document/ukTMukTMukTM/uIDMxEjLyATMx4iMwETM)[[API] Send Share Group Message](/document/ukTMukTMukTM/ucjMxEjL3ITMx4yNyETM)[[API] Send Text Message](/document/ukTMukTMukTM/uUjNz4SN2MjL1YzM)

View All  
  
Send batch messages to members from one or more departments

Advanced

im:message:send_multi_depts

| 

Send messages to users of a department or multiple departments in batches. Send messages in the form of text, rich text, image, file, interactive message card, video, audio, and emoji. For available message types, view the developer documentation "Send message content introduction" on Feishu Open Platform.

| | | 

[[API] Query the number of pushers and readers of batch messages](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/batch_message/read_user)[[API] Recall messages in batches](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/batch_message/delete)[[API] Query the overall progress of a batch message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/batch_message/get_progress)  
  
Send batch messages to multiple users

Basic

im:message:send_multi_users

| 

Send messages to multiple users in batches. Send messages in the form of text, rich text, image, file, interactive message card, video, audio, and emoji. For available message types, view the developer documentation "Send message content introduction" on Feishu Open Platform.

| | | 

[[API] Query the number of pushers and readers of batch messages](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/batch_message/read_user)[[API] Recall messages in batches](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/batch_message/delete)[[API] Query the overall progress of a batch message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/batch_message/get_progress)  
  
Send specified template system message

Advanced

im:message:send_sys_msg

| 

With this scope added, an app can send specified template system messages using tenant_access_token.

| | |   
  
Update message

Basic

im:message:update

| 

This scope allows an app to update messages it has sent within a certain time period.

| | | 

[[API] Update the message card sent by the app](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/patch)[[API] Edit message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/update)  
  
Read and upload images or other files

Advanced

im:resource

| 

Upload images in JPEG, PNG, WEBP formats through the API for image uploading, or upload videos, audio, and common types of files through the API for file uploading.

| | | 

[[API] Upload image](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/image/create)[[API] Upload file](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/file/create)  
  
Retrieve tag information

Advanced

im:tag:read

| 

With this scope, an app can query tag details using their IDs, supporting batch queries. This information includes default names, names in different languages, as well as creation and modification times.

| | |   
  
Update tag information

Advanced

im:tag:write

| 

With this scope, an app can update tag details based on their IDs. This information includes default names and names in different languages.

| | |   
  
Update URL preview

Advanced

im:url_preview.update

| 

This scope allows an app to call the API for updating URL preview.

| | |   
  
View user agent information of client

Basic

im:user_agent:read

| 

This scope enables an app to retrieve the user agent information of the client, such as the operating system and version, browser and version, browser rendering engine, client version, client language, etc.

| | |   
  
Calendar

| 

|  |  |   
  
Update calendar and event information

Advanced

calendar:calendar

| 

Obtain access to all calendar APIs, including user access control, calendar, event, event participants, group members of the event participants, busy/free, time-off, calendar settings, and Exchange account connection.

| | | 

[[API] Create ACL](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-acl/create)[[API] Obtain the ACL](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-acl/list)[[API] Delete Event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event/delete)

View All  
  
Add member to calendar ACL

Advanced

calendar:calendar.acl:create

| 

This scope allows an app to add members to the ACL of calendars.

| | | 

[[API] Create ACL](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-acl/create)  
  
Remove member from calendar ACL

Advanced

calendar:calendar.acl:delete

| 

This scope allows an app to remove members from the ACL of calendars.

| | | 

[[API] Delete ACL](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-acl/delete)  
  
Read calendar ACL

Advanced

calendar:calendar.acl:read

| 

This scope allows an app to read the ACL of calendars.

| | | 

[[API] Obtain the ACL](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-acl/list)[[API] Subscribe ACL Event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-acl/subscription)[[API] Unsubscribe ACL Event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-acl/unsubscription)

View All  
  
Create event

Advanced

calendar:calendar.event:create

| 

This scope allows an app to create calendar events.

| | | 

[[API] Create event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event/create)  
  
Delete event

Advanced

calendar:calendar.event:delete

| 

This scope allows an app to delete calendar events.

| | | 

[[API] Delete Event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event/delete)  
  
Read event

Advanced

calendar:calendar.event:read

| 

With this scope added, an app can read the information of calendar events, including event details and participant lists.

| | | 

[[API] Search Event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event/search)[[API] Obtain event invitee list](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event-attendee/list)[[API] Get Event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event/get)

View All  
  
Reply to event

Advanced

calendar:calendar.event:reply

| 

This scope allows an app to reply to calendar events.

| | |   
  
Update event

Advanced

calendar:calendar.event:update

| 

This scope allows an app to modify calendar events, including editing event details, adding or removing participants, creating meeting groups, and removing the linking relationship between meeting groups and events.

| | | 

[[API] Delete event invitees](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event-attendee/batch_delete)[[API] Update Event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event/patch)[[API] Create event invitees](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event-attendee/create)

View All  
  
View availability in calendar

Advanced

calendar:calendar.free_busy:read

| 

This scope allows an app to view members' availability in their calendar.

| | | 

[[API] Query availability of the primary calendar](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/freebusy/list)  
  
Create calendar

Advanced

calendar:calendar:create

| 

This scope allows an app to create calendars.

| | | 

[[API] Create a shared calendar](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar/create)  
  
Delete calendar

Advanced

calendar:calendar:delete

| 

This scope allows an app to delete calendars.

| | | 

[[API] Delete shared calendar](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar/delete)  
  
View calendar

Advanced

calendar:calendar:read

| 

This scope allows an app to read the information of calendars.

| | | 

[[API] Search Calendar](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar/search)[[API] Query calendar information](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar/get)[[API] Subscribe Calendar Changes ](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar/subscription)

View All  
  
Obtain calendar, event, and availability information

Basic

calendar:calendar:readonly

| 

Obtain permissions of only APIs for reading data, namely APIs called to: obtain access control list, obtain calendar, obtain calendar list, obtain event, obtain event list, obtain event participant list, obtain event participant group member list, query busy/free status, and query status of Exchange account connection.

| | | 

[[API] Obtain the ACL](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-acl/list)[[API] Query availability of the primary calendar](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/freebusy/list)[[API] Subscribe ACL Event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-acl/subscription)

View All  
  
Subscribe to and unsubscribe from calendar

Advanced

calendar:calendar:subscribe

| 

This scope allows an app to subscribe to and unsubscribe from calendars.

| | | 

[[API] Subscribe Calendar](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar/subscribe)[[API] Unsubscribe Calendar](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar/unsubscribe)  
  
Update calendar

Advanced

calendar:calendar:update

| 

This scope allows an app to update calendars.

| | | 

[[API] Update calendar information](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar/patch)  
  
Connect to Exchange server

Advanced

calendar:exchange.bindings:create

| 

This scope allows an app to connect to the Exchange server.

| | | 

[[API] Bind Exchange account to Lark account](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/exchange_binding/create)  
  
Disconnect from Exchange server

Advanced

calendar:exchange.bindings:delete

| 

This scope allows an app to disconnect from the Exchange server.

| | | 

[[API] Unbind the Exchange account](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/exchange_binding/delete)  
  
Read connection to Exchange server

Advanced

calendar:exchange.bindings:read

| 

This scope allows an app to read the connection to the Exchange server.

| | | 

[[API] Query the binding status of the Exchange account](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/exchange_binding/get)  
  
Generate CalDAV configuration

Advanced

calendar:settings.caldav:create

| 

This scope allows an app to generate CalDAV configuration details. CalDAV is a widely-used standard protocol for accessing and managing calendar data across different operating systems. With this scope, the app can create a CalDAV account and credentials for the current user, allowing the user to synchronize their calendar information from the app to their local device's calendar.

| | | 

[[API] Generate CalDAV configuration](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/setting/generate_caldav_conf)  
  
Read WorkHour configurations

Advanced

calendar:settings.workhour:read

| 

This scope allows an app to read WorkHour configurations.

| | |   
  
Create leave event

Advanced

calendar:time_off:create

| 

This scope allows an app to create leave events.

| | | 

[[API] Create Timeoff Event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/timeoff_event/create)  
  
Delete leave event

Advanced

calendar:time_off:delete

| 

This scope allows an app to delete leave events.

| | | 

[[API] Delete Timeoff Event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/timeoff_event/delete)  
  
Create or delete time off event

Advanced

calendar:timeoff

| 

Time-off is a special event. Once a time-off event is created, it will be displayed in both member's calendar and bio. Developers can call this API to sync the user's time-off status to member's calendar and bio. Deleting a time-off event will also delete the time-off status in member's bio.

| | | 

[[API] Create Timeoff Event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/timeoff_event/create)[[API] Delete Timeoff Event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/timeoff_event/delete)  
  
Docs

| 

|  |  |   
  
View, comment, edit and manage Base

Advanced

bitable:app

| 

This scope allows an app to perform the following operations within the access range of Base: Add, delete, and modify a record Add, delete, and modify a column Add, delete, and modify a view Add, delete, and modify a data sheet Add, delete, and modify permissions granted within Base

| | | 

[[API] Upload Media](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/media/upload_all)[[API] Multipart Upload Media (Prepare)](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/media/upload_prepare)[[API] Multipart Upload Media (Upload)](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/media/upload_part)

View All  
  
View, comment, and export Base

Advanced

bitable:app:readonly

| 

This scope allows an app to perform the following operations within the access range of Base: View the content and configurations of data sheets, views, records, and fields of Base View comments on each record of Base Export data of all sheets in Base

| | | 

[[API] Get Temporary Download URL of Media](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/media/batch_get_tmp_download_url)[[API] Download Media](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/media/download)[[API] List Views](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-view/list)

View All  
  
Create board node

Advanced

board:whiteboard:node:create

| 

This scope allows an app to create nodes in a board.

| | |   
  
Delete board node

Advanced

board:whiteboard:node:delete

| 

This scope allows an app to delete nodes in a board.

| | |   
  
View board node

Advanced

board:whiteboard:node:read

| 

This scope allows an app to view nodes in a board.

| | | 

[[API] list nodes](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/board-v1/whiteboard-node/list)[[API] whiteboard image](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/board-v1/whiteboard/download_as_image)  
  
Update board node

Advanced

board:whiteboard:node:update

| 

This scope allows an app to update nodes in a board.

| | |   
  
View, comment, edit, and manage Docs

Advanced

docs:doc

| 

This scope allows an app to perform the following operations within the access range of Docs: Add, delete, and modify Docs Add, delete, and modify Docs content Add, delete, and modify permissions granted within Docs Note: This scope contains all the permissions of "docs:doc:readonly" (View, comment, and export Docs).

| | | 

[[API] Obtain sheet meta info in doc](/document/ukTMukTMukTM/uADOzUjLwgzM14CM4MTN)[[API] Querying if a Collaborator Has a Specific Permission](/document/ukTMukTMukTM/uYzN3UjL2czN14iN3cTN)[[API] Obtain Document Content](/document/ukTMukTMukTM/ukzNzUjL5czM14SO3MTN)

View All  
  
View, comment, and export Docs

Advanced

docs:doc:readonly

| 

This scope allows an app to perform the following operations within the access range of Docs: Obtain Docs content

| | | 

[[API] Obtain sheet meta info in doc](/document/ukTMukTMukTM/uADOzUjLwgzM14CM4MTN)[[API] Querying if a Collaborator Has a Specific Permission](/document/ukTMukTMukTM/uYzN3UjL2czN14iN3cTN)[[API] Obtain Document Content](/document/ukTMukTMukTM/ukzNzUjL5czM14SO3MTN)

View All  
  
Add and reply to comment in document

Advanced

docs:document.comment:create

| 

This scope allows an app to add and reply to comments in documents.

| | | 

[[API] Add a Global Comment](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file-comment/create)  
  
Get comments in document

Advanced

docs:document.comment:read

| 

With this scope, an app can retrieve comments and their replies from a specified document.

| | | 

[[API] Get Document Comments in Pages](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file-comment/list)[[API] Get a Global Comment](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file-comment/get)[[API] Batch Query Comments](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file-comment/batch_query)

View All  
  
Modify comment in document

Advanced

docs:document.comment:update

| 

This scope allows an app to edit the content and status of comments in documents.

| | | 

[[API] Update Reply](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file-comment-reply/update)[[API] Solve or Restore a Comment](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file-comment/patch)  
  
Reply, edit, delete comment in document

Advanced

docs:document.comment:write_only

| 

With this scope added, an app can perform the following actions in documents it can access: Post comment Delete reply to comment Modify reply to comment Modify comment status

| | | 

[[API] Delete Reply](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file-comment-reply/delete)[[API] Add a Global Comment](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file-comment/create)[[API] Update Reply](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file-comment-reply/update)

View All  
  
View document content

Advanced

docs:document.content:read

| 

This scope allows an app to retrieve content in documents it can access, including texts and tables therein.

| | | 

[[API] Get docs content](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/docs-v1/content/get)  
  
Download image and file in document

Advanced

docs:document.media:download

| 

With this scope added, an app can download images and files in documents.

| | | 

[[API] Get Temporary Download URL of Media](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/media/batch_get_tmp_download_url)[[API] Download Media](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/media/download)  
  
Upload image and file to document

Advanced

docs:document.media:upload

| 

With this scope added, an app can upload images and files to documents.

| | | 

[[API] Upload Media](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/media/upload_all)[[API] Multipart Upload Media (Prepare)](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/media/upload_prepare)[[API] Multipart Upload Media (Upload)](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/media/upload_part)

View All  
  
Subscribe to document and update subscription status

Advanced

docs:document.subscription

| 

With this scope, an app can subscribe to a specified document, and also update the subscription status of the document. A "subscription" in this context refers to following updates or comments in a document.

| | | 

[[API] update subscription status](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file-subscription/patch)[[API] Create Subscription](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file-subscription/create)  
  
Get subscription status of document

Advanced

docs:document.subscription:read

| 

This scope allows an app to retrieve the subscription status of a specified document.

| | | 

[[API] Get subscription status](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file-subscription/get)  
  
Duplicate document

Advanced

docs:document:copy

| 

This scope allows an app to creating copies of a specified document.

| | | 

[[API] Copy File](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file/copy)  
  
Export document

Advanced

docs:document:export

| 

With this scope added, an app can export documents.

| | | 

[[API] get export task result](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/export_task/get)[[API] download export file](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/export_task/download)[[API] Create an export task](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/export_task/create)  
  
View and create document import task

Advanced

docs:document:import

| 

With this scope, an app can create document import tasks, and monitor the execution status of specified import tasks.

| | | 

[[API] Create Import Task](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/import_task/create)[[API] Query import task result](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/import_task/get)  
  
Receive document delete event

Advanced

docs:event.document_deleted:read

| 

With this scope added, an app can receive delete event notifications for subscribed documents.

| | | 

[[Event] File Deleted Completely](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/event/file-deleted-completely)[[Event] Delete file to trash can](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/event/delete-file-to-trash-can)  
  
Receive document edit event

Advanced

docs:event.document_edited:read

| 

With this scope added, an app can receive edit event notifications for subscribed documents.

| | | 

[[Event] File Title Update](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/event/file-title-update)[[Event] File Edited](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/event/file-edited)  
  
Receive document open event

Advanced

docs:event.document_opened:read

| 

With this scope added, an app can receive open event notifications for subscribed documents.

| | | 

[[Event] File Read](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/event/file-read)  
  
Subscribe to document-related events

Advanced

docs:event:subscribe

| 

This scope allows an app to subscribe to various notification events for specified documents, check event subscription status, and cancel event subscriptions.

| | | 

[[API] Subscribe to Events](/document/ukTMukTMukTM/uUTNzUjL1UzM14SN1MTN/events)[[API] Subscribe Docs events](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file/subscribe)  
  
View, add, update, and delete document collaborators

Advanced

docs:permission.member

| 

This scope allows an app to view, add, update, and delete collaborators of documents in Docs.

| | |   
  
Verify user's access to document

Advanced

docs:permission.member:auth

| 

With this scope added, an app can verify if the current user has permission for documents or wiki space nodes.

| | |   
  
Add document collaborator

Advanced

docs:permission.member:create

| 

With this scope added, an app can grant users the permission for documents or wiki space nodes.

| | | 

[[API] Add permissions](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/permission-member/create)  
  
Remove document collaborator

Advanced

docs:permission.member:delete

| 

With this scope added, an app can remove users' collaborator permission for documents or wiki space nodes.

| | | 

[[API] DeletePermissionMember](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/permission-member/delete)  
  
View document collaborators (legacy version)

Advanced

docs:permission.member:readonly

| 

This scope allows an app to retrieve the collaborator list of documents in Docs.

| | |   
  
Get document collaborators

Advanced

docs:permission.member:retrieve

| 

With this scope added, an app can view the list of collaborators for documents or wiki space nodes.

| | | 

[[Event] File Collaborator Add](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/event/file-collaborator-add)[[Event] File Collaborator Remove](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/event/file-collaborator-remove)  
  
Transfer ownership of document

Advanced

docs:permission.member:transfer

| 

With this scope added, an app can transfer the ownership of documents or wiki space nodes.

| | |   
  
Update collaborator permission of document

Advanced

docs:permission.member:update

| 

With this scope added, an app can modify users' collaborator permission for documents or wiki space nodes.

| | | 

[[API] UpdatePermissionMember](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/permission-member/update)  
  
View and update document permission settings

Advanced

docs:permission.setting

| 

With this scope added, an app can view and update document permission settings in Docs, including if the documents are allowed to be shared outside the organization, link sharing settings, and who can comment.

| | |   
  
Query permission settings of document

Advanced

docs:permission.setting:read

| 

With this scope added, an app can query the permission settings of documents or wiki space nodes.

| | |   
  
View document permission settings

Advanced

docs:permission.setting:readonly

| 

This scope allows an app to retrieve the permission settings of documents in Docs.

| | |   
  
Modify permission settings of document

Advanced

docs:permission.setting:write_only

| 

With this scope added, an app can modify the permission settings of documents or wiki space nodes.

| | | 

[[API] Update document sharing settings](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/permission-public/patch)  
  
Create and edit upgraded Docs

Advanced

docx:document

| 

This scope allows an app to do the following within the permitted access: Create upgraded Docs Add, delete, modify and query content in upgraded Docs Note: This scope includes all permissions granted by "docx:document:readonly" (View upgraded Docs).

| | | 

[[API] Create Block](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/document-docx/docx-v1/document-block-children/create)[[API] Update Block](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/document-docx/docx-v1/document-block/patch)[[API] Batch Update Blocks](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/document-docx/docx-v1/document-block/batch_update)

View All  
  
文本内容转换为云文档块

Advanced

docx:document.block:convert

| 

文本内容转换为云文档块

| | | 

[[API] Convert To Blocks](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/document-docx/docx-v1/document/convert)  
  
Create upgraded Docs

Advanced

docx:document:create

| 

With this scope added, an app can create Docs in My Space.

| | | 

[[API] Create Document](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/document-docx/docx-v1/document/create)  
  
View upgraded Docs

Advanced

docx:document:readonly

| 

This scope allows an app to do the following within the permitted access: View upgraded Docs

| | | 

[[API] Query Document](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/document-docx/docx-v1/document/get)[[API] Query Document Raw Content](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/document-docx/docx-v1/document/raw_content)[[API] Query All Blocks](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/document-docx/docx-v1/document-block/list)

View All  
  
View, comment, edit, and manage all files in My Space

Advanced

drive:drive

| 

This scope allows an app to perform the following operations within the access range of Docs: Add, delete, and modify a file Add, delete, and modify file content Add, delete, and modify permissions related to a file Note: This scope contains all the permissions of ""drive:drive:readonly" (View, comment, and download all files in Docs).

| | | 

[[API] Query Import Results](/document/ukTMukTMukTM/uETO2YjLxkjN24SM5YjN)[[API] Obtain sheet meta info in doc](/document/ukTMukTMukTM/uADOzUjLwgzM14CM4MTN)[[API] Querying if a Collaborator Has a Specific Permission](/document/ukTMukTMukTM/uYzN3UjL2czN14iN3cTN)

View All  
  
View the metadata of files in My Space

Advanced

drive:drive.metadata:readonly

| 

This scope allows an app to perform the following operations within the access range of Docs: View the metadata of a file, including token, type, title, owner, etc.

| | | 

[[API] Get Document Sharing Settings V2](/document/ukTMukTMukTM/uITM3YjLyEzN24iMxcjN)[[API] Obtain Document Meta](/document/ukTMukTMukTM/uczN3UjL3czN14yN3cTN)[[API] Get Folder Meta](/document/ukTMukTMukTM/uAjNzUjLwYzM14CM2MTN)

View All  
  
Search files in My Space

Advanced

drive:drive.search:readonly

| 

This scope allows an app to perform the following operations within the access range of Docs: View the list of all Docs and files that meet the search conditions and the metadata of files

| | | 

[[API] Document Search](/document/ukTMukTMukTM/ugDM4UjL4ADO14COwgTN)  
  
View, comment, and download all files in My Space

Advanced

drive:drive:readonly

| 

This scope allows an app to perform the following operations within the access range of Docs: Obtain file content Comment file content Save file content

| | | 

[[API] Obtain sheet meta info in doc](/document/ukTMukTMukTM/uADOzUjLwgzM14CM4MTN)[[API] Querying if a Collaborator Has a Specific Permission](/document/ukTMukTMukTM/uYzN3UjL2czN14iN3cTN)[[API] Obtain Document Content](/document/ukTMukTMukTM/ukzNzUjL5czM14SO3MTN)

View All  
  
View, create, and delete document versions

Advanced

drive:drive:version

| 

This scope allows an app to view, create, and delete document versions.

| | | 

[[API] Create document version](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file-version/create)[[API] Delete document version](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file-version/delete)[[API] Get document version](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file-version/get)

View All  
  
View document versions

Advanced

drive:drive:version:readonly

| 

This scope allows an app to view document versions.

| | | 

[[API] Get document version](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file-version/get)[[API] List document version](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file-version/list)  
  
Export Docs documents

Advanced

drive:export:readonly

| 

This scope allows an app to export Docs documents.

| | | 

[[API] get export task result](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/export_task/get)[[API] download export file](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/export_task/download)[[API] Create an export task](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/export_task/create)  
  
Upload and download files to My Space

Advanced

drive:file

| 

This scope allows an app to perform the following operations within the access range of Docs: Upload files to My Space Save file content

| | | 

[[API] Querying if a Collaborator Has a Specific Permission](/document/ukTMukTMukTM/uYzN3UjL2czN14iN3cTN)[[API] Get Document Sharing Settings V2](/document/ukTMukTMukTM/uITM3YjLyEzN24iMxcjN)[[API] Obtain a Collaborator List](/document/ukTMukTMukTM/uATN3UjLwUzN14CM1cTN)

View All  
  
View the likes information of document

Advanced

drive:file.like:readonly

| 

With this scope added, an app can perform the following actions on documents it can access in the cloud space: \- Get the list of users who have liked a particular document

| | |   
  
View document security level label

Advanced

drive:file.meta.sec_label.read_only

| 

Organization administrators can set different security levels for documents and define permissions corresponding to each level. With this scope, an app can view documents' security level labels. In the response data of "Obtain metadata" API, the value of "sec_label_name" field is the security level label name. The scope is available to custom apps only.

| | | 

[[API] Obtain Metadata](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/meta/batch_query)  
  
Download file in My Space

Advanced

drive:file:download

| 

With this scope added, an app can download specified files from My Space and save them locally.

| | | 

[[API] Download Files](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file/download)  
  
View and download files in My Space

Advanced

drive:file:readonly

| 

This scope allows an app to perform the following operations within the access range of Docs: Obtain file content Save file content

| | | 

[[API] Querying if a Collaborator Has a Specific Permission](/document/ukTMukTMukTM/uYzN3UjL2czN14iN3cTN)[[API] Get Document Sharing Settings V2](/document/ukTMukTMukTM/uITM3YjLyEzN24iMxcjN)[[API] Obtain a Collaborator List](/document/ukTMukTMukTM/uATN3UjLwUzN14CM1cTN)

View All  
  
Upload file

Advanced

drive:file:upload

| 

This scope allows an app to upload local files into a specified folder in My Space.

| | | 

[[API] Multipart Upload Files (Upload)](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file/upload_part)[[API] Multipart Upload Files (Finish)](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file/upload_finish)[[API] Upload Files](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file/upload_all)

View All  
  
Get document's view history

Advanced

drive:file:view_record:readonly

| 

This scope allows an app to get documents' view history, including user ID, user's most recent view time, username, and user's avatar URL.

| | |   
  
View, comment, edit, and manage Sheets

Advanced

sheets:spreadsheet

| 

This scope allows an app to perform the following operations within the access range of Sheets: Add, delete, and modify Sheets Add, delete and modify row and column data Add, delete, and modify images over cell and filter view Add, delete, and modify permissions granted within Sheets Note: This scope contains all the permissions of "sheets:spreadsheet:readonly" (View, comment, and export Sheets).

| | | 

[[API] Query Import Results](/document/ukTMukTMukTM/uETO2YjLxkjN24SM5YjN)[[API] Querying if a Collaborator Has a Specific Permission](/document/ukTMukTMukTM/uYzN3UjL2czN14iN3cTN)[[API] Write Data to a Single Range](/document/ukTMukTMukTM/uAjMzUjLwIzM14CMyMTN)

View All  
  
Query metadata of spreadsheet

Advanced

sheets:spreadsheet.meta:read

| 

With this scope added, an app can access the metadata of spreadsheets, including title, URL, owner, etc.

| | |   
  
Modify metadata of spreadsheet

Advanced

sheets:spreadsheet.meta:write_only

| 

With this scope added, an app can modify the metadata of spreadsheets.

| | |   
  
Create spreadsheet

Advanced

sheets:spreadsheet:create

| 

With this scope added, an app can create spreadsheets in My Space.

| | | 

[[API] Create Spreadsheet](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/sheets-v3/spreadsheet/create)  
  
View spreadsheet

Advanced

sheets:spreadsheet:read

| 

With this scope added, an app can perform the following actions in spreadsheets it can access: View the structure and content of spreadsheets

| | | 

[[API] Find cells](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/sheets-v3/spreadsheet-sheet/find)[[API] Obtain Floating Image](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/sheets-v3/spreadsheet-sheet-float_image/get)[[API] Query Filter View](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/sheets-v3/spreadsheet-sheet-filter_view/query)

View All  
  
View, comment, and export Sheets

Advanced

sheets:spreadsheet:readonly

| 

This scope allows an app to perform the following operations within the access range of Sheets: View the content and configurations of spreadsheets, views, records, and fields of Sheets View comments on each row of a spreadsheet Export data of all sheets in a spreadsheet

| | | 

[[API] Querying if a Collaborator Has a Specific Permission](/document/ukTMukTMukTM/uYzN3UjL2czN14iN3cTN)[[API] Reading Multiple Ranges](/document/ukTMukTMukTM/ukTMzUjL5EzM14SOxMTN)[[API] Obtain Spreadsheet Metadata](/document/ukTMukTMukTM/uETMzUjLxEzM14SMxMTN)

View All  
  
Edit spreadsheet

Advanced

sheets:spreadsheet:write_only

| 

With this scope added, an app can perform the following actions in spreadsheets it can access: Add, delete, and update the structure of spreadsheets Add, delete, and update the content of spreadsheets

| | | 

[[API] Create Filter Condition](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/sheets-v3/spreadsheet-sheet-filter_view-condition/create)[[API] Create Filter View](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/sheets-v3/spreadsheet-sheet-filter_view/create)[[API] Delete Filter Condition](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/sheets-v3/spreadsheet-sheet-filter_view-condition/delete)

View All  
  
Subscribe to file-related events under folder

Advanced

space:document.event:read

| 

This scope allows an app to subscribe to file-related events under a folder. Currently, only the "file created" event is supported.

| | |   
  
Delete folder and document in My Space

Advanced

space:document:delete

| 

This scope allows an app to delete specified folders and documents in My Space.

| | | 

[[API] Delete File/Folder](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file/delete)  
  
Move folder and document in My Space

Advanced

space:document:move

| 

This scope allows an app to move specified folders and documents in My Space.

| | | 

[[API] Move File/Folder](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file/move)  
  
Get document list in My Space folder

Advanced

space:document:retrieve

| 

With this scope, an app can access the document list located in a specified My Space folder. This information includes document titles, links, owners, etc.

| | | 

[[API] List items in folder](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file/list)  
  
Create document shortcut

Advanced

space:document:shortcut

| 

This scope allows an app to create shortcuts for specified documents.

| | |   
  
Create folder in My Space

Advanced

space:folder:create

| 

This scope allows an app to create folders in My Space.

| | |   
  
Add wiki space member

Advanced

wiki:member:create

| 

With this scope added, an app can add members to wiki spaces.

| | | 

[[API] Add Wiki space members](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/wiki-v2/space-member/create)  
  
View wiki space member list

Advanced

wiki:member:retrieve

| 

With this scope added, an app can view wiki space members.

| | |   
  
Update wiki space member

Advanced

wiki:member:update

| 

With this scope added, an app can update wiki space members.

| | | 

[[API] Delete Wiki space members](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/wiki-v2/space-member/delete)  
  
Create wiki space node copy

Advanced

wiki:node:copy

| 

With this scope added, an app can create copies of wiki space nodes.

| | | 

[[API] Create a node copy](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/wiki-v2/space-node/copy)  
  
Create wiki space node

Advanced

wiki:node:create

| 

With this scope added, an app can create nodes in wiki spaces.

| | | 

[[API] Create node](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/wiki-v2/space-node/create)  
  
Move wiki space node

Advanced

wiki:node:move

| 

With this scope added, an app can move nodes in wiki spaces.

| | | 

[[API] Move node](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/wiki-v2/space-node/move)[[API] Add an existing document to Wiki space](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/wiki-v2/space-node/move_docs_to_wiki)  
  
View wiki space node information

Advanced

wiki:node:read

| 

With this scope added, an app can view the information of wiki space nodes.

| | | 

[[API] Get Wiki node information](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/wiki-v2/space/get_node)  
  
View wiki space node list

Advanced

wiki:node:retrieve

| 

With this scope added, an app can view the node list of wiki spaces.

| | | 

[[API] Get the list of child nodes](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/wiki-v2/space-node/list)  
  
Update wiki space node information

Advanced

wiki:node:update

| 

With this scope added, an app can update the information of nodes in wiki spaces.

| | | 

[[API] Update title](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/wiki-v2/space-node/update_title)  
  
View wiki space settings

Advanced

wiki:setting:read

| 

With this scope added, an app can view the settings of wiki spaces.

| | |   
  
Update wiki space settings

Advanced

wiki:setting:write_only

| 

With this scope added, an app can update the settings of wiki spaces.

| | | 

[[API] Update Wiki space settings](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/wiki-v2/space-setting/update)  
  
View wiki space information

Advanced

wiki:space:read

| 

With this scope added, an app can view the information of wiki spaces.

| | | 

[[API] Retrieve the result of Wiki task](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/wiki-v2/task/get)[[API] Access to Wiki space information](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/wiki-v2/space/get)  
  
View wiki space list

Advanced

wiki:space:retrieve

| 

With this scope added, an app can view the list of wiki spaces.

| | | 

[[API] Get a list of Wiki spaces](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/wiki-v2/space/list)  
  
Create and update wiki space

Advanced

wiki:space:write_only

| 

With this scope added, an app can create and update wiki spaces.

| | | 

[[API] Create Wiki space](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/wiki-v2/space/create)  
  
View, edit, and manage Wiki

Advanced

wiki:wiki

| 

This scope allows an app to perform the following operations within the access range of Wiki: Add, delete, and modify Wiki Add, delete, and modify Wiki nodes Add, delete, and modify Wiki members and node permissions Note: This scope contains all the permissions of "wiki:wiki:readonly" (View all Wiki).

| | | 

[[API] DeletePermissionMember](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/permission-member/delete)[[API] UpdatePermissionMember](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/permission-member/update)[[API] Add permissions](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/permission-member/create)

View All  
  
View all Wiki

Advanced

wiki:wiki:readonly

| 

This scope allows an app to perform the following operations within the access range of Wiki: Obtain information about Wiki and nodes

| | | 

[[API] Move node](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/wiki-v2/space-node/move)[[API] Retrieve the result of Wiki task](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/wiki-v2/task/get)[[API] Get the list of child nodes](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/wiki-v2/space-node/list)

View All  
  
Rooms

| 

|  |  |   
  
Manage meeting room information

Advanced

calendar:room

| 

This scope allows an app to perform the following operations on meeting room information: Query the name, description, ID, and list of all floors of a specified building Query meeting room name, meeting room ID, building name, building ID, capacity, description, floor name, availability, and availability status Create, update, and delete a building; query a building ID Create, update, and delete a meeting room; query a meeting room ID Book a meeting room in a third-party system

| | | 

[[API] Query meeting room event topics and meeting details](/document/ukTMukTMukTM/uIjM5UjLyITO14iMykTN/)[[API] Create Meeting Room](/document/ukTMukTMukTM/uITNwYjLyUDM24iM1AjN)[[API] Update Meeting Room](/document/ukTMukTMukTM/uMTNwYjLzUDM24yM1AjN)

View All  
  
Obtain meeting room information

Advanced

calendar:room:readonly

| 

This scope allows an app to perform the following operations within the access range of an event: Obtain the event topic of a meeting room Obtain the list of buildings Obtain the list of neeting rooms of a specified building Obtain the list of countries/regions Obtain the list of cities Obtain the list of meeting rooms with alarms (for ByteDance only) Obtain meeting room alarm information (for ByteDance only)

| | | 

[[API] Obtain Country/Region List](/document/ukTMukTMukTM/uQTNwYjL0UDM24CN1AjN)[[API] Obtain Building List](/document/ukTMukTMukTM/ugzNyUjL4cjM14CO3ITN)[[API] Query Meeting Room Details](/document/ukTMukTMukTM/uEDOyUjLxgjM14SM4ITN)

View All  
  
Update video conference meeting room information

Advanced

vc:room

| 

This scope allows an app to set Feishu Rooms information, including: Feishu Rooms background setting Feishu Rooms Display background setting Feishu Rooms digital signage setting and materials management

| | | 

[[API] Get reserve limitation](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/reserve_config/reserve_scope)[[API] Update reserve limitation](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/reserve_config/patch)[[API] Query meeting room list](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/room/list)

View All  
  
Obtain video conference meeting room information

Basic

vc:room:readonly

| 

This scope allows an app to query Feishu Rooms information, including: Feishu Rooms background Feishu Rooms Display background Feishu rooms digital signage and materials

| | | 

[[API] Get reserve limitation](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/reserve_config/reserve_scope)[[API] Query meeting room list](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/room/list)[[API] Get participant details](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/participant_list/get)

View All  
  
Video Conferencing

| 

|  |  |   
  
Obtain alert information in the alert center

Advanced

vc:alert:readonly

| 

This scope allows an app to access alert data in a tenant, including alerts related to meeting room devices, ERC, SIP, etc.

| | | 

[[API] Get alert center history](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/alert/list)  
  
Export video meeting information

Advanced

vc:export

| 

This scope allows an app to export relevant information of video meetings in an organization, including meeting lists, participant lists, audio and video quality of participants, and meeting room reservation data.

| | | 

[[API] Query export task results](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/export/get)[[API] Export meeting details](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/export/meeting_list)[[API] Export participant details](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/export/participant_list)

View All  
  
Update meeting information

Advanced

vc:meeting

| 

This scope allows an app to update the app's own meeting event information, including: Set event expiry time Set meeting topic Set meeting permissions Invite participants Remove participants Set host End meeting

| | | 

[[API] Set meeting host](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/meeting/set_host)[[API] End a meeting](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/meeting/end)[[API] Remove participants](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/meeting/kickout)

View All  
  
获取所有视频会议信息

Advanced

vc:meeting.all_meeting:readonly

| 

获取所有视频会议信息

| | | 

[[Event] Start of corporate meeting](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/meeting/events/all_meeting_started)[[Event] End of corporate meeting](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/meeting/events/all_meeting_ended)  
  
Obtain meeting information

Basic

vc:meeting:readonly

| 

This scope allows an app to obtain meeting event information of a specific period, including: Meeting topic, meeting ID, meeting link Meeting setup time, start time, end time Number of participants, list of participants, participant status

| | | 

[[API] Obtain meeting details](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/meeting/get)[[API] List meetings of same meeting number](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/meeting/list_by_no)[[Event] Finished recording](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/meeting/events/recording_ready)

View All  
  
Update meeting recording information

Advanced

vc:record

| 

This scope allows an app to update the app's own meeting recording files after the meeting ends and allows the app to grant permission to other users, including: Update the users to whom permissions are granted as well as the details of the permissions (the permissions can be granted to users, groups, tenants or anyone accessing via the Internet)

| | | 

[[API] Start recording](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/meeting-recording/start)[[API] Authorize recording files](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/meeting-recording/set_permission)[[API] Stop recording](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/meeting-recording/stop)  
  
Obtain meeting recording information

Advanced

vc:record:readonly

| 

This scope allows an app to obtain information about meeting recording files after a meeting ends, including: Recording file link Recording duration

| | | 

[[API] Obtain recording files](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/meeting-recording/get)  
  
Obtain meeting report

Advanced

vc:report:readonly

| 

This scope allows an app to obtain daily meeting usage reports under an organization over a period of time: Total number of meetings, total meeting duration, total number of participants Daily meeting report list, date, number of meetings, meeting duration, number of participants

| | | 

[[API] Get top user list](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/report/get_top_user)[[API] Obtain meeting reports](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/report/get_daily)  
  
Update meeting reservation

Advanced

vc:reserve

| 

This scope allows an app to update the app's own meeting event information, including: Event expiry time Meeting topic Meeting permission settings

| | | 

[[API] Schedule a meeting](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/reserve/apply)[[API] Update a schedule](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/reserve/update)[[API] Delete a schedule](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/reserve/delete)  
  
Obtain meeting reservation

Basic

vc:reserve:readonly

| 

This scope allows an app to obtain meeting scheduling information of a specific period: Meeting topic, meeting ID, meeting link Meeting setup time, start time, end time Number of participants, list of participants, participant status

| | | 

[[API] Obtain a schedule](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/reserve/get)[[API] Obtain an active meeting](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/reserve/get_active_meeting)  
  
App Information

| 

|  |  |   
  
Verify app administrator

Basic

admin:app.admin:check

| 

An app admin is responsible for the installation and management of the app. This scope is used to verify whether the current user is a common user or a tenant's app admin.

| | | 

[[API] Verify App Admin](/document/ukTMukTMukTM/uITN1EjLyUTNx4iM1UTM)  
  
Obtain the user ID, management scope, and other information of the app administrators

Advanced

admin:app.admin:readonly

| 

Obtain the management scope of an app admin, that is, which departments are under the administration of the app admin.

| | | 

[[API] Obtain an App Admin’s Management Permissions](/document/ukTMukTMukTM/uMzN3QjLzczN04yM3cDN)[[API] Verify App Admin](/document/ukTMukTMukTM/uITN1EjLyUTNx4iM1UTM)[[API] Search App Admin List](/document/ukTMukTMukTM/ucDOwYjL3gDM24yN4AjN)  
  
Obtain the user ID of the app administrators

Basic

admin:app.admin_id:readonly

| 

An app admin is responsible for the installation and management of the app. This scope is used to search the list of app admins.

| | | 

[[API] Search App Admin List](/document/ukTMukTMukTM/ucDOwYjL3gDM24yN4AjN)  
  
更新应用分组

Advanced

admin:app.category:update

| 

更新应用分组

| | | 

[[API] Update application information](/document/uAjLw4CM/ukTMukTMukTM/application-v6/application/patch)  
  
Enable and disable app

Advanced

admin:app.enable:write

| 

This scope allows an app to enable or disable a specified app.

| | | 

[[API] Enable or disable application](/document/uAjLw4CM/ukTMukTMukTM/application-v6/application-management/update)  
  
Obtain apps information

Advanced

admin:app.info:readonly

| 

This scope allows an app to view the basic information and function configuration of apps installed within a company, such as app name, icon, creator, app scopes, online version number, latest version number, etc.

| | | 

[[API] Obtain the App Availability in an Organization](/document/ukTMukTMukTM/uIjM3UjLyIzN14iMycTN)[[API] Obtain the Apps Installed by an Organization](/document/ukTMukTMukTM/uYDN3UjL2QzN14iN0cTN)[[API] Get Application Release Request List](/document/uAjLw4CM/ukTMukTMukTM/application-v6/application/underauditlist)

View All  
  
Obtain apps that are available to users

Advanced

admin:app.user_usable:readonly

| 

This scope allows an app to search the list of apps available to a user, including information such as app ID, app name, app icon, app type, enabled/disabled status.

| | | 

[[API] Obtain the Apps Available to a User](/document/ukTMukTMukTM/uMjM3UjLzIzN14yMycTN)  
  
Manage app visibility

Advanced

admin:app.visibility

| 

This scope allows an app to adjust availability of a certain app, including adding or deleting users or departments.

| | | 

[[API] Update the Availability of an App](/document/ukTMukTMukTM/ucDN3UjL3QzN14yN0cTN)[[API] Update app availability](/document/uAjLw4CM/ukTMukTMukTM/application-v6/application-visibility/patch)  
  
Update apps information

Advanced

application:application

| 

This scope allows an app to update the basic information of a certain app, such as app name, icon, creator, app scopes, grouping, etc.

| | | 

[[API] Update application information](/document/uAjLw4CM/ukTMukTMukTM/application-v6/application/patch)  
  
Obtain overview data of messages sent by the bot

Advanced

application:application.app_message_stats.overview:readonly

| 

This scope allows an app to view the messaging information of a bot in a certain period, including the number of sent messages, the number of people who have received the message, and the number of people who have read the messages.

| | |   
  
Update packages of custom apps in the organization

Advanced

application:application.app_package

| 

This scope allows an app to upload different packages for all custom apps in the organization, including gadget and block packages.

| | |   
  
Obtain overview data of employees' app using

Advanced

application:application.app_usage_stats.overview:readonly

| 

This scope allows an app to view the statistics of a certain app, such as number of active users of the app, cumulative number of active users and other indicators.

| | |   
  
Update app version information

Advanced

application:application.app_version

| 

With this scope, an app can set the specific information of app version, including app name, icon, scopes, events, enabled features and specific configurations, version creation and release time, etc.

| | | 

[[API] Update version information](/document/uAjLw4CM/ukTMukTMukTM/application-v6/application-app_version/patch)  
  
Obtain app version information

Advanced

application:application.app_version:readonly

| 

With this scope, an app can view the specific information of app version, including app name, icon, scopes, events, enabled features and specific configuration, version creation and release time, etc.

| | | 

[[API] Get App Version Information](/document/uAjLw4CM/ukTMukTMukTM/application-v6/application-app_version/get)[[API] Obtain App Version List](/document/uAjLw4CM/ukTMukTMukTM/application-v6/application-app_version/list)[[API] Get the Range of Contacts Data to Access in an App's Version Release Request](/document/uAjLw4CM/ukTMukTMukTM/application-v6/application-app_version/contacts_range_suggest)

View All  
  
Get the name of user operating on custom bot menu

Basic

application:application.bot.operator_name:readonly

| 

Developers can customize a menu for their bot. With this scope, an app can retrieve the name of users operating on the custom bot menu.

| | | 

[[Event] Bot Menu Event](/document/uAjLw4CM/ukTMukTMukTM/application-v6/bot/events/menu)  
  
Update app collaborator

Advanced

application:application.collaborators:write

| 

This scope allows an app to change ownership and edit collaborator lists for any app in the organization.

| | |   
  
Update the range of contacts data to access

Advanced

application:application.contacts_range:write

| 

This scope allows an app to update the range of contacts data accessed by apps in the organization.

| | | 

[[API] Update the contacts permission scope an app can access](/document/uAjLw4CM/ukTMukTMukTM/application-v6/application-contacts_range/patch)  
  
管理应用反馈数据

Advanced

application:application.feedback.feedback_info

| 

管理应用反馈数据

| | |   
  
Manage app's own resources

Basic

application:application:self_manage

| 

With this scope, an app can view and update its own information, including app name, icon, scopes, events, enabled features and specific configurations, version creation and release time, etc.

| | | 

[[API] Get Application Information](/document/uAjLw4CM/ukTMukTMukTM/application-v6/application/get)[[API] Get App Version Information](/document/uAjLw4CM/ukTMukTMukTM/application-v6/application-app_version/get)[[API] Obtain App Version List](/document/uAjLw4CM/ukTMukTMukTM/application-v6/application-app_version/list)

View All  
  
获取机器人千人千面菜单

Basic

application:bot.menu:readonly

| 

获取机器人千人千面菜单

| | |   
  
Create, update, delete bot menu

Basic

application:bot.menu:write

| 

This scope allows an app to create, update, and delete customized bot menus.

| | |   
  
Email

| 

|  |  |   
  
Subscribe to email-related events

Advanced

mail:event

| 

This scope allows an app to subscribe to email-related events.

| | | 

[[API] Cancel Subscribe](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-event/unsubscribe)[[API] Get Subscription Status](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-event/subscription)[[API] Subscribe Event](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-event/subscribe)

View All  
  
Search, create, manage, and delete mailing lists

Advanced

mail:mailgroup

| 

This scope allows an app to: Search the information about a mailing list, including mailing list ID, mailing list address, mailing list name, number of mailing list members, member addresses in a mailing list, etc.; Update some fields of a mailing list, including mailing list name, mailing list description, and permissions to send emails to a mailing list Create or delete mailing list

| | | 

[[API] Obtain Mailing List Member Information](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/mailgroup-member/get)[[API] Delete A Mail Group Permission Member](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/mailgroup-permission_member/delete)[[API] Get A Mail Group Permission Member](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/mailgroup-permission_member/get)

View All  
  
Search mailing lists

Advanced

mail:mailgroup:readonly

| 

With this scope, you can query information about a mailing list, including mailing list ID, mailing list address, mailing list name, number of mailing list members, member addresses in a mailing list, etc.

| | | 

[[API] Obtain Mailing List Member Information](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/mailgroup-member/get)[[API] Get A Mail Group Permission Member](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/mailgroup-permission_member/get)[[API] List Permission Members Of A Mail Group](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/mailgroup-permission_member/list)

View All  
  
Search, create, and manage public mailboxes

Advanced

mail:public_mailbox

| 

This scope allows an app to: Search public mailbox information, including public mailbox unique identifier, public mailbox address, and public mailbox name Update public mailbox name Create public mailbox

| | | 

[[API] Modify Some Information Of Public Mailbox](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/public_mailbox/patch)[[API] Create A Public Mailbox](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/public_mailbox/create)[[API] Check All Public Mailboxes](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/public_mailbox/list)

View All  
  
Search public mailboxes

Advanced

mail:public_mailbox:readonly

| 

With this scope, an app can search the information of a public mailbox, including the unique identifier, address, and name of the public mailbox.

| | | 

[[API] Check All Public Mailboxes](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/public_mailbox/list)[[API] Query The Specified Public Mailbox](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/public_mailbox/get)[[API] List Public Mailbox Members](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/public_mailbox-member/list)

View All  
  
Retrieve, create, update, and delete user's business email

Advanced

mail:user_mailbox

| 

With this scope, an app can only delete users' business emails.

| | | 

[[API] Release Address From Recycle Bin](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox/delete)[[API] Create A Member's Email Alias](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-alias/create)[[API] Obtain All Member's Email Aliases](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-alias/list)

View All  
  
Retrieve email address fields in event

Advanced

mail:user_mailbox.event.mail_address:read

| 

This scope allows an app to retrieve email address fields in an email-related event.

| | | 

[[Event] message received](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-event/events/message_received)  
  
Retrieve email folders

Basic

mail:user_mailbox.folder:read

| 

This scope allows an app to retrieve information about email folders, including folder ID, folder name, etc.

| | | 

[[API] List Email Folders](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-folder/list)  
  
View, create, update, and delete email folders

Basic

mail:user_mailbox.folder:write

| 

This scope allows an app to: Retrieve information about email folders, including folder ID, folder name, etc. Update certain fields of email folders, including folder name, etc. Create or delete folders

| | | 

[[API] Delete Email Folder](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-folder/delete)[[API] Create Email Folder](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-folder/create)[[API] List Email Folders](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-folder/list)

View All  
  
Read email address field of email contact

Advanced

mail:user_mailbox.mail_contact.mail_address:read

| 

With this scope added, an app can read the email address field of email contacts when calling APIs for querying email contacts.

| | | 

[[API] List Email Contacts](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-mail_contact/list)[[API] Create Email Contact](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-mail_contact/create)  
  
Read phone number field of email contact

Advanced

mail:user_mailbox.mail_contact.phone:read

| 

With this scope added, an app can read the phone number field of email contacts when calling APIs for querying email contacts.

| | | 

[[API] List Email Contacts](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-mail_contact/list)[[API] Create Email Contact](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-mail_contact/create)  
  
View email contact

Basic

mail:user_mailbox.mail_contact:read

| 

This scope allows an app to query information about email contacts, including email contact ID, email contact name, email contact company, etc.

| | | 

[[API] List Email Contacts](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-mail_contact/list)  
  
View, create, update, and delete email contact

Basic

mail:user_mailbox.mail_contact:write

| 

With this scope added, an app can: \- Query information about email contacts, including email contact ID, email contact name, email contact company, etc. \- Update certain fields of email contacts, including email contact name and email contact company \- Create or delete email contact

| | | 

[[API] Modify Email Contact's Info](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-mail_contact/patch)[[API] List Email Contacts](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-mail_contact/list)[[API] Create Email Contact](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-mail_contact/create)

View All  
  
Retrieve address-related fields from email content

Advanced

mail:user_mailbox.message.address:read

| 

This scope allows an app to retrieve the data of the sender, recipients, Cc, and Bcc fields from email content.

| | | 

[[API] Get Email Details](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-message/get)  
  
Retrieve email body

Advanced

mail:user_mailbox.message.body:read

| 

This scope allows an app to retrieve the plain text body, HTML body, and other data from email content.

| | | 

[[API] Get Email Details](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-message/get)[[API] Get Attachment Download Links](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-message-attachment/download_url)  
  
Retrieve email subject

Advanced

mail:user_mailbox.message.subject:read

| 

This scope allows an app to retrieve data related to the subject of emails.

| | | 

[[API] Get Email Details](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-message/get)  
  
Retrieve emails

Advanced

mail:user_mailbox.message:readonly

| 

This scope allows an app to: Retrieve email list Retrieve email details

| | | 

[[API] List Emails](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-message/list)[[API] Get Email Details](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-message/get)[[API] list mail of card](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-message/get_by_card)  
  
Send user's email

Advanced

mail:user_mailbox.message:send

| 

With this scope added, an app can request a user's consent on sending emails and send emails on behalf of the user after consent is granted.

| | | 

[[API] Send Message](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-message/send)  
  
View auto filters

Advanced

mail:user_mailbox.rule:read

| 

This scope allows an app to query information about auto filters, including their ID, name, and details.

| | | 

[[API] List Auto FIlters](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-rule/list)  
  
View, create, update, and delete auto filters

Advanced

mail:user_mailbox.rule:write

| 

This scope allows an app to: Retrieve information about auto filters, including their ID, name, details, etc. Update certain fields of auto filters, including their name and details Create or delete auto filters

| | | 

[[API] Reorder Auto Filters](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-rule/reorder)[[API] Create Auto FIlter](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-rule/create)[[API] Update Auto FIlter](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-rule/update)

View All  
  
Retrieve user's business email

Advanced

mail:user_mailbox:readonly

| 

With this scope, an app can only delete users' business emails.

| | | 

[[API] Obtain All Member's Email Aliases](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-alias/list)  
  
Approval

| 

|  |  |   
  
View, create, update, and delete info of Approval app

Advanced

approval:approval

| 

This scope allows an app to view, create, update, and delete information related to Approval app.

| | | 

[[API] Add approvers](/document/ukTMukTMukTM/ukTM5UjL5ETO14SOxkTN/approval-task-addsign)[[API] Preview approval instances](/document/ukTMukTMukTM/ukTM5UjL5ETO14SOxkTN/approval-preview)[[API] Create an approval definition](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/approval/create)

View All  
  
Search Approval list

Advanced

approval:approval.list:readonly

| 

With this scope, an app can call the APIs for querying instance list, querying task list, and querying CC list.

| | | 

[[API] Cc List Query](/document/ukTMukTMukTM/uUjMxYjL1ITM24SNyEjN)[[API] Instance List Query](/document/ukTMukTMukTM/uQjMxYjL0ITM24CNyEjN)[[API] Task List Query](/document/ukTMukTMukTM/uYjMxYjL2ITM24iNyEjN)

View All  
  
Access Approval

Advanced

approval:approval:readonly

| 

With this scope, an app can create approval definitions and approval instances and send and update bot messages for a custom or third-party approval system, and update the bot.

| | | 

[[API] Approval Instance Cancel](/document/ukTMukTMukTM/uYDNyUjL2QjM14iN0ITN)[[API] Obtain Single Approval Form](/document/ukTMukTMukTM/uADNyUjLwQjM14CM0ITN)[[API] Approval Task Transfer](/document/ukTMukTMukTM/uUDNyUjL1QjM14SN0ITN)

View All  
  
View, create, update, and delete info in Approval definition

Advanced

approval:definition

| 

An approval definition defines the basics of approval, including name, icon, description, etc. With this scope enabled, an app can create, update, and view approval definitions.

| | | 

[[API] Create an approval definition](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/approval/create)[[API] View approval definitions](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/approval/get)[[API] Subscribe to approval events](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/approval/subscribe)

View All  
  
View, create, update, and delete info in third-party approval definition

Advanced

approval:external_approval

| 

A third-party approval definition defines the basics of third-party approval, including name, icon, description, etc. With this scope enabled, an app can create and update information about third-party approval definitions.

| | | 

[[API] Create a third-party approval definition](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/external_approval/create)  
  
View, create, update, and delete info in third-party approval instance

Advanced

approval:external_instance

| 

A third-party approval instance is a specific approval flow initiated based on third-party approval definitions, including multiple third-party approval tasks and other information. With this scope enabled, an app can view, create, and verify information about third-party approval instances.

| | | 

[[API] Verify instances](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/external_instance/check)[[API] Sync instances](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/external_instance/create)  
  
View, create, update, and delete info in Approval instance

Advanced

approval:instance

| 

An approval instance is a specific approval flow initiated based on approval definitions, including multiple approval tasks and other information. With this scope enabled, an app can view, create, and cc approval instances and preview approval processes of {APP_DISPLAY_NAME} Approval.

| | | 

[[API] Preview approval instances](/document/ukTMukTMukTM/ukTM5UjL5ETO14SOxkTN/approval-preview)[[API] Obtain details of an approval instance](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/instance/get)[[API] Obtain IDs of multiple approval instances](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/instance/list)

View All  
  
View, create, update, and delete info in Approval comment

Advanced

approval:instance.comment

| 

With this scope enabled, an app can view, create, clear, and delete information about approval comments of {APP_DISPLAY_NAME} Approval.

| | | 

[[API] Create comments](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/instance-comment/create)[[API] Clear comments](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/instance-comment/remove)[[API] Receive comments](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/instance-comment/list)

View All  
  
Perform operations on Approval task

Advanced

approval:task

| 

With this scope enabled, an app can perform operations on approval tasks of {APP_DISPLAY_NAME} Approval, including approving, rejecting, transferring, ccing, and resubmitting.

| | | 

[[API] Add approvers](/document/ukTMukTMukTM/ukTM5UjL5ETO14SOxkTN/approval-task-addsign)[[API] Return approval task](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/instance/specified_rollback)[[API] Refuse to approve tasks](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/task/reject)

View All  
  
以用户身份获取用户可见的审批定义列表

Advanced

serviceaccount:approval:approvals:read

| 

以用户身份获取用户可见的审批定义列表

| | |   
  
Search

| 

|  |  |   
  
Search for apps by keyword

Advanced

search:app

| 

With this scope enabled, an app can search for apps by keyword, and App ID will be returned.

| | |   
  
Create index for data item

Advanced

search:data_item:create

| 

Feishu Open Search is a solution that helps companies to integrate external information search capabilities into Feishu. This solution defines three resources: datasource, schema and item. By managing these three resources, users can quickly integrate external data into Feishu Search and search all of the company information in Feishu. Apps with this scope can create indexes for data items.

| | |   
  
Delete data item

Advanced

search:data_item:delete

| 

Feishu Open Search is a solution that helps companies to integrate external information search capabilities into Feishu. This solution defines three resources: datasource, schema and item. By managing these three resources, users can quickly integrate external data into Feishu Search and search all of the company information in Feishu. Apps with this scope can delete data items.

| | |   
  
Query data item

Advanced

search:data_item:readonly

| 

Feishu Open Search is a solution that helps companies to integrate external information search capabilities into Feishu. This solution defines three resources: datasource, schema and item. By managing these three resources, users can quickly integrate external data into Feishu Search and search all of the company information in Feishu. Apps with this scope can query data items.

| | |   
  
Create data schema

Advanced

search:data_schemas:create

| 

Feishu Open Search is a solution that helps companies to integrate external information search capabilities into Feishu. This solution defines three resources: datasource, schema and item. By managing these three resources, users can quickly integrate external data into Feishu Search and search all of the company information in Feishu. Apps with this scope can create data schemas.

| | |   
  
Delete data schema

Advanced

search:data_schemas:delete

| 

Feishu Open Search is a solution that helps companies to integrate external information search capabilities into Feishu. This solution defines three resources: datasource, schema and item. By managing these three resources, users can quickly integrate external data into Feishu Search and search all of the company information in Feishu. Apps with this scope can delete data schemas.

| | |   
  
Get data schema

Advanced

search:data_schemas:readonly

| 

Feishu Open Search is a solution that helps companies to integrate external information search capabilities into Feishu. This solution defines three resources: datasource, schema and item. By managing these three resources, users can quickly integrate external data into Feishu Search and search all of the company information in Feishu. Apps with this scope can retrieve data schemas.

| | |   
  
Modify data schema

Advanced

search:data_schemas:update

| 

Feishu Open Search is a solution that helps companies to integrate external information search capabilities into Feishu. This solution defines three resources: datasource, schema and item. By managing these three resources, users can quickly integrate external data into Feishu Search and search all of the company information in Feishu. Apps with this scope can modify data schemas.

| | |   
  
Search, create, modify, and delete custom search data source, schema or data item

Advanced

search:data_source

| 

Feishu Open Search is a solution that helps companies to integrate external information search capabilities into Feishu. This solution defines three resources: datasource, schema and item. By managing the three resources, users can quickly integrate external data into Feishu Search and search all of the company information in Feishu. Apps with this scope can access Feishu Open Search by managing datasources, schema and items.

| | |   
  
Create custom search datasource

Advanced

search:data_source:create

| 

Feishu Open Search is a solution that helps companies to integrate external information search capabilities into Feishu. This solution defines three resources: datasource, schema and item. By managing these three resources, users can quickly integrate external data into Feishu Search and search all of the company information in Feishu. Apps with this scope can create custom search datasources.

| | |   
  
Delete custom search datasource

Advanced

search:data_source:delete

| 

Feishu Open Search is a solution that helps companies to integrate external information search capabilities into Feishu. This solution defines three resources: datasource, schema and item. By managing these three resources, users can quickly integrate external data into Feishu Search and search all of the company information in Feishu. Apps with this scope can delete custom search datasources.

| | |   
  
Search custom search data source, schema, or data item

Advanced

search:data_source:readonly

| 

Feishu Open Search is a solution that helps companies to integrate external information search capabilities into Feishu. This solution defines three resources: datasource, schema and item. By managing these three resources, users can quickly integrate external data into Feishu Search and search all of the company information in Feishu. Apps with this scope can view the datasources, schema and items connected to Feishu Open Search.

| | |   
  
Modify custom search datasource

Advanced

search:data_source:update

| 

Feishu Open Search is a solution that helps companies to integrate external information search capabilities into Feishu. This solution defines three resources: datasource, schema and item. By managing these three resources, users can quickly integrate external data into Feishu Search and search all of the company information in Feishu. Apps with this scope can modify custom search datasources.

| | |   
  
Create dataset document for embedding-based retrieval

Advanced

search:dataset.docs:create

| 

A dataset refers to the plain text data uploaded by users. Embedding-based retrieval refers to the process of vectorizing the text in the dataset and performing fuzzy matching based on the user's input. With this scope added, an app can create dataset documents for embedding-based retrieval.

| | |   
  
Delete dataset document for embedding-based retrieval

Advanced

search:dataset.docs:delete

| 

A dataset refers to the plain text data uploaded by users. Embedding-based retrieval refers to the process of vectorizing the text in the dataset and performing fuzzy matching based on the user's input. With this scope added, an app can delete dataset documents for embedding-based retrieval.

| | |   
  
Create dataset for embedding-based retrieval

Advanced

search:dataset:create

| 

A dataset refers to the plain text data uploaded by users. Embedding-based retrieval refers to the process of vectorizing the text in the dataset and performing fuzzy matching based on the user's input. With this scope added, an app can create datasets for embedding-based retrieval.

| | |   
  
Delete dataset for embedding-based retrieval

Advanced

search:dataset:delete

| 

A dataset refers to the plain text data uploaded by users. Embedding-based retrieval refers to the process of vectorizing the text in the dataset and performing fuzzy matching based on the user's input. With this scope added, an app can delete datasets for embedding-based retrieval.

| | |   
  
Search department

Advanced

search:department:read

| 

With this scope added, an app can search for departments the user has access to.

| | |   
  
Search document

Basic

search:docs:read

| 

This scope allows an app to search documents a user can access.

| | |   
  
Search for messages by keyword

Advanced

search:message

| 

With this scope enabled, an app can search for messages by keyword, and message ID will be returned.

| | |   
  
Help Desk

| 

|  |  |   
  
Update resources details of Help Desk

Advanced

helpdesk:all

| 

View and modify details of Help Desk resources, including ticket details fields, FAQs, updates, agent status, schedules, skills, etc.

| | | 

[[API] Create FAQ](/document/uAjLw4CM/ukTMukTMukTM/helpdesk-v1/faq/create)[[API] Update Ticket Detail](/document/uAjLw4CM/ukTMukTMukTM/helpdesk-v1/ticket/update)[[API] Update Ticket Customized Field](/document/uAjLw4CM/ukTMukTMukTM/helpdesk-v1/ticket_customized_field/update-ticket-customized-field)

View All  
  
Obtain resources details of Help Desk

Advanced

helpdesk:all:readonly

| 

View details of Help Desk resources, including ticket details fields, FAQs, updates, agent status, schedules, skills, etc.

| | | 

[[API] Get Ticket Messages](/document/uAjLw4CM/ukTMukTMukTM/helpdesk-v1/ticket-message/list)[[API] List Tickets](/document/uAjLw4CM/ukTMukTMukTM/helpdesk-v1/ticket/list)[[API] Get Ticket Detail](/document/uAjLw4CM/ukTMukTMukTM/helpdesk-v1/ticket/get)

View All  
  
Access Help Desk

Advanced

helpdesk:helpdesk:access

| 

Access Help Desk. Only apps with access to Help Desk can view and modify details of Help Desk resources.

| | | 

[[API] Start Service](/document/uAjLw4CM/ukTMukTMukTM/helpdesk-v1/ticket/start_service)  
  
Company Information

| 

|  |  |   
  
View organization's complete domain name

Advanced

tenant:tenant.domain:read

| 

This scope allows an app to view the organization's complete domain name by accessing the API for retrieving company information.

| | | 

[[API] Get Tenant Information](/document/uAjLw4CM/ukTMukTMukTM/tenant-v2/tenant/query)  
  
Obtain tenant information

Basic

tenant:tenant:readonly

| 

Obtain company details, including company name, company No., and profile photo.

| | | 

[[API] Get Tenant Information](/document/uAjLw4CM/ukTMukTMukTM/tenant-v2/tenant/query)  
  
Admin

| 

|  |  |   
  
Obtain active users and function usage data in the department dimension

Advanced

admin:admin_dept_stat:readonly

| 

Obtain access to user activity and feature usage data of each department in the organization. The features include Messenger, Calendar, Docs, and Meetings. The indicators include total department employees, activated users, active users, active Messenger users, active Calendar users, users that have created files, etc. Only the data of root departments and the top 4 levels of units under the root departments can be queried.

| | | 

[[API] Obtain active users and function usage data in the department dimension](/document/uAjLw4CM/ukTMukTMukTM/reference/admin-v1/admin_dept_stat/list)  
  
Obtain active users and function usage data in the user dimension

Advanced

admin:admin_user_stat:readonly

| 

Obtain access to each user's activity and feature usage data in the organization. The features include Messenger, Calendar, Docs, and Meetings. The indicators include: user activation status, activation time, user activity status, last active time, user activity status on Messenger, number of messages sent, user activity status on Docs, number of created files, user activity status on Calendar, number of created events, user activity status on Meetings, meeting duration, and active devices.

| | | 

[[API] Obtain active users and function usage data in the user dimension](/document/uAjLw4CM/ukTMukTMukTM/reference/admin-v1/admin_user_stat/list)  
  
View, create, and update badge info and upload badge image

Advanced

admin:badge

| 

This scope allows an app to upload badge image and view, create, and update badge information.

| | | 

[[API] Create a badge](/document/uAjLw4CM/ukTMukTMukTM/reference/admin-v1/badge/create)[[API] Modify the badge information](/document/uAjLw4CM/ukTMukTMukTM/reference/admin-v1/badge/update)[[API] Upload a badge image](/document/uAjLw4CM/ukTMukTMukTM/reference/admin-v1/badge_image/create)

View All  
  
View, create, update, and delete the list of members winning badge

Advanced

admin:badge.grant

| 

This scope allows an app to view, create, update, and delete the list of members winning badge. The range of members in the list is not affected by the availability of the app, and any member in the tenant can be added to the list.

| | | 

[[API] Modify the grant list](/document/uAjLw4CM/ukTMukTMukTM/reference/admin-v1/badge-grant/update)[[API] Delete the grant list](/document/uAjLw4CM/ukTMukTMukTM/reference/admin-v1/badge-grant/delete)[[API] List of grants to receive badge](/document/uAjLw4CM/ukTMukTMukTM/reference/admin-v1/badge-grant/list)

View All  
  
Modify business email password

Advanced

admin:ent_email_password

| 

This scope allows an app to modify user's business email password so as to resolve login deadlocks.The user's email should be the same with the business email.

| | | 

[[API] reset user enterprise email password](/document/uAjLw4CM/ukTMukTMukTM/reference/admin-v1/password/reset)  
  
AI

| 

|  |  |   
  
Identify bank card

Advanced

document_ai:bank_card:recognize

| 

This scope allows an app to identify bank cards from the files and present the information in a structured format. This includes the bank cards' number and expiry date.

| | |   
  
Identify business card

Advanced

document_ai:business_card:recognize

| 

This scope allows an app to identify business cards from the files and present the information in a structured format. This includes the contact's name, company name, department, etc.

| | | 

[[API] Recognize business cards in pictures](/document/uAjLw4CM/ukTMukTMukTM/document_ai-v1/business_card/recognize)  
  
高级权限 营业执照识别

Advanced

document_ai:business_license:recognize

| 

高级权限 营业执照识别

| | |   
  
Identify Chinese passport

Advanced

document_ai:chinese_passport:recognize

| 

This scope allows an app to identify Chinese passports from the files and present the information in a structured format. This includes the holders' Chinese and English name, date of birth, and the passports' expiry date, place of issue, and passport number.

| | |   
  
获取合同字段提取

Advanced

document_ai:contract:field_extract

| 

获取合同字段提取

| | |   
  
驾驶证识别

Advanced

document_ai:driving_license:recognize

| 

驾驶证识别

| | |   
  
食品管理许可证识别

Advanced

document_ai:food_manage_license:recognize

| 

食品管理许可证识别

| | |   
  
食品生产许可证识别

Advanced

document_ai:food_produce_license:recoginze

| 

食品生产许可证识别

| | |   
  
Identify health certificate

Basic

document_ai:health_certificate:recognize

| 

This scope allows an app to identify health certificates from the files and present the information in a structured format. This includes names, issuing authorities, and issue dates.

| | |   
  
Identify Mainland Travel Permit for Hong Kong and Macau Residents

Advanced

document_ai:hkm_mainland_travel_permit:recognize

| 

This scope allows an app to identify Mainland Travel Permits for Hong Kong and Macau Residents from the files and present the information in a structured format. This includes the holders' Chinese and English name, date of birth, and the Permits' expiry date and serial number.

| | |   
  
身份证识别

Advanced

document_ai:id_card:recognize

| 

身份证识别

| | |   
  
Identify resume

Advanced

document_ai:resume:recognize

| 

This scope allows an app to identify resumes from the files and present the information in a structured format.

| | |   
  
出租车发票识别

Advanced

document_ai:taxi_invoice:recognize

| 

出租车发票识别

| | |   
  
火车票识别

Advanced

document_ai:train_invoice:recognize

| 

火车票识别

| | |   
  
Identify Mainland Travel Permit for Taiwan Residents

Advanced

document_ai:tw_mainland_travel_permit:recognize

| 

This scope allows an app to identify Mainland Travel Permits for Taiwan Residents from the files and present the information in a structured format. This includes the holders' Chinese and English name, date of birth, and the Permits' expiry date and serial number.

| | |   
  
增值税发票识别

Advanced

document_ai:vat_invoice:recognize

| 

增值税发票识别

| | |   
  
Identify motor vehicle invoice

Basic

document_ai:vehicle_invoice:recognize

| 

This scope allows an app to identify motor vehicle invoice documents from the files and present the information in a structured format. This includes invoice codes, invoice numbers, etc.

| | |   
  
行驶证识别

Advanced

document_ai:vehicle_license:recognize

| 

行驶证识别

| | |   
  
Recognize pictures

Advanced

optical_char_recognition:image

| 

The image recognition feature helps recognize text in images and return text by area. Apps with this scope can recognize text in images.

| | | 

[[API] Basic Recognition](/document/uAjLw4CM/ukTMukTMukTM/reference/ai/optical_char_recognition-v1/image/basic_recognize)  
  
Speech recognition

Advanced

speech_to_text:speech

| 

The speech recognition feature helps convert speech to text. Apps with this scope are capable of streaming speech recognition and file speech recognition. Streaming speech recognition allows users to input an audio clip by clip and receive recognition results in real time. File speech recognition allows users to input the entire audio and receive the recognition result all at once.

| | | 

[[API] Stream Recognition](/document/uAjLw4CM/ukTMukTMukTM/reference/ai/speech_to_text-v1/speech/stream_recognize)[[API] File Recognition](/document/uAjLw4CM/ukTMukTMukTM/reference/ai/speech_to_text-v1/speech/file_recognize)  
  
Translate with machine translation

Advanced

translation:text

| 

Speech-to-text machine translation involves language recognition and machine translation. Apps with this scope can recognize language in audio, and translate the text converted from audio among Chinese, Japanese, and English with machine translation.

| | | 

[[API] Text Translation](/document/uAjLw4CM/ukTMukTMukTM/reference/ai/translation-v1/text/translate)[[API] Language Recognition](/document/uAjLw4CM/ukTMukTMukTM/reference/ai/translation-v1/text/detect)  
  
Attendance

| 

|  |  |   
  
假勤提交加班审批

Advanced

attendance:overtime_approval:write

| 

假勤提交加班审批

| | |   
  
Write attendance management rules

Advanced

attendance:rule

| 

Obtain the permission to write attendance management rules. This allows writing of data such as attendance groups, shifts, and users settings within the authorization scope.

| | | 

[[API] Delete Attendance Groups](/document/uAjLw4CM/ukTMukTMukTM/Attendance//group_delete)[[API] Create or Modify a Schedule](/document/uAjLw4CM/ukTMukTMukTM/Attendance//CreateandEditShifts)[[API] Get Shift Details](/document/uAjLw4CM/ukTMukTMukTM/Attendance//shift_by_id)

View All  
  
Export attendance management rules

Advanced

attendance:rule:readonly

| 

Obtain the permission to read attendance management rules. This allows search or export of data such as attendance groups, shifts, and users settings within the authorization scope.

| | | 

[[API] Get Shift Details](/document/uAjLw4CM/ukTMukTMukTM/Attendance//shift_by_id)[[API] Get Attendance Group Details](/document/uAjLw4CM/ukTMukTMukTM/Attendance//group)[[API] Get Attendance Shift Details](/document/uAjLw4CM/ukTMukTMukTM/reference/attendance-v1/shift/get)

View All  
  
Add attendance data

Advanced

attendance:task

| 

Obtain the permission to write attendance data. This allows writing of data such as attendance records, user shifts, approvals, and statistical settings within the authorization scope.

| | | 

[[API] Query Statistics](/document/uAjLw4CM/ukTMukTMukTM/Attendance//task/query-statistics-data)[[API] Query the Statistics Table Header](/document/uAjLw4CM/ukTMukTMukTM/Attendance//task/query-statistics-header)[[API] Import Attendance Flow Records](/document/uAjLw4CM/ukTMukTMukTM/Attendance//ImportAttendanceFlowRecords)

View All  
  
Export attendance data

Advanced

attendance:task:readonly

| 

Obtain the permission to read attendance data. This allows search or export of data such as attendance records, user shifts, approvals, and statistical settings within the authorization scope.

| | | 

[[API] Query Statistics](/document/uAjLw4CM/ukTMukTMukTM/Attendance//task/query-statistics-data)[[API] Query the Statistics Table Header](/document/uAjLw4CM/ukTMukTMukTM/Attendance//task/query-statistics-header)[[API] Get Attendance Flow Records](/document/uAjLw4CM/ukTMukTMukTM/Attendance//GetCardSwipeHistory)

View All  
  
OKR

| 

|  |  |   
  
Update OKR

Advanced

okr:okr

| 

Obtain the permission to update and search OKR-related information, including: OKR cycles Users' OKRs

| | | 

[[API] Get User OKR List](/document/uAjLw4CM/ukTMukTMukTM/reference/okr-v1/user-okr/list)[[API] Update OKR progress](/document/uAjLw4CM/ukTMukTMukTM/reference/okr-v1/progress_record/update)[[API] Create OKR progress record](/document/uAjLw4CM/ukTMukTMukTM/reference/okr-v1/progress_record/create)

View All  
  
Get OKR content

Advanced

okr:okr.content:readonly

| 

With this scope added, an app can view the OKR content submitted by organization members.

| | | 

[[API] Get User OKR List](/document/uAjLw4CM/ukTMukTMukTM/reference/okr-v1/user-okr/list)[[API] Batch Get OKR](/document/uAjLw4CM/ukTMukTMukTM/reference/okr-v1/okr/batch_get)  
  
Update OKR content

Advanced

okr:okr.content:writeonly

| 

With this scope added, an app can create and update OKRs for organization members.

| | |   
  
Get OKR cycle

Advanced

okr:okr.period:readonly

| 

With this scope added, an app can view the list of OKR cycles for the organization.

| | | 

[[API] Get OKR Period List](/document/uAjLw4CM/ukTMukTMukTM/reference/okr-v1/period/list)  
  
Update OKR cycle

Advanced

okr:okr.period:writeonly

| 

With this scope added, an app can create and modify OKR cycles of the organization.

| | |   
  
Upload image attachment in OKR progress

Advanced

okr:okr.progress.file:upload

| 

With this scope added, an app can upload images to OKR progress for organization members.

| | | 

[[API] Upload progress record image](/document/uAjLw4CM/ukTMukTMukTM/reference/okr-v1/image/upload)  
  
Delete OKR progress

Advanced

okr:okr.progress:delete

| 

With this scope added, an app can delete OKR progress for organization members.

| | | 

[[API] Delete OKR progress](/document/uAjLw4CM/ukTMukTMukTM/reference/okr-v1/progress_record/delete)  
  
Get OKR progress

Advanced

okr:okr.progress:readonly

| 

With this scope added, an app can view the OKR progress records submitted by organization members.

| | | 

[[API] Get OKR progress records](/document/uAjLw4CM/ukTMukTMukTM/reference/okr-v1/progress_record/get)  
  
Update OKR progress

Advanced

okr:okr.progress:writeonly

| 

With this scope added, an app can create and update OKR progress for organization members.

| | | 

[[API] Update OKR progress](/document/uAjLw4CM/ukTMukTMukTM/reference/okr-v1/progress_record/update)[[API] Create OKR progress record](/document/uAjLw4CM/ukTMukTMukTM/reference/okr-v1/progress_record/create)  
  
Get OKR review

Advanced

okr:okr.review:readonly

| 

With this scope added, an app can access OKR review documents of organization members.

| | |   
  
Obtain OKR information

Advanced

okr:okr:readonly

| 

Obtain the permission to update and search OKR-related information, including: OKR cycles Users' OKRs

| | | 

[[API] Get User OKR List](/document/uAjLw4CM/ukTMukTMukTM/reference/okr-v1/user-okr/list)[[API] Batch Get OKR](/document/uAjLw4CM/ukTMukTMukTM/reference/okr-v1/okr/batch_get)[[API] Get OKR Period List](/document/uAjLw4CM/ukTMukTMukTM/reference/okr-v1/period/list)

View All  
  
Feishu CoreHR (Standard version)

| 

|  |  |   
  
Download attachments in Feishu CoreHR (Standard version)

Advanced

ehr:attachment:readonly

| 

Download the attached data using the document token of the API for obtaining employee information in Feishu CoreHR (Standard version).

| | |   
  
Obtain employee information in Feishu CoreHR (Standard version)

Advanced

ehr:employee:readonly

| 

Obtain employee details in Feishu CoreHR (Standard version), including: name, mobile number, department, attachments, etc.

| | |   
  
Hire

| 

|  |  |   
  
Update job advertisement information

Advanced

hire:advertisement

| 

Obtain the permission to post jobs on recruitment websites and employee referral platforms.

| | |   
  
Update head-hunting agency information

Advanced

hire:agency

| 

Obtain the permission to update and search the information of headhunters. This allows setting of replacement guarantee periods and search of headhunter details by their ID and name.

| | |   
  
Obtain head-hunting agency information

Advanced

hire:agency:readonly

| 

Obtain the permission to search the information of headhunters. This allows search of headhunter details by their ID and name.

| | |   
  
更新猎头供应商下猎头信息

Advanced

hire:agency_account

| 

更新猎头供应商下猎头信息

| | |   
  
查询猎头供应商下猎头信息

Advanced

hire:agency_account:readonly

| 

查询猎头供应商下猎头信息

| | |   
  
Update application information 

Advanced

hire:application

| 

Obtain the permission to update and search candidates' applications, offers, and onboarding information. The allowed operations include creating applications, terminating applications, moving stage, obtaining application lists, obtaining application information, obtaining job offer information in hiring, initiating onboarding, canceling onboarding, and search pending onboarding candidates.

| | |   
  
Obtain application information

Advanced

hire:application:readonly

| 

Obtain the permission to search candidates' applications, offers, and onboarding information. The allowed operations include obtaining application lists, obtaining application information, obtaining job offer information in hiring, and search pending onboarding candidates.

| | |   
  
Upload recruitment related attachments

Advanced

hire:attachment

| 

Obtain the permission to update and search attachment information. The allowed operations include obtaining attachment preview information, obtaining attachment information, creating attachments, and uploading attachments.

| | |   
  
Obtain attachment information

Advanced

hire:attachment:readonly

| 

Obtain the permission to search attachment information. The allowed operations include accessing and obtaining the metadata of attachments in the recruitment system, such as file name, creation time, and file URL.

| | |   
  
Update authorization information in hiring

Advanced

hire:auth

| 

This is a tenant-level scope which allows an app to update hiring authorization information of the tenant's users.

| | |   
  
Obtain authorization information in hiring

Advanced

hire:auth:readonly

| 

This is a tenant-level scope which allows an app to obtain hiring authorization information of the tenant's users.

| | |   
  
Update hire background check information

Advanced

hire:background_check_order

| 

This is a tenant-level scope. With this scope added, an app can update users' background check data under the tenant.

| | |   
  
Obtain hire background check information

Advanced

hire:background_check_order:readonly

| 

This is a tenant-level scope. With this scope added, an app can obtain users' background check data under the tenant.

| | |   
  
Update e-HR import task information

Advanced

hire:ehr_import

| 

Obtain permissions of the API for updating e-HR import task information. After processing the e-HR import event, your app can call this API to update the e-HR import task result.

| | |   
  
Update recruiter information

Advanced

hire:employee

| 

Obtain the permission to update and search employees' information. The allowed operations include updating an employee's onboarding status and searching for an employee's onboarding information by application ID or employee ID.

| | |   
  
Obtain recruiter information

Advanced

hire:employee:readonly

| 

Obtain the permission to search employees' information. The allowed operations include searching for an employee's onboarding information by application ID or employee ID.

| | |   
  
Obtain resume evaluation information

Advanced

hire:evaluation:readonly

| 

This is a tenant-level scope. With this scope added, an app can obtain all resume evaluation data under the tenant.

| | |   
  
Update exam information in hiring

Advanced

hire:exam

| 

This is a tenant-level scope which allows an app to update written exam information of the tenant's users.

| | |   
  
Obtain exam information in hiring

Advanced

hire:exam:readonly

| 

This is a tenant-level scope which allows an app to obtain written exam information of the tenant's users.

| | |   
  
Update external application information

Advanced

hire:external_application

| 

Obtain permissions of the API for creating external application. The allowed operations include importing application information from other systems and converting them into external applications.

| | |   
  
查看外部投递

Advanced

hire:external_application:readonly

| 

查看外部投递

| | |   
  
更新外部 Offer

Advanced

hire:external_offer

| 

更新外部 Offer

| | |   
  
查看外部 Offer

Advanced

hire:external_offer:readonly

| 

查看外部 Offer

| | |   
  
Import referral incentive information

Advanced

hire:external_referral_reward

| 

With this scope added, an app can import the information of referral incentives from other systems.

| | |   
  
Update interview information

Advanced

hire:interview

| 

Obtain the permission to update and search interview information and interview evaluation information. The allowed operations include obtaining interview information, obtaining interview lists, obtaining interview evaluation forms, and obtaining interview evaluation details.

| | |   
  
Obtain interview information

Advanced

hire:interview:readonly

| 

Obtain the permission to search interview information and interview evaluation information. The allowed operations include obtaining interview information, obtaining interview lists, obtaining interview evaluation forms, and obtaining interview evaluation details.

| | |   
  
管理面试官信息

Basic

hire:interviewer

| 

管理面试官信息

| | |   
  
获取面试官信息

Basic

hire:interviewer:readonly

| 

获取面试官信息

| | |   
  
Update job information in hiring

Advanced

hire:job

| 

Obtain the permission to update and search information about jobs, job categories, recruitment requirements, and recruitment processes. The allowed operations include creating jobs, updating jobs, closing jobs, reopening jobs, updating job settings, obtaining job lists, obtaining job templates, obtaining recruiter information, obtaining job details, searching job information, updating recruitment requirements, deleting recruitment requirements, obtaining recruitment requirement templates, obtaining recruitment requirement lists, and obtaining recruitment process information.

| | |   
  
View position details

Advanced

hire:job.composite_info:readonly

| 

With this scope added, an app can view basic position information, position settings, and associated recruiting store lists, etc.

| | |   
  
Obtain position information

Advanced

hire:job:readonly

| 

Obtain the permission to search information about jobs, job categories, recruitment requirements, and recruitment processes. The available operations include obtaining job lists, obtaining job templates, obtaining recruiter information, obtaining job details, and searching job information.

| | |   
  
Obtain recruitment process information

Advanced

hire:job_process:readonly

| 

Obtain the permission to search the recruitment process information.

| | |   
  
Update recruitment requirements in hiring

Advanced

hire:job_requirement

| 

Obtain the permission to update and search information related to recruitment requirements. The allowed operations include: updating recruitment requirements, deleting recruitment requirements, obtaining recruitment requirements templates, and obtaining recruitment requirements list.

| | |   
  
Obtain recruitment requirements in hiring

Advanced

hire:job_requirement:readonly

| 

Obtain the permission to search information related to recruitment requirements. The allowed operations include: obtaining recruitment requirements templates, and obtaining recruitment requirements list.

| | |   
  
Obtain recruitment related location information

Advanced

hire:location:readonly

| 

Obtain the permission to search recruitment-related address information. The allowed operations include: obtaining address list and obtaining address code.

| | |   
  
Update notes on recruitment

Advanced

hire:note

| 

Obtain the permission to update and search recruitment note related information. The allowed operations include: creating note, updating note, obtaining note list, and obtaining note details.

| | |   
  
Obtain notes on recruitment

Advanced

hire:note:readonly

| 

Obtain the permission to search recruitment note related information. This scope allows an app to obtain note list and note details.

| | |   
  
Update job offer information in hiring

Advanced

hire:offer

| 

Obtain the permission to update and search job offer information in hiring. The allowed operations include: canceling offer, obtaining list of job offer approval process configurations, obtaining list of offer application forms, obtaining offer application form, and obtaining detailed information about offer application form.

| | |   
  
Obtain job offer information in hiring

Advanced

hire:offer:readonly

| 

Obtain the permission to search job offer information in hiring. The allowed operations include: obtaining offer details.

| | |   
  
Access the configuration of job offer approval process

Basic

hire:offer_approval_template:readonly

| 

Obtain the permissions of the API for obtaining the list of job offer approval process configurations. This scope allows an app to obtain the information about configurations of job offer approval processes.

| | |   
  
Obtain offer application form information

Advanced

hire:offer_schema:readonly

| 

Obtain the permission to search offer application form information. The allowed operations include: obtaining list of offer application forms, obtaining offer application form, and obtaining detailed information about offer application form.

| | |   
  
Update custom field of offer

Advanced

hire:offer_selection_object

| 

Obtain the permission to update custom field information of offer. It can be used to update the options information in full by selecting single/multiple custom field IDs. Note: This scope is no longer maintained and only used to call the legacy API for updating custom field of offer.

| | |   
  
Update post-interview questionnaire information

Advanced

hire:questionnaire

| 

This is a tenant-level scope. With this scope added, an app can update users' post-interview questionnaire data under the tenant.

| | |   
  
Obtain post-interview questionnaire information

Advanced

hire:questionnaire:readonly

| 

This is a tenant-level scope. With this scope added, an app can obtain users' post-interview questionnaire data under the tenant.

| | |   
  
Update referral information

Advanced

hire:referral

| 

Obtain the permissions of the API for obtaining referral information. It can be used to obtain referral information based on the application ID.

| | |   
  
Obtain referral information

Advanced

hire:referral:readonly

| 

Obtain the permissions of the API for obtaining referral information. It can be used to obtain referral information based on the application ID.

| | |   
  
更新内推账号信息

Advanced

hire:referral_account

| 

更新内推账号信息

| | |   
  
获取内推账户信息

Advanced

hire:referral_account:readonly

| 

获取内推账户信息

| | |   
  
获取内推官网信息

Advanced

hire:referral_website:readonly

| 

获取内推官网信息

| | |   
  
Update official website information

Advanced

hire:site

| 

Obtain the permissions to update and search official website information and related information such as jobs, job advertisements, and job functions on the official website. The allowed operations include: creating official website user, creating official website application, obtaining custom official website lists, and searching job lists on custom official website, obtaining job lists on custom official website, obtaining official website job list, obtaining job information on official website, obtaining job advertisement details on custom official website, obtaining job functions list, and obtaining job address list.

| | |   
  
Obtain official website information

Advanced

hire:site:readonly

| 

Obtain the permissions to search official website information. The allowed operations include: obtaining custom official website list, obtaining list of official websites for hiring, and creating official website user.

| | |   
  
Update application information on the official website

Advanced

hire:site_application

| 

With this scope, an app can call the API for creating official website application.

| | |   
  
Obtain application information on the official website

Advanced

hire:site_application:readonly

| 

Obtain the application information on an official website. Note: This scope is no longer maintained and is only used to call the legacy API for obtaining application information; it's recommended to add the scope "hire:application:readonly" (Obtain application information).

| | |   
  
Obtain position information on the official website

Advanced

hire:site_job_post:readonly

| 

Obtain the permissions to search job information and job advertisements on the official website. The allowed operations include: searching job lists on custom official website, obtaining job lists on custom official website, obtaining official website job list, obtaining job information on official website, and obtaining job advertisement details on custom official website.

| | |   
  
Access the program information in hiring

Basic

hire:subject:readonly

| 

Obtain the permissions of the API for accessing hiring program information. It can be used to obtain full information about a hiring program.

| | |   
  
Update talent information

Advanced

hire:talent

| 

Obtain the permissions to update and search talent information, talent-related resume source information, and talent folder information. The allowed operations include: creating talent, updating talent, uploading resume to create talent, obtaining talent list, obtaining talent field, obtaining talent information, obtaining list of resume sources, searching resume sources, and creating folders.

| | |   
  
Obtain talent information

Advanced

hire:talent:readonly

| 

Obtain the permissions to search talent information, talent-related resume source information, and talent folder information. The allowed operations include: obtaining talent list, obtaining talent field, obtaining talent information, obtaining list of resume sources, and searching resume sources.

| | |   
  
Update talent blocklist

Advanced

hire:talent_blocklist

| 

With this scope added, an app can view and update the talent blocklist.

| | |   
  
View talent blocklist

Advanced

hire:talent_blocklist:readonly

| 

With this scope added, an app can view the talent blocklist.

| | |   
  
Update talent pool information

Advanced

hire:talent_folder

| 

With this scope, an app can create talent folders. Note: This scope is no longer maintained and only used to call the legacy API for creating talent folder.

| | |   
  
Obtain talent pool info

Advanced

hire:talent_folder:readonly

| 

This is a tenant-level scope. With this scope added, an app can obtain all the talent pool data under the tenant.

| | |   
  
操作人才加入/移除文件夹

Advanced

hire:talent_folder_association

| 

操作人才加入/移除文件夹

| | |   
  
Update talent tag

Advanced

hire:talent_tag

| 

With this scope added, an app can manage and query talent tags.

| | |   
  
Get talent tag

Basic

hire:talent_tag:readonly

| 

With this scope added, an app can query talent tags.

| | |   
  
Access to-dos in hiring

Basic

hire:todo:readonly

| 

This scope is customized for special downstream demands and is not available for other users.

| | |   
  
Update third-party agreement

Advanced

hire:tripartite_agreement

| 

This scope allows an app to view and update the information of third-party agreements. The app can: Create third-party agreement Modify third-party agreement Cancel third-party agreement

| | |   
  
View third-party agreement

Advanced

hire:tripartite_agreement:readonly

| 

This scope allows an app to view the information of third-party agreements.

| | |   
  
Tasks

| 

|  |  |   
  
View task attachment

Basic

task:attachment:read

| 

Tasks allows users to attach files to tasks and task comments. With this scope enabled, an app can view the task attachment list and attachment details, including uploader name, upload time, download link, etc.

| | | 

[[API] Get Attachment](/document/uAjLw4CM/ukTMukTMukTM/task-v2/attachment/get)[[API] List Attachment](/document/uAjLw4CM/ukTMukTMukTM/task-v2/attachment/list)  
  
View, create, update, and delete task attachment

Advanced

task:attachment:write

| 

Tasks allows users to attach files to tasks and task comments. With this scope enabled, an app can view the task attachment list and attachment details, add attachments uploaded to the cloud drive to tasks, or remove attachments from tasks.

| | | 

[[API] Get Attachment](/document/uAjLw4CM/ukTMukTMukTM/task-v2/attachment/get)[[API] Delete Attachment](/document/uAjLw4CM/ukTMukTMukTM/task-v2/attachment/delete)[[API] Upload Attachment](/document/uAjLw4CM/ukTMukTMukTM/task-v2/attachment/upload)

View All  
  
View, create, update, and delete Task comments (legacy version)

Advanced

task:comment

| 

Create task comments using bot. With this scope, an app can view task, and modify and delete task comment.

| | |   
  
View task comment

Basic

task:comment:read

| 

Tasks allows users to add comments to tasks. With this scope enabled, an app can access the task comment list and view the content of comments.

| | | 

[[API] List Comments](/document/uAjLw4CM/ukTMukTMukTM/task-v2/comment/list)[[API] Get Comment](/document/uAjLw4CM/ukTMukTMukTM/task-v2/comment/get)  
  
View Task comments (legacy version)

Basic

task:comment:readonly

| 

With this scope, an app can only view task comments, and can't create tasks or modify or delete comments.

| | |   
  
View, create, update, and delete task comment

Advanced

task:comment:write

| 

Tasks allows users to add comments to tasks. With this scope enabled, an app can: Access task comment list View comment content Create, update, and delete comment

| | | 

[[API] List Comments](/document/uAjLw4CM/ukTMukTMukTM/task-v2/comment/list)[[API] Create Comment](/document/uAjLw4CM/ukTMukTMukTM/task-v2/comment/create)[[API] Patch Comment](/document/uAjLw4CM/ukTMukTMukTM/task-v2/comment/patch)

View All  
  
View custom field

Basic

task:custom_field:read

| 

Tasks is a streamlined task management tool in the suite. With this scope enabled, an app can retrieve information about custom fields that the user has the authorization to view. This includes various types such as number, member, single choice, multiple choice, and date.

| | | 

[[API] Get Custom Field](/document/uAjLw4CM/ukTMukTMukTM/task-v2/custom_field/get)[[API] List Custom Field](/document/uAjLw4CM/ukTMukTMukTM/task-v2/custom_field/list)  
  
View, create, and update custom field

Basic

task:custom_field:write

| 

Tasks is a streamlined task management tool in the suite. With this scope enabled, an app can: \- View, create, update, and delete custom field \- Add custom field to list \- Remove custom field from list

| | | 

[[API] Create Custom Field](/document/uAjLw4CM/ukTMukTMukTM/task-v2/custom_field/create)[[API] Get Custom Field](/document/uAjLw4CM/ukTMukTMukTM/task-v2/custom_field/get)[[API] Add Custom Field To Resource](/document/uAjLw4CM/ukTMukTMukTM/task-v2/custom_field/add)

View All  
  
View section in Tasks

Basic

task:section:read

| 

In Tasks, users can add tasks in the "Owned" list and Task Lists into sections according to relevance. With this scope enabled, an app can view sections in the "Owned" list and Task Lists, including section names and the summary information about associated Task Lists.

| | | 

[[API] Get Section](/document/uAjLw4CM/ukTMukTMukTM/task-v2/section/get)[[API] List Section](/document/uAjLw4CM/ukTMukTMukTM/task-v2/section/list)[[API] List Tasks of Section](/document/uAjLw4CM/ukTMukTMukTM/task-v2/section/tasks)  
  
View, create, update, and delete section in Tasks

Advanced

task:section:write

| 

In Tasks, users can add tasks in the "Owned" list and Task Lists into sections according to relevance. With this scope enabled, an app can: View sections in the "Owned" list and Task Lists Create, update, and delete sections in the "Owned" list and Task Lists Sort sections in the "Owned" list and Task Lists

| | | 

[[API] Create Section](/document/uAjLw4CM/ukTMukTMukTM/task-v2/section/create)[[API] Get Section](/document/uAjLw4CM/ukTMukTMukTM/task-v2/section/get)[[API] Patch Section](/document/uAjLw4CM/ukTMukTMukTM/task-v2/section/patch)

View All  
  
View, create, update, and delete Task (legacy version)

Advanced

task:task

| 

Create tasks using bot. With this scope, an app can view task details and modify and delete tasks it creates.

| | |   
  
Subscribe to task change events on the tenant level

Advanced

task:task.event_update_tenant:readonly

| 

Receive the open_id of the user related to a changed task. With this scope added, an app can receive the open_id of users related to a changed task by subscribing to relevant events. With the open_id, an app can obtain all tasks related to a user.

| | |   
  
受限根据任务ID获取任务详情

Advanced

task:task.privilege:read

| 

受限根据任务ID获取任务详情

| | |   
  
View task details

Basic

task:task:read

| 

Tasks is a streamlined task management tool in the suite. With this scope enabled, an app can retrieve a list of tasks and their details related to the user (including task title, description, owner, subscriber, due time, etc.).

| | | 

[[API] List Subtask](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task-subtask/list)[[API] List tasklists of task](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/tasklists)[[API] List tasks](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/list)

View All  
  
View Task details

Basic

task:task:readonly

| 

With this scope, an app can only view task details, and can't create tasks or modify or delete comments.

| | |   
  
View, create, update, and delete task

Advanced

task:task:write

| 

Tasks is a streamlined task management tool in the suite. With this scope enabled, an app can: View, create, update, and delete task Add owner or subscriber for task Create sub-task

| | | 

[[API] List Subtask](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task-subtask/list)[[API] Remove task from tasklist](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/remove_tasklist)[[API] List tasklists of task](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/tasklists)

View All  
  
Create and update task

Advanced

task:task:writeonly

| 

With this scope added, an app can create and update tasks.

| | |   
  
受限根据清单ID获取清单详情

Advanced

task:tasklist.privilege:read

| 

受限根据清单ID获取清单详情

| | |   
  
View Task List

Basic

task:tasklist:read

| 

Task List is a feature in Tasks that allows users to manage a group of tasks with a common goal, by assigning and tracking progress. With this scope enabled, an app can retrieve Task Lists that the user has access to, including their names, collaborators, and summary information about tasks within each Task List.

| | | 

[[API] List Tasklists](/document/uAjLw4CM/ukTMukTMukTM/task-v2/tasklist/list)[[API] Get Tasks of Tasklist](/document/uAjLw4CM/ukTMukTMukTM/task-v2/tasklist/tasks)[[API] Get Tasklist Details](/document/uAjLw4CM/ukTMukTMukTM/task-v2/tasklist/get)

View All  
  
View, create, update, and delete Task List

Advanced

task:tasklist:write

| 

Task List is a feature in Tasks that allows users to manage a group of tasks with a common goal, by assigning and tracking progress. With this scope enabled, an app can: View, create, update, and delete Task List Add or remove collaborator for Task List Add or remove task in Task List

| | | 

[[API] Create Tasklist](/document/uAjLw4CM/ukTMukTMukTM/task-v2/tasklist/create)[[API] Remove Tasklist Members](/document/uAjLw4CM/ukTMukTMukTM/task-v2/tasklist/remove_members)[[API] List Tasklists](/document/uAjLw4CM/ukTMukTMukTM/task-v2/tasklist/list)

View All  
  
Smart Access Control

| 

|  |  |   
  
View Smart Access Control records

Advanced

acs:access_record:readonly

| 

This scope allows an app to read user's access records on smart access control devices, which include: access_record_id: Access record's unique identifier user_id: User ID of access record device_id: Smart access control device ID of access record is_clock_in: Whether the access record is used as a attendance record access_time: Access time access_type: Means of access authentication 

| | |   
  
View, create, update, delete access control device information

Advanced

acs:access_record:write

| 

With this scope added, an app can view, create, update, and delete device information for smart access control, including device properties and permission groups.

| | |   
  
门禁机设备写入权限

Advanced

acs:device:write

| 

门禁机设备写入权限

| | |   
  
View Smart Access Control devices

Advanced

acs:devices:readonly

| 

This scope allows an app to read information of all smart access control devices of a tenant. The device information includes: device_id: Unique identifier of smart access control device device_name: Name of smart access control device device_sn: SN code of smart access control device

| | |   
  
View and update Smart Access Control users

Advanced

acs:users

| 

This scope allows an app to read, create, modify, and delete user information in smart access control devices, which includes: card: No. of user's access card face: User's face image

| | |   
  
Report

| 

|  |  |   
  
Obtain all permissions in the Report domain

Advanced

report:report

| 

Obtain permissions of all report APIs, including permissions to read and write report rules and report task data.

| | |   
  
View Report rules

Advanced

report:rule:readonly

| 

Obtain permissions of the API for reading report rules.

| | |   
  
View Report tasks

Advanced

report:task:readonly

| 

Obtain permissions of the API for reading report filling task data.

| | |   
  
Feishu CoreHR Business

| 

|  |  |   
  
获取兼职的薪资类型

Advanced

corehr:additional_job.compensation_type:read

| 

获取兼职的薪资类型

| | |   
  
读写兼职的薪资类型

Advanced

corehr:additional_job.compensation_type:write

| 

读写兼职的薪资类型

| | |   
  
获取兼职的职务信息

Advanced

corehr:additional_job.job:read

| 

获取兼职的职务信息

| | |   
  
读写兼职的职务信息

Advanced

corehr:additional_job.job:write

| 

读写兼职的职务信息

| | |   
  
获取兼职的职级信息

Advanced

corehr:additional_job.job_level:read

| 

获取兼职的职级信息

| | |   
  
读写兼职的职级信息

Advanced

corehr:additional_job.job_level:write

| 

读写兼职的职级信息

| | |   
  
读取兼职的岗位

Advanced

corehr:additional_job.position:read

| 

读取兼职的岗位

| | |   
  
读写兼职的岗位

Advanced

corehr:additional_job.position:write

| 

读写兼职的岗位

| | |   
  
获取兼职的任职公司

Advanced

corehr:additional_job.service_company:read

| 

获取兼职的任职公司

| | |   
  
读写兼职的任职公司

Advanced

corehr:additional_job.service_company:write

| 

读写兼职的任职公司

| | |   
  
获取兼职的排班信息

Advanced

corehr:additional_job.work_shift:read

| 

获取兼职的排班信息

| | |   
  
读写兼职的排班信息

Advanced

corehr:additional_job.work_shift:write

| 

读写兼职的排班信息

| | |   
  
获取兼职信息

Advanced

corehr:additional_job:read

| 

获取兼职信息

| | |   
  
读写兼职信息

Advanced

corehr:additional_job:write

| 

读写兼职信息

| | |   
  
获取组织架构调整部门调整内容

Advanced

corehr:approval_groups.orgdraft_department_change:read

| 

获取组织架构调整部门调整内容

| | |   
  
获取组织架构调整人员调整内容

Advanced

corehr:approval_groups.orgdraft_job_change:read

| 

获取组织架构调整人员调整内容

| | |   
  
View position adjustment information from organizational restructuring

Advanced

corehr:approval_groups.orgdraft_position_change:read

| 

With this scope added, an app can access the position adjustment information from organizational restructuring.

| | |   
  
获取组织架构调整流程信息

Advanced

corehr:approval_groups:read

| 

获取组织架构调整流程信息

| | |   
  
查询部门/地点的HRBP/属地BP

Advanced

corehr:authorization.bp:read

| 

查询部门/地点的HRBP/属地BP

| | |   
  
Get user authorization data

Advanced

corehr:authorization:read

| 

This scope allows an app to access the API for querying user authorization data.

| | |   
  
Update user permission

Advanced

corehr:authorization:write

| 

With this scope added, an app can: Grant new roles to users Update the authorization scope of existing roles Remove authorized roles

| | |   
  
View department's BP information

Advanced

corehr:bp.get_by_department:read

| 

With this scope added, an app can access a department's HRBP information.

| | |   
  
View BP list

Advanced

corehr:bp.list:read

| 

With this scope added, an app can access the HRBP list.

| | |   
  
Get basic data information

Advanced

corehr:common_data.basic_data:read

| 

This scope allows an app to access basic data information including country/region information, province/administrative district information, city/area information, currency information, etc.

| | |   
  
Get ID conversion information

Advanced

corehr:common_data.id.convert:read

| 

With the scope added, an app can access ID conversion information between Feishu contacts, Feishu CoreHR, and People Admin.

| | |   
  
Get meta data information

Advanced

corehr:common_data.meta_data:read

| 

This scope allows an app to access APIs for querying metadata, including: Get field details Get custom field list Get Feishu CoreHR object list

| | |   
  
读写元数据信息

Advanced

corehr:common_data.meta_data:write

| 

读写元数据信息

| | |   
  
Get preset data information

Advanced

corehr:common_data.preset_data:read

| 

This scope allows an app to access preset data information including workforce types, national ID types, job status change types, job status change reasons, offboarding reasons, holiday types, etc.

| | |   
  
Update preset data information

Advanced

corehr:common_data.preset_data:write

| 

This scope allows an app to update preset data information including workforce types, national ID types, job status change types, job status change reasons, offboarding reasons, holiday types, etc.

| | |   
  
Get company information

Advanced

corehr:company:read

| 

This scope allows an app to access APIs for querying company information.

| | |   
  
View, create, update, and delete company information

Advanced

corehr:company:write

| 

With this scope added, an app will have access to all APIs related to company information. This will allow your app to view, create, update, and delete company data as needed.

| | |   
  
获取社保公积金险种

Basic

corehr:compensation.insurance:read

| 

获取社保公积金险种

| | |   
  
一次性支付读权限

Advanced

corehr:compensation.lump_sum_payment:read

| 

一次性支付读权限

| | |   
  
一次性支付写权限

Advanced

corehr:compensation.lump_sum_payment:write

| 

一次性支付写权限

| | |   
  
经常性支付记录删除权限

Advanced

corehr:compensation.recurring_payment:delete

| 

经常性支付记录删除权限

| | |   
  
经常性支付记录读权限

Advanced

corehr:compensation.recurring_payment:read

| 

经常性支付记录读权限

| | |   
  
经常性支付记录更新权限

Advanced

corehr:compensation.recurring_payment:update

| 

经常性支付记录更新权限

| | |   
  
经常性支付记录写权限

Advanced

corehr:compensation.recurring_payment:write

| 

经常性支付记录写权限

| | |   
  
获取员工增减员记录信息

Advanced

corehr:compensation.social_adjust_record:read

| 

获取员工增减员记录信息

| | |   
  
获取员工参保档案信息

Advanced

corehr:compensation.social_archive:read

| 

获取员工参保档案信息

| | |   
  
查询参保方案信息

Advanced

corehr:compensation.social_plan:read

| 

查询参保方案信息

| | |   
  
Create salary setting and adjustment task

Advanced

corehr:compensation_archive:write

| 

With this scope added, an app can create a salary setting or adjustment task record for a member, generating a salary profile.

| | |   
  
Get compensation adjustment note of compensation profile

Advanced

corehr:compensation_archive_detail.change_description:read

| 

With this scope added, an app can access the API for reading compensation profiles to retrieve the compensation adjustment notes of the profiles.

| | |   
  
Get related compensation statistical indicator of compensation profile

Advanced

corehr:compensation_archive_detail.indicators:read

| 

With this scope added, an app can access the API for reading compensation profiles to retrieve the related compensation statistical indicators of the profiles.

| | |   
  
Get related compensation item of compensation profile

Advanced

corehr:compensation_archive_detail.items:read

| 

With this scope added, an app can access the API for reading compensation profiles to retrieve the related compensation items of the profiles.

| | |   
  
Get related plan of compensation profile

Advanced

corehr:compensation_archive_detail.plan:read

| 

With this scope added, an app can access the API for reading compensation profiles to retrieve the related compensation plans of the profiles.

| | |   
  
Get related pay step and grade of compensation profile

Advanced

corehr:compensation_archive_detail.salary_level:read

| 

With this scope added, an app can access the API for reading compensation profiles to retrieve pay step and grade data from the profiles.

| | |   
  
Get compensation profile of basic salary

Advanced

corehr:compensation_archive_detail:read

| 

With this scope added, an app can retrieve the compensation profiles of basic salaries. The information includes compensation profile IDs, compensation profile TIDs, active and expiry dates of compensation profiles, related compensation plan TIDs, related compensation adjustment reason IDs, related compensation items, and related compensation statistical indicators.

| | |   
  
Get compensation adjustment reason of basic salary

Advanced

corehr:compensation_change_reason:read

| 

With this scope added, an app can retrieve the compensation adjustment reasons of basic salaries. The information includes the IDs, names, descriptions, and activation status of the reasons.

| | |   
  
Get compensation statistical indicator of basic salary

Advanced

corehr:compensation_indicator:read

| 

With this scope added, an app can retrieve the compensation statistical indicators of basic salaries. The information includes the IDs, names, numeric value types, etc. of the indicators.

| | |   
  
Get compensation item of basic salary

Advanced

corehr:compensation_item:read

| 

With this scope added, an app can retrieve the compensation items of basic salaries. The information includes the IDs, names, descriptions, category IDs, data types, usage frequency, etc. of the items.

| | |   
  
Get compensation item category of basic salary

Advanced

corehr:compensation_item_category:read

| 

With this scope added, an app can retrieve the compensation item categories of basic salaries. The information includes the IDs, names, etc. of the categories.

| | |   
  
Get compensation plan of basic salary

Advanced

corehr:compensation_plan:read

| 

With this scope added, an app can retrieve the compensation plans of basic salaries. The information includes the IDs, TIDs, names, active dates, and application scope of the plans, as well as related compensation items and related compensation statistical indicators.

| | |   
  
Get related compensation statistical indicator of compensation plan

Advanced

corehr:compensation_plan_detail.indicators:read

| 

With this scope added, an app can access the API for reading compensation plans to retrieve the related compensation statistical indicators of the plans.

| | |   
  
Get related compensation item of compensation plan

Advanced

corehr:compensation_plan_detail.items:read

| 

With this scope added, an app can access the API for reading compensation plans to retrieve the related compensation items of the plans.

| | |   
  
Obtain salary range information

Advanced

corehr:compensation_standards:read

| 

With this scope added, an app can query salary ranges.

| | |   
  
Get information of contracting parties

Advanced

corehr:contract.company:read

| 

This scope allows an app to obtain the following information when calling APIs related to contract or job status change information: original_company: original company target_company: new company first_party_company_id: contracting parties

| | |   
  
Read and write information of contracting parties

Advanced

corehr:contract.company:write

| 

With this scope enabled, an app can read and write the information of contracting parties (i.e., the "company_id" field).

| | |   
  
Get employee's employment contract period

Advanced

corehr:contract.period:read

| 

This scope allows an app to obtain the following information when calling APIs related to contract or job status change information: original_contract_start_date: start date of original contract target_contract_start_date: start date of new contract original_contract_end_date: end date of original contract target_contract_end_date: end date of new contract effective_time: contract start date expiration_time: actual end date contract_end_date: contract end date

| | |   
  
Read and write employee's employment contract period

Advanced

corehr:contract.period:write

| 

With this scope enabled, an app can read and write employees' employment contract period (including "contract_start_date" and "contract_end_date" fields).

| | |   
  
创建合同接口权限

Advanced

corehr:contract:create

| 

创建合同接口权限

| | |   
  
View contract

Advanced

corehr:contract:read

| 

This scope allows an app to view contracts.

| | |   
  
Create, update, and delete contract

Advanced

corehr:contract:write

| 

This scope allows an app to create, update, and delete contracts.

| | |   
  
Update core HR information

Advanced

corehr:corehr

| 

This scope allows an app to update core HR information. The app can obtain or update cost center information, job grade, job ranking, ID document type, working hour system, employee type, grade data, resident tax information, pending employees' data, personal information, employment information, contracts, job title information, department data, company data, image information, location data, and report relationship.

| | |   
  
Obtain core HR information

Advanced

corehr:corehr:readonly

| 

This scope allows an app to query core HR information. The app can obtain cost center information, job grade, resident tax information, department data, company data, employee type, job title information, sequence data, pending employees' data, personal information, location data, contracts, certificate type data, and reporting relationship.

| | |   
  
成本分摊读权限

Advanced

corehr:cost_allocation:read

| 

成本分摊读权限

| | |   
  
成本分摊写权限

Advanced

corehr:cost_allocation:write

| 

成本分摊写权限

| | |   
  
View cost center information

Advanced

corehr:cost_center:read

| 

With this scope added, an app can view the information of cost centers, including their name, code, description, parent cost center ID, activation status, effective date, expiration date, etc.

| | |   
  
Create, update, and delete cost center information

Advanced

corehr:cost_center:write

| 

With this scope added, an app can create, update, and delete cost center information and activate or deactivate cost centers. The information of cost centers include their name, code, description, parent cost center ID, activation status, effective date, expiration date, etc.

| | |   
  
获取自定义组织信息

Advanced

corehr:custom_org:read

| 

获取自定义组织信息

| | |   
  
读写自定义组织信息

Advanced

corehr:custom_org:write

| 

读写自定义组织信息

| | |   
  
默认成本中心读权限

Advanced

corehr:default_cost_center:read

| 

默认成本中心读权限

| | |   
  
默认成本中心写权限

Advanced

corehr:default_cost_center:write

| 

默认成本中心写权限

| | |   
  
获取部门成本中心字段信息

Advanced

corehr:department.cost_center_id:read

| 

获取部门成本中心字段信息

| | |   
  
Get custom field in department information

Advanced

corehr:department.custom_fields:read

| 

This scope allows an app to obtain the following information when calling the APIs for getting department information: custom_fields: custom fields

| | |   
  
Search department by manager

Advanced

corehr:department.manager.search:read

| 

This scope allows an app to search for departments by department manager.

| | |   
  
Get department manager

Advanced

corehr:department.manager:read

| 

This scope allows an app to obtain the following information when calling department information related APIs: manager: employee ID of department manager

| | |   
  
Get department's activity logs

Advanced

corehr:department.operation_log:read

| 

With this scope added, an app can query a department's activity logs.

| | |   
  
Search department by parent department

Advanced

corehr:department.organize.search:read

| 

This scope allows an app to search for departments by parent department.

| | |   
  
Get department structure

Advanced

corehr:department.organize:read

| 

This scope allows an app to obtain the following information when calling department information related APIs: parent_department_id: parent department ID

| | |   
  
Get department information

Advanced

corehr:department:read

| 

This scope allows an app to access APIs and events related to queries of department information. Note: Some sensitive fields may require additional scopes, please refer to the documentation for details.

| | |   
  
Update department information

Advanced

corehr:department:write

| 

This scope allows an app to access all APIs and events related to department information. Note: Some sensitive fields may require additional scopes, please refer to the documentation for details.

| | |   
  
View organizational restructuring process by organizational restructuring ID

Advanced

corehr:draft:read

| 

This scope allows an app to retrieve information about the organizational restructuring process using the organizational restructuring ID.

| | |   
  
Add individual

Advanced

corehr:employee.add:write

| 

This scope allows an app to access the API for adding individuals.

| | |   
  
View all of employee's BP information

Advanced

corehr:employee.all_bp:read

| 

With this scope added, an app can access all BP-related fields of an employee.

| | |   
  
View part of employee's BP information

Advanced

corehr:employee.bp:read

| 

With this scope added, an app can access an employee's HRBP and location BP information.

| | |   
  
获取人员领域事件

Advanced

corehr:employee.event:read

| 

获取人员领域事件

| | |   
  
View employee's job information

Advanced

corehr:employee.job_data:read

| 

This scope allows an app to access APIs for batch retrieving employees' job information and getting the job information list.

| | |   
  
Update individual

Advanced

corehr:employee.update:write

| 

This scope allows an app to access the API for updating individuals.

| | |   
  
Get employee information

Advanced

corehr:employee:read

| 

This scope allows an app to access APIs for querying employee information. Note: Some sensitive fields may require additional scopes, please refer to the documentation for details.

| | |   
  
Update employee information

Advanced

corehr:employee:write

| 

This scope allows an app to access APIs for creating or updating employee information. Note: Some sensitive fields may require additional scopes, please refer to the documentation for details.

| | |   
  
读取外派信息

Advanced

corehr:employees.international_assignment:read

| 

读取外派信息

| | |   
  
读写外派信息

Advanced

corehr:employees.international_assignment:write

| 

读写外派信息

| | |   
  
Get employee's compensation plan

Advanced

corehr:employment.archive_cpst_plan:read

| 

This scope allows an app to get an employee's compensation plan ID.

| | |   
  
获取员工外派信息

Advanced

corehr:employment.assignment:read

| 

获取员工外派信息

| | |   
  
Get employee's international assignment compensation group

Basic

corehr:employment.assignment_pay_group:read

| 

This scope allows an app to get an employee's international assignment compensation group ID.

| | |   
  
View employee's compensation type

Advanced

corehr:employment.compensation_type:read

| 

With this scope enabled, an app can access employees' compensation type information (i.e. the "compensation_type" field).

| | |   
  
Read and write employee's compensation type

Advanced

corehr:employment.compensation_type:write

| 

With this scope enabled, an app can read and write employees' compensation type information (i.e. the "compensation_type" field).

| | |   
  
Get employee's contract type

Basic

corehr:employment.contract_type:read

| 

This scope allows an app to retrieve the active contract type of employees.

| | |   
  
获取员工成本中心信息

Advanced

corehr:employment.cost_center:read

| 

获取员工成本中心信息

| | |   
  
Get custom field in employment information

Advanced

corehr:employment.custom_field:read

| 

This scope allows an app to obtain the following information when calling APIs for getting employee information: custom_fields: custom fields (under basic employment information)

| | |   
  
获取员工的自定义组织信息

Basic

corehr:employment.custom_org:read

| 

获取员工的自定义组织信息

| | |   
  
读写员工的自定义组织信息

Basic

corehr:employment.custom_org:write

| 

读写员工的自定义组织信息

| | |   
  
获取员工的自定义组织信息

Basic

corehr:employment.custom_org_field:read

| 

获取员工的自定义组织信息

| | |   
  
读写员工的自定义组织信息

Basic

corehr:employment.custom_org_field:write

| 

读写员工的自定义组织信息

| | |   
  
查看是否有 Offer 薪酬

Advanced

corehr:employment.has_offer_salary:read

| 

查看是否有 Offer 薪酬

| | |   
  
读取员工的外派信息

Advanced

corehr:employment.international_assignment.bt:read

| 

读取员工的外派信息

| | |   
  
读取外派薪资类型

Advanced

corehr:employment.international_assignment.compensation_type:read

| 

读取外派薪资类型

| | |   
  
读写外派薪资类型

Advanced

corehr:employment.international_assignment.compensation_type:write

| 

读写外派薪资类型

| | |   
  
读取外派自定义字段 aPaas ID

Basic

corehr:employment.international_assignment.custom_field.apaas_id__c:read

| 

读取外派自定义字段 aPaas ID

| | |   
  
读取外派自定义字段

Advanced

corehr:employment.international_assignment.custom_field:read

| 

读取外派自定义字段

| | |   
  
读写外派自定义字段

Advanced

corehr:employment.international_assignment.custom_field:write

| 

读写外派自定义字段

| | |   
  
读取外派职务

Advanced

corehr:employment.international_assignment.job:read

| 

读取外派职务

| | |   
  
读写外派职务

Advanced

corehr:employment.international_assignment.job:write

| 

读写外派职务

| | |   
  
读取外派序列

Advanced

corehr:employment.international_assignment.job_family:read

| 

读取外派序列

| | |   
  
读写外派职务

Advanced

corehr:employment.international_assignment.job_family:write

| 

读写外派职务

| | |   
  
读取外派职等

Advanced

corehr:employment.international_assignment.job_grade:read

| 

读取外派职等

| | |   
  
读写外派职等

Advanced

corehr:employment.international_assignment.job_grade:write

| 

读写外派职等

| | |   
  
读取外派职级

Advanced

corehr:employment.international_assignment.job_level:read

| 

读取外派职级

| | |   
  
读写外派职级

Advanced

corehr:employment.international_assignment.job_level:write

| 

读写外派职级

| | |   
  
读取外派岗位

Advanced

corehr:employment.international_assignment.position:read

| 

读取外派岗位

| | |   
  
读写外派岗位

Advanced

corehr:employment.international_assignment.position:write

| 

读写外派岗位

| | |   
  
读取外派公司

Advanced

corehr:employment.international_assignment.service_company:read

| 

读取外派公司

| | |   
  
读写外派公司

Advanced

corehr:employment.international_assignment.service_company:write

| 

读写外派公司

| | |   
  
读取外派周工作时长

Advanced

corehr:employment.international_assignment.weekly_working_hours:read

| 

读取外派周工作时长

| | |   
  
读写外派周工作时长

Advanced

corehr:employment.international_assignment.weekly_working_hours:write

| 

读写外派周工作时长

| | |   
  
读取外派工作日历

Advanced

corehr:employment.international_assignment.work_calendar:read

| 

读取外派工作日历

| | |   
  
读写外派工作日历

Advanced

corehr:employment.international_assignment.work_calendar:write

| 

读写外派工作日历

| | |   
  
读取外派地点

Advanced

corehr:employment.international_assignment.work_location:read

| 

读取外派地点

| | |   
  
读写外派地点

Advanced

corehr:employment.international_assignment.work_location:write

| 

读写外派地点

| | |   
  
读取外派排班类型

Advanced

corehr:employment.international_assignment.work_shift:read

| 

读取外派排班类型

| | |   
  
读写外派排班类型

Advanced

corehr:employment.international_assignment.work_shift:write

| 

读写外派排班类型

| | |   
  
读取外派工时制度

Advanced

corehr:employment.international_assignment.working_hours_type:read

| 

读取外派工时制度

| | |   
  
读写外派工时制度

Advanced

corehr:employment.international_assignment.working_hours_type:write

| 

读写外派工时制度

| | |   
  
Get employee's job information

Advanced

corehr:employment.job:read

| 

With this scope added, an app can retrieve the following information when accessing APIs for getting employee information, job status change information, and pre-onboarding information: job_id: Job ID original_job: Original job target_job: New job

| | |   
  
Get job grade information

Advanced

corehr:employment.job_grade:read

| 

This scope allows an app to retrieve employees' job grade information.

| | |   
  
Read and write job grade information

Advanced

corehr:employment.job_grade:write

| 

This scope allows an app to read and write employees' job grade information.

| | |   
  
Get employee's job level

Advanced

corehr:employment.job_level:read

| 

With this scope, an app can get the following information when calling APIs related to employee information, job status change information, and pre-employment information: job_level_id: job level ID original_job_level: original job level target_job_level: new job level

| | |   
  
Read and write employee's job level information

Advanced

corehr:employment.job_level:write

| 

With this scope enabled, an app can read and write employees' job level information (including "job_id", "job_level_id" and "job_title" fields).

| | |   
  
View employee's non-compete status

Advanced

corehr:employment.non_compete_covenant:read

| 

With this scope enabled, an app can access employees' non-compete status information (i.e. the "non_compete_covenant" field).

| | |   
  
Read and write employee's non-compete status

Advanced

corehr:employment.non_compete_covenant:write

| 

With this scope enabled, an app can read and write employees' non-compete status information (i.e. the "non_compete_covenant" field).

| | |   
  
Search for employee by offboarding reason

Advanced

corehr:employment.offboarding_reason.search:read

| 

This scope allows an app to search for employees based on their offboarding reason.

| | |   
  
Get employee's offboarding reason

Advanced

corehr:employment.offboarding_reason:read

| 

This scope allows an app to obtain the following information when calling offboarding information related APIs: employee_reason: offboarding reason (employee) employee_reason_explanation: explanation of offboarding reason (employee) reason: offboarding reason reason_explanation: explanation of offboarding reason

| | |   
  
获取员工通道信息

Advanced

corehr:employment.pathway:read

| 

获取员工通道信息

| | |   
  
读写员工通道

Advanced

corehr:employment.pathway:write

| 

读写员工通道

| | |   
  
Get pay group information

Advanced

corehr:employment.pay_group:read

| 

This scope allows an app to retrieve the following information when calling APIs for accessing employee information: \- pay_group_id: pay group ID

| | |   
  
Read employee's position information

Advanced

corehr:employment.position:read

| 

With this scope added, an app can retrieve employees' position information when accessing the APIs for getting employee information.

| | |   
  
Read and write employee's position information

Advanced

corehr:employment.position:write

| 

This scope allows an app to read and write employees' position information.

| | |   
  
查看待入职的招聘项目

Advanced

corehr:employment.recruitment_project_id:read

| 

查看待入职的招聘项目

| | |   
  
Get employment information

Advanced

corehr:employment:read

| 

This scope allows an app to access APIs and events related to queries of employment information, including: query and batch query employment information, employment information created (event), employment information deleted (event), employment information updated (event), and employee probation completed (event). Note: Some sensitive fields may require additional scopes, please refer to the documentation for details.

| | |   
  
Update employment information

Advanced

corehr:employment:write

| 

This scope allows an app to access APIs and events related to employment information, including: create, update and delete employment information, query and batch query employment information, employment information created (event), employment information deleted (event), employment information updated (event), and employee probation completed (event). Note: Some sensitive fields may require additional scopes, please refer to the documentation for details.

| | |   
  
下载文件

Advanced

corehr:file:download

| 

下载文件

| | |   
  
读写飞书人事的附件信息

Advanced

corehr:file:write

| 

读写飞书人事的附件信息

| | |   
  
Get process definition data

Advanced

corehr:flow.definition:read

| 

With this scope added, an app can obtain information related to process definitions.

| | |   
  
获取派驻信息

Advanced

corehr:international_assignment:read

| 

获取派驻信息

| | |   
  
读写派驻信息

Advanced

corehr:international_assignment:write

| 

读写派驻信息

| | |   
  
Get job level information in job

Advanced

corehr:job.job_level:read

| 

With this scope added, an app can retrieve the following information when accessing APIs for querying job information: job_level_id_list: List of job level IDs

| | |   
  
Get employee's job information (job only)

Advanced

corehr:job.only:read

| 

With this scope added, an app can access APIs related to job information to retrieve only the job position data. For associated data, refer to the field permissions. Note: Some sensitive fields may require additional scopes, please refer to the documentation for details.

| | |   
  
Get job information

Advanced

corehr:job:read

| 

This scope allows an app to access the API for querying job information. Note: Some sensitive fields may require additional scopes, please refer to the documentation for details.

| | |   
  
Update job information

Advanced

corehr:job:write

| 

This scope allows an app to access APIs for getting job information, including: create, update, delete, and query job information. Note: Some sensitive fields may require additional scopes, please refer to the documentation for details.

| | |   
  
获取员工异动的公司信息

Advanced

corehr:job_change.company:read

| 

获取员工异动的公司信息

| | |   
  
写入员工异动的公司信息

Advanced

corehr:job_change.company:write

| 

写入员工异动的公司信息

| | |   
  
获取员工异动的薪资类型信息

Advanced

corehr:job_change.compensation_type:read

| 

获取员工异动的薪资类型信息

| | |   
  
写入员工异动的薪资类型信息

Advanced

corehr:job_change.compensation_type:write

| 

写入员工异动的薪资类型信息

| | |   
  
获取员工异动的合同结束日期

Advanced

corehr:job_change.contract_end_date:read

| 

获取员工异动的合同结束日期

| | |   
  
写入员工异动的合同结束日期

Advanced

corehr:job_change.contract_end_date:write

| 

写入员工异动的合同结束日期

| | |   
  
获取员工异动的合同编号信息

Advanced

corehr:job_change.contract_number:read

| 

获取员工异动的合同编号信息

| | |   
  
写入员工异动的合同编号信息

Advanced

corehr:job_change.contract_number:write

| 

写入员工异动的合同编号信息

| | |   
  
获取员工异动的合同开始日期信息

Advanced

corehr:job_change.contract_start_date:read

| 

获取员工异动的合同开始日期信息

| | |   
  
写入员工异动的合同开始日期信息

Advanced

corehr:job_change.contract_start_date:write

| 

写入员工异动的合同开始日期信息

| | |   
  
获取员工异动的合同类型信息

Advanced

corehr:job_change.contract_type:read

| 

获取员工异动的合同类型信息

| | |   
  
写入员工异动的合同类型信息

Advanced

corehr:job_change.contract_type:write

| 

写入员工异动的合同类型信息

| | |   
  
获取异动成本中心信息

Advanced

corehr:job_change.cost_center:read

| 

获取异动成本中心信息

| | |   
  
写入员工异动的成本中心信息

Advanced

corehr:job_change.cost_center:write

| 

写入员工异动的成本中心信息

| | |   
  
获取员工异动的部门信息

Advanced

corehr:job_change.department:read

| 

获取员工异动的部门信息

| | |   
  
写入员工异动的部门信息

Advanced

corehr:job_change.department:write

| 

写入员工异动的部门信息

| | |   
  
写入员工异动的直属上级信息

Advanced

corehr:job_change.direct_manager:write

| 

写入员工异动的直属上级信息

| | |   
  
写入员工异动的虚线上级信息

Advanced

corehr:job_change.dotted_manager:write

| 

写入员工异动的虚线上级信息

| | |   
  
获取员工异动的合同期限类型信息

Advanced

corehr:job_change.duration_type:read

| 

获取员工异动的合同期限类型信息

| | |   
  
写入员工异动的合同期限类型信息

Advanced

corehr:job_change.duration_type:write

| 

写入员工异动的合同期限类型信息

| | |   
  
获取员工异动的人员子类型信息

Advanced

corehr:job_change.employee_subtype:read

| 

获取员工异动的人员子类型信息

| | |   
  
View custom field in job status change information

Advanced

corehr:job_change.employment_custom_field:read

| 

With this scope added, an app can query custom field values of visible work information in the job status change records.

| | |   
  
获取异动单据是否调薪字段

Advanced

corehr:job_change.is_adjust_salary:read

| 

获取异动单据是否调薪字段

| | |   
  
获取员工异动的职务信息

Advanced

corehr:job_change.job:read

| 

获取员工异动的职务信息

| | |   
  
写入员工异动的职务信息

Advanced

corehr:job_change.job:write

| 

写入员工异动的职务信息

| | |   
  
获取员工异动的序列信息

Advanced

corehr:job_change.job_family:read

| 

获取员工异动的序列信息

| | |   
  
写入员工异动的序列信息

Advanced

corehr:job_change.job_family:write

| 

写入员工异动的序列信息

| | |   
  
获取员工异动的职等信息

Advanced

corehr:job_change.job_grade:read

| 

获取员工异动的职等信息

| | |   
  
写入员工异动的职等信息

Advanced

corehr:job_change.job_grade:write

| 

写入员工异动的职等信息

| | |   
  
获取员工异动的职级信息

Advanced

corehr:job_change.job_level:read

| 

获取员工异动的职级信息

| | |   
  
写入员工异动的职级信息

Advanced

corehr:job_change.job_level:write

| 

写入员工异动的职级信息

| | |   
  
读取异动信息中的通道字段信息

Advanced

corehr:job_change.pathway:read

| 

读取异动信息中的通道字段信息

| | |   
  
读写异动信息中的通道字段信息

Advanced

corehr:job_change.pathway:write

| 

读写异动信息中的通道字段信息

| | |   
  
写入员工异动的试用期结束日期

Advanced

corehr:job_change.probation_end_date:write

| 

写入员工异动的试用期结束日期

| | |   
  
获取员工异动的是否有试用期信息

Advanced

corehr:job_change.probation_exist:read

| 

获取员工异动的是否有试用期信息

| | |   
  
写入员工异动的是否有试用期信息

Advanced

corehr:job_change.probation_exist:write

| 

写入员工异动的是否有试用期信息

| | |   
  
Get remark field in job status change process

Advanced

corehr:job_change.remark:read

| 

This scope allows an app to obtain the following information when calling the API for searching job status change information: remark: remark

| | |   
  
写入员工异动的备注信息

Advanced

corehr:job_change.remark:write

| 

写入员工异动的备注信息

| | |   
  
获取员工异动的任职公司信息

Advanced

corehr:job_change.service_company:read

| 

获取员工异动的任职公司信息

| | |   
  
写入员工异动的任职公司信息

Advanced

corehr:job_change.service_company:write

| 

写入员工异动的任职公司信息

| | |   
  
写入员工异动的签订类型信息

Advanced

corehr:job_change.signing_type:write

| 

写入员工异动的签订类型信息

| | |   
  
获取异动单据社保字段

Advanced

corehr:job_change.social_security_city:read

| 

获取异动单据社保字段

| | |   
  
写入员工异动的社保城市信息

Advanced

corehr:job_change.social_security_city:write

| 

写入员工异动的社保城市信息

| | |   
  
获取员工异动状态变更信息

Advanced

corehr:job_change.status_update_event:read

| 

获取员工异动状态变更信息

| | |   
  
Get updates in employee's job status change

Advanced

corehr:job_change.update_event_v2:read

| 

This scope allows an app to access APIs and events for querying updates in employees' job status change information. Note: Some sensitive fields may require additional scopes, please refer to the documentation for details.

| | |   
  
写入员工异动的周工作时长信息

Advanced

corehr:job_change.weekly_working_hours:write

| 

写入员工异动的周工作时长信息

| | |   
  
写入员工异动的工作地点信息

Advanced

corehr:job_change.work_location:write

| 

写入员工异动的工作地点信息

| | |   
  
获取员工异动的排班信息

Advanced

corehr:job_change.work_shift:read

| 

获取员工异动的排班信息

| | |   
  
写入员工异动的排班信息

Advanced

corehr:job_change.work_shift:write

| 

写入员工异动的排班信息

| | |   
  
获取员工异动的人员类型信息

Advanced

corehr:job_change.workforce_type:read

| 

获取员工异动的人员类型信息

| | |   
  
写入员工异动的人员类型信息

Advanced

corehr:job_change.workforce_type:write

| 

写入员工异动的人员类型信息

| | |   
  
获取员工异动的工作日历信息

Advanced

corehr:job_change.working_calendar:read

| 

获取员工异动的工作日历信息

| | |   
  
写入员工异动的工作日历信息

Advanced

corehr:job_change.working_calendar:write

| 

写入员工异动的工作日历信息

| | |   
  
写入员工异动的工时制度信息

Advanced

corehr:job_change.working_hours_type:write

| 

写入员工异动的工时制度信息

| | |   
  
写员工异动信息

Advanced

corehr:job_change:create

| 

写员工异动信息

| | |   
  
Get job status change information

Advanced

corehr:job_change:read

| 

This scope allows an app to access APIs and events related to queries of job status change information. Note: Some sensitive fields may require additional scopes, please refer to the documentation for details.

| | |   
  
Update employee's job status change information

Advanced

corehr:job_change:write

| 

This scope allows an app to access APIs and events related to job status change information. Note: Some sensitive fields may require additional scopes, please refer to the documentation for details.

| | |   
  
View reason field in employment history

Advanced

corehr:job_data.assignment_start_reason:read

| 

This scope allows an app to read the "reason" field in members' employment history.

| | |   
  
Get salary type

Advanced

corehr:job_data.compensation_type:read

| 

This scope allows an app to retrieve employees' salary type.

| | |   
  
读取任职原因

Basic

corehr:job_data.job_data_reason:read

| 

读取任职原因

| | |   
  
Get company of employment

Advanced

corehr:job_data.service_company:read

| 

This scope allows an app to retrieve employees' company of employment.

| | |   
  
Get work shift information

Advanced

corehr:job_data.work_shift:read

| 

This scope allows an app to retrieve employees' work shifts.

| | |   
  
View job information

Advanced

corehr:job_data:read

| 

This scope allows an app to access APIs and events related to the retrieval of job information, including: query and batch query job information. Note: Some sensitive fields may require additional scopes, please refer to the documentation for details.

| | |   
  
Obtain job position information

Advanced

corehr:job_data:readonly

| 

This scope allows an app to obtain data related to job positions.

| | |   
  
Read and write job information

Advanced

corehr:job_data:write

| 

This scope allows an app to access APIs for reading and writing job information.

| | |   
  
Get job family information

Advanced

corehr:job_family:read

| 

This scope allows an app to access the API for querying job family information.

| | |   
  
Update job family information

Advanced

corehr:job_family:write

| 

This scope allows an app to access job family related APIs, including: create, update, delete, and query job family information.

| | |   
  
View job grade information

Advanced

corehr:job_grade:read

| 

With this scope added, an app can view the information of job grades, including their name, grade value, code, description, activation status, etc.

| | |   
  
View, create, update, and delete job grade information

Advanced

corehr:job_grade:write

| 

With this scope added, an app can view, create, update, and delete the information of job grades, including their name, grade value, code, description, activation status, etc.

| | |   
  
Update job grade information

Advanced

corehr:job_level

| 

This scope allows an app to update job grades. The app can create, update, and delete job grades and obtain job grade list.

| | |   
  
Get job level information

Advanced

corehr:job_level:read

| 

This scope allows an app to access APIs for querying job level information.

| | |   
  
Obtain job grade information

Advanced

corehr:job_level:readonly

| 

This scope allows an app to query job grades and obtain job grade list.

| | |   
  
Update job level information

Advanced

corehr:job_level:write

| 

This scope allows an app to access all APIs related to job level information.

| | |   
  
Get leave information

Advanced

corehr:leave:read

| 

This scope allows an app to access APIs for querying leave information.

| | |   
  
获取员工假期发放记录权限

Advanced

corehr:leave_grant:read

| 

获取员工假期发放记录权限

| | |   
  
获取创建、删除、修改员工假期发放记录权限

Advanced

corehr:leave_grant:write

| 

获取创建、删除、修改员工假期发放记录权限

| | |   
  
Update leave granting records

Advanced

corehr:leave_granting_record:write

| 

This scope allows an app to access all APIs for updating leave granting records.

| | |   
  
获取员工请假记录权限

Advanced

corehr:leave_record:read

| 

获取员工请假记录权限

| | |   
  
查询员工假期余额权限

Advanced

corehr:leaves:read

| 

查询员工假期余额权限

| | |   
  
Get location information

Advanced

corehr:locations:read

| 

With this scope, an app can access location information to query for individual or batch locations.

| | |   
  
Update location information

Advanced

corehr:locations:write

| 

With this scope, an app can: Query for batch locations Query for an individual location Create a location Delete a location

| | |   
  
Read post-termination blocklist

Advanced

corehr:offboarding.block_list:read

| 

With this scope added, an app can access the following fields when querying termination information: add_block_list: whether they're added to the block list block_reason: reasons for blocking block_reason_explanation: any extra details about blocking

| | |   
  
Read and write post-termination blocklist

Advanced

corehr:offboarding.block_list:write

| 

With this scope added, an app can view and update the following fields when handling employee departures: add_block_list: whether they're added to the block list block_reason: reasons for blocking block_reason_explanation: any extra details about blocking

| | |   
  
Subscribe to event of offboarding workflow status change

Basic

corehr:offboarding.checklist_status_message:read

| 

With this scope added, an app can subscribe to the event of employee offboarding workflow status change, and access data on changes to the offboarding workflow status and basic fields of employees within the app's Feishu CoreHR data access range.

| | |   
  
Get custom field in offboarding information

Advanced

corehr:offboarding.custom_field:read

| 

This scope allows an app to obtain the following information when calling APIs for getting offboarding information: custom_fields: custom fields

| | |   
  
Get last attendance day in resignation request

Advanced

corehr:offboarding.last_attendance_date:read

| 

With this scope added, an app can access the last attendance day specified in the resignation request.

| | |   
  
Get non-competition clauses in resignation request

Advanced

corehr:offboarding.noncompete_agreement:read

| 

With this scope added, an app can access the non-competition clauses-related fields in the resignation request.

| | |   
  
Read post-termination account retention field

Advanced

corehr:offboarding.retain_account:read

| 

With this scope added, an app can retrieve the "retain_account" field, indicating whether the account is maintained after an employee's departure.

| | |   
  
Read and write post-termination account retention field

Advanced

corehr:offboarding.retain_account:write

| 

With this scope added, an app can read and modify the "retain_account" field when processing employee departures or querying termination information.

| | |   
  
Revoke offboarding request

Advanced

corehr:offboarding.revoke:write

| 

With this scope added, an app can revoke offboarding requests in the Feishu CoreHR. 

| | |   
  
Get e-signature fields in resignation request

Advanced

corehr:offboarding.signature:read

| 

With this scope added, an app can access the e-signature-related fields in the resignation request.

| | |   
  
Get social insurance information in resignation request

Advanced

corehr:offboarding.social_insurance:read

| 

With this scope added, an app can access the social insurance-related fields in the resignation request.

| | |   
  
Subscribe to new-version event of offboarding status change

Advanced

corehr:offboarding.status_message_v2:read

| 

With this scope added, an app can subscribe to the event of employee offboarding status change, and access data on changes to the offboarding status of employees within the app's Feishu CoreHR data access range.

| | |   
  
Read and write offboarding information

Advanced

corehr:offboarding.submit:write

| 

This scope allows an app to gain access to the API and events related to offboarding information. Note: Some sensitive fields may require additional scopes, please refer to the documentation for details.

| | |   
  
Edit offboarding information

Advanced

corehr:offboarding.update:write

| 

This scope allows an app to use the API for editing offboarding information and supports employee authentication.

| | |   
  
Subscribe to event of offboarding field change

Advanced

corehr:offboarding.update_field_message:read

| 

With this scope added, an app can subscribe to the event of employee offboarding field change, and access data on changes to the offboarding fields of employees within the app's Feishu CoreHR data access range.

| | |   
  
Get offboarding information

Advanced

corehr:offboarding:read

| 

This scope allows an app to access APIs and events related to queries of offboarding information. Note: Some sensitive fields may require additional scopes, please refer to the documentation for details.

| | |   
  
Update employee's offboarding information

Advanced

corehr:offboarding:write

| 

This scope allows an app to access APIs and events related to offboarding information. Note: Some sensitive fields may require additional scopes, please refer to the documentation for details.

| | |   
  
获取组织角色

Basic

corehr:orgrole_info:read

| 

获取组织角色

| | |   
  
写入假勤外出数据

Advanced

corehr:out:write

| 

写入假勤外出数据

| | |   
  
Get pathway information

Advanced

corehr:pathway:read

| 

This scope allows an app to retrieve the pathway information.

| | |   
  
Read and write pathway information

Advanced

corehr:pathway:write

| 

This scope allows an app to read and write the pathway information.

| | |   
  
读取其他国籍

Basic

corehr:person.additional_nationalities:read

| 

读取其他国籍

| | |   
  
其他国籍写权限

Advanced

corehr:person.additional_nationalities:write

| 

其他国籍写权限

| | |   
  
Get employee's address

Advanced

corehr:person.address:read

| 

This scope allows an app to obtain the following information when calling employee information related APIs: address_list: address list

| | |   
  
Update employee's address

Advanced

corehr:person.address:write

| 

This scope allows an app to obtain the following information when calling the V2 APIs for creating/updating employee information: address_list: address list

| | |   
  
Get employee's bank account

Advanced

corehr:person.bank_account:read

| 

This scope allows an app to obtain the following information when calling employee information related APIs: bank_account_list: bank account list

| | |   
  
Update employee's bank account

Advanced

corehr:person.bank_account:write

| 

This scope allows an app to obtain the following information when calling the V13 APIs for creating/updating employee information: bank_account_list: bank account list

| | |   
  
Get country/region of birth

Advanced

corehr:person.born_country_region:read

| 

This scope allows an app to retrieve the following information when calling APIs for accessing employee information: \- born_country_region: country/region of birth

| | |   
  
Read and write country/region of birth information

Advanced

corehr:person.born_country_region:write

| 

This scope allows an app to read and write an employee's country/region of birth information.

| | |   
  
读取公民身份

Basic

corehr:person.citizenship_status:read

| 

读取公民身份

| | |   
  
读写公民身份信息

Advanced

corehr:person.citizenship_status:write

| 

读写公民身份信息

| | |   
  
Get custom field in personal information

Advanced

corehr:person.custom_field:read

| 

This scope allows an app to obtain the following information when calling APIs for getting employee information: custom_fields: custom fields

| | |   
  
Read and write custom field in personal information

Advanced

corehr:person.custom_field:write

| 

With this scope enabled, an app can read and write custom fields in employees' personal information (i.e. the "custom_fields" field).

| | |   
  
Get employee's first day of employment

Advanced

corehr:person.date_entered_workforce:read

| 

This scope allows an app to obtain the following information when calling employee information related APIs: date_entered_workforce: first day of employment

| | |   
  
Update employee's first day of employment

Advanced

corehr:person.date_entered_workforce:write

| 

This scope allows an app to obtain the following information when calling the V15 APIs for creating/updating employee information: date_entered_workforce: first day of employment

| | |   
  
Get employee's date of birth

Advanced

corehr:person.date_of_birth:read

| 

This scope allows an app to obtain the following information when calling employee information related APIs: date_of_birth: date of birth age: age

| | |   
  
Update employee's date of birth

Advanced

corehr:person.date_of_birth:write

| 

This scope allows an app to obtain the following information when calling the V2 APIs for creating/updating employee information: date_of_birth: date of birth age: age

| | |   
  
Get employee's dependent

Advanced

corehr:person.dependent:read

| 

This scope allows an app to obtain the following information when calling employee information related APIs: dependent_list: dependent list

| | |   
  
Update employee's dependent

Advanced

corehr:person.dependent:write

| 

This scope allows an app to obtain the following information when calling the V2 APIs for creating/updating employee information: dependent_list: dependent list

| | |   
  
Get employee's education background

Advanced

corehr:person.education:read

| 

This scope allows an app to obtain the following information when calling employee information related APIs: \- education_list: education experience list \- highest_level_of_education: highest education level \- highest_degree_of_education: highest academic degree

| | |   
  
Update employee's education background

Advanced

corehr:person.education:write

| 

This scope allows an app to obtain the following information when calling the V17 APIs for creating/updating employee information: education_list: education experience list

| | |   
  
Get employee's email

Advanced

corehr:person.email:read

| 

This scope allows an app to obtain the following information when calling employee information related APIs: email_list: email list email_address: email address

| | |   
  
Update employee's email

Advanced

corehr:person.email:write

| 

This scope allows an app to obtain the following information when calling the V19 APIs for creating/updating employee information: email_list: email list

| | |   
  
Get employee's emergency contact

Advanced

corehr:person.emergency_contact:read

| 

This scope allows an app to obtain the following information when calling employee information related APIs: emergency_contact_list: emergency contact list

| | |   
  
Update employee's emergency contact

Advanced

corehr:person.emergency_contact:write

| 

This scope allows an app to obtain the following information when calling the V12 APIs for creating/updating employee information: emergency_contact_list: emergency contact list

| | |   
  
Get inbound and outbound dates

Advanced

corehr:person.entry_leave_time:read

| 

This scope allows an app to retrieve the following information when calling APIs for accessing employee information: \- first_entry_time: date of initial entry \- leave_time: projected departure date

| | |   
  
Get employee's gender

Advanced

corehr:person.gender:read

| 

This scope allows an app to obtain the following information when calling employee information related APIs: gender: gender

| | |   
  
Update employee's gender

Advanced

corehr:person.gender:write

| 

This scope allows an app to obtain the following information when calling the V16 APIs for creating/updating employee information: gender: gender

| | |   
  
Get employee's hukou information

Advanced

corehr:person.hukou:read

| 

This scope allows an app to obtain the following information when calling employee information related APIs: hukou_location: hukou location hukou_type: hukou type

| | |   
  
Update employee's hukou information

Advanced

corehr:person.hukou:write

| 

This scope allows an app to obtain the following information when calling the V2 APIs for creating/updating employee information: hukou_location: hukou location hukou_type: hukou type

| | |   
  
Get disability information

Advanced

corehr:person.is_disabled:read

| 

This scope allows an app to retrieve the following information when calling APIs for accessing employee information: \- is_disabled: whether an employee is disabled

| | |   
  
Read and write disability information

Advanced

corehr:person.is_disabled:write

| 

This scope allows an app to update the following information when calling V2 APIs for creating/updating employee information: \- is_disabled: whether an employee is disabled \- disable_card_number: disability certificate number

| | |   
  
Get isolated elderly employee information

Advanced

corehr:person.is_old_alone:read

| 

This scope allows an app to retrieve the following information when calling APIs for accessing employee information: \- is_old_alone: whether an employee is elderly and living independently

| | |   
  
Read and write isolated elderly employee information

Advanced

corehr:person.is_old_alone:write

| 

This scope allows an app to update the following information when calling V2 APIs for creating/updating employee information: \- is_old_alone: whether an employee is elderly and living independently

| | |   
  
Get employee's legal name

Advanced

corehr:person.legal_name:read

| 

This scope allows an app to obtain the following information when calling employee information related APIs: legal_name: legal name

| | |   
  
Update employee's legal name

Advanced

corehr:person.legal_name:write

| 

This scope allows an app to obtain the following information when calling the V2 APIs for creating/updating employee information: name_list: name list

| | |   
  
Get employee's marital status

Advanced

corehr:person.marital_status:read

| 

This scope allows an app to obtain the following information when calling employee information related APIs: marital_status: marital status

| | |   
  
Update employee's marital status

Advanced

corehr:person.marital_status:write

| 

This scope allows an app to obtain the following information when calling the V2 APIs for creating/updating employee information: marital_status: marital status

| | |   
  
Get martyred soldier's family member information

Advanced

corehr:person.martyr_family:read

| 

This scope allows an app to retrieve the following information when calling APIs for accessing employee information: \- is_martyr_family: whether an employee is a martyred soldier's family member

| | |   
  
Read and write martyred soldier's family member information

Advanced

corehr:person.martyr_family:write

| 

This scope allows an app to update the following information when calling V2 APIs for creating/updating employee information: \- is_martyr_family: whether an employee is a martyred soldier's family member \- martyr_card_number: martyred soldier's family member certificate number

| | |   
  
按照身份证号码精确搜索

Advanced

corehr:person.national_id.search:read

| 

按照身份证号码精确搜索

| | |   
  
Get employee's identification document

Advanced

corehr:person.national_id:read

| 

This scope allows an app to obtain the following information when calling employee information related APIs: national_id_list: identification documents

| | |   
  
Update employee's identification document

Advanced

corehr:person.national_id:write

| 

This scope allows an app to obtain the following information when calling the V18 APIs for creating/updating employee information: national_id_list: identification documents

| | |   
  
Get employee's nationality

Advanced

corehr:person.nationality:read

| 

This scope allows an app to obtain the following information when calling employee information related APIs: nationality_id: nationality ID

| | |   
  
Update employee's nationality

Advanced

corehr:person.nationality:write

| 

This scope allows an app to obtain the following information when calling the V2 APIs for creating/updating employee information: nationality_id: nationality information

| | |   
  
Get employee's place of origin

Advanced

corehr:person.native_region:read

| 

This scope allows an app to obtain the following information when calling employee information related APIs: native_region: ID of place of origin

| | |   
  
Update employee's place of origin

Advanced

corehr:person.native_region:write

| 

This scope allows an app to obtain the following information when calling the V2 APIs for creating/updating employee information: native_region: place of origin

| | |   
  
获取护照号码

Advanced

corehr:person.passport_number:read

| 

获取护照号码

| | |   
  
Get employee's personal profile

Advanced

corehr:person.personal_profile:read

| 

This scope allows an app to obtain the following information when calling employee information related APIs: personal_profile: personal profile attachment

| | |   
  
Update employee's personal profile

Advanced

corehr:person.personal_profile:write

| 

This scope allows an app to obtain the following information when calling the V2 APIs for creating/updating employee information: personal_profile: personal profile

| | |   
  
Search for employee by phone number

Advanced

corehr:person.phone.search:read

| 

This scope allows an app to search for employees based on their phone number.

| | |   
  
Get employee's phone number

Advanced

corehr:person.phone:read

| 

This scope allows an app to obtain the following information when calling employee information related APIs: phone_number: personal phone number phone_list: phone number list

| | |   
  
Update employee's phone number

Advanced

corehr:person.phone:write

| 

This scope allows an app to obtain the following information when calling the V2 APIs for creating/updating employee information: phone_list: phone number list

| | |   
  
Get employee's political affiliation

Advanced

corehr:person.political_affiliation:read

| 

This scope allows an app to obtain the following information when calling APIs for getting employee information: political_affiliation_list: political affiliation

| | |   
  
Read and write employee's political status information

Advanced

corehr:person.political_affiliation:write

| 

This scope allows an app to read and write employees' political status data in their personal information.

| | |   
  
读写常用名信息

Advanced

corehr:person.preferred_name:write

| 

读写常用名信息

| | |   
  
Get employee's ethnicity

Advanced

corehr:person.race:read

| 

This scope allows an app to obtain the following information when calling APIs for searching employee information: race: ethnicity

| | |   
  
读写民族/种族信息

Advanced

corehr:person.race:write

| 

读写民族/种族信息

| | |   
  
View employee's religious belief

Advanced

corehr:person.religion:read

| 

With this scope enabled, an app can access employees' religious belief information (i.e. the "religion" field).

| | |   
  
Read and write employee's religious belief

Advanced

corehr:person.religion:write

| 

With this scope enabled, an app can read and write employees' religious belief information (i.e. the "religion" field).

| | |   
  
Get resident identity information

Advanced

corehr:person.resident_tax:read

| 

This scope allows an app to retrieve the following information when calling APIs for accessing employee information: \- resident_tax_list: resident identity information

| | |   
  
Read and write resident identity information

Advanced

corehr:person.resident_tax:write

| 

This scope allows an app to update the following information when calling V2 APIs for creating/updating employee information: \- resident_taxes: resident identity information

| | |   
  
Get custom fields in resident identity information

Advanced

corehr:person.resident_tax_custom_field:read

| 

This scope allows an app to retrieve the following information when calling APIs for accessing employee information: \- resident_taxes.custom_field: custom fields

| | |   
  
Read and write custom fields in resident identity information

Advanced

corehr:person.resident_tax_custom_field:write

| 

This scope allows an app to update the following information when calling APIs for creating/updating employee information: \- resident_taxes.custom_field: custom fields

| | |   
  
Get employee's work experience

Advanced

corehr:person.work_experience:read

| 

This scope allows an app to obtain the following information when calling employee information related APIs: work_experience_list: work experience list

| | |   
  
Update employee's work experience

Advanced

corehr:person.work_experience:write

| 

This scope allows an app to obtain the following information when calling the V14 APIs for creating/updating employee information: work_experience_list: work experience list

| | |   
  
Read and write employee's personal information

Advanced

corehr:person:write

| 

This scope allows an app to: Create personal information Update personal information Individually query personal information

| | |   
  
Get direct leader information of job position

Advanced

corehr:position.direct_leader:read

| 

With this scope added, an app can access the direct leader information of job positions.

| | |   
  
Get workforce type information of job position

Advanced

corehr:position.employee_type:read

| 

With this scope added, an app can access the workforce type information of job positions.

| | |   
  
Get job title information of job position

Advanced

corehr:position.job:read

| 

With this scope added, an app can access the job title information of job positions.

| | |   
  
Get job family information of job position

Advanced

corehr:position.job_family:read

| 

With this scope added, an app can access the job family information of job positions.

| | |   
  
Get job grade information of job position

Advanced

corehr:position.job_grade:read

| 

With this scope added, an app can access the job grade information of job positions.

| | |   
  
Get job level information of job position

Advanced

corehr:position.job_level:read

| 

With this scope added, an app can access the job level information of job positions.

| | |   
  
Get working hours information of job position

Advanced

corehr:position.working_hours_type:read

| 

With this scope added, an app can access the working hours information of job positions.

| | |   
  
获取岗位信息

Advanced

corehr:position:read

| 

获取岗位信息

| | |   
  
读写岗位信息

Advanced

corehr:position:write

| 

读写岗位信息

| | |   
  
获取待入职的异常信息

Advanced

corehr:pre_hire.abnormal_reason_field:read

| 

获取待入职的异常信息

| | |   
  
获取待入职人员的签到数据

Advanced

corehr:pre_hire.check_in_data:read

| 

获取待入职人员的签到数据

| | |   
  
查看待入职是否被更新过公司主体

Advanced

corehr:pre_hire.company_manual_updated:read

| 

查看待入职是否被更新过公司主体

| | |   
  
View employee's visa requirements

Advanced

corehr:pre_hire.company_sponsored_visa:read

| 

With this scope enabled, an app can access employees' visa requirements (i.e. the "company_sponsored_visa" field).

| | |   
  
View pre-onboarding employee's cost center information

Advanced

corehr:pre_hire.cost_center:read

| 

With this scope enabled, an app can get the following information when accessing APIs for searching pre-onboarding employee information: cost_center_rates: cost allocation information in cost center

| | |   
  
Read and write pre-onboarding employee's cost center information

Advanced

corehr:pre_hire.cost_center:write

| 

With this scope enabled, an app can read and write the following information when accessing APIs for searching pre-onboarding employee information: cost_center_rates: cost allocation information in cost center

| | |   
  
获取入职流程

Advanced

corehr:pre_hire.flow_id:read

| 

获取入职流程

| | |   
  
获取办公地址

Advanced

corehr:pre_hire.office_address:read

| 

获取办公地址

| | |   
  
获取入职地址

Advanced

corehr:pre_hire.onboarding_address:read

| 

获取入职地址

| | |   
  
Search pre-onboarding employee information

Advanced

corehr:pre_hire.search:read

| 

This scope allows an app to access APIs for searching pre-onboarding employee information.

| | |   
  
待入职撤销原因

Advanced

corehr:pre_hire.withdrawn_reason:read

| 

待入职撤销原因

| | |   
  
工作邮箱校验权限

Basic

corehr:pre_hire:check_work_email

| 

工作邮箱校验权限

| | |   
  
完成入职

Basic

corehr:pre_hire:complete

| 

完成入职

| | |   
  
删除待入职

Advanced

corehr:pre_hire:delete

| 

删除待入职

| | |   
  
View pre-onboarding employee information

Advanced

corehr:pre_hire:read

| 

This scope allows an app to access APIs for viewing pre-onboarding employee information and subscribe to the pre-onboarding event.

| | |   
  
查询待入职信息

Advanced

corehr:pre_hire:read_only

| 

查询待入职信息

| | |   
  
Restore onboarding process

Basic

corehr:pre_hire:restore_flow_instance

| 

With this scope added, an app can restore the onboarding process.

| | |   
  
入职常规任务的通用流转

Basic

corehr:pre_hire:transform_onboarding_task

| 

入职常规任务的通用流转

| | |   
  
入职任务流转

Basic

corehr:pre_hire:transit_tasks

| 

入职任务流转

| | |   
  
Update pre-onboarding employee information

Advanced

corehr:pre_hire:update

| 

This scope allows an app to update the information of pre-onboarding employees.

| | |   
  
Revoke onboarding process

Basic

corehr:pre_hire:withdraw_onboarding

| 

With this scope added, an app can revoke the onboarding process.

| | |   
  
Read and write pre-onboarding employee information

Advanced

corehr:pre_hire:write

| 

This scope allows an app to access APIs for viewing, creating, updating, and deleting pre-onboarding employee information and subscribe to the pre-onboarding event.

| | |   
  
读写试用期考核信息

Advanced

corehr:probation.assessment.submit2:write

| 

读写试用期考核信息

| | |   
  
读写试用期考核信息

Advanced

corehr:probation.assessment:write

| 

读写试用期考核信息

| | |   
  
读取试用期备注信息

Advanced

corehr:probation.notes:read

| 

读取试用期备注信息

| | |   
  
获取试用期考核得分信息

Advanced

corehr:probation.score:read

| 

获取试用期考核得分信息

| | |   
  
读取员工自评信息

Advanced

corehr:probation.self_review:read

| 

读取员工自评信息

| | |   
  
读写试用期信息

Advanced

corehr:probation.submit:write

| 

读写试用期信息

| | |   
  
获取试用期信息

Advanced

corehr:probation:read

| 

获取试用期信息

| | |   
  
读写试用期信息

Advanced

corehr:probation:write

| 

读写试用期信息

| | |   
  
查询流程实例

Advanced

corehr:process.detail:read

| 

查询流程实例

| | |   
  
获取流程实例详情

Advanced

corehr:process.instance:read

| 

获取流程实例详情

| | |   
  
Approve or reject approval task

Basic

corehr:process.instance:write

| 

This scope allows an app to approve or reject approval tasks and modify approval form fields.

| | |   
  
Get process information

Advanced

corehr:process:read

| 

This scope allows an app to access APIs for retrieving the information of processes.

| | |   
  
获取角色信息

Advanced

corehr:security_group:read

| 

获取角色信息

| | |   
  
入职员工电子签文件读权限

Advanced

corehr:signature_file.pre_hire:read

| 

入职员工电子签文件读权限

| | |   
  
对待入职员工发起电子签签署权限

Advanced

corehr:signature_file.pre_hire:write

| 

对待入职员工发起电子签签署权限

| | |   
  
View signature file

Advanced

corehr:signature_file:read

| 

This scope allows an app to access APIs for viewing and downloading signature files.

| | |   
  
获取电子签模板信息

Advanced

corehr:signature_template:read

| 

获取电子签模板信息

| | |   
  
View details of workforce plan

Advanced

corehr:workforce_detail:read

| 

This scope allows an app to view the details of a workforce plan.

| | |   
  
写入编制规划明细信息

Advanced

corehr:workforce_detail:write

| 

写入编制规划明细信息

| | |   
  
View information of workforce plan

Advanced

corehr:workforce_plan:read

| 

This scope allows an app to view the information of a workforce plan.

| | |   
  
写入编制规划集中填报明细信息

Advanced

corehr:workforce_plan_centralized_reporting_project_detail:write

| 

写入编制规划集中填报明细信息

| | |   
  
Lingo

| 

|  |  |   
  
View, create, edit, and delete Lingo entries

Advanced

baike:entity

| 

View, create, and edit information in Lingo. Apps with this scope can add, modify, and query Lingo data. The data mainly includes: drafts (creation of or changes to an entry that have not been approved) and entries (approved Lingo entries that can be displayed publicly).

| | |   
  
Delete Lingo entries without approval

Advanced

baike:entity:exempt_delete

| 

With this scope added, an app can delete Lingo entries without the approval of the Lingo administrator.

| | |   
  
Create and update automatically approved Lingo entries

Advanced

baike:entity:exempt_review

| 

An app can create or update Lingo data without the approval of Lingo administrator. With this scope, an app can create, update, and read Lingo data, i.e. create or update entries, without the approval of Lingo administrator. The entries created will be displayed to members directly.

| | |   
  
View Lingo entries

Advanced

baike:entity:readonly

| 

View Lingo information. With this scope, an app can read, search and highlight Lingo entries. The app can only view entries, and can't modify them.

| | |   
  
Passport

| 

|  |  |   
  
Logout specified users

Advanced

passport:session:logout

| 

Force one or more employees of a tenant to log out.

| | | 

[[API] Log out](/document/uAjLw4CM/ukTMukTMukTM/passport-v1/session/logout)  
  
Obtain user's login information (mask)

Advanced

passport:session_mask:readonly

| 

This scope allows an app to obtain user's login information, including session creation time and device type. Key fields will be masked.

| | | 

[[API] Obtain desensitized user login information in batches](/document/uAjLw4CM/ukTMukTMukTM/passport-v1/session/query)  
  
Moments

| 

|  |  |   
  
View Moments content and sections

Advanced

moments:moments:readonly

| 

This scope allows an app to query the Moments content as a user, including posts, comments, message reaction, and section list. Note: Apps that do not involve write operations should request this scope instead of the scope "moments:moments" (View, create, update, and delete Moments content and sections).

| | | 

[[API] Get Temporary Download URL of Media](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/media/batch_get_tmp_download_url)[[API] Download Media](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/media/download)[[API] Query post information](/document/uAjLw4CM/ukTMukTMukTM/moments-v1/post/get)

View All  
  
Workplace

| 

|  |  |   
  
View usage data of Workplace

Advanced

workplace:workplace_using_data:read

| 

With this scope added, an app can view analytics data about the usage of Workplaces in an organization within a specified time period. The data includes user counts and usage frequency, and it can be segmented between the default Workplace and any custom ones. The app can also view the user counts and usage frequency of blocks in custom Workplaces.

| | | 

[[API] Search Workplace Access Data](/document/uAjLw4CM/ukTMukTMukTM/workplace-v1/workplace_access_data/search)[[API] Get Custom Workplace Access Data](/document/uAjLw4CM/ukTMukTMukTM/workplace-v1/custom_workplace_access_data/search)[[API] Get Block Access Data](/document/uAjLw4CM/ukTMukTMukTM/workplace-v1/workplace_block_access_data/search)  
  
Performance

| 

|  |  |   
  
获取关键指标数据

Advanced

performance:metric:read

| 

获取关键指标数据

| | |   
  
管理关键指标数据

Advanced

performance:metric:write

| 

管理关键指标数据

| | |   
  
获取指标配置信息

Advanced

performance:metric_lib:read

| 

获取指标配置信息

| | |   
  
Manage performance information

Advanced

performance:performance

| 

This scope allows an app to query the performance evaluation information, including the information about the person to be evaluated, scores, ratings, and comments of each evaluation stage.

| | |   
  
View performance information

Advanced

performance:performance:readonly

| 

This scope allows an app to query the performance evaluation information, including the information about the person to be evaluated, scores, ratings, and comments of each evaluation stage.

| | |   
  
Get review configuration information

Advanced

performance:review_template:read

| 

With this scope enabled, an app can retrieve performance review configuration details, such as review templates, review criteria, and tag-based questions.

| | |   
  
查看周期数据

Advanced

performance:semester:read

| 

查看周期数据

| | |   
  
Get cycle and project configuration information

Advanced

performance:semester_activity:read

| 

With this scope enabled, an app can access information related to performance cycles and project configurations, including cycle and project details.

| | |   
  
Manage cycle and project configuration information

Advanced

performance:semester_activity:write

| 

This scope allows an app to manage cycle and project configuration information.

| | |   
  
获取周期人员信息

Advanced

performance:semester_user:read

| 

获取周期人员信息

| | |   
  
Master Data Management

| 

|  |  |   
  
View master data of company bank account information

Basic

mdm:company.company_bank_account.account:readonly

| 

View company's bank account master data. With this scope, an app can view master data of a company's bank account. The scope is usually used for the integration of third-party trading systems and Spend's corporate banking documents. The master data includes: company's bank accounts.

| | |   
  
Query public data of country/region

Basic

mdm:country_region:read

| 

This scope allows an app to retrieve country/region information by code and conduct customized searches based on specific criteria.

| | |   
  
View, create, and update legal entity information in master data

Advanced

mdm:legal_entity

| 

View, create, and update legal entity information in master data. This scope allows an app to read, create and update the legal entity information in master data and is mostly used for the integration of third-party transaction systems and SaaS master data management systems. The legal entity information includes: Basic information and bank account.

| | |   
  
Obtain legal entity information in master data

Advanced

mdm:legal_entity:readonly

| 

Obtain legal entity information in master data. This scope allows an app to query the legal entity information in master data and is mostly used for the integration of third-party transaction systems and SaaS master data management systems. The legal entity information includes: Basic information and bank account.

| | |   
  
View, create, update, and delete master data information of Spend

Advanced

mdm:spend

| 

View, create, update, and delete Spend master data. With this scope, an app can create, delete, update, and query the Spend master data. The scope is usually used for the integration of third-party trading systems and Spend's corporate banking documents. The master data includes the following categories: company, company's bank assets, accounting items, relationship between accounting item and company, cost center, relationship between department and cost center, and internal orders.

| | |   
  
View master data information of Spend

Advanced

mdm:spend:readonly

| 

View Spend master data. With this scope, an app can view the Spend master data. The scope is usually used for the integration of third-party trading systems and Spend's corporate banking documents. The master data includes the following categories: company, company's bank assets, accounting items, relationship between accounting item and company, cost center, relationship between department and cost center, and internal orders.

| | |   
  
View, create, and update vendor information in master data

Advanced

mdm:vendor

| 

View, create, and update vendor information in master data. This scope allows an app to view, create, and update the vendor information in master data and is mostly used for the integration of third-party transaction systems and SaaS master data management systems. The vendor information includes: Basic information, business address, contacts, bank account, and company view.

| | |   
  
Obtain vendor information in master data

Advanced

mdm:vendor:readonly

| 

Obtain vendor information in master data. This scope allows an app to query vendor information in master data and is mostly used for the integration of third-party transaction systems and SaaS master data management systems. The vendor information includes: Basic information, business address, contacts, bank account, and company view.

| | |   
  
Event Subscription

| 

|  |  |   
  
Get event's outbound IP address

Basic

event:ip_list

| 

This scope allows an app to get the static outbound IP address of events. An enterprise can configure the IPs they get in its firewall to enhance internet security.

| | | 

[[API] Get event's outbound IP](/document/ukTMukTMukTM/uYDNxYjL2QTM24iN0EjN/event-v1/outbound_ip/list)  
  
Authentication

| 

|  |  |   
  
Access authorized data offline

Advanced

offline_access

| 

With this scope added, an app can access the user's authorized data offline by refreshing user_access_token.

| | |   
  
AI Companion

| 

|  |  |   
  
Get AI companion usage data

Advanced

myai_data:myai_data:read

| 

This scope allows an app to access the daily usage statistics of AI companion.

| | |   
  
Security and Compliance

| 

|  |  |   
  
View OpenAPI audit log

Advanced

security_and_compliance:audit_log.openapi_log:readonly

| 

This scope allows an app to retrieve OpenAPI audit log.

| | | 

[[API] Obtain OpenAPI audit log](/document/uAjLw4CM/ukTMukTMukTM/security_and_compliance-v1/openapi_log/list_data)  
  
Query device declaration information

Advanced

security_and_compliance:device_apply_record:read

| 

This scope allows an app to access device declaration requests submitted by organization members. This includes information such as device details, ownership, requester, and submission time.

| | |   
  
Review device declaration

Advanced

security_and_compliance:device_apply_record:write

| 

This scope allows an app to approve or reject device declaration requests submitted by organization members.

| | |   
  
Retrieve device information

Advanced

security_and_compliance:device_record:read

| 

This scope allows an app to access device information such as device parameters, ownership, and status.

| | |   
  
Add, update, and delete device

Advanced

security_and_compliance:device_record:write

| 

This scope allows an app to add devices, update device information, and delete devices. Device information that can be updated via the API includes device parameters, ownership, status, etc.

| | |   
  
Trust Party

| 

|  |  |   
  
Read trust parties as an app

Advanced

trust_party:collaboration.tenant:readonly

| 

With this scope enabled, an app can obtain the organizational structure information of trust parties.

| | |   
  
Get collaboration rules for trusted party

Advanced

trust_party:collaboration_rule:read

| 

This scope allows an app to access the sharing scope of trusted parties and the collaboration rules set by the current organization.

| | |   
  
Update collaboration rules for trusted party

Advanced

trust_party:collaboration_rule:write

| 

With this scope added, an app can create, update, and delete the collaboration rules for trusted parties.

| | |   
  
Personal Settings

| 

|  |  |   
  
Enable or disable user's system status

Advanced

personal_settings:status:system_status_operate

| 

"System status" is a status label granted by a tenant to its members, such as "on leave". With this scope, an app can enable or disable users' access to system status in a tenant.

| | | 

[[API] Batch open system status](/document/uAjLw4CM/ukTMukTMukTM/personal_settings-v1/system_status/batch_open)[[API] Batch close system status](/document/uAjLw4CM/ukTMukTMukTM/personal_settings-v1/system_status/batch_close)  
  
Obtain and update system status

Advanced

personal_settings:status:system_status_update

| 

"System status" is a status label granted by a tenant to its members, such as "on leave". With this scope, an app can add, delete, modify, and query all system statuses in a tenant.

| | | 

[[API] Create system status](/document/uAjLw4CM/ukTMukTMukTM/personal_settings-v1/system_status/create)[[API] Delete system status](/document/uAjLw4CM/ukTMukTMukTM/personal_settings-v1/system_status/delete)[[API] Patch system status](/document/uAjLw4CM/ukTMukTMukTM/personal_settings-v1/system_status/patch)

View All  
  
Minutes

| 

|  |  |   
  
View, create, edit, and manage minutes

Advanced

minutes:minutes

| 

This scope allows an app to view, create, edit, and manage minutes.

| | | 

[[API] Get minutes statistics](/document/uAjLw4CM/ukTMukTMukTM/minutes-v1/minute-statistics/get)[[API] Get minutes meta](/document/uAjLw4CM/ukTMukTMukTM/minutes-v1/minute/get)  
  
Read basic information of Minutes

Advanced

minutes:minutes.basic:read

| 

This scope allows an app to view the basic information of Minutes files.

| | | 

[[API] Get minutes meta](/document/uAjLw4CM/ukTMukTMukTM/minutes-v1/minute/get)  
  
Download audio/video files of minutes

Advanced

minutes:minutes.media:export

| 

With this scope added, an app can download audio and video files from publicly shared minutes, within its authorized data access.

| | | 

[[API] Download minutes audio or video file](/document/uAjLw4CM/ukTMukTMukTM/minutes-v1/minute-media/get)  
  
Read stats information of Minutes

Advanced

minutes:minutes.statistics:read

| 

With this scope added, an app can access the stats of Minutes, including user views and page views.

| | | 

[[API] Get minutes statistics](/document/uAjLw4CM/ukTMukTMukTM/minutes-v1/minute-statistics/get)  
  
Export text transcriptions from minutes

Advanced

minutes:minutes.transcript:export

| 

With this scope added, an app can export text transcriptions from publicly shared minutes, within its authorized data access.

| | | 

[[API] Export minutes transcript](/document/uAjLw4CM/ukTMukTMukTM/minutes-v1/minute-transcript/get)  
  
View minutes

Advanced

minutes:minutes:readonly

| 

This scope allows an app to view minutes.

| | | 

[[API] Get minutes statistics](/document/uAjLw4CM/ukTMukTMukTM/minutes-v1/minute-statistics/get)[[API] Get minutes meta](/document/uAjLw4CM/ukTMukTMukTM/minutes-v1/minute/get)  
  
Organization

| 

|  |  |   
  
Create, update, delete custom field

Advanced

directory:custom_field:write

| 

With this scope added, an app can: Create custom field Update custom field Delete custom field

| | |   
  
View department's basic information

Advanced

directory:department.base:read

| 

With this scope added, an app can access the following information of departments: ID Name

| | | 

[[API] Search department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/search)[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] List department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/filter)

View All  
  
View the count of department members and sub-departments

Advanced

directory:department.count:read

| 

This scope allows an app to access the count of department members and sub-departments under a department.

| | | 

[[API] Search department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/search)[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] List department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/filter)

View All  
  
Create department

Advanced

directory:department.create:write

| 

With this scope added, an app can create departments.

| | | 

[[API] Create department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/create)  
  
View department's custom field value

Advanced

directory:department.custom_field:read

| 

This scope allows an app to access departments' custom field values.

| | | 

[[API] Search department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/search)[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] List department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/filter)

View All  
  
View source of department data

Advanced

directory:department.data_source:read

| 

This scope allows an app to access the source of department data, including Admin Console, CoreHR, etc.

| | | 

[[API] Search department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/search)[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] List department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/filter)

View All  
  
Delete department

Advanced

directory:department.delete:write

| 

With this scope added, an app can delete departments.

| | | 

[[API] Delete department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/delete)  
  
View department's path

Advanced

directory:department.department_path:read

| 

This scope allows an app to access departments' path information.

| | | 

[[API] Search department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/search)[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] List department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/filter)

View All  
  
View department's custom ID

Advanced

directory:department.external_id:read

| 

This scope allows an app to access departments' custom ID.

| | | 

[[API] Search department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/search)[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] List department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/filter)

View All  
  
Verify if department has any sub-department

Advanced

directory:department.has_child:read

| 

This scope allows an app to verify if a department has any sub-department.

| | | 

[[API] Search department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/search)[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] List department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/filter)

View All  
  
Get department's ID conversion information

Basic

directory:department.idconvert:read

| 

With this scope added, an app can use the idconvert API to retrieve different types of ID values for departments.

| | |   
  
View department's supervisor

Advanced

directory:department.leader:read

| 

This scope allows an app to access departments' supervisor.

| | | 

[[API] Search department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/search)[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] List department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/filter)

View All  
  
View department's name

Advanced

directory:department.name:read

| 

This scope allows an app to access departments' name.

| | | 

[[API] Search department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/search)[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] List department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/filter)

View All  
  
View department's ranking weight factor

Advanced

directory:department.order_weight:read

| 

This scope allows an app to access a department's ranking weight factor under its parent department.

| | | 

[[API] Search department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/search)[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] List department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/filter)

View All  
  
View department's organization structure

Advanced

directory:department.organization:read

| 

With this scope added, an app can access the following information of departments: Parent department ID Whether any sub-department exists Count of department members and sub-departments Ranking weight factor under parent department

| | | 

[[API] Search department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/search)[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] List department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/filter)

View All  
  
View department's parent department ID

Advanced

directory:department.parent_id:read

| 

This scope allows an app to access departments' parent department ID.

| | | 

[[API] Search department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/search)[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] List department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/filter)

View All  
  
View department's enabled status

Advanced

directory:department.status:read

| 

This scope allows an app to view whether a department is enabled or disabled.

| | | 

[[API] Search department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/search)[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] List department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/filter)

View All  
  
Update department

Advanced

directory:department.update:write

| 

With this scope added, an app can update department information.

| | | 

[[API] Update department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/patch)  
  
View department list by accessing API

Advanced

directory:department:list

| 

This scope allows an app to query departments that meet specified conditions.

| | | 

[[API] List department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/filter)  
  
View department information by accessing API

Advanced

directory:department:read

| 

This scope allows an app to access the information of departments by department ID. Note: Accessing detailed department information may require additional scopes. Please refer to API documentation for details.

| | | 

[[API] Batch get department info](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/mget)[[Event] Department Created](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/events/created)[[Event] Department Modified](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/events/updated)

View All  
  
Search department

Advanced

directory:department:search

| 

This scope allows an app to search for departments by name.

| | | 

[[API] Search department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/search)  
  
Create, update, delete department

Advanced

directory:department:write

| 

With this scope added, an app can: Create department Update department information Delete department

| | | 

[[API] Update department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/patch)[[API] Create department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/create)[[API] Delete department](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/delete)  
  
View employee's account activity status

Advanced

directory:employee.base.active_status:read

| 

This scope allows an app to access employees' account activity status, including "active", "inactive", "deactivated", etc.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's avatar

Advanced

directory:employee.base.avatar:read

| 

This scope allows an app to access employees' avatar URL.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's profile page background

Advanced

directory:employee.base.background_image:read

| 

This scope allows an app to access the URL of employees' profile page background image URL.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's basic personal information

Advanced

directory:employee.base.base:read

| 

With this scope added, an app can access the following information of the employee: ID Last name First name Full name Alias Avatar Profile page background Bio Source of employee data Data residency List of license seat IDs assigned to the employee

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's custom field value

Advanced

directory:employee.base.custom_field:read

| 

This scope allows an app to access employees' custom field values.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View source of employee data

Advanced

directory:employee.base.data_source:read

| 

This scope allows an app to access the source of employee data, including Admin Console, CoreHR, etc.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)  
  
View employee's department information

Advanced

directory:employee.base.department:read

| 

This scope allows an app to access employees' department information and their ranking within the department. Note: Accessing detailed department information may require additional scopes. Please refer to API documentation for details.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's department structure

Advanced

directory:employee.base.department_path:read

| 

This scope allows an app to access employees' department path information.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)  
  
View employee's ranking in department

Advanced

directory:employee.base.dept_order:read

| 

This scope allows an app to access employees' ranking information within their department, including their ranking weight factor, whether the department is their main department, etc.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's bio

Advanced

directory:employee.base.description:read

| 

This scope allows an app to access employees' bio.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's dotted-line manager ID

Advanced

directory:employee.base.dotted_line_leaders:read

| 

This scope allows an app to access employees' dotted-line manager ID.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's work email

Advanced

directory:employee.base.email:read

| 

With this scope added, an app can retrieve the work email of employees.

| | | 

[[API] Obtain single user's information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/get)[[API] Modify user information in part](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/patch)[[API] Create a user](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/create)

View All  
  
View employee's business email

Advanced

directory:employee.base.enterprise_email:read

| 

This scope allows an app to access employees' business email and alias email address.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)  
  
View employee's alias email address

Advanced

directory:employee.base.enterprise_email_alias:read

| 

This scope allows an app to access employees' alias email address.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)  
  
View employee's custom ID

Advanced

directory:employee.base.external_id:read

| 

This scope allows an app to access employees' custom ID.

| | |   
  
View employee's gender

Advanced

directory:employee.base.gender:read

| 

This scope allows an app to access employees' gender.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's data residency

Advanced

directory:employee.base.geo:read

| 

This scope allows an app to access employees' data residency.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)  
  
Create, update, delete employee's data residency

Advanced

directory:employee.base.geo:write

| 

With this scope added, an app can create, update, delete employees' data residency when creating new members.

| | |   
  
Verify if employee has admin access

Advanced

directory:employee.base.is_admin:read

| 

This scope allows an app to verify if an employee is a regular admin (admin roles other than the primary admin) in the organization.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)  
  
Verify if employee has primary admin access

Advanced

directory:employee.base.is_primary_admin:read

| 

This scope allows an app to verify if an employee is a primary admin in the organization.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)  
  
View employee's offboarding status

Advanced

directory:employee.base.is_resigned:read

| 

This scope allows an app to get whether an employee has left the organization.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's manager information

Advanced

directory:employee.base.leader:read

| 

This scope allows an app to access employees' direct and dotted-line manager ID.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's direct manager ID

Advanced

directory:employee.base.leader_id:read

| 

This scope allows an app to access employees' direct manager ID.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's phone number

Advanced

directory:employee.base.mobile:read

| 

This scope allows an app to access employees' phone number.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's alias

Advanced

directory:employee.base.name.another_name:read

| 

This scope allows an app to access employees' alias.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's first name

Advanced

directory:employee.base.name.first_name:read

| 

This scope allows an app to access employees' first name.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's last name

Advanced

directory:employee.base.name.last_name:read

| 

This scope allows an app to access employees' last name.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's name

Advanced

directory:employee.base.name.name:read

| 

This scope allows an app to access employees' name.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's offboarding time

Advanced

directory:employee.base.resign_time:read

| 

This scope allows an app to access employees' offboarding time.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's role information

Advanced

directory:employee.base.role:read

| 

This scope allows an app to verify if an employee is a primary admin or a regular admin.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)  
  
View employee's status information

Advanced

directory:employee.base.status:read

| 

This scope allows an app to access employees' account status and employment status.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's license seats

Advanced

directory:employee.base.subscription_ids:read

| 

This scope allows an app to access the list of license seat IDs assigned to employees.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)  
  
Create, update, delete employee's license seat

Advanced

directory:employee.base.subscription_ids:write

| 

With the scope added, an app can assign license seats to employees when creating new members.

| | |   
  
Create employee

Advanced

directory:employee.create:write

| 

With this scope added, an app can create employees.

| | | 

[[API] Create employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/create)  
  
Get employee's ID conversion information

Basic

directory:employee.idconvert:read

| 

With this scope added, an app can use the idconvert API to retrieve alternative ID values for employees.

| | |   
  
Terminate employee

Advanced

directory:employee.resign:write

| 

With this scope added, an app can terminate employees.

| | | 

[[API] Delete employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/delete)  
  
Restore employee

Advanced

directory:employee.resurrect:write

| 

With this scope added, an app can recover employees who left the organization within the last 30 days.

| | | 

[[API] Reinstate departed employees](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/resurrect)  
  
更新待离职员工

Advanced

directory:employee.to_be_resigned:write

| 

This scope allows an app to update the status of employees who are in the process of leaving the organization, as well as reinstate employees with a pending departure.

| | | 

[[API] Update pre-resigned members to un-resigned employees](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/regular)[[API] Update un-resigned employees to be resigned](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/to_be_resigned)  
  
Update employee

Advanced

directory:employee.update:write

| 

With this scope added, an app can update employee information.

| | | 

[[API] Update employee information](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/patch)  
  
View employee's basic work information

Advanced

directory:employee.work.base_work:read

| 

With this scope added, an app can access the following information of employees: Country or region of work Work location Physical seat No. in office Employee ID Phone extension number

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's workforce type

Advanced

directory:employee.work.employment_type:read

| 

This scope allows an app to access employees' workforce type, including custom workforce types defined by the organization.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's phone extension number

Advanced

directory:employee.work.extension_number:read

| 

This scope allows an app to access employees' phone extension number.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's Employee ID

Advanced

directory:employee.work.job_number:read

| 

This scope allows an app to access employees' Employee ID.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's job information

Advanced

directory:employee.work.job_title:read

| 

This scope allows an app to access employees' job information. Note: Accessing detailed job information may require additional scopes. Please refer to API documentation for details.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's onboarding date

Advanced

directory:employee.work.join_date:read

| 

This scope allows an app to access employees' onboarding date.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's position information

Advanced

directory:employee.work.positions:read

| 

This scope allows an app to access employees' position information, including: Job code Job title Whether the job is main job Manager's ID Manager's job code Department ID

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's offboarding date

Advanced

directory:employee.work.resign_date:read

| 

This scope allows an app to retrieve the date an employee's employment was terminated.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's offboarding reason

Advanced

directory:employee.work.resign_reason:read

| 

This scope allows an app to obtain information about the primary cause of an employee's termination (e.g., personal, professional).

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's offboarding note

Advanced

directory:employee.work.resign_remark:read

| 

This scope allows an app to retrieve any supplementary information documented about an employee's termination.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's offboarding type

Advanced

directory:employee.work.resign_type:read

| 

This scope allows an app to identify the category of an employee's termination (e.g., self-initiated, employer-initiated).

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's employment status

Advanced

directory:employee.work.staff_status:read

| 

This scope allows an app to access employees' current employment status, including "active", "terminated", etc.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's country/region of work

Advanced

directory:employee.work.work_country_or_region:read

| 

This scope allows an app to access employees' work country or region code.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's work location

Advanced

directory:employee.work.work_place:read

| 

This scope allows an app to access employees' work location information. Note: Accessing detailed location information may require additional scopes. Please refer to API documentation for details.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee's physical seat ID

Advanced

directory:employee.work.work_station:read

| 

This scope allows an app to access employees' physical seat ID in their office.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
View employee list by accessing API

Advanced

directory:employee:list

| 

This scope allows an app to query employees who meet specified conditions.

| | | 

[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)  
  
View employee information by accessing API

Advanced

directory:employee:read

| 

This scope allows an app to access employees' detailed information by ID. Note: Accessing more fields may require additional scopes. Please refer to API documentation for details.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[Event] Employee modified](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/events/updated)[[Event] Employee to be resigned](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/events/to_be_resigned)

View All  
  
Search employee

Advanced

directory:employee:search

| 

This scope allows an app to search for employees by name, ID, mobile number, or email.

| | | 

[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)  
  
Create, update, terminate, recover employee

Advanced

directory:employee:write

| 

With this scope added, an app can: Create employee Update employee information Terminate employee Restore employee who left within 30 days

| | | 

[[API] Create employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/create)[[API] Update employee information](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/patch)[[API] Delete employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/delete)

View All  
  
Create, update, delete custom workforce type

Advanced

directory:employee_type_enum:write

| 

With this scope added, an app can: Create custom workforce type Update custom workforce type Delete custom workforce type

| | |   
  
View job's basic information

Advanced

directory:job_title.base:read

| 

With this scope added, an app can access the following information of job: ID Name Description Data source

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)  
  
View job's status

Advanced

directory:job_title.status:read

| 

This scope allows an app to access the activation status of jobs.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)  
  
Create, update, delete job

Advanced

directory:job_title:write

| 

With this scope added, an app can: Create job Update job Delete job

| | |   
  
View location's basic information

Advanced

directory:place.base:read

| 

With this scope added, an app can access the following information of locations: ID Name Description Data source

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)  
  
View location's status

Advanced

directory:place.status:read

| 

This scope allows an app to access the activation status of locations.

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)  
  
Create, update, delete location

Advanced

directory:place:write

| 

With this scope added, an app can: Create location Update location Delete location

| | |   
  
Base

| 

|  |  |   
  
Duplicate base

Advanced

base:app:copy

| 

This scope allows an app to make duplicates of bases.

| | |   
  
创建多维表格

Advanced

base:app:create

| 

创建多维表格

| | |   
  
获取多维表格信息

Advanced

base:app:read

| 

获取多维表格信息

| | |   
  
更新多维表格

Advanced

base:app:update

| 

更新多维表格

| | |   
  
新增协作者

Advanced

base:collaborator:create

| 

新增协作者

| | |   
  
删除协作者

Advanced

base:collaborator:delete

| 

删除协作者

| | |   
  
列出协作者

Advanced

base:collaborator:read

| 

列出协作者

| | |   
  
复制仪表盘

Advanced

base:dashboard:copy

| 

复制仪表盘

| | |   
  
获取仪表盘信息

Advanced

base:dashboard:read

| 

获取仪表盘信息

| | |   
  
新增字段

Advanced

base:field:create

| 

新增字段

| | |   
  
删除字段

Advanced

base:field:delete

| 

删除字段

| | |   
  
获取字段信息

Advanced

base:field:read

| 

获取字段信息

| | |   
  
更新字段

Advanced

base:field:update

| 

更新字段

| | |   
  
获取表单数据

Advanced

base:form:read

| 

获取表单数据

| | |   
  
更新表单数据

Advanced

base:form:update

| 

更新表单数据

| | |   
  
新增记录

Advanced

base:record:create

| 

新增记录

| | |   
  
删除记录

Advanced

base:record:delete

| 

删除记录

| | |   
  
检索特定记录

Advanced

base:record:read

| 

检索特定记录

| | |   
  
根据条件搜索记录

Advanced

base:record:retrieve

| 

根据条件搜索记录

| | |   
  
更新记录

Advanced

base:record:update

| 

更新记录

| | |   
  
Add custom role

Advanced

base:role:create

| 

This scope allows an app to add custom roles in bases.

| | |   
  
Delete custom role

Advanced

base:role:delete

| 

This scope allows an app to delete the custom roles in bases.

| | |   
  
Read custom role

Advanced

base:role:read

| 

This scope allows an app to view the custom roles in bases.

| | |   
  
Update custom role

Advanced

base:role:update

| 

This scope allows an app to update the custom roles in bases.

| | |   
  
新增数据表

Advanced

base:table:create

| 

新增数据表

| | |   
  
删除数据表

Advanced

base:table:delete

| 

删除数据表

| | |   
  
获取数据表信息

Advanced

base:table:read

| 

获取数据表信息

| | |   
  
更新数据表

Advanced

base:table:update

| 

更新数据表

| | |   
  
检索视图

Advanced

base:view:read

| 

检索视图

| | |   
  
新增、更新或删除视图

Advanced

base:view:write_only

| 

新增、更新或删除视图

| | |   
  
Block

| 

|  |  |   
  
Create and update BlockEntity

Basic

block:entity

| 

This scope allows an app to create and update BlockEntity. Stored on the Open Platform server, BlockEntity is a string of standard data structures, including BlockID, SourceMeta, SourceData, etc. A block needs BlockEntity data to render. Through the creation and update of BlockEntity, blocks of the same blockID will receive the same data push.

| | | 

[[API] update block entity](/document/uAjLw4CM/ukTMukTMukTM/block-v2/entity/update)[[API] Create block entity](/document/uAjLw4CM/ukTMukTMukTM/block-v2/entity/create)  
  
Push sync data to a block

Basic

block:message

| 

This scope allows an app to push sync data to its block. Sync data refers to data which can be displayed in a block on a user-by-user basis. Through the push of sync data, data displayed in the block can be differentiated by individual users. 

| | | 

[[API] PushMessage](/document/uAjLw4CM/ukTMukTMukTM/block-v2/message/create)  
  
Financial Access Platform

| 

|  |  |   
  
Read and write business financial data

Advanced

financial_access_platform:data:write

| 

This scope allows an app to read and write the financial data of corresponding business lines.

| | |   
  
Collaboration Plugins

| 

|  |  |   
  
Activate and deactivate collaboration plugin

Basic

collab_plugins:collab_plugins

| 

This scope allows an app to activate or deactivate collaboration plugins.

| | |   
  
View linking relationship changes of collaboration plugin

Basic

collab_plugins:collab_plugins.relation.change:read

| 

This scope allows an app to view changes in the linking relationships of collaboration plugins, such as the linking and unlinking between entity and group.

| | |   
  
Enterprise Application Integration Platform

| 

|  |  |   
  
Read caseload capacity of law firms and attorneys

Advanced

ea_integration_platform:lawfirm_attorney_capacity:read

| 

This scope allows an app to retrieve the caseload capacity information of law firms and attorneys in the Symphony system.

| | |   
  
Feishu Aily

| 

|  |  |   
  
View data and knowledge assets in Aily

Basic

aily:data_asset:read

| 

This scope allows an app to access data and knowledge assets in the Feishu Aily.

| | |   
  
Upload data and knowledge files

Basic

aily:data_asset:upload_file

| 

With this scope added, an app can upload data and knowledge files. User permissions control will be consistent with end-user permissions configuration on the platform.

| | |   
  
Create, update, delete data and knowledge assets in Aily

Basic

aily:data_asset:write

| 

With this scope added, an app can create, update, and delete data and knowledge assets in the Aily. User permissions control will be consistent with end-user permissions configuration on the platform.

| | |   
  
Read file

Advanced

aily:file:read

| 

This scope allows an app to retrieve information about files uploaded to Aily.

| | |   
  
Upload file

Advanced

aily:file:write

| 

This scope allows an app to upload files to Aily, so that they can referenced in subsequent actions.

| | |   
  
Execute Knowledge Q&A capability

Advanced

aily:knowledge:ask

| 

This scope allows an app to leverage the Knowledge Q&A capability of an AI companion.

| | |   
  
智能伙伴知识库读取

Advanced

aily:knowledge:read

| 

智能伙伴知识库读取

| | |   
  
智能伙伴知识写入

Advanced

aily:knowledge:write

| 

智能伙伴知识写入

| | |   
  
Read message

Advanced

aily:message:read

| 

This scope allows an app to read messages in sessions created in Aily.

| | |   
  
Send message

Advanced

aily:message:write

| 

This scope allows an app to send messages in sessions created in Aily.

| | |   
  
Read run information

Basic

aily:run:read

| 

This scope allows an app to access the information of runs within an Aily agent, including their start time, end time, and status.

| | |   
  
Create run

Basic

aily:run:write

| 

This scope allows your app to create a run using session content in a specified Aily agent.

| | |   
  
Read session information

Advanced

aily:session:read

| 

This scope allows an app to access the information of sessions created in Aily, including their create time, context, etc.

| | |   
  
Read and write session information

Advanced

aily:session:write

| 

This scope allows an app to create, update, and delete the information of sessions created in Aily, including their create time, context, etc.

| | |   
  
View skill information

Basic

aily:skill:read

| 

This scope allows an app to retrieve skills created in the Feishu Aily.

| | |   
  
Execute skill

Basic

aily:skill:write

| 

This scope allows an app to execute skills created in the Feishu Aily.

| | |   
  
CardKit

| 

|  |  |   
  
Get card information

Basic

cardkit:card:read

| 

With this scope added, an app can retrieve the card instance ID associated with the card type using message_id. Once you have the card instance ID, you can use the Update Card API to update the card content.

| | |   
  
Create and update card

Basic

cardkit:card:write

| 

With this scope added, an app can create card instances using the Create Card API and use them in functions such as sending messages and preview links. Once a card instance is successfully created, you can update the card content using APIs for full or partial updates.

| | | 

[[API] Create card entity](/document/uAjLw4CM/ukTMukTMukTM/cardkit-v1/card/create)[[API] Patch Update Element](/document/uAjLw4CM/ukTMukTMukTM/cardkit-v1/card-element/patch)[[API] Update card config](/document/uAjLw4CM/ukTMukTMukTM/cardkit-v1/card/settings)

View All  
  
获取卡片模板信息

Basic

cardkit:template:read

| 

获取卡片模板信息

| | |   
  
Feishu aPaaS

| 

|  |  |   
  
Query environment variables

Advanced

app_engine:application.environment_variable:read

| 

With this scope enabled, an app can view the environment variables of apps built on the Feishu aPaaS within your organization, including their name, description, value, etc.

| | |   
  
View monitoring events for Feishu aPaaS apps

Basic

app_engine:application.event:read

| 

This scope allows an app to retrieve monitoring events for Feishu aPaaS apps.

| | |   
  
获取事件订阅器

Advanced

app_engine:application.event_subscriber:read

| 

获取事件订阅器

| | |   
  
Execute function

Advanced

app_engine:application.function:write

| 

With this scope enabled, you can execute the custom functions in apps built on the Feishu aPaaS within your organization.

| | |   
  
View monitoring logs for Feishu aPaaS apps

Basic

app_engine:application.log:read

| 

This scope allows an app to retrieve monitoring logs for Feishu aPaaS apps.

| | |   
  
View monitoring metrics for Feishu aPaaS apps

Basic

app_engine:application.metric:read

| 

With this scope added, an app can retrieve monitoring metrics of Feishu aPaaS apps.

| | |   
  
View approvals on Feishu aPaaS

Advanced

app_engine:approval:read

| 

With this scope added, an app can obtain approval information from the Feishu aPaaS, including approver identities, initiator details, approval specifics, comments, etc.

| | |   
  
Modify approvals on Feishu aPaaS

Advanced

app_engine:approval:write

| 

With this scope added, an app can modify approval tasks within the Feishu aPaaS by approving, rejecting, transferring tasks, and adding an additional approver.

| | |   
  
Get app's basic information

Advanced

app_engine:apps:read

| 

With this scope added, an app can obtain the basic information of apps under the organization, such as app namespace, app name, etc.

| | |   
  
Download attachments on Feishu aPaaS

Advanced

app_engine:attachment:read

| 

With this scope added, an app can download files uploaded to the Feishu aPaaS.

| | |   
  
Upload, delete attachments on Feishu aPaaS

Advanced

app_engine:attachment:write

| 

With this scope added, an app can upload files to the Feishu aPaaS and delete uploaded files.

| | |   
  
Query dataset and its fields

Advanced

app_engine:dataset.meta:read

| 

With this scope added, an app can query the basic information of datasets and their fields.

| | |   
  
Query records in dataset

Advanced

app_engine:dataset.record:read

| 

With this scope added, an app can query record data within datasets.

| | |   
  
执行流程

Advanced

app_engine:flow:write

| 

执行流程

| | |   
  
Query global options

Advanced

app_engine:global_option:read

| 

With this scope added, an app can query the global options configured on the Feishu aPaaS.

| | |   
  
Query object and its fields

Advanced

app_engine:object.meta:read

| 

With this scope added, an app can query the basic information of objects and their fields.

| | |   
  
View object record

Advanced

app_engine:object.record:read

| 

This scope allows an app to view custom object records.

| | |   
  
Create, update, delete object record

Advanced

app_engine:object.record:write

| 

This scope allows an app to create, update, and delete custom object records.

| | |   
  
Edit users assigned to record access permission

Advanced

app_engine:record_permission.member:write

| 

This scope allows an app to edit the user list assigned to specific record access permissions.

| | |   
  
Edit users assigned to role

Advanced

app_engine:role.member:write

| 

This scope allows an app to edit the user list assigned to specific roles.

| | |   
  
Get role configurations

Advanced

app_engine:role:read

| 

This scope allows an app to query role permission configurations, authorized user scopes, etc.

| | |   
  
View seat activity details

Basic

app_engine:seat_activities:read

| 

With this scope added, an app can access seat activity details within the organization, such as seat activity time and user ID.

| | |   
  
View seat allocation details

Advanced

app_engine:seat_assignments:read

| 

With this scope added, an app can access seat allocation details within the organization, such as user ID and app namespace.

| | |   
  
View audit logs on Feishu aPaaS

Advanced

app_engine:security.audit_log:read

| 

This scope allows an app to access audit logs on the Feishu aPaaS. These logs include login activities and enterprise management records.

| | |   
  
Legacy scope

| 

|  |  |   
  
使用数据保险箱时根据权限判断是否过滤敏感人员信息

Advanced

ability:security_and_compliance.exempt_kp_protect

| 

使用数据保险箱时根据权限判断是否过滤敏感人员信息

| | |   
  
Obtain overview data of employees' app using (legacy version)

Advanced

admin:app.usage.detail:readonly

| 

This scope allows an app to view the list of people who have access to a certain app.

| | |   
  
Obtain overview data of employees' app using

Advanced

admin:app.usage.overview:readonly

| 

This scope allows an app to view the statistics of a certain app, such as number of active users, cumulative number of active users and other indicators.

| | |   
  
Obtain overview data of messages sent by the bot

Advanced

admin:message.bot.overview:readonly

| 

This scope allows an app to view the messaging statistics of a bot in a certain period, including the number of sent messages, the number of people who have received the messages, and the number of people who have read the messages.

| | |   
  
【废弃】查询环境变量

Advanced

app_engine:application.global_variable:read

| 

【废弃】查询环境变量

| | |   
  
Retrieve shared libraries on Feishu Low-Code Platform

Advanced

app_engine:component_lib:read

| 

With this scope added, an app can retrieve the list of shared library versions from the Feishu Low-Code Platform.

| | |   
  
更新应用配置

Advanced

application:application:write

| 

更新应用配置

| | |   
  
View, comment, edit, and manage Base (In Suite)

Advanced

bitable:bitable

| 

This scope is no longer maintained and cannot be added to your app. Please request the scope "bitable:app" (View, comment, edit and manage Base) instead.

| | | 

[[API] DeletePermissionMember](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/permission-member/delete)[[API] UpdatePermissionMember](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/permission-member/update)[[API] Add permissions](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/permission-member/create)

View All  
  
View, comment, and export Base (In Suite)

Advanced

bitable:bitable:readonly

| 

This scope is no longer maintained and cannot be added to your app. Please request the scope "bitable:app:readonly" (View, comment, and export Base) instead.

| | |   
  
查询BlockEntity内容

Basic

block:entity:readlonly

| 

查询BlockEntity内容

| | |   
  
查看、创建、修改、删除客户360客户信息

Advanced

c360:account

| 

查看、创建、修改、删除客户360客户信息

| | |   
  
查看客户360客户信息

Advanced

c360:account:readonly

| 

查看客户360客户信息

| | |   
  
获得客户360对象信息变更事件推送

Advanced

c360:object:event

| 

获得客户360对象信息变更事件推送

| | |   
  
查看、创建、修改、删除客户360商机信息

Advanced

c360:opportunity

| 

查看、创建、修改、删除客户360商机信息

| | |   
  
查看客户360商机信息

Advanced

c360:opportunity:readonly

| 

查看客户360商机信息

| | |   
  
查看、创建、修改、删除客户360订单信息

Advanced

c360:order

| 

查看、创建、修改、删除客户360订单信息

| | |   
  
查看客户360订单信息

Advanced

c360:order:readonly

| 

查看客户360订单信息

| | |   
  
查看客户360跟进记录信息

Advanced

c360:record_follow:readonly

| 

查看客户360跟进记录信息

| | |   
  
Access Calendar

Advanced

calendar:calendar:access

| 

Obtain permissions of all calendar APIs. Note: This scope is no longer maintained and cannot be added to your app. Please request the scope "calendar:calendar" (Update calendar and event information) instead.

| | |   
  
Connect to Exchange server

Advanced

calendar:exchange.bingdings:create

| 

This scope allows an app to connect to the Exchange server.

| | |   
  
Disconnect from Exchange server

Advanced

calendar:exchange.bingdings:delete

| 

This scope allows an app to disconnect from the Exchange server.

| | |   
  
Read connection to Exchange server

Advanced

calendar:exchange.bingdings:read

| 

This scope allows an app to read the connection to the Exchange server.

| | |   
  
Read trust parties as an app

Advanced

contact:collaboration.tenant:readonly

| 

This scope allows an app to access the organizational structure of trust parties.

| | |   
  
Update contacts

Advanced

contact:contact.old

| 

This scope allows an app to update user, department, and workforce type. Note: This scope is no longer maintained and cannot be added to your app. Please request the scope "contact:contact" (Update Contacts) instead.

| | |   
  
Access Contacts as an app

Basic

contact:contact:access_as_app

| 

This scope allows an app to use tenant_access_token to obtain permissions of the following APIs: 1\. Read user information: including obtain information of single user, obtain user list, and obtain user change events 2\. Read department information: including obtain information of single department, obtain department information list, obtain parent department information, search department, and obtain department change events 3\. Read workforce type: including query workforce type and workforce change events 4\. Access events of any change in the range of contacts data an app can access Note: Additional scopes may be required to use certain fields of the APIs. For more information, please refer to relevant documentation.

| | | 

[[API] Obtain parent department information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/parent)[[API] Modify department information in part](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/patch)[[API] Delete a User](/document/ukTMukTMukTM/uUzNz4SN3MjL1czM)

View All  
  
Read contacts

Advanced

contact:contact:readonly

| 

This scope is deprecated.

| | | 

[[API] Obtain parent department information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/parent)[[API] Modify department information in part](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/patch)[[API] Obtain single user's information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/get)

View All  
  
Obtain the basic information of user's contacts

Basic

contact:user.base_old:readonly

| 

This scope is deprecated.

| | |   
  
Obtain user's account information

Basic

contact:user.identity:readonly

| 

This scope is deprecated.

| | |   
  
Obtain user's union ID

Advanced

contact:user.union_id:readonly

| 

This scope allows an app to query a user's open_id/user_id with union_id. Note: This scope is no longer maintained and cannot be added to your app. Please request the scope "contact:user.employee_id:readonly" (Obtain user ID) instead.

| | | 

[[API] Obtain single user's information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/get)[[API] Modify user information in part](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/patch)[[API] Create a user](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/create)

View All  
  
Obtain basic data information (legacy version)

Advanced

corehr:common_data.basic_data.read

| 

获取基础数据信息

| | |   
  
读写公司信息

Advanced

corehr:companies

| 

读写公司信息

| | |   
  
获取公司信息

Advanced

corehr:companies:readonly

| 

获取公司信息

| | |   
  
读写成本中心信息（废弃）

Advanced

corehr:cost_centers

| 

读写成本中心信息（废弃）

| | |   
  
获取货币信息

Advanced

corehr:currencies:readonly

| 

获取货币信息

| | |   
  
获取自定义字段信息

Advanced

corehr:custom_fields:readonly

| 

获取自定义字段信息

| | |   
  
更新人员类型信息

Advanced

corehr:employee_types

| 

更新人员类型信息

| | |   
  
获取人员类型信息

Advanced

corehr:employee_types:readonly

| 

获取人员类型信息

| | |   
  
获取员工是否回流

Advanced

corehr:employment.custom_field.whether_returnee:read

| 

获取员工是否回流

| | |   
  
获取地理库信息

Advanced

corehr:geographic_datas:readonly

| 

获取地理库信息

| | |   
  
更新职务序列信息

Advanced

corehr:job_families

| 

更新职务序列信息

| | |   
  
获取职务序列信息

Advanced

corehr:job_families:readonly

| 

获取职务序列信息

| | |   
  
更新职务级别信息

Advanced

corehr:job_levels

| 

更新职务级别信息

| | |   
  
Obtain job level information (legacy version)

Advanced

corehr:job_levels:readonly

| 

获取职务级别信息

| | |   
  
更新职务信息

Advanced

corehr:jobs

| 

更新职务信息

| | |   
  
获取职务信息

Advanced

corehr:jobs:readonly

| 

获取职务信息

| | |   
  
Update location information (legacy version)

Advanced

corehr:locations

| 

更新地点信息

| | |   
  
Obtain location information (legacy version)

Advanced

corehr:locations:readonly

| 

获取地点信息

| | |   
  
更新国家证件类型信息

Advanced

corehr:national_id_types

| 

更新国家证件类型信息

| | |   
  
获取国家证件类型信息

Advanced

corehr:national_id_types:readonly

| 

获取国家证件类型信息

| | |   
  
读写工时制度信息

Advanced

corehr:working_hours_types

| 

读写工时制度信息

| | |   
  
获取工时制度信息

Advanced

corehr:working_hours_types:readonly

| 

获取工时制度信息

| | |   
  
创建、更新用户数据迁移任务（已迁移至security_and_compliance:user_migration_task)

Advanced

data_compliance:user_migration_task

| 

创建、更新用户数据迁移任务（已迁移至security_and_compliance:user_migration_task)

| | |   
  
查看用户数据迁移任务(已迁移至security_and_compliance:user_migration_task:readonly)

Basic

data_compliance:user_migration_task:readonly

| 

查看用户数据迁移任务(已迁移至security_and_compliance:user_migration_task:readonly)

| | |   
  
101184

Advanced

directory:bank_account:write

| 

101184

| | |   
  
查看员工雇佣信息

Advanced

directory:employee.work.employment:read

| 

查看员工雇佣信息

| | | 

[[API] Obtain employee information in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/mget)[[API] Get employee list in batches](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/filter)[[API] Search employee](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/search)

View All  
  
Access Docs as a user

Advanced

docs:docs:operate_as_user

| 

This scope is deprecated.

| | |   
  
查看云文档协作者的权限

Advanced

docs:permission.member:read

| 

查看云文档协作者的权限

| | |   
  
查看云文档权限设置的权限

Advanced

docs:permission.public:read

| 

查看云文档权限设置的权限

| | |   
  
Obtain resources list of Help Desk

Advanced

helpdesk:resource.list:readonly

| 

View details of Help Desk resources, including ticket details fields, FAQs, updates, agent status, schedules, skills, etc. Note: This scope is no longer maintained and cannot be added to your app. Please request the scope "helpdesk:all:readonly" (Obtain resources details of Help Desk) instead.

| | |   
  
Subscribe to events related to accessing bot chat

Basic

im:chat.bot_p2p_chat.access_event:read

| 

With this scope added, an app can subscribe to events related to users accessing their chat with its bot.

| | |   
  
读取新版群置顶

Advanced

im:chat.chat_pins.read

| 

读取新版群置顶

| | |   
  
操作新版群置顶

Advanced

im:chat.chat_pins.write_only

| 

操作新版群置顶

| | |   
  
Read group information (legacy version)

Advanced

im:chat.group_info:readonly

| 

This scope allows an app to get group information, including: group name, group description, group avatar, group owner ID, group mode and type, visibility of system message notifying joining or leaving a group, posting permission of group members, group joining approval, and Tenant Key. Note: This scope is no longer being maintained. We recommend you request the scope "im:chat:read" (View group information) or "im:chat.members:read" (View group members) instead.

| | | 

[[API] Search All Groups to Which User Belongs](/document/ukTMukTMukTM/uUTOyUjL1kjM14SN5ITN)[[API] Obtain Member List](/document/ukTMukTMukTM/uUzMwUjL1MDM14SNzATN)[[API] Obtain Group List to Which User Belongs](/document/ukTMukTMukTM/uQzMwUjL0MDM14CNzATN)

View All  
  
Read group chat messages mentioning the bot (legacy version)

Basic

im:message.group_at_msg

| 

Receive messages mentioning the bot in a group chat. Note: This scope is no longer being maintained. We recommend you request the scope "im:message.group_at_msg:readonly" (Obtain group messages mentioning the bot) instead.

| | | 

[[Event] Receive message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/events/receive)  
  
Obtain all messages in the associated group chats

Advanced

im:message.group_msg:readonly

| 

Receive all messages in the group chat to which its bot has been added.

| | | 

[[Event] Receive message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/events/receive)  
  
Update the information of groups created by the app (legacy version)

Advanced

im:message.groups

| 

Update the information of a group created by the app, including: group name, group description, group avatar, group owner ID, group mode and type, visibility of system message notifying joining or leaving a group, posting permission of group members, group joining approval, etc. Note: This scope is no longer being maintained. We recommend you request the scope "im:chat:operate_as_owner" (Update the information of groups created by app) instead.

| | | 

[[API] Remove users or bots from a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-members/delete)[[API] Delete a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/delete)[[API] Add users or bots to a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-members/create)

View All  
  
Read chat history for private and group chats

Basic

im:message.history:readonly

| 

This scope is no longer maintained and cannot be added to your app. Please request the scope "im:message" (Read and send messages in private and group chats) instead.

| | | 

[[API] Get chat history](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/list)[[API] Obtain resource files in messages](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message-resource/get)  
  
Read private messages sent to the bot (legacy version)

Basic

im:message.p2p_msg

| 

Receive messages sent by users in private chats. Note: This scope is no longer being maintained. We recommend you request the scope "im:message.p2p_msg:readonly" (Obtain private messages sent to the bot) instead.

| | | 

[[Event] Receive message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/events/receive)  
  
Obtain recalling actions in chats

Advanced

im:message.revert_msg:readonly

| 

This scope is no longer maintained and cannot be added to your app. Please request the scope "im:message" (Read and send messages in private and group chats) instead.

| | |   
  
Obtain the basic information of messages V2

Basic

im:message:basic

| 

This scope is no longer maintained and cannot be added to your app. Please request the scope "im:message:readonly" (Read messages in private and group chats) instead.

| | | 

[[API] Query the read status of message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/read_users)  
  
Send messages V2

Basic

im:message:send

| 

This scope is no longer maintained and cannot be added to your app. Please request the scope "im:message" (Read and send messages in private and group chats) instead.

| | | 

[[API] Reply message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/reply)[[API] Send message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/create)  
  
Send messages in group chats they have not joined

Advanced

im:message:send_any_group

| 

This scope is no longer maintained and cannot be added to your app. Please request the scope "im:message" (Read and send messages in private and group chats) instead.

| | |   
  
Upload files V2

Advanced

im:resource:upload

| 

This scope is no longer maintained and cannot be added to your app. Please request the scope "im:resource" (Read and upload images or other files) instead.

| | | 

[[API] Upload image](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/image/create)[[API] Upload file](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/file/create)  
  
View, create, update, and delete Moments content and sections

Advanced

moments:moments

| 

This scope allows an app to perform operations on the Moments content as a user, including querying posts, comments, message reaction, and section list, and creating and deleting posts, comments, and message reaction. It cannot be used to create section resources, and can only manage the data of authorized users. Note: To manage company's data, please request the scope "moments:moments:access_all" (Manage all Moments data of tenant) instead.

| | | 

[[API] Upload Media](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/media/upload_all)[[API] Multipart Upload Media (Upload)](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/media/upload_part)[[API] Get Temporary Download URL of Media](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/media/batch_get_tmp_download_url)

View All  
  
安全的错误日志

Advanced

security_and_compliance:audit_log.security_err_log:read

| 

安全的错误日志

| | |   
  
DLP(集成天空卫士)系统执行日志读权限 (不支持申请)

Advanced

security_and_compliance:dlp_skg_execute_log:read

| 

DLP(集成天空卫士)系统执行日志读权限 (不支持申请)

| | |   
  
使用数据保险箱功能审计特定成员

Advanced

security_and_compliance:usts

| 

使用数据保险箱功能审计特定成员

| | |   
  
Export member content via content auditing (USTS)

Advanced

security_and_compliance:vault.usts

| 

With this scope added, an app can access the content auditing feature (USTS) to export member-generated content, including messages, documents, emails, minutes, calendar data, etc.

| | |   
  
[Previous:Server API list](/document/server-docs/getting-started/server-api-list)[Next:Server SDK](/document/ukTMukTMukTM/uETO1YjLxkTN24SM5UjN)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=e028ca71-2e87-4839-bb2b-33265272b26d&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=85159b09-eec0-4941-bcc4-423b4abe3bc9&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgetting-started%2Fscope-list&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=e028ca71-2e87-4839-bb2b-33265272b26d&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=85159b09-eec0-4941-bcc4-423b4abe3bc9&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgetting-started%2Fscope-list&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
