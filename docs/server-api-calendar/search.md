---
title: Search Calendar
url: https://open.larksuite.com/document/server-docs/calendar-v4/calendar/search
section: server-api-calendar
last_updated: Last updated on 2025-01-14
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&project=calendar&version=v4&resource=calendar&apiName=search)[Developer tutorials](/document/home/course)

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

Search Calendar

# Search Calendar

Last updated on 2025-01-14

The contents of this article

Request

Request header

Query parameters

Request body

Request example

Response

Response body

Response body example

Error code

# Search for calendars

Invoke this interface to search the calendar by keyword. The search results will be public calendars or the user's main calendar where the title or description contains the keyword.

Try It

  * If you call this interface using the application identity, you need to ensure that the application has [Bot capabilities](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability).
  * Application identities do not support searching the user's primary calendar.



## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/calendar/v4/calendars/search  
  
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

View calendar

Obtain calendar, event, and availability information  
  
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
  
### Query parameters

Parameter

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
page_token

| 

string

| 

No

| 

Page identifier. It is not filled in the first request, indicating traversal from the beginning; when there will be more groups, the new page_token will be returned at the same time, and the next traversal can use the page_token to get more groups

 **Example value** : "10"  
  
page_size

| 

int

| 

No

| 

The maximum number of calendars returned in a single request.

 **Example value** : 10

 **Default value** : `20`

 **Data validation rules** :

  * Maximum value: `50`

  
  
### Request body

Parameter

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
query

| 

string

| 

Yes

| 

Search keyword. The interface will search public calendars or the user's main calendar where the title or description contains this keyword.

 **Example value** : "query words"

 **Data validation rules** :

  * Length range: `1` characters ～ `200` characters

  
  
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

19

20

{

"code": 0,

"msg": "success",

"data": {

"items": [

{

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

],

"page_token": "10"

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

Internal service error, please contact [Technical Support](https://applink.larksuite.com/TLJpeNdW).  
  
429

| 

190004

| 

method rate limited

| 

Method frequency limit. It is recommended to try again later and reduce the request QPS appropriately.  
  
429

| 

190005

| 

app rate limited

| 

Frequency limiting is applied. We recommend that you try again later and reduce the request QPS appropriately.  
  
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

The bot_id of the application is not found. You need to make sure that the application has enabled [bot capability](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability). If the problem is still not solved, please contact [technical support](https://applink.larksuite.com/TLJpeNdW).  
  
400

| 

190008

| 

page_token or sync_token expired

| 

The page_token or sync_token has expired. You need to empty the token parameter value and try again.  
  
429

| 

190010

| 

current operation rate limited

| 

The current operation is limited, usually because concurrent preemption of public resources fails. You can appropriately reduce the frequency of the current operation and try again.  
  
404

| 

191000

| 

calendar not found

| 

Calendar not found. You need to check and change to the correct calendar ID.  
  
400

| 

191001

| 

invalid calendar_id

| 

The calendar_id is invalid. You need to check and change it to the correct calendar ID.  
  
403

| 

191002

| 

no calendar access_role

| 

The current identity does not have permission to access the calendar. If you want to query a calendar, you need to ensure that the current identity has permission to access the calendar.  
  
403

| 

191003

| 

calendar is deleted

| 

The calendar has been deleted. You need to check and change to the correct calendar ID.  
  
403

| 

191004

| 

invalid calendar type

| 

The calendar type is incorrect. You can call the [query calendar information](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar/get) interface to obtain the calendar type information, and then ensure that the calendar type is applicable to the current interface.  
  
404

| 

195100

| 

user is dismiss or not exist in the tenant

| 

The current identity or specified user has resigned or is no longer in the tenant. Please check and change to the correct identity to call the interface.  
  
For more error code information, see [General error codes](/document/ukTMukTMukTM/ugjM14COyUjL4ITN).

[Previous:Update calendar information](/document/server-docs/calendar-v4/calendar/patch)[Next:Subscribe Calendar](/document/server-docs/calendar-v4/calendar/subscribe)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=search&project=calendar&resource=calendar&version=v4)

Need help with a problem?

The contents of this article

Request

Request header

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=ac12dc75-c487-4bc3-9a68-a4b9ed9dea8a&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=25fc429d-a2b4-4305-9c9f-02ee35f9526b&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcalendar-v4%2Fcalendar%2Fsearch&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=ac12dc75-c487-4bc3-9a68-a4b9ed9dea8a&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=25fc429d-a2b4-4305-9c9f-02ee35f9526b&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcalendar-v4%2Fcalendar%2Fsearch&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
