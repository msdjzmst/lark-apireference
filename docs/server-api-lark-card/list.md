---
title: Get pins in group
url: https://open.larksuite.com/document/server-docs/im-v1/pin/list
section: server-api-lark-card
last_updated: Last updated on 2024-06-05
---



[API Explorer](/api-explorer?from=op_doc_tab&project=im&version=v1&resource=pin&apiName=list)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Messaging](/document/server-docs/im-v1/introduction)[Pin](/document/server-docs/im-v1/pin/create)

Get pins in group

# Get pins in group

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

# Get pins in group

Get all pin data within the specified time range in the chat.

Try It

Notes:

  * [Bot ability](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability) must be enabled.
  * When you get pins in a group, the bot must be in the group chat.
  * The obtained pins are sorted in descending order by the creation time of the pin.
  * The default query limit of the API is 50 QPS.



## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/im/v1/pins  
  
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

Read and send messages in private and group chats

View pinned message

Read messages in private and group chats  
  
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
  
chat_id

| 

string

| 

Yes

| 

Group ID. For details, refer to [Group ID description](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-id-description).

 **Example value** : "oc_234jsi43d3ssi993d43545f"  
  
start_time

| 

string

| 

No

| 

Start time of pin (millisecond timestamp). If not filled in, the earliest pin information in the group chat will be obtained by default

 **Example value** : "1658632251800"  
  
end_time

| 

string

| 

No

| 

End time of pin (millisecond timestamp). If not filled in, the default will be obtained from the latest pin information in the group chat

 **Note** : the `end_time` value should be greater than the `start_time` value

 **Example value** : "1658731646425"  
  
page_size

| 

int

| 

No

| 

 **Example value** : 20

 **Default value** : `20`

 **Data validation rules** :

  * Value range: `1` ～ `50`

  
  
page_token

| 

string

| 

No

| 

Page identifier. It is not filled in the first request, indicating traversal from the beginning; when there will be more groups, the new page_token will be returned at the same time, and the next traversal can use the page_token to get more groups

 **Example value** : "GxmvlNRvP0NdQZpa7yIqf_Lv_QuBwTQ8tXkX7w-irAghVD_TvuYd1aoJ1LQph86O-XImC4X9j9FhUPhXQDvtrQ=="  
  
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

pins?

chat_id=oc_234jsi43d3ssi993d43545

f&end_time=1658731646425&

page_size=20&

page_token=GxmvlNRvP0NdQZpa7yIqf_

Lv_QuBwTQ8tXkX7w-irAghVD_TvuYd1ao

J1LQph86O-XImC4X9j9FhUPhXQDvtrQ%3

D%3D&start_time=1658632251800' \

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

{

"code": 0,

"msg": "success",

"data": {

"items": [

{

"message_id": "om_dc13264520392913993dd051dba21dcf",

"chat_id": "oc_a0553eda9014c201e6969b478895c230",

"operator_id": "ou_7d8a6e6df7621556ce0d21922b676706ccs",

"operator_id_type": "open_id",

"create_time": "1615380573211"

}

],

"has_more": true,

"page_token": "GxmvlNRvP0NdQZpa7yIqf_Lv_QuBwTQ8tXkX7w-irAghVD_TvuYd1aoJ1LQph86O-XImC4X9j9FhUPhXQDvtrQ=="

}

}

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
400

| 

230001

| 

Your request contains an invalid request parameter.

| 

Parameter error. Please check the input parameter according to the error message returned by the interface and refer to the document.  
  
400

| 

230002

| 

The bot can not be outside the group.

| 

The bot isn't in the group chat.  
  
400

| 

230006

| 

Bot ability is not activated.

| 

[Bot ability](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability) is not enabled. The bot ability can be added on the [Developer Console](https://open.larksuite.com/app) -> Features -> Add Features, and it will take effect after a new version is released.  
  
400

| 

230013

| 

Bot has NO availability to this user.

| 

The bot is not [available](/document/home/introduction-to-scope-and-authorization/availability) for the user. You can edit the available scope of the application on the [Developer Console](https://open.larksuite.com/app) -> App Versions -> Version Management & Release -> Create a version, and it will take effect after the new version is released.  
  
400

| 

230027

| 

Lack of necessary permissions.

| 

This operation is not currently supported in external groups.  
  
400

| 

230048

| 

Get chat pins trigger app_id limit.

| 

Rate-limiting is triggered. Please reduce the request speed and try again later.  
  
 __

For other server-side error codes, refer to[Server-side error codes](/document/ukTMukTMukTM/ugjM14COyUjL4ITN).

[Previous:Unpin a message](/document/server-docs/im-v1/pin/delete)[Next:Resource introduction](/document/server-docs/im-v1/message-card/overview)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=list&project=im&resource=pin&version=v1)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=e0218fe5-6a93-42e9-bbee-210a60b4c20a&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=316b404b-cb14-4104-a7f9-55d922e56c3c&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fim-v1%2Fpin%2Flist&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=e0218fe5-6a93-42e9-bbee-210a60b4c20a&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=316b404b-cb14-4104-a7f9-55d922e56c3c&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fim-v1%2Fpin%2Flist&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
