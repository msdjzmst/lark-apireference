---
title: Restore deleted users
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/resurrect
section: server-api-contacts
last_updated: Last updated on 2024-12-03
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&project=contact&version=v3&resource=user&apiName=resurrect)[Developer tutorials](/document/home/course)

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

Restore deleted users

# Restore deleted users

Last updated on 2024-12-03

The contents of this article

Usage restrictions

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

# Restore deleted users

This interface is used to restore deleted users (resigned members).

Try It

## Usage restrictions

  * This interface is only applicable to Lark Pro Edition and Lark Enterprise Edition. For version information, see [Version Comparison](https://www.larksuite.com/zh_cn/plans).
  * This interface is only applicable to enterprise self-built applications. Store applications do not have permission to call this interface. For an introduction to application types, see [Introduction to Application Types](/document/home/app-types-introduction/overview).



## Precautions

  * Calling this interface only supports the restoration of members who have resigned within 30 days. After recovery, some user data is still unrecoverable, so please call with caution.
    * Recoverable data: individual chat records, external contacts, group chats, corporate email addresses and emails; untransferred documents, notes, and questionnaires.
    * Unrecoverable data: transferred resources, departments to which members belong, administrator roles, etc.
  * The user ID of the member to be restored cannot be used by other members in the enterprise. If there are duplicates, please leave the member with the duplicate ID first, otherwise the interface will report an error.
  * The mobile phone number and email address of the member to be restored cannot be used by other members in the company. If there are duplicates, please modify the mobile phone number or email address of the duplicate member first, otherwise the interface will report an error.



## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/contact/v3/users/:user_id/resurrect  
  
HTTP Method| 

POST  
  
Rate Limit| 

[10 per minute](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN)  
  
Supported app types| 

Only custom apps  
  
Billing type| 

Unlimited  
  
Required scopes | 

Update Contacts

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

User ID. The ID type needs to be consistent with the user_id_type type in the query parameter. For how to obtain user ID, please refer to [How to obtain different user IDs](/document/home/user-identity-introduction/open-id).

 **Example value** : "ou_7dab8a3d3cdcc9da365777c7ad535d62"  
  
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

 **Example value** : "user_id"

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

The type of department ID used in this call. For a detailed introduction to department ID, please refer to [Department ID Description](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/field-overview#23857fe0).

 **Example value** : "department_id"

 **Optional values are** :

  * `department_id`：Supports user-defined configured department IDs. The deleted department_id can be reused when customizing the configuration, so department_id is unique within the scope of the department that has not been deleted.
  * `open_department_id`：Department ID automatically generated by the system. The ID prefix is fixed to od- and is globally unique within the tenant.



 **Default value** : `open_department_id`  
  
### Request body

Parameter

Show sublists

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
departments

| 

user_department_info[]

| 

No

| 

User sorting information. Users may exist in multiple departments and have different sortings. This parameter is used to set the sorting of user departments.

 **Note** : If the departments parameter is not provided in the request, the user will be moved back to the root department.

 **Data validation rules** :

  * Maximum length: `50`

  
  
subscription_ids

| 

string[]

| 

No

| 

If the user is assigned a seat in the normal state, you can use this parameter to specify the seat ID assigned after recovery.

 **Notice** :

  * This field is required when in [Mixed license mode](/document/uAjLw4CM/ukTMukTMukTM/tenant-v2/tenant-product_assign_info/query).
  * This field requires the **Assign seat for user** permission.



 **Example value** : ["23213213213123123"]  
  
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

44028

| 

Exceed recoverable time

| 

Please check the user's resignation time, more than 30 days cannot be recovered.  
  
400

| 

44029

| 

No access to resurrect

| 

Unable to recover. To apply for permission to use the interface, please contact [Technical Support](https://applink.larksuite.com/TLJpeNdW).  
  
400

| 

44030

| 

Mobile duplicated

| 

Duplicate mobile phone number. You can choose to modify the user's duplicate mobile phone number, or transfer the user with duplicate mobile phone number to the resignation status, and then try again.  
  
400

| 

44031

| 

Email duplicated

| 

Duplicate email address. You can choose to modify the email address of the user with duplicate mailboxes, or transfer the user with duplicate mailboxes to the resignation status and try again.  
  
400

| 

44032

| 

UserID duplicated

| 

User's user_id is duplicated. The user_id of the user to be restored cannot be occupied by other users in the tenant. If there are duplicates, please resign the current user occupying user_id first, and then try the recovery operation.

 **Note** : If user_id is repeated, user_id cannot be used to request this interface. Please use the open_id or union_id of the user to be restored to request this interface. To obtain the user ID, please refer to [How to obtain different user IDs](/document/home/user-identity-introduction/open-id).  
  
400

| 

44033

| 

User not resigned

| 

Users do not need to be reinstated while still employed. If you use user_id to request this interface, you need to check whether the user_id passed in the request parameter has been used by an active user. If it has been used, please leave the current user who occupies user_id first, and then try the recovery operation.

 **Note** : If user_id is repeated, user_id cannot be used to request this interface. Please use the open_id or union_id of the user to be restored to request this interface. To obtain the user ID, please refer to [How to obtain different user IDs](/document/home/user-identity-introduction/open-id).  
  
400

| 

44034

| 

User is in delete progress, retry later

| 

User exit process is still in progress, please wait up to 48 hours and try again.  
  
400

| 

41008

| 

exceed bill seat limit error

| 

The number of tenant members exceeds the system limit and the user cannot recover. You need to clean up invalid members in the tenant or increase the number of Lark members. Consult [Technical Support](https://applink.larksuite.com/TLJpeNdW) for details.  
  
400

| 

41007

| 

exceed uncertain tenant seat limit error

| 

The number of members of the unauthenticated tenant exceeds the system limit and the user cannot recover. You need to clean up invalid members in the tenant or increase the number of Lark members. Consult [Technical Support](https://applink.larksuite.com/TLJpeNdW) for details.  
  
400

| 

44023

| 

exceed feature contact seat limit

| 

The contacts user resource limit has been exceeded. If you need more user quotas, please upgrade the Lark version. For more information, see [Version Comparison](https://www.larksuite.com/zh_cn/plans).  
  
400

| 

44041

| 

Anonymized user info is not allowed to update

| 

Anonymized user information is not allowed to be updated.  
  
400

| 

44046

| 

User license subscription id must not empty in multi-license tenant

| 

In a multi-license tenant, the seat ID cannot be empty. You need to set the subscription_ids parameter on the request. You can call the [Get Enterprise Seat Information Interface](/document/uAjLw4CM/ukTMukTMukTM/tenant-v2/tenant-product_assign_info/query) interface to obtain the correct and available seat ID.  
  
400

| 

44047

| 

License subscription id exceeds limit

| 

The seat ID has exceeded the usage limit. Please modify it to an available seat ID. You can call the [Get Enterprise Seat Information Interface](/document/uAjLw4CM/ukTMukTMukTM/tenant-v2/tenant-product_assign_info/query) interface to obtain the correct and available seat ID.  
  
400

| 

44048

| 

User license subscription id invalid

| 

Invalid seat ID. You can call the [Get Enterprise Seat Information Interface](/document/uAjLw4CM/ukTMukTMukTM/tenant-v2/tenant-product_assign_info/query) interface to obtain the correct and available seat ID.  
  
403

| 

44050

| 

Not setting subscription ids auth

| 

The seat ID does not have permission. You need to activate the **Assign seat for user** permission in [Developer Console](https://open.larksuite.com/app) > Application Details Page > Permission & Scopes > API Scopes.  
  
For more error code information, see [General error codes](/document/ukTMukTMukTM/ugjM14COyUjL4ITN).

[Previous:Delete User](/document/server-docs/contact-v3/user/delete)[Next:Employment](/document/server-docs/contact-v3/user/events/created)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=resurrect&project=contact&resource=user&version=v3)

Need help with a problem?

The contents of this article

Usage restrictions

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=8b12e5a6-3c47-404e-aba8-57f298f541a2&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=5199d73b-0267-45a2-b6e9-86c7bea956b6&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fcontact-v3%2Fuser%2Fresurrect&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=8b12e5a6-3c47-404e-aba8-57f298f541a2&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=5199d73b-0267-45a2-b6e9-86c7bea956b6&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fcontact-v3%2Fuser%2Fresurrect&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
