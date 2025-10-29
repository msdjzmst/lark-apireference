---
title: Resource introduction
url: https://open.larksuite.com/document/server-docs/im-v1/message/intro
section: server-api-messaging
last_updated: Last updated on 2024-06-05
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

Resource introduction

# Resource introduction

Last updated on 2024-06-05

The contents of this article

Resource definition

Field description

Data example

Message-related ID description

1\. message_id description

2\. Description of root_id and parent_id

3\. Description of upper_message_id

# Resource introduction

## Resource definition

This API indicates a message in the Lark chat.

## Field description

Parameter| Type| Description  
---|---|---  
  
message_id

| 

string

| 

Message ID; for the description, refer to [Message ID description](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/intro#ac79c1c2).  
  
root_id

| 

string

| 

Root message ID; used for replying to message scenarios; for the description, refer to [Message ID description](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/intro#ac79c1c2).  
  
parent_id

| 

string

| 

Parent message ID; used for replying to message scenarios; for the description, refer to [Message ID description](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/intro#ac79c1c2).  
  
msg_type

| 

string

| 

Message types include: text, post, image, file, audio, media, sticker, interactive, share_chat, and share_user; for the definitions of types, refer to [Sent message content](/document/uAjLw4CM/ukTMukTMukTM/im-v1/message/create_json).  
  
create_time

| 

string

| 

Message generation timestamp (in ms).  
  
update_time

| 

string

| 

Message update timestamp (in ms).  
  
deleted

| 

boolean

| 

Whether the message is recalled.  
  
updated

| 

boolean

| 

Whether the message is updated.  
  
chat_id

| 

string

| 

Group of the message.  
  
sender

| 

sender

| 

Sender, which can be the user or app.  
  
∟ id

| 

string

| 

This field identifies the sender's ID  
  
∟ id_type

| 

string

| 

This field identifies the sender's ID type, such as `open_id`, `app_id`.  
  
∟ sender_type

| 

string

| 

This field identifies the sender type, Optional values are: `user`, `app`.  
  
∟ tenant_key

| 

string

| 

A tenant's unique ID in Lark. It can be used to obtain tenant_access_token, and can also be used as a tenant's unique ID in an app.  
  
body

| 

message_body

| 

Message content  
  
∟ content

| 

string

| 

Message content, which is a JSON string; different msg_type values correspond to different contents; message types include text, post, image, file, audio, media, sticker, interactive, share_chat, and share_user; for the description of the format, refer to [Sent message content](/document/uAjLw4CM/ukTMukTMukTM/im-v1/message/create_json).  
  
mentions

| 

mention[]

| 

List of IDs of the mentioned users or bots  
  
∟ key

| 

string

| 

Serial number of the mentioned user or bot; for example, for the third mentioned member, the value is "@_user_3".  
  
∟ id

| 

string

| 

The ID of the mentioned user or bot.  
  
∟ id_type

| 

string

| 

ID type of the mentioned user or bot; currently, such as `open_id` ([What is Open ID?](/document/home/user-identity-introduction/open-id)).  
  
∟ name

| 

string

| 

Name of the mentioned user or bot.  
  
∟ tenant_key

| 

string

| 

Tenant key. A tenant's unique ID in Lark. It can be used to obtain tenant_access_token, and can also be used as a tenant's unique ID in an app.  
  
thread_id

| 

string

| 

The thread ID to which the message belongs. This ID can be used to forward the thread, obtain all the messages in the thread, etc. Please refer to [Thread Introduction](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/thread-introduction).  
  
upper_message_id

| 

string

| 

message_id in the upper level of the combined and forwarded message; for the description, refer to [Message ID description](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/intro#ac79c1c2).  
  
### Data example
    
    
    {
    
            "message_id": "om_dc13264520392913993dd051dba21dcf",
    
            "root_id": "om_40eb06e7b84dc71c03e009ad3c754195",
    
            "parent_id": "om_d4be107c616aed9c1da8ed8068570a9f",
    
            "msg_type": "card",
    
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
    
                "content": "{\"text\":\"@_user_1 test content\"}"
    
            },
    
            "mentions": [
    
                {
    
                    "key": "@_user_1",
    
                    "id": "ou_155184d1e73cbfb8973e5a9e698e74f2",
    
                    "id_type": "open_id",
    
                    "name": "Tom",
    
                    "tenant_key": "736588c9260f175e"
    
                }
    
            ],
    
            "thread_id": "omt_16f3c7e1268f1749",
    
            "upper_message_id": "om_40eb06e7b84dc71c03e009ad3c754195"
    
    }

## Message-related ID description

### 1\. message_id description

`message_id` is the unique identifier of a message. When you send a message, the system automatically generates a unique ID for the message.The `message_id` value is a string starting with om_, for example: om_934be5776f5a87239a298af9e74c0f72.

  
 **How to obtain message_id?**

  * Method 1: Call the [send messages](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/create) API and obtain the `message_id` field from the response.

  * Method 2: Monitor the [receive messages](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/events/receive) event and obtain the `message_id` field of the message entity from the event body.

  * Method 3: Call the [Read chat history](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/list) API and obtain the `message_id` field from the response.




### 2\. Description of root_id and parent_id

  * `root_id`: If a message replies to another message, then `root_id` is the `message_id` of the root message in the reply tree.
  * `parent_id`: If a message replies to another message, then `parent_id` is the `message_id` of the latter message.



  
 **The figure below shows an example message reply:**

  * msg2 replies to msg1, then both `root_id` and `parent_id` of msg2 are `message_id` of msg1.
  * msg3 replies to msg2, then `root_id` of msg3 is `message_id` of msg1, and `parent_id` is `message_id` of msg2.



![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

### 3\. Description of upper_message_id

`upper_message_id` is `message_id` of the combined and forwarded message where sub-messages of the combined and forwarded message are located.

  
 **The figure below shows an example message reply:**

msg1, msg2, and msg3 are three sub-messages in the combined and forwarded message, and their `upper_message` is `message_id` of the combined and forwarded message where they are located.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

[Previous:FAQs](/document/server-docs/im-v1/faq)[Next:Thread Introduction](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/thread-introduction)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Resource definition

Field description

Data example

Message-related ID description

1\. message_id description

2\. Description of root_id and parent_id

3\. Description of upper_message_id

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=151f92c1-cfe5-488f-9373-a3fa9f4bbb0c&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=6a281728-29e1-4345-8d4b-af7d1384c631&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fim-v1%2Fmessage%2Fintro&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=151f92c1-cfe5-488f-9373-a3fa9f4bbb0c&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=6a281728-29e1-4345-8d4b-af7d1384c631&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fim-v1%2Fmessage%2Fintro&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
