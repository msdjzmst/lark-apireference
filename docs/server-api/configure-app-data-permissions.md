---
title: Configure app data permissions
url: https://open.larksuite.com/document/home/introduction-to-scope-and-authorization/configure-app-data-permissions
section: server-api
last_updated: Last updated on 2023-08-03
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

[Process overview](/document/server-docs/getting-started/getting-started)

[Obtain access tokens](/document/server-docs/getting-started/api-access-token/app-access-token-development-guide)

[Apply for API permission](/document/server-docs/getting-started/overview-of-app-scopes)

[Configure app data permissions](/document/home/introduction-to-scope-and-authorization/configure-app-data-permissions)

[Set IP allowlist](/document/server-docs/getting-started/ip-allowlist)

[Calling APIs](/document/server-docs/getting-started/api-access-token/get-)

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

[Server API](/document/server-docs/getting-started/getting-started)[API Call Guide](/document/server-docs/getting-started/getting-started)[Calling Process](/document/server-docs/getting-started/getting-started)

Configure app data permissions

# Configure app data permissions

Last updated on 2023-08-03

The contents of this article

Introduction to Data Permissions

Data permissions for self-built applications

Data Permissions for Store Apps

Enterprise self-built application

Procedure

Store App

# Configure app data permissions

Application data permissions refer to the range of data that can be obtained when accessing business resources as an application. After the application has applied for some API permissions (for example, Contacts), it also needs to configure the corresponding data permissions and submit them for review. After the permission is approved, the API can be successfully called to obtain data. Otherwise, a permission error will be returned when calling the API.

## Introduction to Data Permissions

Both enterprise-built apps and store apps support configuring data permissions, You can use this chapter to learn about the details and configuration methods of data permissions for various applications.

### Data permissions for self-built applications

Self-built apps support configuring data permissions for **Contacts**.

Data permission type| Permission Description| Management style  
---|---|---  
  
Contacts Permission Scope

| 

When calling the address book API as an application, the range of address book data that the application can obtain. For example, when calling the address book API to query user A's information as an application, the application needs to have the data permission of user A.

By default, the permission scope of the address book is consistent with the [availability scope](/document/home/introduction-to-scope-and-authorization/availability) of the application.

| 

  * Method 1: The app owner, administrator, or development role configures the address book permission range within the app.

  * Method 2: The enterprise administrator configures the address book permission scope of the specified application in the management background.


  
  
 __

Organizational structure data such as departments and users are sensitive data for enterprises. Once the app authorizes the corresponding data permissions, it can add, delete, modify, and query these sensitive data. Therefore, after the app developer configures the data permissions, he needs to publish the app and wait for the app reviewer to pass the review before the data permissions can take effect.

### Data Permissions for Store Apps

The store app only supports the enterprise administrator to configure the data permissions of **Contacts** , and does not support the configuration of data permissions of other open capabilities. App developers can call [Get Address Book Authorization Scope](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/scope/list) to view the data permissions of the app.

Data permission type| Permission Description| Management style  
---|---|---  
  
Contacts Permission Scope

| 

When calling the address book API as an application, the range of address book data that the application can obtain. For example, when calling the address book API to query user A's information as an application, the application needs to have the data permission of user A.

| 

The enterprise administrator configures the address book permission range of the specified application in the management background.  
  
## Enterprise self-built application

If the application you develop involves calling the Contacts API or Lark Personnel (Enterprise Edition) API as an application, you need to configure the corresponding data permissions.

 __

  * Data permissions need to be combined with API permissions to take effect, that is, before configuring data permissions, you need to ensure that you have applied for the corresponding API permissions for the application. For details, see[Apply for API permissions](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN).

  * For more concept introduction about the scope of authority of the address book, see [Detailed explanation of scope of authority](/document/ukTMukTMukTM/uETNz4SM1MjLxUzM/v3/guides/scope_authority).

  * If you use the [Testing Enterprise and Personnel](/document/home/introduction-to-custom-app-development/testing-enterprise-and-personnel-functions) capability of the app and switch the app to the test version for joint development and debugging, the app has the address book permission of all employees by default.




### Procedure

  1. Log in to [Developer Consle](https://open.larksuite.com/app). Find and enter the specified application details page.

  2. In the left navigation bar, select **Development Configuration** > **Permissions & Scopes**.

  3. In the **Range of contacts data to access** area, click **Configure**.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  4. Configure the permission range and click **OK**.

By default, the data permission scope of the address book is **consistent with the available scope of the application**.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

    *  **Identical to the availability of app** : The permission scope of the address book is consistent with the available scope of the application. For a detailed introduction to application scope and authorization, see [Configure Application Availability Scope](/document/home/introduction-to-scope-and-authorization/availability).

    *  **Some members** : After selecting this range, you also need to manually select a department or member to confirm the permission range of the address book.

    *  **All Members** : The address book permission of all members in the company.




 __

The enterprise administrator can find the specified application in the workbench of[Lark Admin](https://www.larksuite.com/admin) and modify the application's address book permission range.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

## Store App

The store application only supports the enterprise administrator to find the specified application in the workbench of [Lark Admin](https://www.larksuite.com/admin) and modify the application's address book permission range.

 __

App developers can call[Get Address Book Authorization Scope](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/scope/list) to view the data permissions of the app.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

[Previous:Apply for API permission](/document/server-docs/getting-started/overview-of-app-scopes)[Next:Set IP allowlist](/document/server-docs/getting-started/ip-allowlist)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Introduction to Data Permissions

Data permissions for self-built applications

Data Permissions for Store Apps

Enterprise self-built application

Procedure

Store App

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=6d5ff385-a06f-446b-829e-b43ac78e98ae&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=754d1ee9-1681-42cd-8dc6-d84078146d2b&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fhome%2Fintroduction-to-scope-and-authorization%2Fconfigure-app-data-permissions&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=6d5ff385-a06f-446b-829e-b43ac78e98ae&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=754d1ee9-1681-42cd-8dc6-d84078146d2b&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fhome%2Fintroduction-to-scope-and-authorization%2Fconfigure-app-data-permissions&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
