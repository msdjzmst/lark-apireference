---
title: Search Users
url: https://open.larksuite.com/document/server-docs/historic-version//user/search-users
section: server-api-contacts
last_updated: Last updated on 2022-03-11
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

[Overview](/document/server-docs/contact-v3/user/field-overview)

[Country/Region Code Reference Table](/document/server-docs/contact-v3/user/country-code-description)

[Create a user](/document/server-docs/contact-v3/user/create)

[Modify user information in part](/document/server-docs/contact-v3/user/patch)

[Update UserID](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/update_user_id)

[Obtain single user's information](/document/server-docs/contact-v3/user/get)

[Obtain multiple users' information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/batch)

[Obtain the list of users directly under a department](/document/server-docs/contact-v3/user/find_by_department)

[Obtain user ID via email or mobile number](/document/server-docs/contact-v3/user/batch_get_id)

[Search Users](/document/server-docs/historic-version//user/search-users)

[Delete User](/document/server-docs/contact-v3/user/delete)

[Restore deleted users](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/resurrect)

Events

[Fully Update User Information](/document/server-docs/contact-v3/user/update)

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

[Server API](/document/server-docs/getting-started/getting-started)[Contacts](/document/server-docs/contact-v3/resources)[User](/document/server-docs/contact-v3/user/field-overview)

Search Users

# Search Users

Last updated on 2022-03-11

The contents of this article

Request

Request header

Query parameters

Response

Response body

Response body example

Error code

# Search Users

Uses a user's identity to search for other users. Users external to theorganization or those that have left the organization cannot be found.

Permission to search users must have been granted to invoke this API.

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/search/v1/user?query=zhangsan&page_size=20  
  
HTTP Method| 

GET  
  
Required scopes | 

[search users ](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)  
  
Required field scopes 

Enable the scopes for fields you want to return

| 

[Obtain user ID](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)  
  
### Request header

Parameter| Type| Required| Description  
---|---|---|---  
  
Authorization

| 

string

| 

Yes

| 

user_access_token

 **Value Format** : "Bearer `access_token`"

 **Example Value** : "Bearer u-7f1bcd13fc57d46bac21793a18e560"

[Learn more about obtaining and using access_token.](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)  
  
Content-Type

| 

string

| 

Yes

| 

 **Fixed value** : "application/json; charset=utf-8"  
  
### Query parameters

Parameters| Type| Required/optional| Example| Description  
---|---|---|---|---  
query| string| Required| zhangsan| The string with which to execute the search, normally the user name  
page_size| int| Optional| 20| The page size. The minimum is 1, the maximum is 200, and the default is 20.  
page_token| string| Optional| 20| Page identifier. This is not required to get the first page of results. To get the next page of results, pass the page ID returned in the previous response. Note that the value of the field here has no particular meaning. Please use the page ID obtained through the last call.  
  
## Response

### Response body

Parameters| Description  
---|---  
code| Response code, anything but 0 indicates failure  
msg| Text description of the response code  
data| -  
∟has_more| If there are more users. When true, it means there is another page  
∟page_token| The page ID, returned when there is another page. The next call can pass this ID to obtain the next page of users  
∟users| The list of users found  
∟avatar| The user’s avatar  
∟avatar_72| The URL of the user's avatar image, 72 px * 72 px  
∟avatar_240| The URL of the user's avatar image, 240 px * 240 px  
∟avatar_640| The URL of the user's avatar image, 640 px * 640 px  
∟avatar_origin| The URL of the user's avatar image, original size  
∟department_ids| The user’s department ID  
∟name| User name  
∟open_id| User’s open_id  
∟user_id| The user's user_id. This field is only returned for custom apps that have been granted permission to Obtain the UserID  
  
### Response body example
    
    
    {
    
    "code": 0,
    
    "msg": "ok",
    
    "data": {
    
    "has_more": true,
    
    "page_token": "20",
    
    "users": [
    
    {
    
    "avatar": {
    
    "avatar_72":
    
    "https:*//sf6-ttcdn-tos.pstatp.com/img/lark.avatar/d1ca00148ad2c2cf62ed~72x72.png",*
    
    "avatar_240":
    
    "https:*//sf6-ttcdn-tos.pstatp.com/img/lark.avatar/d1ca00148ad2c2cf62ed~240x240.png",*
    
    "avatar_640":
    
    "https:*//sf6-ttcdn-tos.pstatp.com/img/lark.avatar/d1ca00148ad2c2cf62ed~640x640.png",*
    
    "avatar_origin":
    
    "https:*//lf3-ttcdn-tos.pstatp.com/img/lark.avatar/d1ca00148ad2c2cf62ed~noop.png"*
    
    },
    
    "department_ids": [
    
    "od-c02cc3b682a71cdb3a4f14fc4cdb76ac"
    
    ],
    
    "name": "zhangsan",
    
    "open_id": "ou_7d8a6e6df7621556ce0d21922b676706",
    
    "user_id": "02a13a9d"
    
    }
    
    ]
    
    }
    
    }

### Error code

For details, please refer to: [Service-side error codes](/document/ukTMukTMukTM/ugjM14COyUjL4ITN)

[Previous:Obtain user ID via email or mobile number](/document/server-docs/contact-v3/user/batch_get_id)[Next:Delete User](/document/server-docs/contact-v3/user/delete)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Request

Request header

Query parameters

Response

Response body

Response body example

Error code

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=85ce2a4b-60c8-4955-87ea-837e2e68ac67&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=88f0668b-7fc7-4ca5-954d-df460f91611c&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fhistoric-version%2F%2Fuser%2Fsearch-users&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=85ce2a4b-60c8-4955-87ea-837e2e68ac67&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=88f0668b-7fc7-4ca5-954d-df460f91611c&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fhistoric-version%2F%2Fuser%2Fsearch-users&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
