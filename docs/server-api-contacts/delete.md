---
title: Delete User
url: https://open.larksuite.com/document/server-docs/contact-v3/user/delete
section: server-api-contacts
last_updated: Last updated on 2024-11-19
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

Delete User

# Delete User

Last updated on 2024-11-19

The contents of this article

Request

Request header

Path parameters

Query parameters

Request body

Request body example

Response

Response body

Response body example

Error code

# Delete a user

This API is used to delete a user from Contacts when an employee is terminated. [FAQs](/document/ugTN1YjL4UTN24CO1UjN/uQzN1YjL0cTN24CN3UjN).[Try it](/api-explorer?from=op_doc&project=contact&version=v3&resource=user&apiName=delete)

If the user belongs to departments A and B, the app's contact scope must include departments A and B so as to delete the user.

Users can specify the recipients of employee data (such as department groups, documents, schedules, etc.) when deleting employees. If not specified, the default processing logic will be triggered. The default processing logic for different data is different, see the description of each acceptor request parameter below for details

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/contact/v3/users/:user_id  
  
HTTP Method| 

DELETE  
  
Supported app types| 

Only custom apps  
  
Required scopes | 

Update Contacts

Only custom apps  
  
Required field scopes | 

The response body of the API contains the following sensitive fields, and they will be returned only after corresponding scopes are added. If you do not need the fields, it is not recommended that you request the scopes.

Obtain user ID

Only custom apps  
  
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

User ID, which must match the user_id_type in the query parameter.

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

 **Example value** : "open_id"

 **Optional values are** :

  * `open_id`：Identifies a user to an app. The same user has different Open IDs in different apps. [How to get Open ID](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-openid)

  * `union_id`：Identifies a user to a tenant that acts as a developer. A user has the same Union ID in apps developed by the same developer, and has different Union IDs in apps developed by different developers. A developer can use Union ID to link the same user's identities in multiple apps.[How to get Union ID](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-union-id)

  * `user_id`：Identifies a user to a tenant. The same user has different User IDs in different tenants. In one single tenant, a user has the same User ID in all apps （including store apps）. User ID is usually used to communicate user data between different apps. [How to get User ID](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-user-id)




 **Default value** : `open_id`

 **When the value is`user_id`, the following field scopes are required**:

Obtain user ID

Only custom apps  
  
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
  
department_chat_acceptor_user_id

| 

string

| 

No

| 

Department group recipient. If the deleted user is the owner of a department group, the specified recipient will be assigned as the new owner. If no recipient is specified, the first member joining the group will be assigned as the new owner by default.

 **Example value** : "ou_7dab8a3d3cdcc9da365777c7ad535d62"  
  
external_chat_acceptor_user_id

| 

string

| 

No

| 

External group recipient. If the deleted user is the owner of an external group, the specified recipient will be assigned as the new owner. If no recipient is specified, the first member joining the group who is in the same organization as the deleted user will be assigned as the new owner by default. If the deleted user is the only one in the organization that is in the external group, the group will be deleted.

 **Example value** : "ou_7dab8a3d3cdcc9da365777c7ad535d62"  
  
docs_acceptor_user_id

| 

string

| 

No

| 

Document recipient. When a user is deleted, their documents will be transferred to the specified recipient. If no recipient is specified, the documents will be transferred to the user's direct leader by default. In case of no direct leader, the documents will be deleted directly.

 **Example value** : "ou_7dab8a3d3cdcc9da365777c7ad535d62"  
  
calendar_acceptor_user_id

| 

string

| 

No

| 

Event recipient. When a user is deleted, their events will be transferred to the specified recipient. If no recipient is specified, the events will be transferred by default to the user's direct leader. In case of no direct leader, the events will be deleted directly.

 **Example value** : "ou_7dab8a3d3cdcc9da365777c7ad535d62"  
  
application_acceptor_user_id

| 

string

| 

No

| 

App recipient. When a user is deleted, the apps they created will be transferred to the specified recipient. If no recipient is specified, the apps will be transferred to the user's direct leader by default. In case of no direct leader, the apps will not be transferred and will be unavailable

 **Example value** : "ou_7dab8a3d3cdcc9da365777c7ad535d62"  
  
minutes_acceptor_user_id

| 

string

| 

No

| 

Minute recipient's user ID. When a user is deleted, the Minute resources they own are transferred to the recipient.

 **Notice** :

  * The ID type needs to be consistent with the user_id_type type in the query parameter. For how to obtain user ID, please refer to [How to obtain different user IDs](/document/home/user-identity-introduction/open-id).
  * If no recipient is specified, it will be transferred to the immediate superior of the deleted user by default. If the deleted user has no immediate superior, Minute will remain under the user name.
  * After the Minute is transferred, only the Minute owner is changed, and the shared Minute link is not affected.



 **Example value** : "ou_7dab8a3d3cdcc9da365777c7ad535d62"  
  
survey_acceptor_user_id

| 

string

| 

No

| 

The user ID of the survey recipient. When a user is deleted, the Survey resources they own are transferred to the recipient.

 **Notice** :

  * The ID type needs to be consistent with the user_id_type type in the query parameter. For how to obtain user ID, please refer to [How to obtain different user IDs](/document/home/user-identity-introduction/open-id).
  * If no recipient is specified, it will be transferred to the immediate superior of the deleted user by default. If the deleted user has no immediate superior, the Survey resource will be deleted directly.



 **Example value** : "ou_7dab8a3d3cdcc9da365777c7ad535d62"  
  
email_acceptor

| 

resource_acceptor

| 

No

| 

User email resource processing method.

This parameter is optional. If no value is passed, the email resources will be transferred to the deleted user's immediate superior by default. If the deleted user has no immediate superior, the email resources will be retained under the user's name.  
  
### Request body example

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

{

"department_chat_acceptor_user_id": "ou_7dab8a3d3cdcc9da365777c7ad535d62",

"external_chat_acceptor_user_id": "ou_7dab8a3d3cdcc9da365777c7ad535d62",

"docs_acceptor_user_id": "ou_7dab8a3d3cdcc9da365777c7ad535d62",

"calendar_acceptor_user_id": "ou_7dab8a3d3cdcc9da365777c7ad535d62",

"application_acceptor_user_id": "ou_7dab8a3d3cdcc9da365777c7ad535d62",

"minutes_acceptor_user_id": "ou_7dab8a3d3cdcc9da365777c7ad535d62",

"survey_acceptor_user_id": "ou_7dab8a3d3cdcc9da365777c7ad535d62",

"email_acceptor": {

"processing_type": "1",

"acceptor_user_id": "ou_7dab8a3d3cdcc9da365777c7ad535d62"

}

}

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

6

7

{

"code": 0,

"msg": "success",

"data": {

}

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

Parameter error.  
  
403

| 

40004

| 

no dept authority error

| 

The department must be within the range of contacts data that the app can access. [Learn more](/document/ukTMukTMukTM/uETNz4SM1MjLxUzM/v3/guides/scope_authority)  
  
403

| 

41050

| 

no user authority error

| 

The user must be within the range of contacts data that the app can access. [Learn more](/document/ukTMukTMukTM/uETNz4SM1MjLxUzM/v3/guides/scope_authority).  
  
400

| 

41052

| 

user resign acceptor is invalid error

| 

Invalid user resignation approver.  
  
400

| 

44037

| 

tenant manager cannot be deleted

| 

Unable to delete tenant administrator. You need to go to the [Admin](https://www.larksuite.com/admin) > **Settings** > **Administrator Permissions** page, remove the user as an administrator and try again.  
  
400

| 

44042

| 

User is in resurrect progress, retry later

| 

The current user is in the resurrection process and cannot complete the operation. Please try again later.  
  
[Previous:Search Users](/document/server-docs/historic-version//user/search-users)[Next:Restore deleted users](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/resurrect)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Request

Request header

Path parameters

Query parameters

Request body

Request body example

Response

Response body

Response body example

Error code

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=c52704c5-3909-407c-965c-98332f230f25&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=733ea3fc-e8ef-42b9-aaee-3a8a46f627a7&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcontact-v3%2Fuser%2Fdelete&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=c52704c5-3909-407c-965c-98332f230f25&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=733ea3fc-e8ef-42b9-aaee-3a8a46f627a7&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcontact-v3%2Fuser%2Fdelete&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
