---
title: Obtain resource files in messages
url: https://open.larksuite.com/document/server-docs/im-v1/message/get
section: server-api-messaging
last_updated: Last updated on 2024-06-05
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&project=im&version=v1&resource=message.resource&apiName=get)[Developer tutorials](/document/home/course)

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

Obtain resource files in messages

# Obtain resource files in messages

Last updated on 2024-06-05

The contents of this article

Request

Request header

Path parameters

Query parameters

Request example

Request example

Response

Error code

# Obtain resource files in messages

Obtains resource files in messages, including audios, videos, images, and files. **Emoji resources can’t be downloaded** , and the resource files for download can’t exceed 100 MB.

Try It

Notes:

  * [Bot ability](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability) must be enabled.
  * The bot and message must be in the same chat.
  * Obtaining resource files of sub-messages in combined and forwarded messages is currently unsupported.
  * The type of the file can be obtained through the `Content-Type` field in the response header.



## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/im/v1/messages/:message_id/resources/:file_key  
  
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

Message ID for the resource to be queried

 **Example value** : "om_dc13264520392913993dd051dba21dcf"  
  
file_key

| 

string

| 

Key of the resource to be queried. You can call the [Obtain the content of the specified message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/get) API to query the resource Key in the message content through the message ID.

 **Note** : the requested file_key and message_id must match

 **Example value** : "file_456a92d6-c6ea-4de4-ac3f-7afcf44ac78g"  
  
### Query parameters

Parameter

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
type

| 

string

| 

Yes

| 

Resource type

 **Optional values are:** :

  * `image`: corresponds to the image in the message or the image in the rich-text message.
  * `file`: corresponds to the file, audio, or video in the message (except the emoji).



 **Example value** : "image"  
  
### Request example
    
    
    curl --location --request GET 'https://open.larksuite.com/open-apis/im/v1/messages/om_aa0944122e2ec23545d9a93df0ceec02/resources/img_v2_98f3923d-3351-4017-8156-ee34d92196bj?type=image' \
    
    --header 'Authorization: Bearer t-9fef198b83bfdb975f09297cf14c4a63a117c52e' 
    
    
    curl --location --request GET 'https://open.larksuite.com/open-apis/im/v1/messages/om_4b6abce3eb423be3c2dfd11d4ca9e97b/resources/file_v2_83e69b47-5d67-4e21-bfb4-66f8bf80b7ej?type=file' \
    
    --header 'Authorization: Bearer t-9fef198b83bfdb975f09297cf14c4a63a117c52e' 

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

When the HTTP status code is 200, it means success

Return file binary stream

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
400

| 

230110

| 

Action unavailable as the message has been deleted.

| 

Action unavailable as the message has been deleted.  
  
400

| 

234001

| 

Invalid request param.

| 

Check that the request parameters are correct.  
  
401

| 

234002

| 

Unauthorized.

| 

Authentication failed, contact Oncall to solve.  
  
400

| 

234003

| 

File not in message.

| 

The resource does not belong to the current message, please check the message ID and resource key.  
  
400

| 

234004

| 

App not in chat.

| 

The app is not in the same group as the message, please check if the message ID is correct.  
  
400

| 

234009

| 

Lack of necessary permissions.

| 

This operation is not currently supported in external groups.  
  
400

| 

234019

| 

scope CheckAppTenant fail.

| 

Please retry.  
  
400

| 

234037

| 

Downloaded file size exceeds limit.

| 

Downloaded file size exceeds 100MB limit forbid.  
  
400

| 

234038

| 

Do not allow downloading of message resources in restricted mode.

| 

Resource files in restricted messages cannot be downloaded. Please check whether the message has been set as restricted, or the group has enabled the restricted mode.  
  
400

| 

234040

| 

The message is invisible to the operator.

| 

The message is invisible to the operator, please contact the group owner or group administrator to check whether "New members can view historical messages" is turned off in the group settings.  
  
400

| 

234041

| 

Tenant master key has been deleted, please contact the tenant administrator.

| 

Tenant master key has been deleted, please contact the tenant administrator.  
  
400

| 

234042

| 

Hybrid deployment tenant storage error, such as full storage space, please contact tenant administrator.

| 

Hybrid deployment tenant storage error, such as full storage space, please contact tenant administrator.  
  
400

| 

234043

| 

Unsupported message type.

| 

Unsupported message type, such as card messages, merge and forward messages.  
  
[Previous:Get chat history](/document/server-docs/im-v1/message/list)[Next:Obtain the content of the specified message](/document/server-docs/im-v1/message/get-2)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=get&project=im&resource=message.resource&version=v1)

Need help with a problem?

The contents of this article

Request

Request header

Path parameters

Query parameters

Request example

Request example

Response

Error code

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=770c7789-3a8c-45de-a587-e3d343519dcb&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=2ba2a8ca-d981-48c0-84b1-fbb4e368f058&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fim-v1%2Fmessage%2Fget&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=770c7789-3a8c-45de-a587-e3d343519dcb&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=2ba2a8ca-d981-48c0-84b1-fbb4e368f058&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fim-v1%2Fmessage%2Fget&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
