---
title: Obtain multiple users' information
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/batch
section: server-api-contacts
last_updated: Last updated on 2023-08-24
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&project=contact&version=v3&resource=user&apiName=batch)[Developer tutorials](/document/home/course)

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

[Server API](/document/server-docs/getting-started/getting-started)[Contacts](/document/server-docs/contact-v3/resources)[User](/document/server-docs/contact-v3/user/field-overview)

Obtain multiple users' information

# Obtain multiple users' information

Last updated on 2023-08-24

The contents of this article

Request

Request header

Query parameters

Request example

Response

Response body

Response body example

Error code

# Obtain multiple users' information

This API is used to obtain the information of bulk users in Contacts.

Try It

  * The field assign_info and department_path of the response will not be returned in this API.



## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/contact/v3/users/batch  
  
HTTP Method| 

GET  
  
Rate Limit| 

[1000 per minute、50 per second](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN)  
  
Supported app types| 

Custom apps

Store apps  
  
Billing type| 

Unlimited  
  
Required scopes | 

Get basic information in contacts  
  
Required field scopes| 

The response body of the API contains the following sensitive fields, and they will be returned only after corresponding scopes are added. If you do not need the fields, it is not recommended that you request the scopes.

Get user's seat information

Obtain user's basic information

Obtain user's organization information

Obtain member's department path

View member's dotted-line leader ID

Obtain user's employment information

Obtain user ID

View member's Employee Number

Obtain user's gender

View member's geo location

Only custom apps

Obtain user's mobile number

Only custom apps

Assign seat for user

Only custom apps

Obtain user's email information

Only custom apps

View user's job family

Only custom apps

View user's job level

Only custom apps

Access Contacts as an app

Scope of older version

Read contacts

Scope of older version

Read Contacts as an app

Scope of older version  
  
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
  
user_ids

| 

string[]

| 

Yes

| 

User Identification, the type needs to be consistent with the user_id_type in the query parameters.

For example user_id_type = open_id, user_id must be of type open_id

For a description of the different IDs, see [User-related ID concepts](/document/home/user-identity-introduction/introduction)

To query for multiple User Identifications at once, you can pass the same parameter name multiple times with different parameter values each time. For example: `https://{url}?user_ids={user_id1}&user_ids={user_id2}`

Of which:

  * `user_ids` is a parameter name that can be passed multiple times
  * `user_id1` and `user_id2` are parameter values



 **Example value** : ["7be5fg"]  
  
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
  
department_id_type

| 

string

| 

No

| 

Specify the department ID type associated with the user in the query results

 **Example value** : "open_department_id"

 **Optional values are** :

  * `open_department_id`：used to identify a department in a specific application. The open_department_id of the same department across different applications is the same.
  * `department_id`：a unique ID used to identify a department within a tenant.



 **Default value** : `open_department_id`  
  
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

oapi-sdk-go/v3/service/contact/

v3"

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

{"code":0,

"msg":"success",

"data":{"items":[{"union_id":"on_94a1ee5551019f18cd73d9f111898cf2",

"user_id":"3e3cf96b",

"open_id":"ou_7dab8a3d3cdcc9da365777c7ad535d62",

"name":"John",

"en_name":"San Zhang",

"nickname":"Alex Zhang",

"email":"zhangsan@gmail.com",

"mobile":"13011111111(Other examples, Mobile numbers in mainland China：13011111111 or +8613011111111；

Overseas mobile numbers: +41446681800)",

"mobile_visible":false,

"gender":1,

"avatar_key":"key",

"avatar":{"avatar_72":"https://foo.icon.com/xxxx",

"avatar_240":"https://foo.icon.com/xxxx",

"avatar_640":"https://foo.icon.com/xxxx",

"avatar_origin":"https://foo.icon.com/xxxx"},

"status":{"is_frozen":false,

"is_resigned":false,

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
400

| 

40001

| 

invalid parameter

| 

Parameter error.  
  
400

| 

41050

| 

no user authority

| 

The user must be within the range of contacts data that the app can access. [Learn more](/document/ukTMukTMukTM/uETNz4SM1MjLxUzM/v3/guides/scope_authority).  
  
403

| 

40004

| 

no dept. authority

| 

The department must be within the range of contacts data that the app can access. [Learn more](/document/ukTMukTMukTM/uETNz4SM1MjLxUzM/v3/guides/scope_authority).  
  
[Previous:Obtain single user's information](/document/server-docs/contact-v3/user/get)[Next:Obtain the list of users directly under a department](/document/server-docs/contact-v3/user/find_by_department)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=batch&project=contact&resource=user&version=v3)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=34462907-f080-4e73-9e49-3a882b1a4384&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=28e26622-2c44-484a-bf93-0155b58e1be0&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fcontact-v3%2Fuser%2Fbatch&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=34462907-f080-4e73-9e49-3a882b1a4384&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=28e26622-2c44-484a-bf93-0155b58e1be0&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fcontact-v3%2Fuser%2Fbatch&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
