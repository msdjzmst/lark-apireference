---
title: Forward a message
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/forward
section: server-api-messaging
last_updated: Last updated on 2024-06-05
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&project=im&version=v1&resource=message&apiName=forward)[Developer tutorials](/document/home/course)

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

Forward a message

# Forward a message

Last updated on 2024-06-05

The contents of this article

Request

Request header

Path parameters

Query parameters

Request body

Request example

Response

Response body

Response body example

Error code

# Forward a message

Forwards a specified message to a user, group chat or thread.

Try It

Notes:

  * [Bot ability](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability) must be enabled.
  * To forward a message to a user, the bot must be [available](/document/home/introduction-to-scope-and-authorization/availability) for the user.
  * To forward a message to the group, the bot needs to be in the group.
  * This API has the following restrictions:
    * Message types such as red envelopes, voting, audio and schedule transfers are not supported.
    * Re-forwarding a sub-message (the message with upper_message_id field) in merge-forward messages is not supported.
  * To avoid disturbing users, the frequency limit for sending messages to the same user is 5 QPS, and the frequency limit for sending messages to the same group is 5 QPS shared by bots in the group.



## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/im/v1/messages/:message_id/forward  
  
HTTP Method| 

POST  
  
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

ID of message to forward. For the description, refer to [Message ID description](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/intro#ac79c1c2).

 **Example value** : "om_dc13264520392913993dd051dba21dcf"  
  
### Query parameters

Parameter

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
receive_id_type

| 

string

| 

Yes

| 

ID type of the message receiver, which can be open_id, user_id, union_id, email, or chat_id

 **Example value** : "open_id"

 **Optional values are** :

  * `open_id`：Identifies a user to an app. The same user has different Open IDs in different apps. [How to get Open ID](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-openid)
  * `user_id`：Identifies a user to a tenant. The same user has different User IDs in different tenants. In one single tenant, a user has the same User ID in all apps （including store apps）. User ID is usually used to communicate user data between different apps. [How to get User ID](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-user-id)
  * `union_id`：Identifies a user to a tenant that acts as a developer. A user has the same Union ID in apps developed by the same developer, and has different Union IDs in apps developed by different developers. A developer can use Union ID to link the same user's identities in multiple apps. [How to get Union ID](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-union-id)
  * `email`：Identifies users by "email", which is the user's actual email address
  * `chat_id`：Identifies group chats by chat_id. You can call the API [Search for groups visible to a user or bot](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/search) to obtain the chat_id value. For group ID description, refer to [Group ID description](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-id-description)



Expand  
  
uuid

| 

string

| 

No

| 

A unique string sequence generated by the developer to forward message requests deduplicate; requests with the same uuid can only be successfully forwarded to the same target once within 1 hour.

 **Example value** : "b13g2t38-1jd2-458b-8djf-dtbca5104204"

 **Data validation rules** :

  * Maximum length: `50` characters

  
  
### Request body

Parameter

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
receive_id

| 

string

| 

Yes

| 

According to the value of `receive_id_type`, fill in the ID of the corresponding forwarding target

 **Example value** : "ou_a0553eda9014c201e6969b478895c230"  
  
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

 **cURL Example**
    
    
     curl --location --request POST 'https://open.larksuite.com/open-apis/im/v1/messages/om_dc13264520392913993dd051dba21dcf/forward?receive_id_type=open_id' \
    
    --header 'Authorization: Bearer Bearer t-XXX' \
    
    --header 'Content-Type: application/json; charset=utf-8' \
    
    --data-raw '{
    
        "receive_id": "ou_a0553eda9014c201e6969b478895c230"
    
    }'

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

"msg_type": "text",

"create_time": "1615380573411",

"update_time": "1615380573411",

"deleted": false,

"updated": false,

"chat_id": "oc_5ad11d72b830411d72b836c20",

"sender": {

"id": "cli_9f427eec54ae901b",

"id_type": "app_id",

"sender_type": "app",

"tenant_key": "736588c9260f175e"

},

"body": {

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

230019

| 

The thread does NOT exist.

| 

The thread you want to forward to does not exist.  
  
400

| 

230020

| 

This operation triggers the frequency limit.

| 

The current action triggers the frequency limit. Please reduce the request frequency.  
  
400

| 

230027

| 

Lack of necessary permissions.

| 

This operation is not currently supported in external groups.  
  
400

| 

230029

| 

User has resigned.

| 

The user is terminated.  
  
400

| 

230034

| 

The receive_id is invalid

| 

The receive_id in request body is invalid, please check it.  
  
400

| 

230035

| 

Send Message Permission deny.

| 

Do not have permission to send messages. Please check whether the group has been muted, or is controlled by the communication permission of the tenant dimension.  
  
400

| 

230036

| 

Tenant crypt key has been deleted.

| 

The tenant encryption key has been deleted, please contact the enterprise administrator.  
  
400

| 

230038

| 

Cross tenant p2p chat operate forbid.

| 

Cross tenant P2P chat is not allowed to send messages through this interface.  
  
400

| 

230049

| 

The message is being sent.

| 

The message is being sent, please try again later.  
  
400

| 

230050

| 

The message is invisible to the operator.

| 

This operation cannot be performed on invisible messages.  
  
400

| 

230053

| 

The user has stopped the bot from sending messages.

| 

The target user has been set to no longer receive bot messages, and cannot actively send single chat messages to the user.  
  
400

| 

230061

| 

The message type does not support forwarding.

| 

System message, red envelope, voting, audio, schedule transfer and other message types do not support forwarding.  
  
400

| 

230062

| 

No permission to forward to third-party encryption group.

| 

No permission to forward to third-party encryption groups.  
  
400

| 

230063

| 

The chat_id of group to forward is invalid.

| 

The chat_id you want to forward to is invalid, check if the corresponding group chat_id exists.  
  
400

| 

230064

| 

The message to be forwarded is invalid.

| 

The messages to be forwarded are invalid, such as non-existent, recalled, and invisible to the operator.  
  
400

| 

230065

| 

The message to be forwarded has been recalled.

| 

All messages to be forwarded have been recalled.  
  
400

| 

230066

| 

The message to be forwarded is in a secret group, forwarding is not supported.

| 

Forwarding messages from secret groups is not supported.  
  
400

| 

230070

| 

Forwarding of messages in restricted mode is not allowed.

| 

Forwarding restricted messages is not supported. Please check whether the message has been set as restricted or the group has enabled the restricted mode.  
  
400

| 

230074

| 

The target thread is invisible to the operator.

| 

The thread to be forwarded to is not visible to the operator. If "New members can see chat history" is turned off in the group chat and the thread was created before the operator entered the group chat, the thread needs to be passively subscribed by the operator to be visible, such as other users @ the operator in the thread.  
  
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

Your request specifies a chat which has already been dissolved.  
  
[Previous:Recall message](/document/server-docs/im-v1/message/delete)[Next:Merge forward messages](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/merge_forward)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=forward&project=im&resource=message&version=v1)

Need help with a problem?

The contents of this article

Request

Request header

Path parameters

Query parameters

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=8c91e954-7f22-4f04-b959-2ea0dc816d13&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=fa24fafe-f389-400d-846d-c78cb26ecc55&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fim-v1%2Fmessage%2Fforward&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=8c91e954-7f22-4f04-b959-2ea0dc816d13&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=fa24fafe-f389-400d-846d-c78cb26ecc55&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fim-v1%2Fmessage%2Fforward&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
