---
title: Apply for API permission
url: https://open.larksuite.com/document/server-docs/getting-started/overview-of-app-scopes
section: server-api
last_updated: Last updated on 2023-11-10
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

Apply for API permission

# Apply for API permission

Last updated on 2023-11-10

The contents of this article

What are API permissions

Permission levels

Permission application principles

Determine the required permissions

Apply for API permissions for custom apps

Step 1: Apply for permissions

Step 2: Test and Debug APIs with approval required permissions

Step 3: Release the app

Apply for API permission for store apps

Step 1: Apply for permissions

Step 2: Test and debug APIs with approval required permissions

Step 3: Release the app

# Apply for API permissions

Through this article, you can learn what API permissions are and how to apply for them.

## What are API permissions

During app development, you may need to call server APIs of the open platform services, or listen to subscribed events, etc. These operations may require access to tenant and user privacy information or involve manipulation of tenant and user app data. For security reasons, you need to apply for the corresponding permissions for your app. The permissions will take effect only after the app review is approved, and subsequently the app can invoke [server APIs](/document/ukTMukTMukTM/uYTM5UjL2ETO14iNxkTN/server-api-list) or listen to subscribed [event list](/document/ukTMukTMukTM/uYDNxYjL2QTM24iN0EjN/event-list). In simple terms, the API permissions (Scope) of an app determine which server-side capabilities the app can use.

### Permission levels

There are different permission levels for different app types: store apps and custom apps. You can refer to the table below.

 __

For a detailed list of all permissions supported by the open platform, you can refer to the[API permission list](/document/ukTMukTMukTM/uYTM5UjL2ETO14iNxkTN/scope-list).

#### Custom apps

Permission level|  Description| Review rules  
---|---|---  
  
Automatic approval permissions

| 

Tenant administrators can configure automatic approval permissions based on the actual data governance requirements of the tenant to reduce the review burden. For specific configuration methods, see [How do administrators set up custom app review rules](https://www.larksuite.com/hc/zh-CN/articles/360048488346).

| 

No review is required, and it takes effect immediately after applying.  
  
Review-required permissions

| 

For permissions involving sensitive data, include them in the review-required permission list.

| 

After applying, you need to create a version and submit it for review. The app administrator will review and approve it before it takes effect.  
  
#### Store apps

Permission level| Description| Review rules  
---|---|---  
  
Non-senstive permissions

| 

Data access is of low sensitivity.

| 

For store apps, all permission operations need to go through the following review processes:

  * App launch review: Reviewed by the Lark open platform.
  * Tenant installation review: Reviewed by the tenant administrator when updating the version.

  
  
Advanced permissions

| 

Data access is of high sensitivity. Apps with no significant reason will not pass the review when applying for advanced permissions.

| 

For store apps, all permission operations need to go through the following review processes:

  * App launch review: Reviewed by the Lark open platform.
  * Tenant installation review: Reviewed by the tenant administrator when updating the version.

  
  
### Permission application principles

The application for permissions should follow the principle of minimum privilege. Applying for permissions with a large scope may pose a threat to enterprise data security control. Avoid applying for a large number of interface permissions directly without sufficient reasons. Therefore, in the Lark open system, permissions are strictly controlled through a review process.

  *  **Custom apps** : The permissions applied for by the app developer need to be reviewed by the tenant administrator. The tenant administrator can configure review rules and modes as needed. For more information, see [Custom app review guide](https://www.larksuite.com/hc/zh-CN/articles/360048488346).

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  *  **Store apps** : If you need to apply for permissions, you need to pass two review processes when [publishing apps](/document/uMzNwEjLzcDMx4yM3ATM/uYjMyUjL2IjM14iNyITN) on the Lark Open Platform and [installing apps by tenants](https://www.larksuite.com/hc/zh-CN/articles/777448915154).

When a store app is installed for the first time or updated, it will receive an authorization prompt. Tenant administrators can set management rules as needed, refer to [Review application acquisition and use application](https://www.larksuite.com/hc/zh-CN/articles/360023575474).




### Determine the required permissions

When developing an app, you can obtain the corresponding permission information based on the API or event development documents.

Taking the [Get user information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/get) interface as an example, in the corresponding API document, you can obtain information about the permission requirements and field permission requirements of the interface.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

Among them:

  *  **Required scopes** : Represents the permission requirements of the entire interface, and there is an “OR” relationship between such permissions. That is, the application can call the interface after applying for any one of the permissions.

  *  **Required field scopes** : Displays the permission requirements for accessing field data in the response body.

For example, as shown in the figure below, if a self-built application wants to obtain the value of the `user_id` field in the response body, it must enable the **Obtain user ID** permission.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)




## Apply for API permissions for custom apps

### Step 1: Apply for permissions

  1. Log in to the [Developer Consle](https://open.larksuite.com/app), and enter the designated self-built application.

  2. Enter **Development Configuration** > **Permissions & Scopes** function page in the left navigation bar.

  3. On the **API Scopes** tab, select the permission required to call the API.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  4. After the selection is complete, click **Add in bulk** in the upper right corner of the **Manage scopes** area.




### Step 2: Test and Debug APIs with approval required permissions

In the app testing and debugging phase, you can debug APIs that require review without waiting for review. You can do this by using the following methods.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

#### Method 1: Test APIs using user_access_token

When applying for API permissions in bulk, if a permission supports calling APIs using the app developer's user_access_token without review (as shown in the figure below), you can click **Confirm** to use the user_access_token to debug APIs without the need to publish the app.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

Take [List roles](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-role/list) interface as an example. Before calling this API, you need to apply for **View, comment, edit and manage Bitable** or **View, comment, and export Bitable** permissions on the app’s **API Scopes** page.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

After applying, you don't need to publish the app and wait for the approval. Instead, you can directly use the user_access_token of the app developer to debug the API.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

#### Method 2: Test APIs using test company function

Some APIs do not support authorization using user_access_token, and a small number of sensitive permissions in APIs that support user_access_token authorization cannot be debugged without review. You can find prompts when applying for such permissions (as shown in the figure below).

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

In this case, you can configure a test company for the app, switch to the test version . For specific operations, see [Test companies and users](/document/home/introduction-to-custom-app-development/testing-enterprise-and-personnel-functions). After switching, go to the **Development Configuration** > **Permissions & Scopes** page, and apply for the specified permissions on the **API Scopes** tab. The permissions applied for are all automatically approved and take effect immediately after clicking **Confirm**.

 __

If you apply for permissions related to **Contacts** or **Lark HR (Enterprise)** APIs and need to call the corresponding APIs using the app identity (tenant_access_token), you also need to configure the corresponding data permissions for the app. For details, see [Configure data permissions](/document/home/introduction-to-scope-and-authorization/configure-app-data-permissions).

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

### Step 3: Release the app

  1. After ensuring that the permissions applied for during the test phase meet business expectations, go to the **App Versions** > **Version Management & Release** page, and click **Create a version**.



 __

In the scenario of debugging APIs using a test company, the permissions enabled will not take effect in the official version of the app. Therefore, after completing testing and debugging, you need to switch back to the official version, enable the same permissions again, and then create a version release request.

  2. On the **Version Details** page, configure the following fields, and click **Save**.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

    *  **App version** : Customize the app version number, for example: 1.0.0.

    *  **Update notes** : Customize the update details of the current version.

    *  **Features** and **Scope changes** : Check and confirm whether the added capabilities and permissions meet expectations.

    *  **Availability** : The availability scope of the app. Click Edit to adjust the availability scope. For more information , see [Configure availability](/document/home/introduction-to-scope-and-authorization/availability).

    *  **Reason for request** : It is used to help reviewers learn more about the app version.

  3. In the pop-up dialog box, click **Submit for release**.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  4. Wait for the enterprise administrator to review the application.

All API permissions will take effect only after the app has passed the review.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)




## Apply for API permission for store apps

### Step 1: Apply for permissions

  1. Go to the specified store app in the [Developer Console](https://open.larksuite.com/app).

  2. Go to **Development Configuration** > **Permissions & Scopes** in the left navigation pane.

  3. Apply for permissions in the **Manage scopes** area.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  4. After the selection is complete, click **Add in bulk** in the upper right corner of the **Manage scopes** area.

  5. In the **Reminder** dialog box, after confirming that the requested permission list is correct, click **Confirm**.




### Step 2: Test and debug APIs with approval required permissions

During the test and debugging phase of the app, you can generate and test the version through the test enterprise and personnel function of the store app. The permissions activated based on the test version can take effect without waiting for approval, so as to perform API debugging.

  1. In the left navigation bar, select **Development Configuration** > **Test Companies and Users** , and create a test enterprise.



 __

For details, see[6\. Test store application](/document/uMzNwEjLzcDMx4yM3ATM/uUjMyUjL1IjM14SNyITN).

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  2. In the left navigation bar, select **App Release** > **Version Management & Release**, and then click **Create a version**.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  3. Configure the version number and version description in turn, and confirm the integrity of the permissions to be activated, and finally click **Save** at the bottom of the page.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  4. On the version details page, click **Set as test version** , and complete the setting of the test version in the pop-up dialog box.

After the configuration is complete, the version status will change to **Testing**. At this time, the app has been installed in the corresponding test company, and the APIs can be called in the test company without review.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)




### Step 3: Release the app

After ensuring that the permissions applied for during the test phase meet business expectations, go to the **App Release** > **Version Management & Release** page to publish the app.

The official release of the store app is divided into targeted listing, full listing, and non-public listing. You need to choose the appropriate release option based on your actual business situation. For details, see [7\. Publish store apps](/document/uMzNwEjLzcDMx4yM3ATM/uYjMyUjL2IjM14iNyITN).

[Previous:Obtain access tokens](/document/server-docs/getting-started/api-access-token/app-access-token-development-guide)[Next:Configure app data permissions](/document/home/introduction-to-scope-and-authorization/configure-app-data-permissions)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

What are API permissions

Permission levels

Permission application principles

Determine the required permissions

Apply for API permissions for custom apps

Step 1: Apply for permissions

Step 2: Test and Debug APIs with approval required permissions

Step 3: Release the app

Apply for API permission for store apps

Step 1: Apply for permissions

Step 2: Test and debug APIs with approval required permissions

Step 3: Release the app

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=e1485db0-ccef-4ab7-a25e-3d74a73aee04&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=d52dc304-517a-4539-bff7-fa80fd97684a&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgetting-started%2Foverview-of-app-scopes&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=e1485db0-ccef-4ab7-a25e-3d74a73aee04&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=d52dc304-517a-4539-bff7-fa80fd97684a&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgetting-started%2Foverview-of-app-scopes&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
