---
title: Get chat history
url: https://open.larksuite.com/document/server-docs/im-v1/message/list
section: server-api-messaging
last_updated: Last updated on 2024-06-05
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&project=im&version=v1&resource=message&apiName=list)[Developer tutorials](/document/home/course)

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

Get chat history

# Get chat history

Last updated on 2024-06-05

The contents of this article

Request

Request header

Query parameters

Request example

Response

Response body

Response body example

Error code

# Get chat history

Obtains chat history (chat records) of chats (including private chats and group chats).

Try It

  * [Bot ability](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability) must be enabled.
  * When you obtain messages, the bot must be in the group chat.
  * For thread messages in ordinary conversation groups, only the root message of the thread can be obtained through the "chat" container type, and all messages in the thread replies can be obtained by specifying the container type as "thread".



By default, the API-level scope can only obtain private chat messages. If you need to obtain group chat messages, the app must also have the scope **Read all messages in associated group chat**.

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/im/v1/messages  
  
HTTP Method| 

GET  
  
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

Read messages in private and group chats

Read chat history for private and group chats

Scope of older version

Only custom apps  
  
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
  
### Query parameters

Parameter

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
container_id_type

| 

string

| 

Yes

| 

Container type

 **Options** ：

  * `chat`：including p2p chat and group chat.
  * `thread`: thread



 **Example value** : "chat"  
  
container_id

| 

string

| 

Yes

| 

Container ID, which can be filled in:

  * chat_id, refer to [Group ID Description](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-id-description)
  * thread_id, refer to [Thread Introduction](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/thread-introduction)



 **Example value** : "oc_234jsi43d3ssi993d43545f"  
  
start_time

| 

string

| 

No

| 

Start time of historical information

 **Notice:**

  * The thread container type currently does not support obtaining messages within a specified time range.



 **Example value** : "1608594809"  
  
end_time

| 

string

| 

No

| 

End time of historical information

 **Notice:**

  * The thread container type currently does not support obtaining messages within a specified time range.



 **Example value** : "1609296809"  
  
sort_type

| 

string

| 

No

| 

message sorting type

 **Example value** : "ByCreateTimeAsc"

 **Optional values are** :

  * `ByCreateTimeAsc`：Sort by message creation time ascending
  * `ByCreateTimeDesc`：Sort by message creation time descending



 **Default value** : `ByCreateTimeAsc`  
  
page_size

| 

int

| 

No

| 

 **Example value** : 20

 **Default value** : `20`

 **Data validation rules** :

  * Value range: `1` ～ `50`

  
  
page_token

| 

string

| 

No

| 

Page identifier. It is not filled in the first request, indicating traversal from the beginning; when there will be more groups, the new page_token will be returned at the same time, and the next traversal can use the page_token to get more groups

 **Example value** : "GxmvlNRvP0NdQZpa7yIqf_Lv_QuBwTQ8tXkX7w-irAghVD_TvuYd1aoJ1LQph86O-XImC4X9j9FhUPhXQDvtrQ"  
  
 __

When using the`page_token`, the sorting type is consistent with the first request, and it does not support changing the sorting method midway.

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

-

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

"has_more": false,

"page_token": "GxmvlNRvP0NdQZpa7yIqf_Lv_QuBwTQ8tXkX7w-irAghVD_TvuYd1aoJ1LQph86O-XImC4X9j9FhUPhXQDvtrQ",

"items": [{

"message_id": "om_dc13264520392913993dd051dba21dcf",

"root_id": "om_40eb06e7b84dc71c03e009ad3c754195",

"parent_id": "om_d4be107c616aed9c1da8ed8068570a9f",

"msg_type": "interactive",

"create_time": "1615380573411",

"update_time": "1615380573411",

"deleted": false,

"updated": false,

"chat_id": "oc_5ad11d72b830411d72b836c20",

"sender": {

"id": "cli_9f427eec54ae901b",

"id_type": "app_id",

"sender_type": "app",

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

230027

| 

Lack of necessary permissions.

| 

Please supplement the required permissions according to the permission requirements in this document, such as the permission to obtain all messages in the group. In addition, this operation is not currently supported in external groups.  
  
400

| 

230073

| 

The thread is invisible to the operator.

| 

The thread is not visible to the operator. If "New members can see chat history" is turned off in the group chat and the thread was created before the operator entered the group chat, the thread needs to be passively subscribed by the operator to be visible, such as other users @ the operator in the thread.  
  
400

| 

230110

| 

Action unavailable as the message has been deleted.

| 

Action unavailable as the message has been deleted.  
  
For other unlisted error codes, please refer to [Server Error Codes](/document/ukTMukTMukTM/ugjM14COyUjL4ITN).

[Previous:Query the read status of message](/document/server-docs/im-v1/message/read_users)[Next:Obtain resource files in messages](/document/server-docs/im-v1/message/get)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=list&project=im&resource=message&version=v1)

Need help with a problem?

The contents of this article

Request

Request header

Query parameters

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=5316f819-d077-4acd-80b3-df61fa4ea2f4&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=00af0c0a-af3f-4d31-a139-f61716a373e3&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fim-v1%2Fmessage%2Flist&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=5316f819-d077-4acd-80b3-df61fa4ea2f4&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=00af0c0a-af3f-4d31-a139-f61716a373e3&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fim-v1%2Fmessage%2Flist&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
