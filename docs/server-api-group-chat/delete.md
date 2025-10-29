---
title: Delete a group
url: https://open.larksuite.com/document/server-docs/group/chat/delete
section: server-api-group-chat
last_updated: Last updated on 2024-06-05
---



[API Explorer](/api-explorer?from=op_doc_tab&project=im&version=v1&resource=chat&apiName=delete)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Group Chat](/document/server-docs/group/overview)[Group management](/document/server-docs/group/chat/intro)

Delete a group

# Delete a group

Last updated on 2024-06-05

The contents of this article

Request

Request header

Path parameters

Request example

Response

Response body

Response body example

Error code

# Delete a group

Deletes a group.

Try It

Notes:

  * The [bot ability](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability) needs to be enabled for the app.
  * If tenant_access_token is used, the bot must meet any of the following conditions to delete the group:
    * The bot is the group owner.
    * The bot is the creator of the group and has the Update the information of groups created by app scope.
  * If user_access_token is used, the group can be deleted only when the user is the group owner.



## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/im/v1/chats/:chat_id  
  
HTTP Method| 

DELETE  
  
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

Disband group  
  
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

curl -i -X DELETE 'https://open.

larksuite.com/open-apis/im/v1/

chats/

oc_a0553eda9014c201e6969b478895c2

30' \

-H 'Authorization: Bearer 

t-7f1b******8e560'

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

232008

| 

Your request specifies a chat whose type is NOT supported currently.

| 

Unsupported group mode (chat_mode) or group type (chat_type).  
  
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

232017

| 

No Permission: If the operator is NOT owner or creator with the scope, the operator can NOT complete the request.

| 

The operator is neither the group owner nor the group creator with permission scopes.  
  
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
  
[Previous:Create a group](/document/server-docs/group/chat/create)[Next:Update group information](/document/server-docs/group/chat/update)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=delete&project=im&resource=chat&version=v1)

Need help with a problem?

The contents of this article

Request

Request header

Path parameters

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=59590969-aeca-435d-821e-9a2bef7eabc3&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=c7614bcb-1ddf-4a47-af96-137f91f1c5ea&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgroup%2Fchat%2Fdelete&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=59590969-aeca-435d-821e-9a2bef7eabc3&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=c7614bcb-1ddf-4a47-af96-137f91f1c5ea&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgroup%2Fchat%2Fdelete&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
