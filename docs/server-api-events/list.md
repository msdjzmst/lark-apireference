---
title: Get event's outbound IP
url: https://open.larksuite.com/document/server-docs/event-subscription/outbound_ip/list
section: server-api-events
last_updated: Last updated on 2023-11-13
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&project=event&version=v1&resource=outbound_ip&apiName=list)[Developer tutorials](/document/home/course)

Search content

API Call Guide

Events and callbacks

Event subscriptions

[Event Overview](/document/server-docs/event-subscription/overview-of-event-subscription)

[Event List](/document/server-docs/event-subscription/event-list)

Subscription Process

[Get event's outbound IP](/document/server-docs/event-subscription/outbound_ip/list)

[Event Callback Optimization Guide](/document/uAjLw4CM/ukTMukTMukTM/event-subscription-guide/event-callback-optimization-guide)

Callback Subscription

[FAQ](/document/uAjLw4CM/ukTMukTMukTM/event-subscription-guide/event-subscriptions/faq)

Authenticate and Authorize

Contacts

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

[Server API](/document/server-docs/getting-started/getting-started)[Events and callbacks](/document/server-docs/event-subscription/overview-of-event-subscription)[Event subscriptions](/document/server-docs/event-subscription/overview-of-event-subscription)

Get event's outbound IP

# Get event's outbound IP

Last updated on 2023-11-13

The contents of this article

Request

Request header

Query parameters

Response

Response body

Response body example

Error code

# Get event's outbound IP

Lark Open Platform sends events to the callback address configured for the app using specific IP addresses. Apps can use this interface to obtain all related IP addresses.[Try it](/api-explorer?from=op_doc&project=event&version=v1&resource=outbound_ip&apiName=list)

IP addresses may change, so it is recommended to regularly fetch the latest IP addresses and automatically update them in the firewall rules. Additionally, when IP changes occur, the Open Platform will push card messages and publish update logs to notify developers.

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/event/v1/outbound_ip  
  
HTTP Method| 

GET  
  
Supported app types| 

Custom apps

Store apps  
  
Required scopes | 

Get event's outbound IP address  
  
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

 **Value format** : "Bearer `access_token`"

 **Example value** : "Bearer t-7f1bcd13fc57d46bac21793a18e560"

[How to choose and get access token](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-choose-which-type-of-token-to-use)  
  
### Query parameters

Parameter

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
page_size

| 

int

| 

No

| 

Page size

 **Example value** : 10

 **Data validation rules** :

  * Maximum value: `50`

  
  
page_token

| 

string

| 

No

| 

Page identifier. It is not filled in the first request, indicating traversal from the beginning; when there will be more groups, the new page_token will be returned at the same time, and the next traversal can use the page_token to get more groups

 **Example value** : "AQD9/Rn9eij9Pm39ED40/dk53s4Ebp882DYfFaPFbz00L4CMZJrqGdzNyc8BcZtDbwVUvRmQTvyMYicnGWrde9X56TgdBuS+JKiSIkdexPw="  
  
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

{

"code": 0,

"msg": "success",

"data": {

"ip_list": [

"1.1.1.1"

],

"page_token": """",

"has_more": false

}

}

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
400

| 

1810001

| 

param is invalid

| 

check params  
  
[Previous:Step 3: Receive events](/document/server-docs/event-subscription/event-subscription-configure-/encrypt-key-encryption-configuration-case)[Next:Event Callback Optimization Guide](/document/uAjLw4CM/ukTMukTMukTM/event-subscription-guide/event-callback-optimization-guide)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Request

Request header

Query parameters

Response

Response body

Response body example

Error code

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=56a84128-9921-4423-97c2-9d3e3ae7d689&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=05897a41-e74a-49ec-a1f4-c9196be751db&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fevent-subscription%2Foutbound_ip%2Flist&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=56a84128-9921-4423-97c2-9d3e3ae7d689&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=05897a41-e74a-49ec-a1f4-c9196be751db&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fevent-subscription%2Foutbound_ip%2Flist&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
