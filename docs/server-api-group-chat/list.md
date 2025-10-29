---
title: Obtain groups where the user or bot is a member
url: https://open.larksuite.com/document/server-docs/group/chat/list
section: server-api-group-chat
last_updated: Last updated on 2024-06-05
---



[API Explorer](/api-explorer?from=op_doc_tab&project=im&version=v1&resource=chat&apiName=list)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Group Chat](/document/server-docs/group/overview)[Group management](/document/server-docs/group/chat/intro)

Obtain groups where the user or bot is a member

# Obtain groups where the user or bot is a member

Last updated on 2024-06-05

The contents of this article

Request

Request header

Query parameters

Request example

Response

Response body

Response body example

Error code

# Obtain groups with the user or bot

Get the list of groups where the user or bot represented by [access_token](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-choose-which-type-of-token-to-use) is a member.

Try It

Notes:

  * The [bot ability](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability) needs to be enabled for the app.
  * Be careful not to confuse the request URLs of this API and the [Obtain group information](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/get) API.
  * The obtained group list does not include P2P chat groups.



## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/im/v1/chats  
  
HTTP Method| 

GET  
  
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

Obtain and update group information

Obtain group information

View group information

Read group information (legacy version)

Scope of older version  
  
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

 **Default value** : `open_id`

 **When the value is`user_id`, the following field scopes are required**:

Obtain user ID  
  
sort_type

| 

string

| 

No

| 

Sort type of chat list

 **Example value** : "ByCreateTimeAsc"

 **Optional values are** :

  * `ByCreateTimeAsc`：Sort by group creation time in ascending order
  * `ByActiveTimeDesc`：Sort by group active time in descending order



 **Default value** : `ByCreateTimeAsc`  
  
page_token

| 

string

| 

No

| 

Page identifier. It is not filled in the first request, indicating traversal from the beginning; when there will be more groups, the new page_token will be returned at the same time, and the next traversal can use the page_token to get more groups

 **Example value** : "dmJCRHhpd3JRbGV1VEVNRFFyTitRWDY5ZFkybmYrMEUwMUFYT0VMMWdENEtuYUhsNUxGMDIwemtvdE5ORjBNQQ

im.v1.type.list_chat.prop.avatar.desc=$$$URL of group profile photo"  
  
page_size

| 

int

| 

No

| 

 **Example value** : 10

 **Default value** : `20`

 **Data validation rules** :

  * Maximum value: `100`

  
  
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

curl -i -X GET 'https://open.

larksuite.com/open-apis/im/v1/

chats?page_size=10&

page_token=dmJCRHhpd3JRbGV1VEVNRF

FyTitRWDY5ZFkybmYrMEUwMUFYT0VMMWd

ENEtuYUhsNUxGMDIwemtvdE5ORjBNQQ%0

A%0A%0Aim.v1.type.list_chat.prop.

avatar.desc%3D%24%24%24URL+of

+group+profile+photo&

sort_type=ByCreateTimeAsc&

user_id_type=open_id' \

-H 'Authorization: Bearer 

t-7f1b******8e560'

 __

 **Notes** :

  * The query parameter **user_id_type** is used to control the owner_id type of the response body.
  * Due to the frequent changes in the active order of groups, using the `ByActiveTimeDesc` sorting method may cause group omissions. For example, if the page size is set to 10, after the first request is made to obtain the first page of data, and a member of the group originally ranked 11 sends a message, the group will be ranked first. At this time, when a request is made to obtain the data on the second page, the group cannot be obtained, and it needs to be obtained from the first page.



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

{"code":0,

"msg":"success",

"data":{"items":[{

"chat_id": "oc_a0553eda9014c201e6969b478895c230",

"avatar": "https://p3-lark-file.byteimg.com/img/lark-avatar-staging/default-avatar_44ae0ca3-e140-494b-956f-78091e348435~100x100.jpg",

"name": "Test group name",

"description": "Test group description",

"owner_id": "4d7a3c6g",

"owner_id_type": "user_id",

"external": false,

"tenant_key": "736588c9260f175e",

"chat_status": "normal"

}],

"page_token":"dmJCRHhpd3JRbGV1VEVNRFFyTitRWDY5ZFkybmYrMEUwMUFYT0VMMWdENEtuYUhsNUxGMDIwemtvdE5ORjBNQQ

im.v1.type.list_chat.prop.owner_id.desc=$$$Group owner ID",

"has_more":false}}

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
400

| 

232001

| 

Your request contains an invalid request parameter.

| 

Parameter error. Check the input parameters according to the appropriate document.  
  
400

| 

232004

| 

Such an app does NOT exist.

| 

The app_id as the operator doesn't exist. Please contact [technical support](https://applink.larksuite.com/TLJsX982).  
  
400

| 

232025

| 

Bot ability is not activated.

| 

The [bot ability](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability) needs to be enabled for the app.  
  
400

| 

232034

| 

The app is unavailable or inactivated by the tenant.

| 

The app is unavailable or inactivated by the tenant.  
  
[Previous:Revoke group pinning](/document/server-docs/group/chat/delete_top_notice)[Next:Search for groups visible to a user or bot](/document/server-docs/group/chat/search)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=list&project=im&resource=chat&version=v1)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=83c11eef-2ce3-4440-9eb8-c7b5abf0f610&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=8dfda512-04df-4154-bf12-a237f3bfd17b&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgroup%2Fchat%2Flist&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=83c11eef-2ce3-4440-9eb8-c7b5abf0f610&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=8dfda512-04df-4154-bf12-a237f3bfd17b&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgroup%2Fchat%2Flist&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
