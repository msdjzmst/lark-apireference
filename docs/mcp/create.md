---
title: Send message
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/create
section: mcp
last_updated: Last updated on 2024-06-05
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&project=im&version=v1&resource=message&apiName=create)[Developer tutorials](/document/home/course)

Search content

API Call Guide

Events and callbacks

Authenticate and Authorize

Contacts

Organization

Messaging

[Overview](/document/server-docs/im-v1/introduction)

[FAQs](/document/server-docs/im-v1/faq)

Message management

[Resource introduction](/document/server-docs/im-v1/message/intro)

[Thread Introduction](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/thread-introduction)

[Send message](/document/server-docs/im-v1/message/create)

[Reply message](/document/server-docs/im-v1/message/reply)

[Edit message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/update)

[Recall message](/document/server-docs/im-v1/message/delete)

[Forward a message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/forward)

[Merge forward messages](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/merge_forward)

[Forward a thread](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/thread/forward)

[Query the read status of message](/document/server-docs/im-v1/message/read_users)

[Get chat history](/document/server-docs/im-v1/message/list)

[Obtain resource files in messages](/document/server-docs/im-v1/message/get)

[Obtain the content of the specified message](/document/server-docs/im-v1/message/get-2)

Message content introduction

Events

Batch message

Images message

File message

Buzz message

Message reaction

Pin

Message card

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

[Server API](/document/server-docs/getting-started/getting-started)[Messaging](/document/server-docs/im-v1/introduction)[Message management](/document/server-docs/im-v1/message/intro)

Send message

# Send message

Last updated on 2024-06-05

The contents of this article

Request

Request header

Query parameters

Request body

Request example

Response

Response body

Response body example

Error code

# Send a message

Sends messages to a specific user or chat, with text, rich text, interactive [message cards](/document/ukTMukTMukTM/uczM3QjL3MzN04yNzcDN), group cards, name cards, images, videos, audios, files, and emojis supported.

Try It

Notes:

  * [Bot ability](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability) must be enabled.
  * To send messages to a user, the bot must be [available](/document/home/introduction-to-scope-and-authorization/availability) for the user.
  * To send messages to a group, the bot must be in the group chat.
  * To avoid disturbing users, the frequency limit for sending messages to the same user is 5 QPS, and the frequency limit for sending messages to the same group is 5 QPS shared by bots in the group.



## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/im/v1/messages  
  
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

Read and send messages in private and group chats

Send messages as an app

Send messages V2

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
  
### Query parameters

Parameter

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
receive_id_type

| 

string

| 

Yes

| 

User ID categories

 **Example value** : "open_id"

 **Optional values are** :

  * `open_id`：Identifies a user to an app. The same user has different Open IDs in different apps. [How to get Open ID](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-openid)
  * `union_id`：Identifies a user to a tenant that acts as a developer. A user has the same Union ID in apps developed by the same developer, and has different Union IDs in apps developed by different developers. A developer can use Union ID to link the same user's identities in multiple apps.[How to get Union ID](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-union-id)
  * `user_id`：Identifies a user to a tenant. The same user has different User IDs in different tenants. In one single tenant, a user has the same User ID in all apps （including store apps）. User ID is usually used to communicate user data between different apps. [How to get User ID](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-user-id)
  * `email`：Identifies users by "email", which is the user's actual email address
  * `chat_id`：Identifies group chats by chat_id. You can call the API [Search for groups visible to a user or bot](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/search) to obtain the chat_id value. For group ID description, refer to [Group ID description](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-id-description).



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
  
receive_id

| 

string

| 

Yes

| 

Fill in the corresponding message receiver ID based on the receive_id_type value. Open ID is recommended here. For details, refer to [How to get Open ID?](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-openid)

 **Example value** : "ou_7d8a6e6df7621556ce0d21922b676706ccs"  
  
msg_type

| 

string

| 

Yes

| 

Message types include: text, post, image, file, audio, media, sticker, interactive, share_chat, and share_user; for the definitions of types, refer to [Sent message content](/document/uAjLw4CM/ukTMukTMukTM/im-v1/message/create_json)

 **Example value** : "text"  
  
content

| 

string

| 

Yes

| 

Message content, which is a string after the serialization of the JSON structure; different msg_type values correspond to different contents; message types include text, post, image, file, audio, media, sticker, interactive, share_chat, and share_user; for the description of the format, refer to [Sent message content](/document/uAjLw4CM/ukTMukTMukTM/im-v1/message/create_json)

 **Notices:**

  * The JSON string needs to be escaped, such as `\\n` for line breaks.
  * The maximum size of the text-message request body is 150 KB.
  * The maximum size of the card- and rich-text-message request body is 30 KB.



 **Example value** : "`{\"text\":\"test content\"}`"  
  
uuid

| 

string

| 

No

| 

A unique string sequence generated by the developer for request deduplication; Requests with the same uuid can successfully send at most one message within 1 hour.

 **Example value** : "a0d69e20-1dd1-458b-k525-dfeca4015204"

 **Data validation rules** :

  * Maximum length: `50` characters

  
  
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

messages?

receive_id_type=open_id' \

-H 'Authorization: Bearer 

t-7f1b******8e560' \

-H 'Content-Type: application/

json' \

-d '{

"content": "{\"text\":\"test 

content\"}",

"msg_type": "text",

"receive_id": 

"ou_7d8a6e6df7621556ce0d21922b6

76706ccs",

"uuid": 

**cURL Example**
    
    
     curl --location --request POST 'https://open.larksuite.com/open-apis/im/v1/messages?receive_id_type=chat_id' \
    
    --header 'Authorization: Bearer t-XXX' \
    
    --header 'Content-Type: application/json; charset=utf-8' \
    
    --data-raw '{
    
        "receive_id": "oc_84983ff6516d731e5b5f68d4ea2e1da5",
    
        "msg_type": "text",
    
        "content": "{\"text\":\"test content\"}"
    
    }'

 **Python Example**
    
    
     import json
    
    import requests
    
    def send():
    
        url = "https://open.larksuite.com/open-apis/im/v1/messages"
    
        params = {"receive_id_type":"chat_id"}
    
        msg = "text content"
    
        msgContent = {
    
            "text": msg,
    
        }
    
        req = {
    
            "receive_id": "oc_xxx", # chat id
    
            "msg_type": "text",
    
            "content": json.dumps(msgContent)
    
        }
    
        payload = json.dumps(req)
    
        headers = {
    
            'Authorization': 'Bearer xxx', # your access token
    
            'Content-Type': 'application/json'
    
        }
    
        response = requests.request("POST", url, params=params, headers=headers, data=payload)
    
        print(response.headers['X-Tt-Logid']) # for debug or oncall
    
        print(response.content) # Print Response
    
    if __name__ == '__main__':
    
        send()

Golang demo refer to[Robot automatic pull group alarm tutorial (including Go sample code)](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message-development-tutorial/determine-the-api-and-event-to-call)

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

message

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

19

20

{

"code": 0,

"msg": "success",

"data": {

"message_id": "om_dc13264520392913993dd051dba21dcf",

"root_id": "om_40eb06e7b84dc71c03e009ad3c754195",

"parent_id": "om_d4be107c616aed9c1da8ed8068570a9f",

"thread_id": "omt_d4be107c616a",

"msg_type": "card",

"create_time": "1615380573411",

"update_time": "1615380573411",

"deleted": false,

"updated": false,

"chat_id": "oc_5ad11d72b830411d72b836c20",

"sender": {

"id": "cli_9f427eec54ae901b",

"id_type": "app_id",

"sender_type": "app",

"tenant_key": "736588c9260f175e"

},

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

230015

| 

P2P chat can NOT be shared.

| 

Private chat messages can't be shared.  
  
400

| 

230017

| 

Bot is NOT the owner of the resource.

| 

The bot isn’t the resource owner.  
  
400

| 

230018

| 

These operations are NOT allowed at current group settings.

| 

The current action is blocked by group settings. Please check the group settings or contact the group administrator.  
  
400

| 

230019

| 

The topic does NOT exist.

| 

The current topic doesn't exist.  
  
400

| 

230020

| 

This operation triggers the frequency limit.

| 

The current action triggers the frequency limit. Please reduce the request frequency.  
  
400

| 

230022

| 

The content of the message contains sensitive information.

| 

The message contains sensitive information. Please check the message content.  
  
400

| 

230025

| 

The length of the message content reaches its limit.

| 

The message body length exceeds the limit. Text messages cannot exceed 150KB, and cards and rich text messages cannot exceed 30KB. requires attention:

  * If a card template (template_id) is used to send a message, the actual size also includes the card data size corresponding to the template.
  * If the message contains a large number of style tags, the actual message body length will be greater than the request body length you entered.

  
  
400

| 

230027

| 

Lack of necessary permissions.

| 

You are not authorized to perform this operation. Possible reasons are:

  1. Lack of corresponding permissions, please troubleshoot according to the error message;
  2. User authorization information was not checked;
  3. This operation is not supported in external groups.

  
  
400

| 

230099

| 

Failed to create card content.

| 

Unable to create the card. For the reason of the failure, please refer to the interface error message. If there is no error message, you need to check whether there is any problem with the constructed card content.  
  
400

| 

230028

| 

The messages do NOT pass the audit.

| 

The message DLP review failed. This error may be triggered when the message content contains plaintext phone numbers, plaintext email, etc. Please check the message content according to the error information returned by the interface.  
  
400

| 

230029

| 

User has resigned.

| 

The user is terminated.  
  
400

| 

230034

| 

The receive_id is invalid

| 

The receive_id in request body is invalid, please check it.  
  
400

| 

230035

| 

Send Message Permission deny.

| 

Do not have permission to send messages. Please check whether the group has been muted, blocked by this user, or is controlled by the communication permission of the tenant dimension.  
  
400

| 

230036

| 

Tenant crypt key has been deleted.

| 

The tenant encryption key has been deleted, please contact the enterprise administrator.  
  
400

| 

230038

| 

Cross tenant p2p chat operate forbid.

| 

Cross tenant P2P chat is not allowed to send messages through this interface.  
  
400

| 

230049

| 

The message is being sent.

| 

The message is being sent, please try again later.  
  
400

| 

230053

| 

The user has stopped the bot from sending messages.

| 

The target user has been set to no longer receive bot messages, and cannot actively send single chat messages to the user.  
  
400

| 

230054

| 

This type of message is unavailable in the connection group.

| 

This type of message is unavailable in the connection group.  
  
400

| 

230055

| 

The type of file upload does not match the type of message being sent.

| 

The type of file upload does not match the type of message being sent.  
  
400

| 

230075

| 

Sending encrypted messages is not supported.

| 

Sending encrypted messages is not supported.  
  
400

| 

232009

| 

Your request specifies a chat which has already been dissolved.

| 

The group has been deleted.  
  
 __

For other server-side error codes, refer to[Server-side error codes](/document/ukTMukTMukTM/ugjM14COyUjL4ITN).

[Previous:Thread Introduction](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/thread-introduction)[Next:Reply message](/document/server-docs/im-v1/message/reply)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=create&project=im&resource=message&version=v1)

Need help with a problem?

The contents of this article

Request

Request header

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=2808f62d-0e46-41f4-99a4-16a5568b7e5e&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=92dac1b7-a5d2-481f-b5ed-611e50374008&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fim-v1%2Fmessage%2Fcreate&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=2808f62d-0e46-41f4-99a4-16a5568b7e5e&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=92dac1b7-a5d2-481f-b5ed-611e50374008&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fim-v1%2Fmessage%2Fcreate&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
