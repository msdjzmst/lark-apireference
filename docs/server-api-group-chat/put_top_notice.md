---
title: Update group pinning
url: https://open.larksuite.com/document/server-docs/group/chat/put_top_notice
section: server-api-group-chat
last_updated: Last updated on 2024-11-27
---



[API Explorer](/api-explorer?from=op_doc_tab&project=im&version=v1&resource=chat.top_notice&apiName=put_top_notice)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Group Chat](/document/server-docs/group/overview)[Group management](/document/server-docs/group/chat/intro)

Update group pinning

# Update group pinning

Last updated on 2024-11-27

The contents of this article

Prerequisites

Usage restrictions

Request

Request header

Path parameters

Request body

Request example

Response

Response body

Response body example

Error code

# Update group pinning

Updates the pinned information in a group chat. A group message or announcement can be pinned.

Try It

## Prerequisites

The app needs to enable [bot capability](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability).

## Usage restrictions

The bot or user that calls the interface must be in the group and belong to the same tenant as the group.

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/im/v1/chats/:chat_id/top_notice/put_top_notice  
  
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

Obtain and update group information

Manage group pin  
  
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

Group ID. How to get it:

 **Example value** : "oc_5ad11d72b830411d72b836c20"  
  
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
  
chat_top_notice

| 

chat.top_notice[]

| 

Yes

| 

Group Pin configuration  
  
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

curl -i -X POST 'https://open.

larksuite.com/open-apis/im/v1/

chats/

oc_5ad11d72b830411d72b836c20/

top_notice/put_top_notice' \

-H 'Authorization: Bearer 

t-7f1b******8e560' \

-H 'Content-Type: application/

json' \

-d '{

"chat_top_notice": [

{

"action_type": "2",

"message_id": 

"om_dc13264520392913993dd05

1dba21dcf"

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

230111

| 

Action unavailable as the message will self-destruct soon.

| 

Action unavailable as the message will self-destruct soon.  
  
400

| 

232001

| 

Your request contains an invalid request parameter.

| 

Parameter error. Check the input parameters according to the appropriate document.  
  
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

The operator is not in the group. You need to [add the application or user currently calling the API to the group to be operated](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-members/create) and try again.  
  
400

| 

232014

| 

The token used in the request does NOT have the permissions necessary to complete the request.

| 

The operator does not have permission to perform this operation, please check whether it has the corresponding permission.  
  
400

| 

232024

| 

Users do not have the visibility of the app, or the operator does not have collaboration permissions with the target users.

| 

The robot is not visible to the user, or the operator does not have collaboration permissions with the user.  
  
400

| 

232025

| 

Bot ability is not activated.

| 

The app does not have bot capabilities enabled. You need to log in to the [Developer Console](https://open.larksuite.com/app), add the **Bot** capability in **Features** > **Add Features** on the app details page, and publish the app to make the configuration effective. For specific operations, see [Bot Capabilities](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability).  
  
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

The app is unavailable or inactivate in the tenant.

| 

The app is unavailable or inactivate in the tenant.  
  
For more error code information, see [General error codes](/document/ukTMukTMukTM/ugjM14COyUjL4ITN).

[Previous:Obtain group information](/document/server-docs/group/chat/get)[Next:Revoke group pinning](/document/server-docs/group/chat/delete_top_notice)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=put_top_notice&project=im&resource=chat.top_notice&version=v1)

Need help with a problem?

The contents of this article

Prerequisites

Usage restrictions

Request

Request header

Path parameters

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=545c584c-de34-4782-890e-2dd7bcd94996&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=fbfa275c-049a-422a-be2f-5df6efe3b227&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgroup%2Fchat%2Fput_top_notice&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=545c584c-de34-4782-890e-2dd7bcd94996&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=fbfa275c-049a-422a-be2f-5df6efe3b227&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgroup%2Fchat%2Fput_top_notice&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
