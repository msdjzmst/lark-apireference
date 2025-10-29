---
title: Update UserID
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/update_user_id
section: server-api-contacts
last_updated: Last updated on 2024-11-26
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&project=contact&version=v3&resource=user&apiName=update_user_id)[Developer tutorials](/document/home/course)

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

Update UserID

# Update UserID

Last updated on 2024-11-26

The contents of this article

Precautions

Request

Request header

Path parameters

Query parameters

Request body

Request example

Response

Response body

Response body example

Error code

# Update User ID

Call this interface to update the user's user_id.

Try It

## Precautions

The updated user user_id needs to ensure that it is not occupied in the current tenant.

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/contact/v3/users/:user_id/update_user_id  
  
HTTP Method| 

PATCH  
  
Rate Limit| 

[20 per second](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN)  
  
Supported app types| 

Only custom apps  
  
Billing type| 

Unlimited  
  
Required scopes | 

Update user ID

Only custom apps  
  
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

tenant_access_token

Call the API on behalf of the app. The range of readable and writable data is determined by the app's own [data access range](/document/home/introduction-to-scope-and-authorization/configure-app-data-permissions). Refer to [Get custom app's tenant_access_token](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/auth-v3/auth/tenant_access_token_internal) or [Get store app's tenant_access_token](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/auth-v3/auth/tenant_access_token).

 **Value format** : "Bearer `access_token`"

 **Example value** : "Bearer t-g1044qeGEDXTB6NDJOGV4JQCYDGHRBARFTGT1234"  
  
Content-Type

| 

string

| 

Yes

| 

 **Fixed value** : "application/json; charset=utf-8"  
  
### Path parameters

Parameter

| 

Type

| 

Description  
  
---|---|---  
  
user_id

| 

string

| 

The user ID and ID type are consistent with the value of the query parameter user_id_type.

 **Example value** : "ou-938e3e4fdc5e1993bee01250076f0cc2"  
  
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
  
### Request body

Parameter

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
new_user_id

| 

string

| 

Yes

| 

Customize new user user_id. Length cannot exceed 64 characters.

 **Example value** : "3e3cf96b"  
  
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

{

"code": 0,

"msg": "success",

"data": {}

}

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
400

| 

40001

| 

param error

| 

Parameter error. Please refer to the parameter description in the interface document to check whether the input parameters are filled in correctly.  
  
400

| 

41009

| 

no email or mobile error

| 

No email or mobile phone number is found, please add it and try again.  
  
400

| 

41011

| 

userID already exist error

| 

The user's user_id already exists, you need to change the ID and try again.  
  
400

| 

41013

| 

exceed userID update limit error

| 

User ID update limit exceeded.  
  
400

| 

41050

| 

no user authority error

| 

No user permissions. The user currently operating must be within the address book permissions of the app. For the introduction and setting method of address book permission scope, please refer to [Permission Scope Resource Introduction](/document/ukTMukTMukTM/uETNz4SM1MjLxUzM/v3/guides/scope_authority).  
  
400

| 

41054

| 

new user id is required error

| 

Error in updated user_id. Please change the user_id value and try again.  
  
For more error code information, see [General Error Codes](/document/ukTMukTMukTM/ugjM14COyUjL4ITN).

[Previous:Modify user information in part](/document/server-docs/contact-v3/user/patch)[Next:Obtain single user's information](/document/server-docs/contact-v3/user/get)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=update_user_id&project=contact&resource=user&version=v3)

Need help with a problem?

The contents of this article

Precautions

Request

Request header

Path parameters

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=2b02a12c-920f-407d-b553-6d3d5472d8da&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=6d3eb7ac-bac7-4997-915e-c080a33dfe3e&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fcontact-v3%2Fuser%2Fupdate_user_id&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=2b02a12c-920f-407d-b553-6d3d5472d8da&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=6d3eb7ac-bac7-4997-915e-c080a33dfe3e&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fcontact-v3%2Fuser%2Fupdate_user_id&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
