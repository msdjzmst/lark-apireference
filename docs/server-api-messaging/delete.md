---
title: Recall message
url: https://open.larksuite.com/document/server-docs/im-v1/message/delete
section: server-api-messaging
last_updated: Last updated on 2024-06-05
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&project=im&version=v1&resource=message&apiName=delete)[Developer tutorials](/document/home/course)

Search content

API Call Guide

Events and callbacks

Authenticate and Authorize

Contacts

Organization

Messaging

[Overview](/document/server-docs/im-v1/introduction)

[FAQs](/document/server-docs/im-v1/faq)

Message management

[Resource introduction](/document/server-docs/im-v1/message/intro)

[Thread Introduction](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/thread-introduction)

[Send message](/document/server-docs/im-v1/message/create)

[Reply message](/document/server-docs/im-v1/message/reply)

[Edit message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/update)

[Recall message](/document/server-docs/im-v1/message/delete)

[Forward a message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/forward)

[Merge forward messages](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/merge_forward)

[Forward a thread](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/thread/forward)

[Query the read status of message](/document/server-docs/im-v1/message/read_users)

[Get chat history](/document/server-docs/im-v1/message/list)

[Obtain resource files in messages](/document/server-docs/im-v1/message/get)

[Obtain the content of the specified message](/document/server-docs/im-v1/message/get-2)

Message content introduction

Events

Batch message

Images message

File message

Buzz message

Message reaction

Pin

Message card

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

[Server API](/document/server-docs/getting-started/getting-started)[Messaging](/document/server-docs/im-v1/introduction)[Message management](/document/server-docs/im-v1/message/intro)

Recall message

# Recall message

Last updated on 2024-06-05

The contents of this article

Request

Request header

Path parameters

Request example

Response

Response body

Response body example

Error code

# Recall message

The bot recalls messages it sent or the group owner recalls messages within a group.

Try It

Notes:

  * [Bot ability](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability) must be enabled, and the bot must be in the chat when recalling messages.
  * The bot can recall messages sent by itself in a single chat or group, and the sending time does not exceed the retractable time limit configured by the tenant administrator (the default is 24 hours).
  * If the bot wants to recall a message sent by one another in the group, the bot must be the owner, admin or creator of the group, and the message was sent within 1 year.
  * Messages sent via "[Send messages in batches](/document/ukTMukTMukTM/ucDO1EjL3gTNx4yN4UTM)" API **can't be recalled**.



## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/im/v1/messages/:message_id  
  
HTTP Method| 

DELETE  
  
Rate Limit| 

[1000 per minute、50 per second](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN)  
  
Supported app types| 

Custom apps

Store apps  
  
Billing type| 

Basic API  
  
Required scopes 

Enable any scope from the list

| 

Read and send messages in private and group chats

Recall message

Send messages as an app  
  
### Request header

Parameter| Type| Required| Description  
---|---|---|---  
  
Authorization

| 

string

| 

Yes

| 

When calling an API, the app needs to authenticate its identity through an access token. The data obtained with different types of access tokens may vary. Refer to [Choose and obtain access tokens](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM).

 **Value format** : "Bearer `access_token`"

 **Supported options are** :

tenant_access_token

Call the API on behalf of the app. The range of readable and writable data is determined by the app's own [data access range](/document/home/introduction-to-scope-and-authorization/configure-app-data-permissions). Refer to [Get custom app's tenant_access_token](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/auth-v3/auth/tenant_access_token_internal) or [Get store app's tenant_access_token](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/auth-v3/auth/tenant_access_token). Example value: "Bearer t-g1044qeGEDXTB6NDJOGV4JQCYDGHRBARFTGT1234"

user_access_token

Call the API on behalf of the logged-in user. The range of readable and writable data is determined by the user's data access range. Refer to [Get user_access_token](/document/uAjLw4CM/ukTMukTMukTM/authentication-management/access-token/get-user-access-token). Example value: "Bearer u-cjz1eKCEx289x1TXEiQJqAh5171B4gDHPq00l0GE1234"  
  
Content-Type

| 

string

| 

Yes

| 

 **Fixed value** : "application/json; charset=utf-8"  
  
 __

The access token corresponds to the entity that initiates a recall.

### Path parameters

Parameter

| 

Type

| 

Description  
  
---|---|---  
  
message_id

| 

string

| 

ID of the message to be recalled

 **Example value** : "om_dc13264520392913993dd051dba21dcf"  
  
### Request example

Below is a standard code example. To customize the request parameters based on your specific use case, go to the , input the parameters, and you can copy the corresponding API code. 

cURL

Go SDK

Python SDK

Java SDK

Node SDK

Php - Guzzle

C# - Restsharp

More

1

2

3

4

5

6

7

8

9

10

11

package main

import (

"context"

"fmt"

"github.com/larksuite/

oapi-sdk-go/v3"

"github.com/larksuite/

oapi-sdk-go/v3/core"

"github.com/larksuite/

oapi-sdk-go/v3/service/im/v1"

)

// SDK 使用文档：https://open.

feishu.cn/document/uAjLw4CM/

ukTMukTMukTM/server-side-sdk/

## Response

### Response body

Parameter

| 

Type

| 

Description  
  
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
  
data

| 

-

| 

-  
  
### Response body example

1

2

3

4

5

{

"code": 0,

"msg": "success",

"data": {}

}

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
400

| 

230001

| 

Your request contains an invalid request parameter.

| 

Parameter error. Please check the input parameter according to the error message returned by the interface and refer to the document.  
  
400

| 

230002

| 

The bot can not be outside the group.

| 

The bot isn't in the group chat.  
  
400

| 

230006

| 

Bot ability is not activated.

| 

[Bot ability](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability) is not enabled. The bot ability can be added on the [Developer Console](https://open.larksuite.com/app) -> Features -> Add Features, and it will take effect after a new version is released.  
  
400

| 

230009

| 

Message can only be recalled within one days.

| 

The message was sent too long ago (more than 1 day) to perform the current action.  
  
400

| 

230013

| 

Bot has NO availability to this user.

| 

The bot is not [available](/document/home/introduction-to-scope-and-authorization/availability) for the user. You can edit the available scope of the application on the [Developer Console](https://open.larksuite.com/app) -> App Versions -> Version Management & Release -> Create a version, and it will take effect after the new version is released.  
  
400

| 

230026

| 

No permission to recall this message.

| 

The bot doesn't have the permission to recall the message, but the message sent by the itself.  
  
400

| 

230027

| 

Lack of necessary permissions.

| 

Currently, this operation is not supported in external groups.  
  
400

| 

230050

| 

The message is invisible to the operator.

| 

This operation cannot be performed on invisible messages.  
  
400

| 

230054

| 

This operation is not supported for this message type.

| 

The message type does not support this operation. For details, please refer to [Some APIs under message and group domain add unsupported message type verification](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/breaking-change/unsupported-message-type-verification).  
  
400

| 

230110

| 

Action unavailable as the message has been deleted.

| 

Action unavailable as the message has been deleted.  
  
400

| 

232009

| 

Your request specifies a chat which has already been dissolved.

| 

The group has been deleted.  
  
[Previous:Edit message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/update)[Next:Forward a message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/forward)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=delete&project=im&resource=message&version=v1)

Need help with a problem?

The contents of this article

Request

Request header

Path parameters

Request example

Response

Response body

Response body example

Error code

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=dd7ffb4f-295d-4f63-8c80-a5313a7cac06&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=fe2d1973-5183-4257-8400-35c198dfb638&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fim-v1%2Fmessage%2Fdelete&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=dd7ffb4f-295d-4f63-8c80-a5313a7cac06&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=fe2d1973-5183-4257-8400-35c198dfb638&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fim-v1%2Fmessage%2Fdelete&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
