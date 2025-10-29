---
title: Obtains the group member speech scopes
url: https://open.larksuite.com/document/server-docs/group/chat/get-2
section: server-api-group-chat
last_updated: Last updated on 2024-06-05
---



[API Explorer](/api-explorer?from=op_doc_tab&project=im&version=v1&resource=chat.moderation&apiName=get)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Group Chat](/document/server-docs/group/overview)[Group management](/document/server-docs/group/chat/intro)

Obtains the group member speech scopes

# Obtains the group member speech scopes

Last updated on 2024-06-05

The contents of this article

Request

Request header

Path parameters

Query parameters

Request example

Response

Response body

Response body example

Error code

# Obtains the group member speech scopes

Obtains the group speech mode, the list of users who can speak, and more.

Try It

Notes:

  * The [bot ability](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability) needs to be enabled for the app.
  * The bot or authorized user must be in the group.



## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/im/v1/chats/:chat_id/moderation  
  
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

View group posting permissions

Obtain group information  
  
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
  
### Path parameters

Parameter

| 

Type

| 

Description  
  
---|---|---  
  
chat_id

| 

string

| 

Group ID. For details, refer to [Group ID description](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-id-description).

 **Example value** : "oc_a0553eda9014c201e6969b478895c230"  
  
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
  
page_size

| 

int

| 

No

| 

 **Example value** : dmJCRHhpd3JRbGV1VEVNRFFyTitRWDY5ZFkybmYrMEUwMUFYT0VMMWdENEtuYUhsNUxGMDIwemtvdE5ORjBNQQ

im.v1.type.list_moderator.prop.user_id.string.example=$$$4d7a3c6g  
  
page_token

| 

string

| 

No

| 

Page identifier. It is not filled in the first request, indicating traversal from the beginning; when there will be more groups, the new page_token will be returned at the same time, and the next traversal can use the page_token to get more groups

 **Example value** : "10"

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

chats/

oc_a0553eda9014c201e6969b478895c2

30/moderation?

page_size=dmJCRHhpd3JRbGV1VEVNRFF

yTitRWDY5ZFkybmYrMEUwMUFYT0VMMWdE

NEtuYUhsNUxGMDIwemtvdE5ORjBNQQ%0A

%0A%0Aim.v1.type.list_moderator.

prop.user_id.string.

example%3D%24%24%244d7a3c6g&

page_token=10&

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

{

"code": 0,

"msg": "success",

"data": {

"moderation_setting": "moderator_list",

"page_token": "dmJCRHhpd3JRbGV1VEVNRFFyTitRWDY5ZFkybmYrMEUwMUFYT0VMMWdENEtuYUhsNUxGMDIwemtvdE5ORjBNQQ==",

"has_more": true,

"items": [

{

"user_id_type": "user_id",

"user_id": "4d7a3c6g",

"tenant_key": "2ca1d211f64f6438"

}

]

}

}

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

232006

| 

Your request specifies a chat_id which is invalid.

| 

Invalid chat_id, please check if the chat_id is correct.  
  
400

| 

232009

| 

Your request specifies a chat which has already been dissolved.

| 

The group has been deleted.  
  
400

| 

232010

| 

Operator and chat can NOT be in different tenants.

| 

The operator and the group being operated should be under the same tenant.  
  
400

| 

232011

| 

Operator can NOT be out of the chat.

| 

The operator must be a member of the chat.  
  
400

| 

232025

| 

Bot ability is not activated.

| 

The [bot ability](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability) needs to be enabled for the app.  
  
400

| 

232033

| 

The operator or invited bots does NOT have the authority to manage external chats without the scope.

| 

No permission to operate external groups.  
  
400

| 

232034

| 

The app is unavailable or inactivated by the tenant.

| 

The app is unavailable or inactivated by the tenant.  
  
[Previous:Search for groups visible to a user or bot](/document/server-docs/group/chat/search)[Next:Get group share link](/document/server-docs/group/chat/link)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=get&project=im&resource=chat.moderation&version=v1)

Need help with a problem?

The contents of this article

Request

Request header

Path parameters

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=2a8363f0-5281-4b7a-8c7c-d94d39bf1e07&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=edbd0d93-f364-4eab-8e4b-fa82645cf770&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgroup%2Fchat%2Fget-2&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=2a8363f0-5281-4b7a-8c7c-d94d39bf1e07&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=edbd0d93-f364-4eab-8e4b-fa82645cf770&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgroup%2Fchat%2Fget-2&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
