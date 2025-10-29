---
title: Calling APIs
url: https://open.larksuite.com/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/get-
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

Calling APIs

# Calling APIs

Last updated on 2023-11-10

The contents of this article

Prerequisites

Calling examples

Sending messages to employees within an organization

Querying user information

Response result

# Calling APIs

To facilitate developers in calling the API conveniently, Lark Open Platform provides Java SDK, Golang SDK, and NodeJS SDK. For detailed information about the SDKs, see [Server SDK](/document/ukTMukTMukTM/uETO1YjLxkTN24SM5UjN). This article introduces the basic API calling methods.

## Prerequisites

  * Before calling the server APIs, you need to complete the steps of creating an app, [applying for permissions](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN), [obtaining an access token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM), and [setting IP allowlist](/document/ukTMukTMukTM/ucTMxYjL3ETM24yNxEjN).
  * When calling the server API, you need to include the access token in the request header `Authorization: Bearer <access token>`.
  * When calling the server API, you need to use the HTTPS protocol and UTF-8 encoding.



## Calling examples

### Sending messages to employees within an organization

You can use the [Send message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/create) interface to send messages to employees within an organization. Based on the interface documentation, prior to calling this interface, you need to obtain the `tenant_access_token`.

  1. Refer to [Obtaining an access token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM) to obtain the `tenant_access_token`.

The example request for obtaining the token is as follows. Please replace `app_id` and `app_secret` with the actual values.
    
        curl -X POST 'https://open.larksuite.com/open-apis/auth/v3/tenant_access_token/internal/'
    
    -H 'Content-Type: application/json; charset=utf-8'
    
    -d '{
    
      "app_id": "<app_id>",
    
      "app_secret": "<app_secret>"
    
    }'

  2. Based on the request parameter description in the documentation, call the [Send message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/create) interface.

    * Method 1: Initiate API call in the API explorer

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

    * Method 2: Send a curl request locally

This API needs to be called using the POST method.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

The following is an example, please replace the parameter values with the actual ones.
        
                curl -X POST 'https://open.larksuite.com/open-apis/im/v1/messages?receive_id_type=user_id'
        
        -H 'Authorization: Bearer <tenant_access_token>'
        
        -H 'Content-Type: application/json; charset=utf-8'
        
        -d '{
        
            "content": {
        
                 "text": "Hello World"
        
            },
        
            "msg_type": "text",
        
            "receive_id": "<user_id>"
        
        }'

      * `receive_id_type` is used as a query parameter.
      * `content`, `msg_type`, and `receive_id` are included in the request body.
      * The required `tenant_access_token` and `Content-Type` are included in the header.



### Querying user information

You can use the [Get user information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/get) interface to query user information. Based on the interface documentation, prior to calling this interface, you need to obtain either the `tenant_access_token` or `user_access_token`. Choose the appropriate access token based on the scope of user information you need.

  1. Refer to [Obtaining an access token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM) to obtain the `tenant_access_token` or `user_access_token`.

  2. Based on the request parameter description in the documentation, call the [Get user information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/get) interface.

    * Method 1: Initiate API call in the API explorer

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

    * Method 2: Send a curl request locally

From the interface documentation, we can see that `user_id` is a path parameter for this interface. For example, to query user information for a `user_id` of `ou_c99c5f35d542efc7ee492afe11af19ef`, use the following example:
        
                curl -X GET 'https://open.larksuite.com/open-apis/contact/v3/users/ou_c99c5f35d542efc7ee492afe11af19ef?user_id_type=user_id' \
        
        -H 'Authorization: Bearer <tenant_access_token>' \
        
        -H 'Content-Type: application/json; charset=utf-8'




## Response result

The response structure of most APIs consists of three parts: `code`, `msg`, and `data`:

  * `code`: Error code. If the response is successful, `code` is set to 0.
  * `msg`: Error message.
  * `data`: Result of the API call. In some operation APIs, `data` may not exist.



 __

  * Do not rely on`msg` to determine if a request has failed.
  * After receiving a failed response, you can first refer to the [Common error codes](/document/ukTMukTMukTM/ugjM14COyUjL4ITN) for troubleshooting. If the issue persists, you can provide the `x-tt-log` `id` value in the response header to the Lark Open Platform for assistance in problem diagnosis.



Example of a successful response:
    
    
    {
    
      "code": 0,
    
      "msg": "success",
    
      "data": {
    
        // Specific data content in the response
    
      }
    
    }

Example of a failed response:
    
    
    {
    
      "code": 40004,
    
      "msg": "no dept authority error"
    
    }

[Previous:Set IP allowlist](/document/server-docs/getting-started/ip-allowlist)[Next:Adjusting API call limits for custom apps](/document/uAjLw4CM/ukTMukTMukTM/api-call-guide/api-billing)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Prerequisites

Calling examples

Sending messages to employees within an organization

Querying user information

Response result

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=bf5cc476-4850-4a32-8bb0-32848dcf7260&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=25b6050a-5e4f-4adb-a8df-a3cc65a5bcc3&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FukTMukTMukTM%2FukDNz4SO0MjL5QzM%2Fget-&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=bf5cc476-4850-4a32-8bb0-32848dcf7260&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=25b6050a-5e4f-4adb-a8df-a3cc65a5bcc3&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FukTMukTMukTM%2FukDNz4SO0MjL5QzM%2Fget-&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
