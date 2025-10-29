---
title: Store applications get tenant_access_token
url: https://open.larksuite.com/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/auth-v3/auth/tenant_access_token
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

Store applications get tenant_access_token

# Store applications get tenant_access_token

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

# Obtain tenant_access_token (for store apps)

A store app calls this API to obtain tenant_access_token, which is used as the auth token to obtain company resources.

The token is valid for 2 hours, and remains unchanged when the API is called during this period. When the validity period of the token is less than 30 minutes, a new request leads to the creation of a new token, and the old token is still valid.

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/auth/v3/tenant_access_token  
  
HTTP Method| 

POST  
  
Supported app types| 

Only store apps  
  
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
  
app_access_token

| 

string

| 

Yes

| 

The auth token of an app

 **Example value** : "a-32bd8551db2f081cbfd26293f27516390b9feb04"  
  
tenant_key

| 

string

| 

Yes

| 

The company ID, which can be obtained in two ways:   
1\. Pushed by the Platform to the app launched by a company. For details, see [Initial app enabling](/document/uAjLw4CM/ukTMukTMukTM/application-v6/event/app-first-enabled).  
2\. Returned when a user logs in. For details, see [Obtain user ID access token](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/get-).

 **Example value** : "73658811060f175d"  
  
### Request body example
    
    
    {
    
        "app_access_token": "a-32bd8551db2f081cbfd26293f27516390b9feb04",
    
        "tenant_key": "73658811060f175d"
    
    }

## Response

### Response body

Parameter| Type| Description  
---|---|---  
  
code

| 

int

| 

Error codes, fail if not zero  
  
msg

| 

string

| 

Error descriptions  
  
tenant_access_token

| 

string

| 

The access token  
  
expire

| 

int

| 

The expiration time of tenant_access_token, in seconds  
  
### Response body example
    
    
    {
    
        "code": 0,
    
        "msg": "success",
    
        "tenant_access_token": "t-caecc734c2e3328a62489fe0648c4b98779515d3",
    
        "expire": 7140
    
    }

### Error code

For details, refer to [Server-side error codes](/document/ukTMukTMukTM/ugjM14COyUjL4ITN).

[Previous:Store applications get app_access_token](/document/server-docs/getting-started/api-access-token/auth-v3/app_access_token)[Next:Contacts overview](/document/server-docs/contact-v3/resources)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=c5762353-21b5-47ee-abe0-f196b5eb2e0a&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=08b43d13-13d7-48ae-ba39-e765d776a8ea&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FukTMukTMukTM%2FukDNz4SO0MjL5QzM%2Fauth-v3%2Fauth%2Ftenant_access_token&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=c5762353-21b5-47ee-abe0-f196b5eb2e0a&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=08b43d13-13d7-48ae-ba39-e765d776a8ea&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FukTMukTMukTM%2FukDNz4SO0MjL5QzM%2Fauth-v3%2Fauth%2Ftenant_access_token&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
