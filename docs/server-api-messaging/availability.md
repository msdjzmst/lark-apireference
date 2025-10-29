---
title: Configure the  app availability
url: https://open.larksuite.com/document/home/introduction-to-scope-and-authorization/availability
section: server-api-messaging
last_updated: Last updated on 2024-07-19
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

Search content

Platform Introduction

Develop Process

[Custom app development process](/document/home/introduction-to-custom-app-development/self-built-application-development-process)

Store App Development Process

Test and Release Apps

[Test companies and users](/document/home/introduction-to-custom-app-development/testing-enterprise-and-personnel-functions)

[Configure the app availability](/document/home/introduction-to-scope-and-authorization/availability)

[Review custom apps](/document/best-practices/intro-to-custom-app-review)

Operation and Maintenance

Quick Starts

Develop Bots

Develop Web Apps

Develop Gadgets (Not Recommended)

Develop Docs Add-ons

Develop Base Extensions

Develop Workplace Blocks

Development link preview

Message cards

SSO&End User Consent

AppLink Protocol

Tools and SDKs

FAQ

Management Practice

Platform Notices

Deprecated Guides

Configure App Entry

[Developer Guides](/document/client-docs/intro)[Develop Process](/document/home/introduction-to-custom-app-development/self-built-application-development-process)[Test and Release Apps](/document/home/introduction-to-custom-app-development/testing-enterprise-and-personnel-functions)

Configure the app availability

# Configure the app availability

Last updated on 2024-07-19

The contents of this article

Feature introduction

Configure availability for custom apps

App developers

Organization administrators

Configure availability for store apps

App developers

Organization administrators

FAQs

What should I do if the data range that the app needs to access is larger than the app's availability?

Why can't the users find the app even though they are set to be within the app availability?

# Configure app availability

The app availability defines which user groups (organizations, user groups, individuals) can use the app. It is suitable for scenarios where app usage permissions need to be controlled. For example, if you develop an app that only needs to be available to members of the IT department, you can set the app's availability to the IT department. In this way, members of other departments will not be able to use the app, thus achieving permission control.

## Feature introduction

When configuring the app availability, the "minimum availability principle" should be followed, which means that the availability should be set to the department or member that must use the app. This avoids the risk of ordinary members obtaining sensitive enterprise data due to a large availability scope, thus ensuring data security.

  * Both custom apps and store apps support configuring the app availability.

  * App developers can configure the availability of the app during the app publishing phase. Organization administrators can manage the availability of specified apps in the admin console.




## Configure availability for custom apps

### App developers

If you are an app developer, when creating app versions, you can configure the availability of the app. Each time the availability is modified, a version review needs to be submitted. After passing the review by the organization administrator and officially launching, the new availability will take effect.

  1. Log in to [Developer Consle](https://open.larksuite.com/app). Find and enter the specified app details page.

  2. Go to the **App Versions** > **Version Management & Release** page, and click **Create a version**.

  3. On the **Version Details** page, find the **Availability** section, and click **Edit**.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  4. In the dialog box that pops up, configure the availability of the app.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

    *  **All Members** : The app is accessible to all members within the organization.

    *  **Part of Members** : You need to manually select departments or members within the organization. Only these selected departments or members will be able to use the app.




### Organization administrators

If you are an organization administrator, you can adjust the availability of specific apps in the admin console. You can set it based on departments, user groups, or individual users. Since the organization administrator already has permission change and approval rights, there is no need to publish a new version. You can directly modify the availability of the app.

#### Method 1: Adjust availability during the review phase

  1. In **Workplace** > **App Review** of [Lark Admin](https://larksuite.com/admin), enter the app details page under review and find **Availability settings**.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  2. Click **Configure** to manually adjust the availability.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

    *  **All Members** : If selected, the app is accessible to all members within the organization.

    *  **Part of Members** : If selected, you need to manually select departments or members within the organization. Only these selected departments or members will be able to use the app.




#### Method 2: Adjust the availability in app management

  1. In [Lark Admin](https://larksuite.com/admin), go to **Workplace** > **App Management** , enter the details page of the specified app.

  2. In the **App availability** section, complete the following configurations.




![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

| Configuration items| Description  
---|---  
  
Allow members to request app access

| 

If the **Allow members to request app access** function is enabled in the application management rules, you can select the checkbox here. After enabling it, members without app availability can apply to use the app through methods such as sharing links.

![image.png](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/a946d3763d336c441bc87418d4b1f145_LlJYNH0UFu.png?height=1252&lazyload=true&maxWidth=500&width=2148)  
  
Display rules

| 

When selected, the app will be displayed in the client app directory.  
  
Allowed members

| 

Click **Configure** to manually adjust the app's availability.

  *  **All Members** : If selected, the app is accessible to all members within the organization.

  *  **Select members** : If selected, you need to manually select departments or members within the organization. Only these selected departments or members will be able to use the app.


  
  
Blocked members

| 

Click **Configure** to manually set the forbidden range, and members within the forbidden range can not use the app.

 __

  * When both accessible members and disabled members are configured, the configuration of disabled members takes priority over accessible members. For example: If a member is present in both the accessible members and disabled members range, they will be disabled from using the current app.

  * If a member is the owner of the current app, even if the administrator includes them in the disabled members range, they can still use the app.


  
  
## Configure availability for store apps

### App developers

If you are an app developer, when publishing the app, you can set the availability of the app through different publishing methods.

App launch type|  Availabilty| App installation method  
---|---|---  
  
All available

| 

All Lark users (Lark personal and team edition tenants)

| 

Install in the app directory  
  
Private listing

| 

All Lark users (Lark personal and team edition tenants)

| 

Users who obtain installation links  
  
Targeted listing

| 

Lark users within the app gray-scale visibility range (Lark team edition tenants, with an upper limit of 30 tenants)

| 

Install in the app directory  
  
 __

For detailed explanations, see[Step 7, Publish store apps](/document/uMzNwEjLzcDMx4yM3ATM/uYjMyUjL2IjM14iNyITN).

### Organization administrators

If you are an organization administrator, you can adjust the availability of specific apps in the admin console.

  1. In the [admin console](https://larksuite.com/admin), go to **Workplace** > **App Management** , and enter the details page of the specified app.

  2. In the **App availability** section, complete the following configurations.




![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

Configuration items| Description  
---|---  
  
Allow members to request app access

| 

If the **Allow members to request app access** function is enabled in the app management rules, you can select the checkbox here. After enabling it, members without app availability can apply to use the app through methods such as sharing links.

![image.png](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/a946d3763d336c441bc87418d4b1f145_LlJYNH0UFu.png?height=1252&lazyload=true&maxWidth=500&width=2148)  
  
Allowed members

| 

Click **Configure** to manually adjust the app's availability.

  *  **All Members** : If selected, the app is accessible to all members within the organization.

  *  **Select members** : If selected, you need to manually select departments or members within the organization. Only these selected departments or members will be able to use the app.


  
  
Blocked members

| 

Click **Configure** to manually set the forbidden range, and members within the forbidden range cannot use the app.

 __

  * When both allowed members and disabled members are configured, the configuration of disabled members takes priority. For example: If a member is present in both the allowed members and disabled members range, they will be disabled from using the current app.

  * If a member is the owner of the current app, even if the administrator includes them in the disabled members , they can still use the app.


  
  
## FAQs

### What should I do if the data range that the app needs to access is larger than the app's availability?

  * Problem: You may encounter the following scenarios when developing an app.

The user group of the app has a specific range, but the app needs to access data beyond the scope of this user group. For example, for a financial app, the user group is the finance department personnel, but the app needs to retrieve data for all employees in the company.

  * Solution: The app developer needs to separately configure the app availability and data permission range.

    * In the app availability, configure it to be accessible only to finance department personnel.

    * In the contacts permission range, configure it to retrieve data for all employees. For details, see [Contact scope](/document/ukTMukTMukTM/uETNz4SM1MjLxUzM/v3/guides/scope_authority).




### Why can't the users find the app even though they are set to be within the app availability?

Troubleshooting plan:

  * Method 1:

The app developer should check if the latest published version of the app includes the user/department. At the same time, organization administrators can view the availability range of the latest online version in the Lark admin console app management.

  * Method 2:

The app developer can try to reconfigure the app availability and republish the version. This could be due to caching of the app configuration, which will be invalidated by reconfiguring and republishing.

  * Method 3:

Organization administrators should check if the user is within the disabled members range in the admin console app management.




[Previous:Test companies and users](/document/home/introduction-to-custom-app-development/testing-enterprise-and-personnel-functions)[Next:Review custom apps](/document/best-practices/intro-to-custom-app-review)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Feature introduction

Configure availability for custom apps

App developers

Organization administrators

Configure availability for store apps

App developers

Organization administrators

FAQs

What should I do if the data range that the app needs to access is larger than the app's availability?

Why can't the users find the app even though they are set to be within the app availability?

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=c40efd32-87cd-4f8d-9700-23074991a502&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=84c6ac48-2d0a-43f2-819b-9947eca0db10&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fhome%2Fintroduction-to-scope-and-authorization%2Favailability&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=c40efd32-87cd-4f8d-9700-23074991a502&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=84c6ac48-2d0a-43f2-819b-9947eca0db10&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fhome%2Fintroduction-to-scope-and-authorization%2Favailability&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
