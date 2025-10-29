---
title: Overview
url: https://open.larksuite.com/document/server-docs/im-v1/introduction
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

[Server API](/document/server-docs/getting-started/getting-started)[Messaging](/document/server-docs/im-v1/introduction)

Overview

# Overview

Last updated on 2024-06-05

The contents of this article

Services

How to integrate

Development tutorial

Resources

Resource: Message

Resource: Message - Images

Resource: Message - Files

Resource: Message - Message cards

Resource: Message - Message reactions

# Overview

## Services

Lark provides a series of APIs for instant messaging (IM) scenarios. By creating a [Lark bot](/document/ukTMukTMukTM/uATM04CMxQjLwEDN) and calling Messenger APIs, you can do the following:

  * Send different types of messages via Lark, such as text, rich text, images, files, interactive [message cards](/document/ukTMukTMukTM/uczM3QjL3MzN04yNzcDN), videos, audios, and emojis.
  * Manage Lark groups, such as creating a group and adding a user or a bot to a group.



For more application scenarios, refer to the customer case:

  * Huazhu: [From Notification to Efficient Collaboration, Lark Uniform Alarm Solution Guarantees Services](https://open.larksuite.com/solutions/detail/alert)
  * NIO: [Lark Facilitates Project Management, Making Collaboration Much Easier](https://open.larksuite.com/solutions/detail/project)



### How to integrate

| Step| Description  
---|---|---  
  
1

| 

Create an app

| 

  * For creating a custom app, see [Custom app development process](/document/home/introduction-to-custom-app-development/self-built-application-development-process).
  * For creating a store app, see [Develop and publish store apps](/document/uMzNwEjLzcDMx4yM3ATM/uYzNwEjL2cDMx4iN3ATM).

  
  
2

| 

Call APIs to operate messages or groups

| 

Before calling APIs, you need to obtain the access token and enable corresponding permission scopes. For details, refer to [How to call server-side APIs](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM).

You can debug these APIs in [API Explorer![API en.svg](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/77417553b88af927342054c2a7ca02b9_ZLfujqpD69.svg?height=24&lazyload=true&width=139)](https://open.larksuite.com/api-explorer?from=guide). For usage methods, see [API Explorer Guide](/document/tools-and-resources/api-explorer-guide).  
  
3

| 

Listen on events to obtain changes in messages or groups

| 

You need to apply for relevant permission scope before listening on events. For details, see [Event subscription overview](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM).  
  
### Development tutorial

Quick start|   
---|---  
  
[Bot creates a group and sends alarms automatically](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message-development-tutorial/introduction)

![14机器人自动拉群报警.png](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/32d3403236206fb1d8d837adfdace264_BLCbiE1mjG.png?height=400&lazyload=true&width=752)

| 

[Send mass messages to specified departments](/document/home/mass-messaging-to-designated-departments/introduction)

![13将企业组织架构同步到Larkcn.png](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/8acc06dd2dddd013321aaff68d9be544_99kA3JoDQx.png?height=400&lazyload=true&width=752)  
  
[Bot sends a welcome message to new group members](/document/home/event-based-messaging/introduction)![13将企业组织架构同步到Larkcn.png](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/a930de540b9fc01bab32937c2fe67f95_1EG3i8YIlA.png?height=400&lazyload=true&width=752)

| 

[Chat-based interactive bots](/document/home/interactive-session-based-robot/introduction)![13将企业组织架构同步到Larkcn.png](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/64260520e74e8564e017476ad35256d8_Azq1dfnMya.png?height=400&lazyload=true&width=752)  
  
[Send interactive message cards (approval cards)](/document/home/interactive-message-card-sending/introduction)![13将企业组织架构同步到Larkcn.png](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/f549cc39058fed469396671ba251a1c9_ll5E8mleX0.png?height=400&lazyload=true&width=752)

|   
  
## Resources

Messenger business domains are open around resources. The following figure illustrates the relationship among resources:

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

[User](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/field-overview) resources are within the Contacts service. Refer to [Contacts documentation](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/resources#3b13f0a0) for details.

Messenger related resources are describes as follows:

Resource| Definition  
---|---  
  
[Message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/intro)

| 

Message sent via IM service, with text, rich text, cards, group cards, name cards, images, videos, and files supported.  
  
[Message - Images](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/image/create)

| 

A static resource carrying image information in Lark.  
  
[Message- Files](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/file/create)

| 

A static resource carrying file information in Lark.  
  
[Message - Message cards](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message-card/overview)

| 

A message type that contain rich text, images, and interactive components.  
  
[Message - Message reactions](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message-reaction/overview-of-message-reaction-resources)

| 

Emotions response to messages.  
  
[Group message](/document/uAjLw4CM/ukTMukTMukTM/im-v1/chat/chat-info/intro)

| 

It refers to the chat groups in Lark.  
  
[Group - group member](/document/uAjLw4CM/ukTMukTMukTM/im-v1/chat/chat-announcement/intro)

| 

A collection of members in a group (including users and bots), which describes the relationship between a group and its members.  
  
[Group - group announcement](/document/uAjLw4CM/ukTMukTMukTM/im-v1/chat/chat-announcement/intro)

| 

An announcement file in a group.  
  
Below are details for fields, methods and events of each resource.

> "Store" represents Store Apps; "Custom" represents Custom Apps. For details, please refer to [Application Type Description](/document/home/app-types-introduction/overview).

### Resource: Message

View [Resource Fields and Examples](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/intro).

#### Methods

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Required scopes (Satisfy any)| | 

 **[Access token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM) (Select any)**

| Store| Custom  
---|---|---|---|---|---|---  
  
[Send messages](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/create)

`POST` /open-apis/im/v1/messages

> Sends messages to a specific user or chat, with text, rich text, cards, group cards, name cards, images, videos, audios, files, and emojis supported.

| 

[Send messages as an app](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

| 

 **✓**

| 

 **✓**  
  
[ Send messages in batches](/document/ukTMukTMukTM/ucDO1EjL3gTNx4yN4UTM)

`POST` /open-apis/message/v4/batch_send/

> Sends messages to multiple users or departments.

| 

[Send batch messages to multiple users](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

[Send batch messages to members from one or more departments](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

| 

 **✓**

| 

 **✓**  
  
[ Reply to messages](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/reply)

`POST` /open-apis/im/v1/messages/:message_id/reply

> Replies to a specific message, with text, rich text, cards, group cards, name cards, images, videos, audios, files, and emojis supported.

| 

[Send messages as an app](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

| 

 **✓**

| 

 **✓**  
  
[ Recall messages](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/delete)

`DELETE` /open-apis/im/v1/messages/:message_id

> The bot recalls messages it sent or the group owner recalls messages within a group.

| 

[Recall message](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

[Send messages as an app](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Query the read status of a message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/read_users)

`GET` /open-apis/im/v1/messages/:message_id

> Queries the read status of a message.

| 

[Read messages in private and group chats](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

| 

 **✓**

| 

 **✓**  
  
[ Read chat history](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/list)

`GET` /open-apis/im/v1/messages

> Reads chat history for private and group chats.

| 

[Read messages in private and group chats](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

| 

 **✓**

| 

 **✓**  
  
[ Obtain resource files in messages](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message-resource/get)

`GET` /open-apis/im/v1/messages/:message_id/resources/:file_key

> Obtain resource files in messages, including audios, videos, images, and files. Emoji resources cannot be downloaded, and the resource files for download cannot exceed 100 MB.

| 

[Read messages in private and group chats](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

| 

 **✓**

| 

 **✓**  
  
[ Obtain content of a specific message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/get)

`GET` /open-apis/im/v1/messages/:message_id

> Query message content with message_id.

| 

[Read messages in private and group chats](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

| 

 **✓**

| 

 **✓**  
  
#### Event list

| 

 **[Event](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM)**

|  Trigger time| Required scopes (Satisfy any)| Event type| Store| Custom  
---|---|---|---|---|---|---  
  
[Receive messages](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/events/receive)

| 

This event is triggered when the bot receives a message sent by a user.

| 

[Obtain private messages sent to the bot](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

[Read all messages in associated group chat](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

[Obtain group messages mentioning the bot](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

im.message.receive_v1

| 

 **✓**

| 

 **✓**  
  
[ Message read](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/events/message_read)

| 

This event is triggered when a user reads a private chat message sent by the bot.

| 

[Read messages in private and group chats](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

im.message.message_read_v1

| 

 **✓**

| 

 **✓**  
  
### Resource: Message - Images

View [Resource Fields and Examples](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/image/create).

#### Methods

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Required scopes (Satisfy any)| | 

 **[Access token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM) (Select any)**

| Store| Custom  
---|---|---|---|---|---|---  
  
[Upload images](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/image/create)

`POST` /open-apis/im/v1/images

> Upload images, with JPEG, PNG, and WEBP formats supported.

| 

[Read and upload images or other files ](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

| 

 **✓**

| 

 **✓**  
  
[ Download images](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/image/get)

`GET` /open-apis/im/v1/images/:image_key

> Download image resources. Only images of the message type uploaded by an app itself can be downloaded.

| 

None

| 

tenant_access_token

| 

 **✓**

| 

 **✓**  
  
### Resource: Message - Files

View [Resource Fields and Examples](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/file/create).

#### Methods

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Required scopes (Satisfy any)| | 

 **[Access token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM) (Select any)**

| Store| Custom  
---|---|---|---|---|---|---  
  
[Upload files](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/file/create)

`POST` /open-apis/im/v1/files

> Upload files, with videos, audios, and common file types supported.

| 

[Read and upload images or other files ](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

| 

 **✓**

| 

 **✓**  
  
[ Download files](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/file/get)

`GET` /open-apis/im/v1/files/:file_key

> Download files. Only files uploaded by an app itself can be downloaded.

| 

None

| 

tenant_access_token

| 

 **✓**

| 

 **✓**  
  
### Resource: Message - Message cards

View [Resource Fields and Examples](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message-card/overview).

#### Methods

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Required scopes (Satisfy any)| | 

 **[Access token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM) (Select any)**

| Store| Custom  
---|---|---|---|---|---|---  
  
[Update app messages](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/patch)

`PATCH` /open-apis/im/v1/messages/:message_id

> Update the content of message cards sent by an app.

| 

[Update message](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

[Send messages as an app](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Delay message card update](/document/ukTMukTMukTM/uMDO1YjLzgTN24yM4UjN)

`POST` /open-apis/interactive/v1/card/update

> Delay the update of message cards after interaction with users.

| 

None

| 

tenant_access_token

| 

 **✓**

| 

 **✓**  
  
[ Send temporary card messages](/document/ukTMukTMukTM/uETOyYjLxkjM24SM5IjN)

`POST` /open-apis/ephemeral/v1/send

> A bot send message cards visible to specific users in a group chat.

| 

None

| 

tenant_access_token

| 

 **✓**

| 

 **✓**  
  
[ Delete temporary messages](/document/ukTMukTMukTM/uITOyYjLykjM24iM5IjN)

`POST` /open-apis/ephemeral/v1/delete

> Delete temporary message cards of specific users in a group chat.Temporary card messages can be deleted explicitly via this API, and will leave no trace once deleted.

| 

None

| 

tenant_access_token

| 

 **✓**

| 

 **✓**  
  
### Resource: Message - Message reactions

View [Resource Fields and Examples](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message-reaction/overview-of-message-reaction-resources)

#### Methods

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Required scopes (Satisfy any)| | 

 **[Access token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM) (Select any)**

| Store| Custom  
---|---|---|---|---|---|---  
  
[Add a reaction for a message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message-reaction/create)

`POST` /open-apis/im/v1/messages/:message_id/reactions

> Adds a reaction of the specified type for a specified message.

| 

[Send and delete message reaction](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Obtain a reaction for a message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message-reaction/list)

`GET` /open-apis/im/v1/messages/:message_id/reactions

> Obtains a list of reactions of the specified type for a specified message.

| 

[View message reaction](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

[Read messages in private and group chats](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Delete a reaction for a message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message-reaction/delete)

`DELETE` /open-apis/im/v1/messages/:message_id/reactions/:reaction_id

> Deletes a reaction for a specified message.

| 

[Send and delete message reaction](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
#### Event list

| 

 **[Event](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM)**

|  Trigger time| Required scopes (Satisfy any)| Event type| Store| Custom  
---|---|---|---|---|---|---  
  
[Add a reaction for a message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message-reaction/events/created)

| 

This event is triggered when a reaction for a message is added.

| 

[View message reaction](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

[Read messages in private and group chats](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

im.message.reaction.created_v1

| 

 **✓**

| 

 **✓**  
  
[ Delete a reaction for a message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message-reaction/events/deleted)

| 

This event is triggered when a reaction for a message is deleted.

| 

[View message reaction](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

[Read messages in private and group chats](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

im.message.reaction.deleted_v1

| 

 **✓**

| 

 **✓**  
  
[ Previous:Department Deleted](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/events/deleted)[Next:FAQs](/document/server-docs/im-v1/faq)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Services

How to integrate

Development tutorial

Resources

Resource: Message

Resource: Message - Images

Resource: Message - Files

Resource: Message - Message cards

Resource: Message - Message reactions

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=b4c738b7-daee-49e0-9f5f-79cadda5a00a&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=bc620665-6ea3-4c9a-8b52-d38d3fda84f4&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fim-v1%2Fintroduction&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=b4c738b7-daee-49e0-9f5f-79cadda5a00a&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=bc620665-6ea3-4c9a-8b52-d38d3fda84f4&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fim-v1%2Fintroduction&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
