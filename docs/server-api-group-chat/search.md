---
title: Search for groups visible to a user or bot
url: https://open.larksuite.com/document/server-docs/group/chat/search
section: server-api-group-chat
last_updated: Last updated on 2024-06-05
---



[API Explorer](/api-explorer?from=op_doc_tab&project=im&version=v1&resource=chat&apiName=search)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Group Chat](/document/server-docs/group/overview)[Group management](/document/server-docs/group/chat/intro)

Search for groups visible to a user or bot

# Search for groups visible to a user or bot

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

# Search for groups visible to a user or bot

Searches for the list of groups visible to a user or bot based on the access_token used, including the groups that the user or bot is in, and groups that are open to the user or bot.   
The group information that can be obtained include group ID (chat_id), group name, and group description.

Try It

Notes:

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/im/v1/chats/search  
  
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
  
 __

The access token corresponds to the entity that initiates a search.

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
  
query

| 

string

| 

No

| 

Keyword.

 **Notes** :

  * The keyword supports matching the internationalized name of the group and the name of the group member
  * Supports searching in multiple languages
  * Support fuzzy search such as pinyin, prefix, etc.
  * An empty result will be returned if the keyword is empty or longer than `64` characters



 **Example value** : "abc"  
  
page_token

| 

string

| 

No

| 

Page identifier. It is not filled in the first request, indicating traversal from the beginning; when there will be more groups, the new page_token will be returned at the same time, and the next traversal can use the page_token to get more groups

 **Example value** : "dmJCRHhpd3JRbGV1VEVNRFFyTitRWDY5ZFkybmYrMEUwMUFYT0VMMWdENEtuYUhsNUxGMDIwemtvdE5ORjBNQQ

im.v1.errorcode.232001.desc=$$$Your request contains an invalid request parameter."  
  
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

chats/search?page_size=10&

page_token=dmJCRHhpd3JRbGV1VEVNRF

FyTitRWDY5ZFkybmYrMEUwMUFYT0VMMWd

ENEtuYUhsNUxGMDIwemtvdE5ORjBNQQ%0

A%0A%0Aim.v1.errorcode.232001.

desc%3D%24%24%24Your+request

+contains+an+invalid+request

+parameter.&query=abc&

user_id_type=open_id' \

-H 'Authorization: Bearer 

t-7f1b******8e560'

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

im.v1.type.list_chat.prop.description.desc=$$$Group description",

"has_more":true}}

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

The app is unavailable or inactivate in the tenant.

| 

The app is unavailable or inactivate in the tenant.  
  
[Previous:Obtain groups where the user or bot is a member](/document/server-docs/group/chat/list)[Next:Obtains the group member speech scopes](/document/server-docs/group/chat/get-2)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=search&project=im&resource=chat&version=v1)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=bd3a4080-7c31-4843-8a16-79b0e8412eef&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=e2d3afe4-2d39-4fc3-9471-a31fa63f4516&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgroup%2Fchat%2Fsearch&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=bd3a4080-7c31-4843-8a16-79b0e8412eef&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=e2d3afe4-2d39-4fc3-9471-a31fa63f4516&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgroup%2Fchat%2Fsearch&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
