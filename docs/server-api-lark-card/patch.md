---
title: Update the message card sent by the app
url: https://open.larksuite.com/document/server-docs/im-v1/message-card/patch
section: server-api-lark-card
last_updated: Last updated on 2024-06-05
---



[API Explorer](/api-explorer?from=op_doc_tab&project=im&version=v1&resource=message&apiName=patch)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Messaging](/document/server-docs/im-v1/introduction)[Message card](/document/server-docs/im-v1/message-card/overview)

Update the message card sent by the app

# Update the message card sent by the app

Last updated on 2024-06-05

The contents of this article

Request

Request header

Path parameters

Request body

Request example

Response

Response body

Response body example

Error code

# Update the message card sent by the app

Updates the content of message cards sent by an app.

Try It

Notes:

  * [Bot ability](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability) must be enabled.
  * If the message is updated with user_access_token, the operation user must be the sender of the card message.
  * Only supports updating **unrecalled** "[Shared cards](ukTMukTMukTM/uAjNwUjLwYDM14CM2ATN)" messages for everyone, you need to explicitly declare "update_multi": true in the card's config attribute.
  *  **Updating batch messages is not supported.**
  * The maximum text message request body cannot exceed 150KB; the maximum card and rich text message request body cannot exceed 30KB.
  * Only supports modifying messages sent within 14 days.
  * Single message update frequency control is **5QPS**.



## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/im/v1/messages/:message_id  
  
HTTP Method| 

PATCH  
  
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

Send messages as an app

Update message  
  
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
  
message_id

| 

string

| 

ID of the message to be updated. Only support update message card (`interactive` type). For the description, refer to [Message ID description](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/intro#ac79c1c2)

 **Example value** : "om_dc13264520392913993dd051dba21dcf"  
  
### Request body

Parameter

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
content

| 

string

| 

Yes

| 

Message content. The value is in JSON format. For more information about the card format, see [Sent message content](/document/uAjLw4CM/ukTMukTMukTM/im-v1/message/create_json).

 **Example value** : "Reference URL"  
  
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

curl -i -X PATCH 'https://open.

larksuite.com/open-apis/im/v1/

messages/

om_dc13264520392913993dd051dba21d

cf' \

-H 'Authorization: Bearer 

t-7f1b******8e560' \

-H 'Content-Type: application/

json' \

-d '{

"content": "Reference URL"

}'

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

"data": {},

"msg": "ok"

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

230006

| 

Bot ability is not activated.

| 

[Bot ability](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability) is not enabled. The bot ability can be added on the [Developer Console](https://open.larksuite.com/app) -> Features -> Add Features, and it will take effect after a new version is released.  
  
400

| 

230011

| 

The message is recalled.

| 

The operation is not supported because the message has been recalled.  
  
400

| 

230013

| 

Bot has NO availability to this user.

| 

The bot is not [available](/document/home/introduction-to-scope-and-authorization/availability) for the user. You can edit the available scope of the application on the [Developer Console](https://open.larksuite.com/app) -> App Versions -> Version Management & Release -> Create a version, and it will take effect after the new version is released.  
  
400

| 

230020

| 

This operation triggers the frequency limit.

| 

The current action triggers the frequency limit. Please reduce the request frequency.  
  
400

| 

230025

| 

The length of the message content reaches its limit.

| 

The length of the message body exceeds the limit. The maximum size of the text message body is 150 KB and the maximum size of the card and rich text message body is 30 KB. In addition, if the message contains a large number of styles, the actual length of the message body will be greater than the length of the request body you entered.  
  
400

| 

230027

| 

Lack of necessary permissions.

| 

This operation is not currently supported in external groups.  
  
400

| 

230028

| 

The messages do NOT pass the audit.

| 

The message DLP review failed. This error may be triggered when the message content contains plaintext phone numbers, plaintext email, etc. Please check the message content according to the error information returned by the interface.  
  
400

| 

230031

| 

Message can only be modified within 14 days after sending.

| 

The content of a message can be modified only within 14 days after the message is sent.  
  
400

| 

230099

| 

Failed to create card content.

| 

Unable to create the card. For the reason of the failure, please refer to the interface error message.  
  
400

| 

230110

| 

Action unavailable as the message has been deleted.

| 

Action unavailable as the message has been deleted.  
  
400

| 

232009

| 

Your request specifies a chat which has already been dissolved.

| 

The group has been deleted.  
  
[Previous:Resource introduction](/document/server-docs/im-v1/message-card/overview)[Next:Delay update message card](/document/server-docs/im-v1/message-card/delay-update-message-card)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=patch&project=im&resource=message&version=v1)

Need help with a problem?

The contents of this article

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=0e087a3c-09b0-49e9-94c6-3c78426b7a84&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=3a48d98f-e467-4913-a25c-37e73d9cd936&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fim-v1%2Fmessage-card%2Fpatch&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=0e087a3c-09b0-49e9-94c6-3c78426b7a84&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=3a48d98f-e467-4913-a25c-37e73d9cd936&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fim-v1%2Fmessage-card%2Fpatch&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
