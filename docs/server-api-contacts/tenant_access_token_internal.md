---
title: Get custom app tenant_access_token
url: https://open.larksuite.com/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/auth-v3/auth/tenant_access_token_internal
section: server-api-contacts
last_updated: Last updated on 2023-11-13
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

Login state management

Get Access Tokens

[Get custom app tenant_access_token](/document/server-docs/getting-started/api-access-token/auth-v3/tenant_access_token_internal)

[Get custom app app_access_token](/document/server-docs/getting-started/api-access-token/auth-v3/app_access_token_internal)

[Get authorization code](/document/common-capabilities/sso/api/obtain-oauth-code)

[Get user_access_token](/document/uAjLw4CM/ukTMukTMukTM/authentication-management/access-token/get-user-access-token)

[Refresh user_access_token](/document/uAjLw4CM/ukTMukTMukTM/authentication-management/access-token/refresh-user-access-token)

[Re-pushing app_ticket](/document/server-docs/getting-started/api-access-token/auth-v3/app_ticket_resend)

[Store applications get app_access_token](/document/server-docs/getting-started/api-access-token/auth-v3/app_access_token)

[Store applications get tenant_access_token](/document/server-docs/getting-started/api-access-token/auth-v3/tenant_access_token)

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

[Server API](/document/server-docs/getting-started/getting-started)[Authenticate and Authorize](/document/uAjLw4CM/ukTMukTMukTM/passport-v1/session/usum)[Get Access Tokens](/document/server-docs/getting-started/api-access-token/auth-v3/tenant_access_token_internal)

Get custom app tenant_access_token

# Get custom app tenant_access_token

Last updated on 2023-11-13

The contents of this article

Request

Request header

Request body

Request body example

Response

Response body

Response body example

Error code

# Custom apps get tenant_access_token

Custom apps can obtain `tenant_access_token` through this interface.

 __

The maximum validity period of`tenant_a ccess_token` is 2 hours. If called when the validity is less than 30 minutes, this interface will return a new `tenant_a ccess_token`, resulting in two valid tokens existing simultaneously.

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/auth/v3/tenant_access_token/internal  
  
HTTP Method| 

POST  
  
Supported app types| 

Only custom apps  
  
Required scopes | 

None  
  
### Request header

Parameter| Type| Required| Description  
---|---|---|---  
  
Content-Type

| 

string

| 

Yes

| 

 **Fixed value** : "application/json; charset=utf-8"  
  
### Request body

Parameter| Type| Required| Description  
---|---|---|---  
  
app_id

| 

string

| 

Yes

| 

The unique identifier of the application is obtained after the application is created. For a detailed introduction to `app_id`, please refer to the introduction of [General parameters](/document/ukTMukTMukTM/uYTM5UjL2ETO14iNxkTN/terminology).

 **Example value:** "cli_slkdjalasdkjasd"  
  
app_secret

| 

string

| 

Yes

| 

Application key, obtained after creating the application. For a detailed introduction to `app_secret`, please refer to the introduction of [General parameters](/document/ukTMukTMukTM/uYTM5UjL2ETO14iNxkTN/terminology).

 **Example value:** "dskLLdkasdjlasdKK"  
  
### Request body example
    
    
    {
    
        "app_id": "cli_slkdjalasdkjasd",
    
        "app_secret": "dskLLdkasdjlasdKK"
    
    }

## Response

### Response body

Parameter| Type| Description  
---|---|---  
  
code

| 

int

| 

Error code, non-0 indicates failure.  
  
msg

| 

string

| 

Error description.  
  
tenant_access_token

| 

string

| 

The access token.  
  
expire

| 

int

| 

The expiration time of tenant_access_token, in seconds.  
  
### Response body example
    
    
    {
    
        "code": 0,
    
        "msg": "ok",
    
        "tenant_access_token": "t-caecc734c2e3328a62489fe0648c4b98779515d3",
    
        "expire": 7200
    
    }

### Error code

For a detailed description of error codes, see Introduction to [Common error codes](/document/ukTMukTMukTM/ugjM14COyUjL4ITN).

[Previous:Log out](/document/uAjLw4CM/ukTMukTMukTM/passport-v1/session/logout)[Next:Get custom app app_access_token](/document/server-docs/getting-started/api-access-token/auth-v3/app_access_token_internal)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Request

Request header

Request body

Request body example

Response

Response body

Response body example

Error code

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=8815b81f-cd7a-4fe2-a90a-eaf5a341e526&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=609855f8-f929-4585-8985-1de580a08606&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FukTMukTMukTM%2FukDNz4SO0MjL5QzM%2Fauth-v3%2Fauth%2Ftenant_access_token_internal&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=8815b81f-cd7a-4fe2-a90a-eaf5a341e526&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=609855f8-f929-4585-8985-1de580a08606&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FukTMukTMukTM%2FukDNz4SO0MjL5QzM%2Fauth-v3%2Fauth%2Ftenant_access_token_internal&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
