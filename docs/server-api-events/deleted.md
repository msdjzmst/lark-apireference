---
title: Termination
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/events/deleted
section: server-api-events
last_updated: Last updated on 2023-08-24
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

[Employment](/document/server-docs/contact-v3/user/events/created)

[Termination](/document/server-docs/contact-v3/user/events/deleted)

[Employee change](/document/server-docs/contact-v3/user/events/updated)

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

[Server API](/document/server-docs/getting-started/getting-started)[Contacts](/document/server-docs/contact-v3/resources)[User](/document/server-docs/contact-v3/user/field-overview)[Events](/document/server-docs/contact-v3/user/events/created)

Termination

# Termination

Last updated on 2023-08-24

The contents of this article

Event

Event body

Event body example

Sample code for event subscriptions

# Termination

This event is triggered when an employee is terminated. The "Access Contacts as an app" is a scope of older version and is not recommended to be requested.

An app will receive the event only when it has the data scope for the fields being changed. For the relationship between data scopes and fields, refer to [App scopes](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN), or view the field descriptions in the parameter table for the event body.

## Event

Facts|   
---|---  
Event type| 

contact.user.deleted_v3  
  
Supported app types| 

Custom apps

Store apps  
  
Required scopes 

Enable any scope from the list

| 

Get basic information in contacts

Read Contacts as an app

Access Contacts as an app

Scope of older version  
  
Required field scopes | 

The response body of the API contains the following sensitive fields, and they will be returned only after corresponding scopes are added. If you do not need the fields, it is not recommended that you request the scopes.

Read Contacts as an app

Obtain user's basic information

Obtain user's organization information

View member's dotted-line leader ID

Obtain user's employment information

View member's Employee Number

Obtain user's gender

View user's job level

Only custom apps

Obtain user ID

Only custom apps

Obtain user's mobile number

Only custom apps

Obtain user's email information

Only custom apps

View user's job family

Only custom apps

Access Contacts as an app

Scope of older version

Read contacts

Scope of older version  
  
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

"event_type": "contact.user.deleted_v3",

"create_time": "1608725989000",

"token": "rvaYgkND1GOiu5MM0E1rncYC6PLtF7JV",

"app_id": "cli_9f5343c580712544",

"tenant_key": "2ca1d211f64f6438"

},

"event": {

"object": {

"open_id": "ou_7dab8a3d3cdcc9da365777c7ad535d62",

"union_id": "on_2b832a8c219b087c57208039282c0aa3",

"user_id": "e33ggbyz",

"name": "John",

"en_name": "San Zhang",

"nickname": "Sunny Zhang",

"email": "zhangsan@gmail.com",

"enterprise_email": "demo@mail.com",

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

"github.com/larksuite/oapi-sdk-go/v3/service/contact/v3"

larkws "github.com/larksuite/oapi-sdk-go/v3/ws"

)

// SDK 使用说明 SDK user guide：https://open.feishu.cn/document/

uAjLw4CM/ukTMukTMukTM/server-side-sdk/golang-sdk-guide/

preparations

func main() {

More

1

p

[Previous:Employment](/document/server-docs/contact-v3/user/events/created)[Next:Employee change](/document/server-docs/contact-v3/user/events/updated)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=2112006d-ad1f-458d-9976-db341ca4945d&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=3c2686e2-e85f-4db0-81ce-eb4580e4551e&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fcontact-v3%2Fuser%2Fevents%2Fdeleted&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=2112006d-ad1f-458d-9976-db341ca4945d&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=3c2686e2-e85f-4db0-81ce-eb4580e4551e&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fcontact-v3%2Fuser%2Fevents%2Fdeleted&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
