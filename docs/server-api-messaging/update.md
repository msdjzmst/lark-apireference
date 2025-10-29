---
title: Edit message
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/update
section: server-api-messaging
last_updated: Last updated on 2024-06-05
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&project=im&version=v1&resource=message&apiName=update)[Developer tutorials](/document/home/course)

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

Edit message

# Edit message

Last updated on 2024-06-05

The contents of this article

Request

Request header

Path parameters

Request body

Request example

Response

Response body

Response body example

Error code

# Edit message

Edit the content of the sent message, currently supports editing text and rich text messages. To update the message card, please refer to [Update the message card sent by the app](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/patch).

Try It

 **Notes** :

  * A message can be edited up to 20 times.
  * Only messages sent by the operator himself can be edited.
  * Uneditable messages that have been withdrawn, deleted, beyond editable time.
  * The operator must be in the group to which the message belongs and have permission to speak before editing the message.



## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/im/v1/messages/:message_id  
  
HTTP Method| 

PUT  
  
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

Send messages as an app

Update message  
  
### Request header

Parameter| Type| Required| Description  
---|---|---|---  
  
Authorization

| 

string

| 

Yes

| 

tenant_access_token

Call the API on behalf of the app. The range of readable and writable data is determined by the app's own [data access range](/document/home/introduction-to-scope-and-authorization/configure-app-data-permissions). Refer to [Get custom app's tenant_access_token](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/auth-v3/auth/tenant_access_token_internal) or [Get store app's tenant_access_token](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/auth-v3/auth/tenant_access_token).

 **Value format** : "Bearer `access_token`"

 **Example value** : "Bearer t-g1044qeGEDXTB6NDJOGV4JQCYDGHRBARFTGT1234"  
  
Content-Type

| 

string

| 

Yes

| 

 **Fixed value** : "application/json; charset=utf-8"  
  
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

The ID of the message to be edited, only text or post type messages are supported, see [Message ID Description](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/intro#ac79c1c2)

 **Example value** : "om_dc13264520392913993dd051dba21dcf"  
  
### Request body

Parameter

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
msg_type

| 

string

| 

Yes

| 

The type of message, currently only text and post types are supported

 **Example value** : "text"  
  
content

| 

string

| 

Yes

| 

Message content, string after serialization of JSON structure. Different msg_type correspond to different content. For specific format description, please refer to: [Send Message Content](/document/uAjLw4CM/ukTMukTMukTM/im-v1/message/create_json)

 **Note:**

  * JSON string needs to be escaped, such as'\ n' after newline escape
  * The maximum text message request body cannot exceed 150KB
  * Rich text message request body cannot exceed 30KB at most



 **Example value** : "{"text":"test content"}"  
  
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

Show sublists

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

message

| 

-  
  
### Response body example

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

12

13

14

15

16

17

18

19

20

{

"code": 0,

"msg": "success",

"data": {

"message_id": "om_dc13264520392913993dd051dba21dcf",

"root_id": "om_40eb06e7b84dc71c03e009ad3c754195",

"parent_id": "om_d4be107c616aed9c1da8ed8068570a9f",

"thread_id": "omt_d4be107c616a",

"msg_type": "card",

"create_time": "1609296809",

"update_time": "1609336806",

"deleted": false,

"updated": true,

"chat_id": "oc_5ad11d72b830411d72b836c20",

"sender": {

"id": "cli_9f427eec54ae901b",

"id_type": "app_id",

"sender_type": "App",

"tenant_key": "736588c9260f175e"

},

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

230011

| 

The message is recalled.

| 

The operation is not supported because the message has been recalled.  
  
400

| 

230013

| 

Bot has NO availability to this user.

| 

The bot is not [available](/document/home/introduction-to-scope-and-authorization/availability) for the user. You can edit the available scope of the application on the [Developer Console](https://open.larksuite.com/app) -> App Versions -> Version Management & Release -> Create a version, and it will take effect after the new version is released.  
  
400

| 

230018

| 

These operations are NOT allowed at current group settings.

| 

The current action is blocked by group settings. Please check the group settings or contact the group administrator.  
  
400

| 

230020

| 

This operation triggers the frequency limit.

| 

The current action triggers the frequency limit. Please reduce the request frequency.  
  
400

| 

230022

| 

The content of the message contains sensitive information.

| 

The message contains sensitive information. Please check the message content.  
  
400

| 

230025

| 

The length of the message content reaches its limit.

| 

The length of the message body exceeds the limit. The maximum size of the text message body is 150 KB and the maximum size of the card and rich text message body is 30 KB. In addition, if the message contains a large number of styles, the actual length of the message body will be greater than the length of the request body you entered.  
  
400

| 

230027

| 

Lack of necessary permissions.

| 

Editing messages in external groups or editing messages as a user is not currently supported.  
  
400

| 

230028

| 

The messages do NOT pass the audit.

| 

The message DLP review failed. This error may be triggered when the message content contains plaintext phone numbers, plaintext email, etc. Please check the message content according to the error information returned by the interface.  
  
400

| 

230035

| 

Send message permission deny.

| 

Do not have permission to send messages. Please check whether the group has been muted, or is controlled by the communication permission of the tenant dimension.  
  
400

| 

230038

| 

Cross tenant p2p chat operate forbid.

| 

Cross tenant P2P chat is not allowed to send messages through this interface.  
  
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

The message type does not support this operation.  
  
400

| 

230055

| 

The type of file upload does not match the type of message being sent.

| 

The type of file upload does not match the type of message being sent.  
  
400

| 

230071

| 

The operator is not the sender of the message.

| 

The operator is not the sender of the message.  
  
400

| 

230072

| 

The message has reached the number of times it can be edited.

| 

The message has reached the number of times it can be edited.  
  
400

| 

230073

| 

The message in the secret group is not allowed to be edited.

| 

The message in the secret group is not allowed to be edited.  
  
400

| 

230074

| 

The message in the third-party encryption group is not allowed to be edited.

| 

The message in the third-party encryption group is not allowed to be edited.  
  
400

| 

230075

| 

The message has exceeded the time that can be edited.

| 

The message has exceeded the time that can be edited.  
  
400

| 

230110

| 

Action unavailable as the message has been deleted.

| 

The message has been deleted.  
  
400

| 

232009

| 

Your request specifies a chat which has already been dissolved.

| 

The group the message belongs to has been disbanded.  
  
[Previous:Reply message](/document/server-docs/im-v1/message/reply)[Next:Recall message](/document/server-docs/im-v1/message/delete)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=update&project=im&resource=message&version=v1)

Need help with a problem?

The contents of this article

Request

Request header

Path parameters

Request body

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=6572ef68-4b8f-4515-ae70-a4ae114e870e&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=25196d7d-e2c2-4da3-8e7f-798a6a7126db&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fim-v1%2Fmessage%2Fupdate&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=6572ef68-4b8f-4515-ae70-a4ae114e870e&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=25196d7d-e2c2-4da3-8e7f-798a6a7126db&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fim-v1%2Fmessage%2Fupdate&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
