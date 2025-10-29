---
title: Query primary calendar information
url: https://open.larksuite.com/document/server-docs/calendar-v4/calendar/primary
section: server-api-calendar
last_updated: Last updated on 2025-01-14
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&project=calendar&version=v4&resource=calendar&apiName=primary)[Developer tutorials](/document/home/course)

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

Query primary calendar information

# Query primary calendar information

Last updated on 2025-01-14

The contents of this article

Request

Request header

Query parameters

Request example

Response

Response body

Response body example

Error code

# Query primary calendar information

Call this interface to get the main calendar information of the current identity (application or user).

Try It

  * The current identity is determined by the Token type of Header Authorization. Tenant_access_token refers to the application identity, user_access_token refers to the user identity.
  * Before calling this interface with the application identity, it's necessary to ensure that this application has enabled [bot capabilities](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability).
  * When calling this interface using the application identity, the query parameter user_id_type cannot be set to user_id. You can choose open_id or union_id. In the returned result, the user_id parameter value will contain the open_id or union_id corresponding to the application robot.



## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/calendar/v4/calendars/primary  
  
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

View calendar

Obtain calendar, event, and availability information  
  
Required field scopes| 

The response body of the API contains the following sensitive fields, and they will be returned only after corresponding scopes are added. If you do not need the fields, it is not recommended that you request the scopes.

Obtain user ID  
  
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
  
user_id_type

| 

string

| 

No

| 

User ID categories

 **Example value** : "open_id"

 **Optional values are** :

  * `open_id`：Identifies a user to an app. The same user has different Open IDs in different apps. [How to get Open ID](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-openid)
  * `union_id`：Identifies a user to a tenant that acts as a developer. A user has the same Union ID in apps developed by the same developer, and has different Union IDs in apps developed by different developers. A developer can use Union ID to link the same user's identities in multiple apps.[How to get Union ID](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-union-id)
  * `user_id`：Identifies a user to a tenant. The same user has different User IDs in different tenants. In one single tenant, a user has the same User ID in all apps （including store apps）. User ID is usually used to communicate user data between different apps. [How to get User ID](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-user-id)



 **Default value** : `open_id`

 **When the value is`user_id`, the following field scopes are required**:

Obtain user ID  
  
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

"calendars": [

{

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

},

"user_id": "ou_xxxxxx"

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

191000

| 

calendar not found

| 

No calendar found. Check whether the calendar ID is correct.  
  
400

| 

191001

| 

invalid calendar_id

| 

Invalid calendar ID. Check whether the calendar ID is correct.  
  
403

| 

191002

| 

no calendar access_role

| 

No access to the calendar. Check whether the calendar ID is correct.  
  
403

| 

191003

| 

calendar is deleted

| 

The calendar has been deleted. Check whether the calendar ID is correct.  
  
403

| 

191004

| 

invalid calendar type

| 

Incorrect calendar type. Check the calendar type.  
  
404

| 

195100

| 

user is dismiss or not exist in the tenant

| 

The current identity or the specified user has been terminated or is not in the tenant.  
  
For more error code information, see [General error codes](/document/ukTMukTMukTM/ugjM14COyUjL4ITN).

[Previous:Delete shared calendar](/document/server-docs/calendar-v4/calendar/delete)[Next:Query calendar information](/document/server-docs/calendar-v4/calendar/get)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=primary&project=calendar&resource=calendar&version=v4)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=8aa3edab-dfe6-459a-a5cf-49bc109a22d0&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=fce36fb1-dfef-410c-9be7-d5b5c90c588f&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcalendar-v4%2Fcalendar%2Fprimary&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=8aa3edab-dfe6-459a-a5cf-49bc109a22d0&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=fce36fb1-dfef-410c-9be7-d5b5c90c588f&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcalendar-v4%2Fcalendar%2Fprimary&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
