---
title: Delete message cards that are only visible to certain people
url: https://open.larksuite.com/document/server-docs/im-v1/message-card/delete-message-cards-that-are-only-visible-to-certain-people
section: server-api-lark-card
last_updated: Last updated on 2024-06-05
---



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Messaging](/document/server-docs/im-v1/introduction)[Message card](/document/server-docs/im-v1/message-card/overview)

Delete message cards that are only visible to certain people

# Delete message cards that are only visible to certain people

Last updated on 2024-06-05

The contents of this article

Request

Request header

Request body

Request body example

Response

Response body example

Error code

# Delete message cards that are only visible to certain people

Deletes a temporary message card that is visible only to a specified user in a group chat.  
Temporary card messages can be deleted explicitly via this API, and will leave no trace once deleted.

 **Permission description** : You must [enable the bot ability](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability) and the bot must be in the chat group.

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/ephemeral/v1/delete  
  
HTTP Method| 

POST  
  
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

[Learn more about how to access and use access_token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)  
  
Content-Type

| 

string

| 

Yes

| 

 **Fixed value** : "application/json; charset=utf-8"  
  
### Request body

Parameter| Type| Required| Description| Example  
---|---|---|---|---  
message_id| string| Yes| ID of the temporary message| om_5ad573a6411d72b8305fda3a9c15c70e  
  
### Request body example
    
    
    {
    
       "message_id": "om_xxxxxxxxxxxx"
    
    }

## Response

### Response body example
    
    
    {
    
        "code": 0,
    
        "msg": "ok"
    
    }

### Error code

Error code| Description| Troubleshooting suggestions  
---|---|---  
  
18051

| 

The temporary message has been deleted.

| 

Deletion failed because the temporary message has been deleted by a user.  
  
For more information about other common error codes, see [Server-side error codes](/document/ukTMukTMukTM/ugjM14COyUjL4ITN).

[Previous:Send message cards that are only visible to certain people](/document/server-docs/im-v1/message-card/send-message-cards-that-are-only-visible-to-certain-people)[Next:Overview](/document/server-docs/group/overview)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Request

Request header

Request body

Request body example

Response

Response body example

Error code

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=040f9a7f-b3a0-48d5-ae0a-49d4c296b694&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=b845c263-3036-4599-b962-e2b81a33bd41&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fim-v1%2Fmessage-card%2Fdelete-message-cards-that-are-only-visible-to-certain-people&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=040f9a7f-b3a0-48d5-ae0a-49d4c296b694&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=b845c263-3036-4599-b962-e2b81a33bd41&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fim-v1%2Fmessage-card%2Fdelete-message-cards-that-are-only-visible-to-certain-people&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
