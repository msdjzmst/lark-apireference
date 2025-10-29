---
title: Contact Scope Description
url: https://open.larksuite.com/document/server-docs/contact-v3/scope_authority
section: server-api-contacts
last_updated: Last updated on 2022-03-09
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

Search content

API Call Guide

Events and callbacks

Authenticate and Authorize

Contacts

[Contacts overview](/document/server-docs/contact-v3/resources)

[FAQ](/document/server-docs/contact-v3/faq)

Contact Scope

User

User group

Custom user fields

Workforce type

Department

role

role member

[Contact Scope Description](/document/server-docs/contact-v3/scope_authority)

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

[Server API](/document/server-docs/getting-started/getting-started)[Contacts](/document/server-docs/contact-v3/resources)

Contact Scope Description

# Contact Scope Description

Last updated on 2022-03-09

The contents of this article

1\. What is the range of contacts data that an app can access?

2\. How do users set the range of contacts data that an app can access?

For tenant administrators

For app developers

Concept explanation

3\. Classification of the range of contacts data that an app can access

User-based contact scope

Department-based contact scope

All-staff contact scope

# About the range of contacts data that an app can access

## 1\. What is the range of contacts data that an app can access?

The **range of contacts data that an app can access** defines which department and user data the app can access via Contacts APIs. Data beyond the range is inaccessible. By default, the range of contacts data that an app can access is consistent with the app availability.  
Suppose Contacts contain departments A, B, and C. If the range of contacts data that an app can access contains departments B and C only, this app can access data of departments B and C only. An error message indicating no permission will be returned when this app accesses data of department A.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

 **Example case:**  
John has developed a custom app for human resource management. For data confidentiality requirements, this app can be used by HR personnel only. However, this app needs to obtain contacts data of all employees so that it can manage human resource information of the entire company.  
In this case, John can set the app availability to HR personnel, and ask the app administrator to make contacts data of all members accessible to this app. In this way, the app can be used only by specified personnel, while it can access all contacts data as needed.

## 2\. How do users set the range of contacts data that an app can access?

### For tenant administrators

Tenant super administrators or tenant administrators installing this app can set the range on the app configuration details page in [Admin > Workplace > App Management](http://www.larksuite.com/admin/appCenter/manage).

  
The following video illustrates the setting method.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

### For app developers

App developers can set the range in Permissions & Scopes in [Developer Console](https://open.larksuite.com/app). The following video illustrates the setting method.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

 __

Note:

  * By default, the range of contacts data that an app can access is consistent with the app availability.
  * After the range of contacts data that an app can access is modified, an app version needs to be created. The modified range can take effect only after approval of the administrator.
  * Related contacts permissions must be configured to ensure the range configuration can take effect. Remember to apply for required contacts permissions in the Manage scopes section.



## Concept explanation

 **Note the differences between the range of contacts data that an app can access and the following concepts.**

  *  **App availability**  
App availability defines which users (departments, user groups, and users) can use this app, which is configured by the tenant super administrator or tenant administrator who installs this app in the Admin.  
To make an app access contacts data of users to which this app is accessible, enable "Keep consistent with the list of allowed app users" in Admin to synchronize the "Range of contacts data that an app can access" from "App availability". In this way, the range of contacts data that the app can access will be identical to the app availability and cannot be modified separately.



![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  *  **Visible scope of organization**  
Visible scope of organization defines the organization scope visible to a user under Organization in Contacts from Lark, which is set by tenant administrators in [Admin > Security > User Permissions > Visible Scope of Organization](http://www.larksuite.com/admin/security/permission/visibility). Visible scope of organization restricts the visible scope of users, while the range of contacts data that an app can access restricts the visible scope of an app.



## 3\. Classification of the range of contacts data that an app can access

### User-based contact scope

This scope is required when user delete, update, patch, get, as well as user group add and delete methods are used.  
If an app can access contacts data of a department, it can access contacts data of all users under this department.

### Department-based contact scope

The latest version of Contacts categorizes the department-based contact scope into parent department-based scope and department-based scope.  
The scope to access parent department contacts data is required when department create, delete, list, update, patch, and parent methods are used.  
The scope to access department contacts data is required when department delete, update, patch, get, as well as user create, delete, update, patch, and list methods are used.  
If an app can access contacts data of a department, it can access contacts data of all sub-departments under this department.

### All-staff contact scope

The scope to access all staff data is required in the following scenarios:

  * Department create method: create a sub-department under a root department
  * Department update and patch methods: update a parent department as the root department
  * Department list method: obtain sub-departments under the root department
  * Department delete method: delete a sub-department from the root department
  * Department get method: obtain the root department information
  * User create method: create a user under the root department
  * User delete method: delete a user from the root department
  * User update and patch methods: update a department as the root department
  * User list method: obtain users under the root department
  * User group create method



[Previous:Delete members from roles](/document/server-docs/contact-v3/functional_role-member/batch_delete)[Next:Organizational structure overview](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/overview)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

1\. What is the range of contacts data that an app can access?

2\. How do users set the range of contacts data that an app can access?

For tenant administrators

For app developers

Concept explanation

3\. Classification of the range of contacts data that an app can access

User-based contact scope

Department-based contact scope

All-staff contact scope

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=cdb56b8d-bfa2-4c18-84de-7f25cdf23452&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=d2556e8a-9f0d-456a-9401-9ab2e33e032a&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcontact-v3%2Fscope_authority&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=cdb56b8d-bfa2-4c18-84de-7f25cdf23452&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=d2556e8a-9f0d-456a-9401-9ab2e33e032a&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcontact-v3%2Fscope_authority&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
