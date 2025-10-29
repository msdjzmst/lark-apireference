---
title: Obtain access tokens
url: https://open.larksuite.com/document/server-docs/getting-started/api-access-token/app-access-token-development-guide
section: server-api
last_updated: Last updated on 2024-08-20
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

Obtain access tokens

# Obtain access tokens

Last updated on 2024-08-20

The contents of this article

Introduction to access tokens

How to choose different types of access tokens

Obtain access tokens

Obtain tenant_access_token for custom apps

Obtain app_access_token for custom apps

Obtain app_access_token for store apps

Obtain tenant_access_token for store apps

Obtain user_access_token

How to use access tokens

# Obtain access tokens

To improve API security, Lark uses an access token mechanism. When calling APIs, the access token authenticates the caller's identity and permissions. This informs Lark who is accessing app data and resources.

The access token is the key to accessing the Lark Open Platform, binding the caller identity, as well as all data access and API call permissions obtained by the app together, allowing the app to perform read and write operations on resources. It is recommended that developers have a thorough understanding of Lark's access token mechanism before starting formal development.

## Introduction to access tokens

The Lark Open Platform provides different types of access tokens for authenticating the calling party's identity. In the actual development process, you can choose the appropriate access token based on your business needs.

Access Token Type| Requires User Authorization| Description  
---|---|---  
  
tenant_access_token

| 

No

| 

The credentials required to call the API as an app. The range of readable and writable data is determined by the app's own [data permission range](/document/home/introduction-to-scope-and-authorization/configure-app-data-permissions).

The value of this type of credential is prefixed with `t-`, and the example value is: `t-24b5bf4e00b2af1234`.  
  
user_access_token

| 

is

| 

The credentials required when calling the API as a user. The range of readable and writable data is determined by the user's data permission range.

The value of this type of credential is prefixed with `u-`, and the example value is: `u-Lr1RT7S8fS03mT1234`.  
  
app_access_token

| 

No

| 

The short-term token for app identity, the open platform identifies the caller's app identity based on the app_access_token.

The value of this type of credential is prefixed with `a-` or `t-`, and the example value is: `a-24b5cef00b1234`.  
  
## How to choose different types of access tokens

 __

APIs may support one or multiple types of access tokens. Different access tokens represent different resource access permissions. Therefore, different access tokens may provide different data information.

  1. Confirm the supported access tokens for the API.

When calling the API, the access token needs to be filled in the HTTP request header. In the request header section of the Lark Open Platform API documentation, you can check the supported access token types for that API.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  2. Choose the appropriate access token.




 __

Since`app_access_token` is rarely used (generally used to [get user_access_token](/document/uAjLw4CM/ukTMukTMukTM/reference/authen-v1/oidc-access_token/create) and [refresh user_access_token](/document/uAjLw4CM/ukTMukTMukTM/reference/authen-v1/oidc-refresh_access_token/create)), Lark Open Platform is gradually unifying the two credentials `app_access_token` and `tenant_access_token`. Therefore, `tenant_access_token` and `user_access_token` are mainly introduced here.

  *  **tenant_access_token**

If your business logic does not require operating on user data resources and only needs to operate on the app's own resources, such as creating a cloud document in the app's document directory space, it is recommended to use the `tenant_access_token` without requiring additional authorization.

  *  **user_access_token**

If your business logic needs to operate the user's data resources, for example, you need to create a cloud document under the user's document directory space, it is recommended to use `user_access_token` without additional application for authorization.

If the `tenant_access_token` is used in this case, you need to additionally add the corresponding authorization for the app at the resource level. For example, if you call the contacts API using the `tenant_access_token`, you need to configure the app's contacts permission range on the Lark Developer Console's permission management page. However, if you use the `user_access_token`, you do not need to configure the contacts permission range separately. It follows the contacts permission range of the user_access_token owner.




## Obtain access tokens

This section describes how to obtain the corresponding access tokens for custom apps and store apps.

 __

Access credentials have a validity period (after calling the access credential acquisition interface, the validity period field will be returned). Developers need to set up business logic to regularly refresh credentials on their own servers to prevent expiration. If you re-obtain the voucher before the current voucher expires, you will get the same value as the original value, but the remaining validity time will change each time it is returned, as shown in the figure below.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

### Obtain tenant_access_token for custom apps

  1. Log in to the [Developer Console](https://open.larksuite.com/app/) and select the specified app.

  2. On the **Credentials & Basic Info** page, obtain the **App ID** and **App Secret** of the app.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  3. Call the [obtain tenant_access_token for custom apps](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/auth-v3/auth/tenant_access_token_internal) API and get the `tenant_access_token` for the custom app using the app credentials.




### Obtain app_access_token for custom apps

  1. Log in to the [Developer Consle](https://open.larksuite.com/app/), and select the specified app.

  2. On the **Credentials & Basic Info** page, obtain the app credentials **App ID** and **App Secret**.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  3. Call the [obtain app_access_token for custom apps](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/auth-v3/auth/app_access_token_internal) interface, and obtain the `app_access_token` of the custom app through the using the app credentials.




### Obtain app_access_token for store apps

  1. Obtain the `app_ticket`.

    1. Configure the event subscription request URL for the store app.

For detailed steps, see [Configure request URL](/document/ukTMukTMukTM/uYDNxYjL2QTM24iN0EjN/event-subscription-configure-/request-url-configuration-case). After completing the configuration, Lark will automatically push the latest `app_ticket` to the specified URL every hour. The app should handle the received [app_ticket event](/document/uAjLw4CM/ukTMukTMukTM/application-v6/event/app_ticket-events) to obtain and save the `app_ticket` for subsequent use.

    2. (Optional) Call the [API for resending `app_ticket`](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/auth-v3/auth/app_ticket_resend) to trigger Lark to resend the `app_ticket`.

There may be delays in the push of `app_ticket`, so if you do not receive the push, you can use this method to resend the `app_ticket`.

  2. Obtain the app credentials: App ID and App Secret.

    1. Log in to the [Developer Consle](https://open.larksuite.com/app/), and select the specified store app.

    2. On the **Credentials & Basic Info** page, obtain the **App ID** and **App Secret**.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  3. Call the [obtain app_access_token for store apps ](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/auth-v3/auth/app_access_token) API to obtain the `app_access_token` of the store app using the app ID, app Secret, and app_ticket.




### Obtain tenant_access_token for store apps

 __

Please obtain and save the`app_access_token` for the store app before obtaining the `tenant_access_token`.

  1. Obtain the `tenant_key`.

`tenant_key` is the unique identifier for the tenant on Lark, used to obtain the corresponding `tenant_access_token`. It can also be used as a unique identifier for the tenant within the app and can be obtained in the following ways:

    * When an enterprise activates the app, Open Platform pushes the `tenant_key` data to the app. For details, see [App enabled initially](/document/uAjLw4CM/ukTMukTMukTM/application-v6/event/app-first-enabled).

    * When a user logs into the gadget, H5 app, or browser app, obtain it from the user's identity information.

  2. Call the [obtain tenant_access_token for store apps](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/auth-v3/auth/tenant_access_token) API and get the `tenant_access_token` for the store app using the `app_access_token` and `tenant_key`.




### Obtain user_access_token

This section uses the web app as an example to illustrate how to obtain the `user_access_token`.

 __

The method for obtaining`user_access_token` is applicable to both custom and store apps.

  1. Log in to the [Developer Console](https://open.larksuite.com/app/) and select the specified app.

  2. On the **Security** **Settings** page, configure the redirect URL.

You need to configure the public address of the server that actually initiates the API request as the redirect URL of the application. Multiple redirect URLs can be configured. Only URLs in the redirect URL list will pass the security verification of the open platform when requested.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  3. Call the [Obtain OAuth code](/document/common-capabilities/sso/api/obtain-oauth-code) API to obtain the login pre-authorization code.

When calling the API, you need to use the app credentials App ID. You can obtain the app credentials App ID on the **Credentials & Basic Info** page.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  4. Call the [obtain user_access_token](/document/uAjLw4CM/ukTMukTMukTM/reference/authen-v1/oidc-access_token/create) API to obtain the `user_access_token`.

At the same time, the validity period of the Token can be obtained (expires_in response field).

  5. (Optional) Call the [refresh user_access_token](/document/uAjLw4CM/ukTMukTMukTM/reference/authen-v1/oidc-refresh_access_token/create) interface to refresh `user_access_token`.

The validity period of `user_access_token` is about two hours. After expiration, it needs to be refreshed before use.




## How to use access tokens

To use an access token (access_token), you need to fill it in the **Request Header** parameter of the HTTP request when calling the API. The value needs to be prefixed with `Bearer<space>`.

 __

For security reasons, do not use access tokens at the front end of the app. Please initiate API access requests from the app server.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

Each OpenAPI document declares the access token type and acquisition method required by the interface.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

For example, a sample cURL request configuration is as follows:

 __

For details on how to call the API, see[Call API](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/get-).
    
    
    curl --location --request GET 'https://open.larksuite.com/open-apis/contact/v3/departments/od-64242a18099d3a31acd24d8fce8dxxxx' \
    
    --header 'Authorization: Bearer t-5888bcb7c421a695ca83c449caba5cxxxx' \
    
    --header 'Content-Type: application/json; charset=utf-8'

[Previous:Process overview](/document/server-docs/getting-started/getting-started)[Next:Apply for API permission](/document/server-docs/getting-started/overview-of-app-scopes)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Introduction to access tokens

How to choose different types of access tokens

Obtain access tokens

Obtain tenant_access_token for custom apps

Obtain app_access_token for custom apps

Obtain app_access_token for store apps

Obtain tenant_access_token for store apps

Obtain user_access_token

How to use access tokens

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=a13c7271-23c8-40ef-b177-a97b85ac9167&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=8ec860f6-5ce8-4dd1-8c44-e0bb773e46bb&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgetting-started%2Fapi-access-token%2Fapp-access-token-development-guide&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=a13c7271-23c8-40ef-b177-a97b85ac9167&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=8ec860f6-5ce8-4dd1-8c44-e0bb773e46bb&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgetting-started%2Fapi-access-token%2Fapp-access-token-development-guide&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
