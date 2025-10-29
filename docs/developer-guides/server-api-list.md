---
title: Server API list
url: https://open.larksuite.com/document/ukTMukTMukTM/uYTM5UjL2ETO14iNxkTN/server-api-list
section: developer-guides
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

Server API list

# Server API list

Last updated on 2022-03-04

# Sever API list

Server-side APIs can help you access and modify data in the Lark system. For how to call server-side APIs, please read: [How to call server-side APIs](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM?lang=en-US)

  * Unlimited: Core features including Authentication and Authorization, Event Subscription, and Contacts are free to use, regardless of your Lark plan.
  * Basic: This covers most Lark features. Usage is tallied, and heavy users may need to consider a higher-tier Lark plan to avoid restrictions.
  * Advanced: Pricing for these APIs is usage-based. To access them, you'll need to buy a dedicated quota package.
  * For all the details, read [Policy Update: Adjusting API Call Limits for Custom Apps](/document/uAjLw4CM/ukTMukTMukTM/api-call-guide/api-billing?lang=en-US).



Search API name/desc

Business domain: All

Supported app type: All

Billing type:All

API name| Description| Billing type| Custom app| Store app  
---|---|---|---|---  
  
![](//lf-package-sg.larksuitecdn.com/obj/lark-static-sgsaas/lark/open/doc/frontend/images/31dafaca1b39955beda5239fff26f1eb.svg)

No data  
  
Contacts

| | | |   
---|---|---|---|---  
[Obtain the Contacts permission scope](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/scope/list)

GET

/open-apis/contact/v3/scopes

| 

This API is used to obtain the range of contacts data that an app is authorized to access, including the department list, user list, and user group list.If the access range is all employees, all the first-level departments of the company will be returned. Otherwise, the departments that the administrator selected when setting the access range (excluding sub-departments of selected departments) will be returned.

| Unlimited| |   
[Create a user](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/create)

POST

/open-apis/contact/v3/users

| 

This API is used to create a user in Contacts when a new employee is employed. After a user is created, only data within the data scope will be returned. For the relationship between data scopes and fields, refer to [App scopes](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN).

| Unlimited| |   
[Modify user information in part](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/patch)

PATCH

/open-apis/contact/v3/users/:user_id

| 

This API is used to update a user's fields in Contacts. Parameters that are not specified will not be updated.

| Unlimited| |   
[Update UserID](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/update_user_id)

PATCH

/open-apis/contact/v3/users/:user_id/update_user_id

| -| Unlimited| |   
[Obtain single user's information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/get)

GET

/open-apis/contact/v3/users/:user_id

| 

This API is used to obtain the information of a single user in Contacts.

| Unlimited| |   
[Obtain multiple users' information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/batch)

GET

/open-apis/contact/v3/users/batch

| -| Unlimited| |   
[Obtain the list of users directly under a department](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/find_by_department)

GET

/open-apis/contact/v3/users/find_by_department

| 

This API is used to obtain the list of users directly under a department based on the department ID.

| Unlimited| |   
[Obtain user ID via email or mobile number](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/batch_get_id)

POST

/open-apis/contact/v3/users/batch_get_id

| 

This API is used to obtain user ID information via mobile number or email. The supported ID types are open_id, user_id, and union_id, which can be specified by using the query parameters.

| Unlimited| |   
[Delete User](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/delete)

DELETE

/open-apis/contact/v3/users/:user_id

| 

This API is used to delete a user from Contacts when an employee is terminated. [FAQs](/document/ugTN1YjL4UTN24CO1UjN/uQzN1YjL0cTN24CN3UjN).

| Unlimited| |   
[Restore deleted users](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/resurrect)

POST

/open-apis/contact/v3/users/:user_id/resurrect

| 

This API is used to restore deleted users (members who have left the organization). This API is applicable to custom apps only. Store apps are not authorized to send API requests.

| Unlimited| |   
[Fully Update User Information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/update)

PUT

/open-apis/contact/v3/users/:user_id

| 

This API is used to update a user's fields in Contacts. [FAQs](/document/ugTN1YjL4UTN24CO1UjN/uQzN1YjL0cTN24CN3UjN).

| Unlimited| |   
[Add User Group](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group/create)

POST

/open-apis/contact/v3/group

| 

This API is used to create a user group. Note that the app's contact scope must be "All employees" so as to create a user group. [Click to learn about the range of contacts data that an app can access](/document/ukTMukTMukTM/uETNz4SM1MjLxUzM/v3/guides/scope_authority).

| Unlimited| |   
[Update User Group](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group/patch)

PATCH

/open-apis/contact/v3/group/:group_id

| -| Unlimited| |   
[Get User Group](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group/get)

GET

/open-apis/contact/v3/group/:group_id

| 

This API is used to query the basic information of a user group by user group ID. You can query a common user group or a dynamic user groupsMake sure that the app's contact scope includes the user group or is "All employees". [Click to learn about the range of contacts data that an app can access](/document/ukTMukTMukTM/uETNz4SM1MjLxUzM/v3/guides/scope_authority).

| Unlimited| |   
[List User Group](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group/simplelist)

GET

/open-apis/contact/v3/group/simplelist

| 

This API is used to query the user group list of a company. You can query common user groups or dynamic user groups respectively.If the app's contact scope is "All employees", you can obtain all user groups in the company. If not, you can only obtain the user groups in the app's contact scope. [Click to learn about the range of contacts data that an app can access](/document/ukTMukTMukTM/uETNz4SM1MjLxUzM/v3/guides/scope_authority).

| Unlimited| |   
[Delete User Group](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group/delete)

DELETE

/open-apis/contact/v3/group/:group_id

| -| Unlimited| |   
[Add User Group Member](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group-member/add)

POST

/open-apis/contact/v3/group/:group_id/member/add

| -| Unlimited| |   
[Batch add user group members](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group-member/batch_add)

POST

/open-apis/contact/v3/group/:group_id/member/batch_add

| 

This API is used to batch add members to a user group (member type can only be users currently). If the app's contact scope is "All employees", you can add any member to any user group. If not, you can only add members in the contact scope to the user groups in the contact scope. [Click to learn about the range of contacts data that an app can access](/document/ukTMukTMukTM/uETNz4SM1MjLxUzM/v3/guides/scope_authority).

| Unlimited| |   
[List User Group Member](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group-member/simplelist)

GET

/open-apis/contact/v3/group/:group_id/member/simplelist

| 

This API is used to query the member list of a user group (member type can be user or department)，supports normal user groups and dynamic user groups. If the app's contact scope is "All employees", you can query the member list of any user group in the company. If not, you can only query the member list of the user groups in the app's contact scope. [Click to learn about the range of contacts data that an app can access](/document/ukTMukTMukTM/uETNz4SM1MjLxUzM/v3/guides/scope_authority).

| Unlimited| |   
[Remove User Group Member](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group-member/remove)

POST

/open-apis/contact/v3/group/:group_id/member/remove

| -| Unlimited| |   
[Batch remove user group members](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group-member/batch_remove)

POST

/open-apis/contact/v3/group/:group_id/member/batch_remove

| 

This API is used to batch remove members to a user group (members type can only be user currently). If the app's contact scope is "All employees", you can remove any member to any user group. If not, you can only remove members in the contact scope to the user groups in the contact scope. [Click to learn about the range of contacts data that an app can access](/document/ukTMukTMukTM/uETNz4SM1MjLxUzM/v3/guides/scope_authority).

| Unlimited| |   
[Obtain Custom User Fields](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/custom_attr/list)

GET

/open-apis/contact/v3/custom_attrs

| 

Obtain customer user field configuration of a company

| Unlimited| |   
[Create Workforce Type](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/employee_type_enum/create)

POST

/open-apis/contact/v3/employee_type_enums

| 

This API is used to add a workforce type.

| Unlimited| |   
[Update Workforce Type](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/employee_type_enum/update)

PUT

/open-apis/contact/v3/employee_type_enums/:enum_id

| 

Update the custom workforce type.

| Unlimited| |   
[Fetch Workforce Type](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/employee_type_enum/list)

GET

/open-apis/contact/v3/employee_type_enums

| 

This API is used to obtain an employee's workforce type.

| Unlimited| |   
[Delete Workforce Type](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/employee_type_enum/delete)

DELETE

/open-apis/contact/v3/employee_type_enums/:enum_id

| 

This API is used to delete custom workforce types.

| Unlimited| |   
[Create a department](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/create)

POST

/open-apis/contact/v3/departments

| 

This API is used to create a department in contacts.

| Unlimited| |   
[Modify department information in part](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/patch)

PATCH

/open-apis/contact/v3/departments/:department_id

| 

This API is used to update any department field in contacts.

| Unlimited| |   
[Update department information in whole](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/update)

PUT

/open-apis/contact/v3/departments/:department_id

| 

This API is used to update all information of the current department.

| Unlimited| |   
  
[Previous:Adjusting API call limits for custom apps](/document/uAjLw4CM/ukTMukTMukTM/api-call-guide/api-billing)[Next:Scope list](/document/server-docs/getting-started/scope-list)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=f74f2a96-234b-4c7b-8574-c6ceef9bcdfb&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=3f7e230b-dab5-46f2-85d1-697483ea593a&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FukTMukTMukTM%2FuYTM5UjL2ETO14iNxkTN%2Fserver-api-list&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=f74f2a96-234b-4c7b-8574-c6ceef9bcdfb&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=3f7e230b-dab5-46f2-85d1-697483ea593a&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FukTMukTMukTM%2FuYTM5UjL2ETO14iNxkTN%2Fserver-api-list&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
