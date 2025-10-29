---
title: Users join a group
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-member-user/events/added
section: server-api-events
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

Group Chat

[Overview](/document/server-docs/group/overview)

Group management

Group member

[Resource introduction](/document/server-docs/group/chat-member/intro)

[Specify group administrators](/document/server-docs/group/chat-member/add_managers)

[Delete group administrators](/document/server-docs/group/chat-member/delete_managers)

[Add users or bots to a group](/document/server-docs/group/chat-member/create)

[Users or bots join a group voluntarily](/document/server-docs/group/chat-member/me_join)

[Remove users or bots from a group](/document/server-docs/group/chat-member/delete)

[Obtain group member list](/document/server-docs/group/chat-member/get)

[Determine whether a user or bot is in a group](/document/server-docs/group/chat-member/is_in_chat)

Events

[Users join a group](/document/server-docs/group/chat-member/event/added-2)

[Users leave a group](/document/server-docs/group/chat-member/event/deleted)

[Invitation revoked](/document/server-docs/group/chat-member/event/withdrawn)

[Bots added to a group](/document/server-docs/group/chat-member/event/added)

[Bots removed from a group](/document/server-docs/group/chat-member/event/deleted-2)

[User and bot chat first created](/document/server-docs/group/chat-member/event/bot-events)

Upgraded Group announcement

Group announcement

Chat tab

Chat menu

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

[Server API](/document/server-docs/getting-started/getting-started)[Group Chat](/document/server-docs/group/overview)[Group member](/document/server-docs/group/chat-member/intro)[Events](/document/server-docs/group/chat-member/event/added-2)

Users join a group

# Users join a group

Last updated on 2024-06-05

The contents of this article

Event

Event body

Event body example

Sample code for event subscriptions

# Users join a group

This event is triggered when a new user joins a group (including topic group).

Notes:

  * The [bot ability](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability) needs to be enabled.
  * The Users join a group/Add users to a group event under the Messenger category needs to be subscribed to.
  * The event is pushed to bots who have subscribed to this event in the group.



## Event

Facts|   
---|---  
Event type| 

im.chat.member.user.added_v1  
  
Supported app types| 

Custom apps

Store apps  
  
Required scopes 

Enable any scope from the list

| 

Obtain and update group information

View group members

Obtain group information  
  
Required field scopes | 

The response body of the API contains the following sensitive fields, and they will be returned only after corresponding scopes are added. If you do not need the fields, it is not recommended that you request the scopes.

Obtain user ID

Only custom apps  
  
Push Mode| 

[Webhook](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM)  
  
### Event body

Parameter

Show sublists

| 

Type

| 

Description  
  
---|---|---  
  
schema

| 

string

| 

Event schema  
  
header

| 

event_header

| 

Event header  
  
event

| 

-

| 

-  
  
### Event body example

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

"schema": "2.0",

"header": {

"event_id": "5e3702a84e847582be8db7fb73283c02",

"event_type": "im.chat.member.user.added_v1",

"create_time": "1608725989000",

"token": "rvaYgkND1GOiu5MM0E1rncYC6PLtF7JV",

"app_id": "cli_9f5343c580712544",

"tenant_key": "2ca1d211f64f6438"

},

"event": {

"chat_id": "oc_413871888e0d5492e25b173f0812efb7",

"operator_id": {

"union_id": "on_8ed6aa67826108097d9ee143816345",

"user_id": "e33ggbyz",

"open_id": "ou_84aad35d084aa403a838cf73ee18467"

},

"external": false,

"operator_tenant_key": "3774yuu3743",

"users": [

### Sample code for event subscriptions

For event subscription process, refer to:[Event Subscription overview](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM)，Guide for beginners:[Tutorial](/document/uAjLw4CM/uMzNwEjLzcDMx4yM3ATM/develop-an-echo-bot/introduction)

Event subscription mode

Receive events through persistent connectionSend events to developer's server

Go SDK

Python SDK

Java SDK

Node SDK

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

12

13

14

15

package main

import (

"context"

"fmt"

larkcore "github.com/larksuite/oapi-sdk-go/v3/core"

larkevent "github.com/larksuite/oapi-sdk-go/v3/event"

"github.com/larksuite/oapi-sdk-go/v3/event/dispatcher"

"github.com/larksuite/oapi-sdk-go/v3/service/im/v1"

larkws "github.com/larksuite/oapi-sdk-go/v3/ws"

)

// SDK 使用说明 SDK user guide：https://open.feishu.cn/document/

uAjLw4CM/ukTMukTMukTM/server-side-sdk/golang-sdk-guide/

preparations

func main() {

More

1

p

[Previous:Determine whether a user or bot is in a group](/document/server-docs/group/chat-member/is_in_chat)[Next:Users leave a group](/document/server-docs/group/chat-member/event/deleted)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Event

Event body

Event body example

Sample code for event subscriptions

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=6526b9f2-a676-4d1d-9aea-c35243c165f7&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=2c03cc0c-1373-4e90-a42d-046b3c0986ff&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fim-v1%2Fchat-member-user%2Fevents%2Fadded&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=6526b9f2-a676-4d1d-9aea-c35243c165f7&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=2c03cc0c-1373-4e90-a42d-046b3c0986ff&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fim-v1%2Fchat-member-user%2Fevents%2Fadded&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
