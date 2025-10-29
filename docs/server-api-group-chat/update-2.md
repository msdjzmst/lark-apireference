---
title: Updates group speech scopes
url: https://open.larksuite.com/document/server-docs/group/chat/update-2
section: server-api-group-chat
last_updated: Last updated on 2024-06-05
---



[API Explorer](/api-explorer?from=op_doc_tab&project=im&version=v1&resource=chat.moderation&apiName=update)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Group Chat](/document/server-docs/group/overview)[Group management](/document/server-docs/group/chat/intro)

Updates group speech scopes

# Updates group speech scopes

Last updated on 2024-06-05

The contents of this article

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

# Updates group speech scopes

Updates the settings of group speech scopes, which can be granted to all members, only admins, or only specified users.

Try It

Notes:

  * The [bot ability](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability) needs to be enabled.
  * If the API is called with user authorization, the group speech scopes can be updated when **the authorized user is the group owner**.
  * If the API is called with tenant authorization (that is, as a bot), the group speech scopes can be updated when **the bot is the group owner** or **the bot is the group creator, has the Update the information of groups created by app scope, and is still in the group**.



## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/im/v1/chats/:chat_id/moderation  
  
HTTP Method| 

PUT  
  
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

Manage group posting permissions  
  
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
  
### Request body

Parameter

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
moderation_setting

| 

string

| 

No

| 

Group speech mode (The options are `all_members`, `only_owner`, and `moderator_list`, and moderator_list indicates certain users are allowed to speak.)

 **Example value** : "moderator_list"  
  
moderator_added_list

| 

string[]

| 

No

| 

The list of users who are allowed to speak when moderator_list is selected. Open ID is recommended here. For details, refer to [How to get Open ID?](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-openid) (The users not in the group are filtered automatically.)

 **Example value** : ["4d7a3c6g"]  
  
moderator_removed_list

| 

string[]

| 

No

| 

The list of users who are not allowed to speak when moderator_list is selected. Open ID is recommended here. For details, refer to [How to get Open ID?](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-openid) (The users not in the group are filtered automatically.)

 **Example value** : ["4d7a3c6g"]  
  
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

curl -i -X PUT 'https://open.

larksuite.com/open-apis/im/v1/

chats/

oc_a0553eda9014c201e6969b478895c2

30/moderation?

user_id_type=open_id' \

-H 'Authorization: Bearer 

t-7f1b******8e560' \

-H 'Content-Type: application/

json' \

-d '{

"moderation_setting": 

"moderator_list",

"moderator_added_list": [

"4d7a3c6g"

],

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

232015

| 

Your request specifies a member_id_type which is NOT supported.

| 

Invalid user_id_type/member_id_type.  
  
400

| 

232017

| 

No Permission: If the operator is NOT owner or creator with the scope, the operator can NOT complete the request.

| 

The operator is neither the group owner nor the group creator with permission scopes.  
  
400

| 

232019

| 

The request has been rate limited.

| 

Rate-limiting is triggered. Pay attention to the request rate. For details, please see [Frequency Control Policy](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN).  
  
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
  
400

| 

232060

| 

This chat is banned.

| 

The group chat is banned, please consult [Technical Support](https://applink.larksuite.com/TLJsX982).  
  
400

| 

232092

| 

Meeting in progress. Unable to modify group posting permissions.

| 

Meeting in progress. Unable to modify group posting permissions.  
  
[Previous:Update group information](/document/server-docs/group/chat/update)[Next:Obtain group information](/document/server-docs/group/chat/get)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=update&project=im&resource=chat.moderation&version=v1)

Need help with a problem?

The contents of this article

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=29eb3c1d-d24b-4a05-be83-549578d89c3f&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=9365eb7b-ac68-4b61-839f-02301f5b1d1d&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgroup%2Fchat%2Fupdate-2&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=29eb3c1d-d24b-4a05-be83-549578d89c3f&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=9365eb7b-ac68-4b61-839f-02301f5b1d1d&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgroup%2Fchat%2Fupdate-2&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
