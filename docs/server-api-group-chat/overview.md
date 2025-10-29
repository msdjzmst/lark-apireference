---
title: Overview
url: https://open.larksuite.com/document/server-docs/group/overview
section: server-api-group-chat
last_updated: Last updated on 2024-06-05
---



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Group Chat](/document/server-docs/group/overview)

Overview

# Overview

Last updated on 2024-06-05

The contents of this article

Resource: Group

Methods

Event list

Resource: Group - group member

Methods

Event list

Resource: Group - group announcement

Methods

# Overview

## Resource: Group

View [Resource Fields and Examples](/document/uAjLw4CM/ukTMukTMukTM/im-v1/chat/chat-info/intro).

### Methods

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Required scopes (Satisfy any)| | 

 **[Access token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM) (Select any)**

| Store| Custom  
---|---|---|---|---|---|---  
  
[Create a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/create)

`POST` /open-apis/im/v1/chats

> Create a group and set the profile photo, name, and description for the group.

| 

[Create group](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

| 

 **✓**

| 

 **✓**  
  
[ Obtain group information](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/get)

`GET` /open-apis/im/v1/chats/:chat_id

> Obtain basic information such as group name, description, profile photo, and owner ID.

| 

[View group information](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Update group information](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/update)

`PUT` /open-apis/im/v1/chats/:chat_id

> Update the group profile photo, name, description, and configuration, or assign new group owner.

| 

[Update group information](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

| 

 **✓**

| 

 **✓**  
  
[ Delete a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/delete)

`DELETE` /open-apis/im/v1/chats/:chat_id

> The bot recalls messages it sent or the group owner recalls messages within a group.

| 

[Disband group](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Obtain the list of groups with the user or bot](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/list)

`GET` /open-apis/im/v1/chats

> Updates the content of message cards sent by an app.

| 

[View group information](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Search for groups visible to a user or bot](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/search)

`GET` /open-apis/im/v1/chats/search

> Delays the update of message cards after interaction with users.

| 

[View group information](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

user _access_token

| 

 **✓**

| 

 **✓**  
  
### Event list

| 

 **[Event](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM)**

|  Trigger time| Required scopes (Satisfy any)| Event type| Store| Custom  
---|---|---|---|---|---|---  
  
[Group deletion](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/events/disbanded)

| 

This event is triggered when a group is deleted.

| 

[View group information](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

im.chat.disbanded_v1

| 

 **✓**

| 

 **✓**  
  
[ Modify group configurations](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/events/updated)

| 

This event is triggered when the group configurations are modified, including assignment of new group owner and modification of basic group information and permission scopes.

| 

[View group information](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

im.chat.updated_v1

| 

 **✓**

| 

 **✓**  
  
## Resource: Group - group member

View [Resource Fields and Examples](/document/uAjLw4CM/ukTMukTMukTM/im-v1/chat/chat-member/intro).

### Methods

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Required scopes (Satisfy any)| | 

 **[Access token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM) (Select any)**

| Store| Custom  
---|---|---|---|---|---|---  
  
[Add a user or bot to a group chat](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-members/create)

`POST` open-apis/im/v1/chats/:chat_id/members

> Adds a user or bot to a group chat.

| 

[Add and remove group member](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Remove a user or bot from a group chat](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-members/delete)

`DELETE` /open-apis/im/v1/chats/:chat_id/members

> Removes a user or bot from a group chat.

| 

[Add and remove group member](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ A user or bot joins a group chat](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-members/me_join)

`PATCH` /open-apis/im/v1/chats/:chat_id/members/me_join

> Replies to a specific message, with text, rich text, cards, group cards, name cards, images, videos, audios, files, and emojis supported.

| 

[Add and remove group member](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Obtain group member list](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-members/get)

`GET` /open-apis/im/v1/chats/:chat_id/members

> The bot recalls messages it sent or the group owner recalls messages within a group.

| 

[View group members](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Determine whether a user or bot is in a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-members/is_in_chat)

`GET` /open-apis/im/v1/chats/:chat_id/members/is_in_chat

> Queries the read status of a message.

| 

[View group members](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

usert_access_token

| 

 **✓**

| 

 **✓**  
  
### Event list

| 

 **[Event](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM)**

|  Trigger time| Required scopes (Satisfy any)| Event type| Store| Custom  
---|---|---|---|---|---|---  
  
[Bots added to a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-member-bot/events/added)

| 

This event is triggered when a bot is added to a group chat.

| 

[Subscribe to events of bot joining and leaving group](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

im.chat.member.bot.added_v1

| 

 **✓**

| 

 **✓**  
  
[ Remove bot from a group chat](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-member-bot/events/deleted)

| 

This event is triggered when a bot is removed from a group chat.

| 

[Subscribe to events of bot joining and leaving group](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

im.chat.member.bot.deleted_v1

| 

 **✓**

| 

 **✓**  
  
[ Users join a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-member-user/events/added)

| 

This event is triggered when a new user joins a group chat.

| 

[View group members](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

im.chat.member.user.added_v1

| 

 **✓**

| 

 **✓**  
  
[ Users leave a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-member-user/events/added)

| 

The event is pushed when users leaves a group voluntarily or are removed from a group chat.

| 

[View group members](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

im.chat.member.user.deleted_v1

| 

 **✓**

| 

 **✓**  
  
[ Revoke invite](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/events/deleted)

| 

This event is triggered when the invitation of a user to a group is revoked.

| 

[View group members](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

im.chat.member.user.withdrawn_v1

| 

 **✓**

| 

 **✓**  
  
## Resource: Group - group announcement

View [Resource fields and examples](/document/uAjLw4CM/ukTMukTMukTM/im-v1/chat/chat-announcement/intro).

### Methods

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Required scopes (Satisfy any)| | 

 **[Access token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM) (Select any)**

| Store| Custom  
---|---|---|---|---|---|---  
  
[Obtain group announcement information](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-announcement/get)

`GET` /open-apis/im/v1/chats/:chat_id/announcement

> Obtain group announcement information in a chat, with the same format as Docs.

| 

[View group announcement](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Update group announcement information](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-announcement/patch)

`PATCH` /open-apis/im/v1/chats/:chat_id/announcement

> Update group announcement information in a chat, with the same format as Docs.

| 

[Update group announcement](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN)

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Previous:Delete message cards that are only visible to certain people](/document/server-docs/im-v1/message-card/delete-message-cards-that-are-only-visible-to-certain-people)[Next:Resource introduction](/document/server-docs/group/chat/intro)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Resource: Group

Methods

Event list

Resource: Group - group member

Methods

Event list

Resource: Group - group announcement

Methods

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=e99c634a-5d3e-4a02-b3e1-ba44b86848fd&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=96cdb574-9d4d-4174-89e5-685480f3c050&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgroup%2Foverview&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=e99c634a-5d3e-4a02-b3e1-ba44b86848fd&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=96cdb574-9d4d-4174-89e5-685480f3c050&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgroup%2Foverview&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
