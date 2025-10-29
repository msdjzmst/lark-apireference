---
title: Create a shared calendar
url: https://open.larksuite.com/document/server-docs/calendar-v4/calendar/create
section: server-api-calendar
last_updated: Last updated on 2025-01-14
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&project=calendar&version=v4&resource=calendar&apiName=create)[Developer tutorials](/document/home/course)

Search content

API Call Guide

Events and callbacks

Authenticate and Authorize

Contacts

Organization

Messaging

Group Chat

Lark Card

Feed

Docs

Calendar

[Calendar overview](/document/server-docs/calendar-v4/calendar-overview)

[Calendar FAQ](/document/server-docs/calendar-v4/calendar-faq)

Calendar management

[Calendar resources introduction](/document/server-docs/calendar-v4/calendar/introduction)

[Create a shared calendar](/document/server-docs/calendar-v4/calendar/create)

[Delete shared calendar](/document/server-docs/calendar-v4/calendar/delete)

[Query primary calendar information](/document/server-docs/calendar-v4/calendar/primary)

[Query calendar information](/document/server-docs/calendar-v4/calendar/get)

[Query availability of the primary calendar](/document/server-docs/calendar-v4/freebusy/list)

[Query the calendar list](/document/server-docs/calendar-v4/calendar/list)

[Update calendar information](/document/server-docs/calendar-v4/calendar/patch)

[Search Calendar](/document/server-docs/calendar-v4/calendar/search)

[Subscribe Calendar](/document/server-docs/calendar-v4/calendar/subscribe)

[Unsubscribe Calendar](/document/server-docs/calendar-v4/calendar/unsubscribe)

[Subscribe Calendar Changes ](/document/server-docs/calendar-v4/calendar/subscription)

[Unsubscribe Calendar Changes](/document/server-docs/calendar-v4/calendar/unsubscription)

Events

Calendar access control

Event management

Meeting Chat

Meeting Minute

Timeoff

Meeting room event

Event attendee (Including meeting room)

Sync to local calendar

Synchronize Exchange calendar information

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

[Server API](/document/server-docs/getting-started/getting-started)[Calendar](/document/server-docs/calendar-v4/calendar-overview)[Calendar management](/document/server-docs/calendar-v4/calendar/introduction)

Create a shared calendar

# Create a shared calendar

Last updated on 2025-01-14

The contents of this article

Request

Request header

Request body

Request example

Response

Response body

Response body example

Error code

# Create a shared calendar

Call this interface to create a shared calendar for the current identity (app or user).

Try It

  * The current identity is determined by the Token type of the Header Authorization. Tenant_access_token refers to app identity, and user_access_token refers to user identity.
  * If this interface is called using the app identity, ensure that the app has activated the [bot capabilities](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability).
  * When using this interface to create a shared calendar, the current identity will automatically subscribe to the calendar. The maximum number of calendars that a single identity can subscribe to is 1000.



## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/calendar/v4/calendars  
  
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

Update calendar and event information

Create calendar  
  
### Request header

Parameter| Type| Required| Description  
---|---|---|---  
  
Authorization

| 

string

| 

Yes

| 

When calling an API, the app needs to authenticate its identity through an access token. The data obtained with different types of access tokens may vary. Refer to [Choose and obtain access tokens](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM).

 **Value format** : "Bearer `access_token`"

 **Supported options are** :

tenant_access_token

Call the API on behalf of the app. The range of readable and writable data is determined by the app's own [data access range](/document/home/introduction-to-scope-and-authorization/configure-app-data-permissions). Refer to [Get custom app's tenant_access_token](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/auth-v3/auth/tenant_access_token_internal) or [Get store app's tenant_access_token](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/auth-v3/auth/tenant_access_token). Example value: "Bearer t-g1044qeGEDXTB6NDJOGV4JQCYDGHRBARFTGT1234"

user_access_token

Call the API on behalf of the logged-in user. The range of readable and writable data is determined by the user's data access range. Refer to [Get user_access_token](/document/uAjLw4CM/ukTMukTMukTM/authentication-management/access-token/get-user-access-token). Example value: "Bearer u-cjz1eKCEx289x1TXEiQJqAh5171B4gDHPq00l0GE1234"  
  
Content-Type

| 

string

| 

Yes

| 

 **Fixed value** : "application/json; charset=utf-8"  
  
### Request body

Parameter

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
summary

| 

string

| 

No

| 

Calendar title.

 **Default value** : Empty

 **Example value** : "Test calendar"

 **Data validation rules** :

  * Maximum length: `255` characters

  
  
description

| 

string

| 

No

| 

Calendar description.

 **Default value** : Empty

 **Example value** : "Create a calendar by calling an open API"

 **Data validation rules** :

  * Maximum length: `255` characters

  
  
permissions

| 

string

| 

No

| 

Calendar visibility range.

 **Default value** : show_only_free_busy

 **Example value** : "private"

 **Optional values are** :

  * `private`：Private.
  * `show_only_free_busy`：Only availability information is displayed.
  * `public`：Public. Event details are visible to other people.

  
  
color

| 

int

| 

No

| 

Calendar color, the value is represented by the int32 of the RGB color value, where, 24 ~ 31 bits are transparency, 16 ~ 23 bits are red, 8 ~ 15 bits are green, 0 ~ 7 bits are blue. For example, -11034625 represents the RGB value (87, 159, 255).

 **Note** :

  * The value range is -2^31 ~ 2^31-1

  * The color of the calendar will be mapped to the closest color on the Lark client palette for display.

  * This color only applies to the current identity.




 **Default value** : -14513409

 **Example value** : -1  
  
summary_alias

| 

string

| 

No

| 

Calendar alias, setting this field (including subsequent modification of this field) only takes effect for the current identity.

 **Default value** : Empty

 **Example value** : "Calendar alias"

 **Data validation rules** :

  * Maximum length: `255` characters

  
  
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

oapi-sdk-go/v3/service/

calendar/v4"

)

// SDK 使用文档：https://open.

feishu.cn/document/uAjLw4CM/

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

{

"code": 0,

"msg": "success",

"data": {

"calendar": {

"calendar_id": "larksuite.com_xxxxxxxxxx@group.calendar.larksuite.com",

"summary": "Test calendar",

"description": "Create a calendar by calling an open API",

"permissions": "private",

"color": -1,

"type": "shared",

"summary_alias": "Calendar alias",

"is_deleted": false,

"is_third_party": false,

"role": "owner"

}

}

}

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
400

| 

190002

| 

invalid parameters in request

| 

Invalid request parameters. Troubleshooting suggestions are as follows:

  * Confirm that the field name and parameter type of the request parameter are correct.
  * Confirm that the permissions for the corresponding resource have been applied for.
  * Confirm that the corresponding resource has not been deleted.

  
  
500

| 

190003

| 

internal service error

| 

Internal service error. Please consult [Technical Support](https://applink.larksuite.com/TLJpeNdW).  
  
429

| 

190004

| 

method rate limited

| 

Reduce the QPS and try again later.  
  
429

| 

190005

| 

app rate limited

| 

Reduce the QPS and try again later.  
  
403

| 

190006

| 

wrong unit for app tenant

| 

Request error, check whether the App ID and App Secret are correct. If the problem still cannot be solved, please consult [Technical Support](https://applink.larksuite.com/TLJpeNdW).  
  
404

| 

190007

| 

app bot_id not found

| 

The bot_id of the application is not found. Please check whether the robot capability is enabled in the application. If the problem is still not solved, please contact [Technical Support](https://applink.larksuite.com/TLJpeNdW).  
  
429

| 

190010

| 

current operation rate limited

| 

The action is throttled. This is usually caused by the failure to preempt public resources. Reduce the QPS and try again.  
  
404

| 

195100

| 

user is dismiss or not exist in the tenant

| 

The current identity or the specified user has been terminated or is not in the tenant.  
  
For more error code information, see [General error codes](/document/ukTMukTMukTM/ugjM14COyUjL4ITN).

[Previous:Calendar resources introduction](/document/server-docs/calendar-v4/calendar/introduction)[Next:Delete shared calendar](/document/server-docs/calendar-v4/calendar/delete)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=create&project=calendar&resource=calendar&version=v4)

Need help with a problem?

The contents of this article

Request

Request header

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=f3e85c42-a209-40da-ab2d-d64b5e9c56ab&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=7615b307-79c6-4577-99f8-34f3010cc519&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcalendar-v4%2Fcalendar%2Fcreate&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=f3e85c42-a209-40da-ab2d-d64b5e9c56ab&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=7615b307-79c6-4577-99f8-34f3010cc519&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcalendar-v4%2Fcalendar%2Fcreate&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
