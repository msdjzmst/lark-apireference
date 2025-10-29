---
title: Contacts overview
url: https://open.larksuite.com/document/server-docs/contact-v3/resources
section: server-api-contacts
last_updated: Last updated on 2022-03-27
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

Contacts overview

# Contacts overview

Last updated on 2022-03-27

The contents of this article

Services

How to integrate

Resources

Resource: User

Resource: Department

Resource: User Group

Resource: Workforce Type

Resource: Custom user fields

Resource: Contact Scope

# Overview

## Services

On the Lark open platform, Contacts indicates the organizational structure of a company, including department and personnel information. With a series of secure, reliable Contacts APIs provided, you can do the following:

  * View the organizational structure of a company

  * Create users for a company

  * Modify basic attributes of existing users in a company

  * Maintain the relationship between users and departments

  * Maintain the relationship between users and user groups




### How to integrate

| Steps| Introduction  
---|---|---  
  
1

| 

Create an app

| 

  * For creating a custom app, see [Custom app development process](/document/home/introduction-to-custom-app-development/self-built-application-development-process).
  * For creating a store app, see [Develop and publish store apps](/document/uMzNwEjLzcDMx4yM3ATM/uYzNwEjL2cDMx4iN3ATM).

  
  
2

| 

Call APIs to operate Contacts.

| 

Before calling APIs, you need to obtain the access token and enable corresponding permission scopes. For details, refer to [How to call server-side APIs](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM).

You can also quickly debug these APIs using Postman: [![Run in Postman](https://run.pstmn.io/button.svg?lazyload=true&width=123&height=30)](https://god.gw.postman.com/run-collection/17195890-6fd42609-12b3-409b-8cbb-73656cf9d805?action=collection/fork&collection-url=entityId=17195890-6fd42609-12b3-409b-8cbb-73656cf9d805&entityType=collection&workspaceId=55edcb9c-bbfe-45f5-a74a-efb882fe5384#?env%5Bfeishu-demo%5D=W3sia2V5IjoiYmFzZVVybCIsInZhbHVlIjoib3Blbi5mZWlzaHUuY24iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6InN0b3JlX2FwcF9pZCIsInZhbHVlIjoiY2xpX2EwYTUwODBjODRiODUwMTMiLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6InN0b3JlX2FwcF9zZWNyZXQiLCJ2YWx1ZSI6InpFb0xLNHBjZE45VXBsNUpDOGNjcGZORlI3Q1FpbmNhIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJhcHBfdGlja2V0IiwidmFsdWUiOiI3YTU1NjFlODdiMjkzYjFjOTEyZWM1NTQ2MDVjNDFlOWZhMjZkYzJmIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJhcHBfYWNjZXNzX3Rva2VuIiwidmFsdWUiOiJhLWNlOTJjZTNhMmRjNmM2ZjQzYTVjNzM2YmRlMzAxM2FkYzdlZGM2MzQiLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6InRlbmFudF9rZXkiLCJ2YWx1ZSI6IjczNjU4OGM5MjYwZjE3NWQiLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6InRlbmFudF9hY2Nlc3NfdG9rZW4iLCJ2YWx1ZSI6InQtMmQ0OWY4ZjMyOTY2YTEzYmMzN2ZiMWJkZWFmZTBkNDdhMjAwZDZkZiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiU1RBVEUiLCJ2YWx1ZSI6IjExIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJSRURJUkVDVF9VUkkiLCJ2YWx1ZSI6Imh0dHBzJTNBJTJGJTJGd3d3LmJhaWR1LmNvbSUyRiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoidXNlcl9hY2Nlc3NfdG9rZW4iLCJ2YWx1ZSI6InUtMDJvYmhid01DSEl5c2ZhNzFWVGNUZCIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiYXBwX2lkIiwidmFsdWUiOiJjbGlfYTA3ZmM0ZDVhMmY5NTAwYyIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiYXBwX3NlY3JldCIsInZhbHVlIjoiVlpBcFd0ZXc2UUdHQm1SbmxJNTF2aEZtbUU0bkJScmwiLCJlbmFibGVkIjp0cnVlfV0=). For usage methods, see [Postman template manual](/document/tools-and-resources/postman-collection-data-manual).  
  
3

| 

Listen events and obtain changes in Contacts.

| 

You need to apply for relevant permission scope before listening on events. For details, see [Event subscription overview](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM).  
  
 __

 **For privacy security reasons, the following permission scope control requirements are configured for Contacts APIs:**

  * Departments and personnel that can be searched or modified by an app depend on the range of contacts data that an app can access, which is configured by the [company administrator](https://www.larksuite.com/hc/zh-CN/articles/360049067822). For details, see [About the range of contacts data that an app can access](/document/ukTMukTMukTM/uETNz4SM1MjLxUzM/v3/guides/scope_authority).

  * App store apps are unable to modify the contacts data of the company to which a user belongs.




## Resources

Contacts business domains are open around resources. The following figure illustrates the relationship among resources:

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

The following table describes different resources. 

Resource| Resource definition  
---|---  
  
[User](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/field-overview)

| 

A user of a company in Lark.  
  
[Department](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/field-overview)

| 

A node in the organizational structure tree of a company  
  
[User group](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group/overview)

| 

Another way to group users besides department. User groups can be associated with users and are divided into [static groups](https://www.larksuite.com/hc/zh-CN/articles/360049067479) and [dynamic groups](https://www.larksuite.com/hc/zh-CN/articles/360049067874).  
  
[Workforce type](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/employee_type_enum/overview)

| 

A special user attribute, used to mark the identity type of a user. Default values include employee, intern, outsourcing, contractor, and consultant. Enumerated values of this field can be customized for each company based on its actual conditions, and each user can be associated with only one enumerated value.  
  
[Custom user fields](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/custom_attr/overview)

| 

User fields customized by a company, used to flexibly reflect user information. Custom user fields are created and updated by the [company administrator](https://www.larksuite.com/hc/zh-CN/articles/360049067822) in [Admin > Organization > Member Profile](http://www.larksuite.com/admin/contacts/employee-field-new/custom). You can obtain all custom fields of a company via the specific API.

![image \(1\).png](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/d272ea8ae44d9c31b353e44186fbe2a9_ll3uSIwIGR.png?lazyload=true&width=1774&height=828?lazyload=true&width=1640&height=774)

![image \(2\).png](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/fcf68d75fadfb5f50f267603976781a3_O79A5Bd69k.png?lazyload=true&width=1773&height=829?lazyload=true&width=1640&height=937)  
  
[Range of contacts data that an app can access](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/scope/overview)

| 

This resource refers to the scope of the organizational structure data that an app can access via the contacts API, which is defined by the [company administrator](https://www.larksuite.com/hc/zh-CN/articles/360049067822) in [Admin > Workplace > App Management](http://www.larksuite.com/admin/appCenter/manage).

![Group 1321314831.png](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/0adc604608902de9d887a0c571cb44a5_hpaRbffgyQ.png?lazyload=true&width=1640&height=1339)

![Group 1321314832.png](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/f1772a032c4ef8467d27bf889a3c2137_Hhk3bdgJ0m.png?lazyload=true&width=1640&height=937?lazyload=true&width=1277&height=436)  
  
Below are details for fields, methods and events of each resource.

### Resource: User

View [Resource fields and examples](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/field-overview).

#### Methods

> "Store" represents [Store Apps](/document/home/app-types-introduction/overview); "Custom" represents [Custom Apps](/document/home/app-types-introduction/overview).

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Required scopes (Satisfy any)| | 

 **[Access token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM) (Select any)**

| Store| Custom  
---|---|---|---|---|---|---  
  
[Create a user](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/create)

`POST` /open-apis/contact/v3/users

> Create a user in the Contacts, used for employment

| 

[Update Contacts](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

| 

 **X**

| 

 **✓**  
  
Obtain single user information(/ssl:ttdoc/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/get)

`GET` /open-apis/contact/v3/users/:user_id

> Obtain information about a single user in Contacts

| 

[Read contacts as an app](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Obtain the list of users directly under a department](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/find_by_department)

`GET` /open-apis/contact/v3/users/find_by_department

> Obtain the list of users directly under a department

| 

[Read contacts as an app](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

[Obtain department's organizational structure](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Modify user information in part](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/patch)

`PATCH` /open-apis/contact/v3/users/:user_id

> Update the user field in the Contacts. Parameters not passed will not be updated

| 

[Update Contacts](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

[Update user's basic information](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

user_access_token

| 

 **X**

| 

 **✓**  
  
[ Update user information in whole](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/update)

`PUT` /open-apis/contact/v3/users/:user_id

> Update the user field in the Contacts.

| 

[Update Contacts](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

| 

 **X**

| 

 **✓**  
  
[ Delete a user](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/delete)

`DELETE` /open-apis/contact/v3/users/:user_id

> Delete a user's information in the Contacts, used for termination

| 

[Update Contacts](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

| 

 **X**

| 

 **✓**  
  
#### Event list

| 

 **[Event](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM)**

|  Trigger time| Required scopes (Satisfy any)| Event type| Store| Custom  
---|---|---|---|---|---|---  
  
[Employee information modified](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/events/updated)

| 

When employee information is modified

[Read contacts as an app](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

contact.user.updated_v3

| 

 **✓**

| 

 **✓**  
  
[ Employment](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/events/created)

| 

When an employee is employed

[Read contacts as an app](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

contact.user.created_v3

| 

 **✓**

| 

 **✓**  
  
[ Termination](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/events/deleted)

| 

When an employee is terminated

[Read contacts as an app](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

contact.user.deleted_v3

| 

 **✓**

| 

 **✓**  
  
### Resource: Department

View [Resource fields and examples](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/field-overview).

#### Methods

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Required scopes (Satisfy any)| | 

 **[Access token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM) (Select any)**

| Store| Custom  
---|---|---|---|---|---|---  
  
[Create a department](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/create)

`POST` /open-apis/contact/v3/departments

> Create a department in the Contacts

| 

[Update Contacts](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

| 

 **X**

| 

 **✓**  
  
[ Obtain single department information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/get)

`GET` /open-apis/contact/v3/departments/:department_id

> Obtain information about a single department in the Contacts

| 

[Read contacts as an app](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Obtain the list of sub-departments](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/children)

`GET` open-apis/contact/v3/departments/:department_id/children

> Obtain the list of sub-departments under the current department

| 

[Read contacts as an app](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

[Obtain department's organizational structure](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Obtain parent department information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/parent)

`GET` /open-apis/contact/v3/departments/parent

> Recursively obtain information about the parent department of a department

| 

[Read contacts as an app](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

[Obtain department's organizational structure](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Search for departments](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/search)

`POST` /open-apis/contact/v3/departments/search

> Search for visible department data by keyword

| 

[Read contacts as an app](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Modify department information in part](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/patch)

`PATCH` /open-apis/contact/v3/departments/:department_id

> Modify any field of the department information in the Contacts

| 

[Update Contacts](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

| 

 **X**

| 

 **✓**  
  
[ Update department information in whole](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/update)

`PUT` /open-apis/contact/v3/departments/:department_id

> Used to update all information of the current department

| 

[Update Contacts](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

| 

 **X**

| 

 **✓**  
  
[ Delete a department](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/delete)

`DELETE` /open-apis/contact/v3/departments/:department_id

> Delete a department in the Contacts

| 

[Update Contacts](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

| 

 **X**

| 

 **✓**  
  
#### Event list

| 

 **[Event](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM)**

|  Trigger time| Required scopes (Satisfy any)| Event type| Store| Custom  
---|---|---|---|---|---|---  
  
[Department information modified](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/events/updated)

| 

When department information is modified

| 

[Read contacts as an app](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

contact.department.updated_v3

| 

 **✓**

| 

 **✓**  
  
[ Department created](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/events/created)

| 

When a department is created

| 

[Read contacts as an app](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

contact.department.created_v3

| 

 **✓**

| 

 **✓**  
  
[ Department deleted](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/events/deleted)

| 

When a department is deleted

| 

[Read contacts as an app](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

contact.department.deleted_v3

| 

 **✓**

| 

 **✓**  
  
### Resource: User Group

View [Resource fields and examples](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group/overview).

#### Methods

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Required scopes (Satisfy any)| | 

 **[Access token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM) (Select any)**

| Store| Custom  
---|---|---|---|---|---|---  
  
[Create a user group](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group/create)

`POST` /open-apis/contact/v3/group

> Create a user group

| 

[Update user groups information](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN#29943da9)

| 

tenant_access_token

| 

 **X**

| 

 **✓**  
  
[ Update a user group](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group/patch)

`PATCH` /open-apis/contact/v3/group/:group_id

> Update information about a user group

| 

[Update user groups information](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN#29943da9)

| 

tenant_access_token

| 

 **X**

| 

 **✓**  
  
[ Delete a user group](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group/delete)

`DELETE` /open-apis/contact/v3/group/:group_id

> Delete a user group

| 

[Update user groups information](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN#29943da9)

| 

tenant_access_token

| 

 **X**

| 

 **✓**  
  
[ Query a user group](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group/get)

`GET` /open-apis/contact/v3/group/:group_id

> Obtain information about a user group

| 

[Obtain user groups information](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN#29943da9)

| 

tenant_access_token

| 

 **✓**

| 

 **✓**  
  
[ Query the list of user groups](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group/simplelist)

`GET` /open-apis/contact/v3/group/simplelist

> Query the list of user groups in an organization

| 

[Obtain user groups information](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN#29943da9)

| 

tenant_access_token

| 

 **✓**

| 

 **✓**  
  
[ Add members to a user group](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group-member/add)

`POST` /open-apis/contact/v3/group/:group_id/member/add

> Add members to a user group

| 

[Update user groups information](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN#29943da9)

| 

tenant_access_token

| 

 **X**

| 

 **✓**  
  
[ Remove members from a user group](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group-member/remove)

`PUT` /open-apis/contact/v3/group/:group_id/member/remove

> Remove members from a user group

| 

[Update user groups information](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN#29943da9)

| 

tenant_access_token

| 

 **X**

| 

 **✓**  
  
[ Obtain the list of members in a user group](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/group-member/simplelist)

`GET` /open-apis/contact/v3/group/:group_id/member/simplelist

> Obtain the list of members in a user group

| 

[Obtain user groups information](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN#29943da9)

| 

tenant_access_token

| 

 **✓**

| 

 **✓**  
  
### Resource: Workforce Type

View [Resource fields and examples](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/employee_type_enum/overview).

#### Methods

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Required scopes (Satisfy any)| | 

 **[Access token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM) (Select any)**

| Store| Custom  
---|---|---|---|---|---|---  
  
[Query the workforce type](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/employee_type_enum/list)

`GET` /open-apis/contact/v3/employee_type_enums

> Obtain the workforce type of an employee

| 

[Read contacts as an app](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

| 

 **✓**

| 

 **✓**  
  
[ Update the workforce type](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/employee_type_enum/update)

`PUT` /open-apis/contact/v3/employee_type_enums/:enum_id

> Update the custom workforce type

| 

[Update Contacts](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

| 

 **X**

| 

 **✓**  
  
[ Delete a workforce type](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/employee_type_enum/delete)

`DELETE` /open-apis/contact/v3/employee_type_enums/:enum_id

> This API is used to delete custom workforce types.

| 

[Update Contacts](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

| 

 **X**

| 

 **✓**  
  
[ Add a workforce type](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/employee_type_enum/create)

`POST` /open-apis/contact/v3/employee_type_enums

> Add a custom workforce type

| 

[Update Contacts](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

| 

 **X**

| 

 **✓**  
  
#### Event list

| 

 **[Event](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM)**

|  Trigger time| Required scopes (Satisfy any)| Event type| Store| Custom  
---|---|---|---|---|---|---  
  
[Workforce type created](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/employee_type_enum/events/created)

| 

When a workforce type is created

| 

[Read contacts as an app](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

contact.employee_type_enum.created_v3

| 

 **✓**

| 

 **✓**  
  
[ Workforce type enabled](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/employee_type_enum/events/actived)

| 

When a workforce type is enabled

| 

[Read contacts as an app](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

contact.employee_type_enum.actived_v3

| 

 **✓**

| 

 **✓**  
  
[ Workforce type disabled](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/employee_type_enum/events/deactivated)

| 

When a workforce type is disabled

| 

[Read contacts as an app](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

contact.employee_type_enum.deactivated_v3

| 

 **✓**

| 

 **✓**  
  
[ Workforce type modified](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/employee_type_enum/events/updated)

| 

When a workforce type is modified

| 

[Read contacts as an app](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

contact.employee_type_enum.updated_v3

| 

 **✓**

| 

 **✓**  
  
[ Workforce type deleted](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/employee_type_enum/events/deleted)

| 

When a workforce type is deleted

| 

[Read contacts as an app](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

contact.employee_type_enum.deleted_v3

| 

 **✓**

| 

 **✓**  
  
### Resource: Custom user fields

View [Resource fields and examples](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/custom_attr/overview).

#### Methods

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Required scopes (Satisfy any)| | 

**[Access token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM) **(Select any)

| Store| Custom  
---|---|---|---|---|---|---  
  
[Obtain custom user fields of a company](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/custom_attr/list)

`GET` /open-apis/contact/v3/custom_attrs

> Obtain custom user field configuration of a company

| 

[Read contacts as an app](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

| 

 **✓**

| 

 **✓**  
  
### Resource: Contact Scope

View [Resource fields and examples](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/scope/overview).

#### Event list

| 

 **[Event](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM)**

|  Trigger time| Required scopes (Satisfy any)| Event type| Store| Custom  
---|---|---|---|---|---|---  
  
[Contact scope changed](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/scope/events/updated)

| 

When the contact scope is changed

| 

[Read contacts as an app](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

contact.scope.updated_v3

| 

 **✓**

| 

 **✓**  
  
[ Previous:Store applications get tenant_access_token](/document/server-docs/getting-started/api-access-token/auth-v3/tenant_access_token)[Next:FAQ](/document/server-docs/contact-v3/faq)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Services

How to integrate

Resources

Resource: User

Resource: Department

Resource: User Group

Resource: Workforce Type

Resource: Custom user fields

Resource: Contact Scope

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=b7979b3a-768d-4487-bf9a-ceeb76e75b96&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=d031e031-affb-4682-a5b4-9f1c76323cde&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcontact-v3%2Fresources&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=b7979b3a-768d-4487-bf9a-ceeb76e75b96&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=d031e031-affb-4682-a5b4-9f1c76323cde&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcontact-v3%2Fresources&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
