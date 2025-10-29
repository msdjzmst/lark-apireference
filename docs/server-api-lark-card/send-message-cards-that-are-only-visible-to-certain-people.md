---
title: Send message cards that are only visible to certain people
url: https://open.larksuite.com/document/server-docs/im-v1/message-card/send-message-cards-that-are-only-visible-to-certain-people
section: server-api-lark-card
last_updated: Last updated on 2024-06-05
---



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Messaging](/document/server-docs/im-v1/introduction)[Message card](/document/server-docs/im-v1/message-card/overview)

Send message cards that are only visible to certain people

# Send message cards that are only visible to certain people

Last updated on 2024-06-05

The contents of this article

Scenarios

Request

Request header

Request body

Request body example

Response

Response body

Response body example

Error code

Request body demo

# Send message cards that are only visible to certain people

Sends a message card that is visible only to a specified user in a group chat.The "Only visible to you" sign will be displayed on the card.  


![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

## Scenarios

A temporary message card is mostly used in the intermediate state of interaction between users and bots in group chats. For example, in a group chat, a user needs to use a to-do bot to create a reminder, and the bot sends an interactive message card in which the user can set the reminder date and reminder content. This card is visible to all members of the group before this card is set as a temporary card. That is, the interaction between the user and the bot is visible to the group. After this card is set as a temporary card, only the user can view the interaction process, and other members in the group can only view the reminder card that has been set by the user.  
  
A temporary message card can reduce the disturbance of the message to irrelevant users in the group chat and reduce the noise caused by group messages.

You must [enable the bot](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability), and the bot must be in the chat group.

  * A temporary message card is visible only to the user who triggers the temporary message card.
  * A temporary message card cannot be forwarded.
  * A temporary message card can only be used in the group chat.
  * A temporary message card is visible only when the user has logged in to Lark.
  * The [Presentation capabilities](/document/ukTMukTMukTM/uEjNwUjLxYDM14SM2ATN) and [interaction capabilities](/document/ukTMukTMukTM/uYjNwUjL2YDM14iN2ATN) of a temporary message card are the same as those of a message card.



## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/ephemeral/v1/send  
  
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
chat_id| string| Yes| ID of the group where you need to send the temporary message. The ID can be obtained by receiving pushed events.| oc_5ad573a6411d72b8305fda3a9c15c70e  
open_id   
user_id   
email   
| string| Yes| Specifies the user to whom you need to send the temporary message card. After you specify the user, the temporary message card is invisible to other members of the group. You only need to specify one of the open_id, email, and user_id parameters of the user. Open ID is recommended here. For details, refer to [How to get Open ID?](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-openid) The server reads the parameters in the following sequence: **open_id** > **user_id** > **email**|  ou_5ad573a6411d72b8305fda3a9c15c70e  
msg_type| string| Yes| Message type, always "interactive"| interactive  
card| object| Yes| Message card description. For more information, see [Basic structure](/document/ukTMukTMukTM/uEjNwUjLxYDM14SM2ATN)|   
  
### Request body example
    
    
    {
    
       "chat_id": "oc_xxxxxxxxxxxx",
    
       "open_id": "ou_xxxxxxxxxxxx",
    
       "msg_type": "interactive",
    
       "card": {
    
            // card content
    
        }
    
    }

## Response

### Response body

Parameter| Type| Description  
---|---|---  
code| int| Return code. A value other than 0 indicates failure.  
msg| string| Return code description  
data| -| -  
∟message_id| string| Message ID  
  
### Response body example
    
    
    {
    
        "code": 0,
    
        "data": {
    
            "message_id": "om_fd2057276f16243756ff8eb6fcd7b705"
    
        },
    
        "msg": "ok"
    
    }

### Error code

For details, refer to [Server-side error codes](/document/ukTMukTMukTM/ugjM14COyUjL4ITN).

### Request body demo
    
    
    {
    
    	 "open_id":"ou_515fbe9d04838174e2035f801453d07f",
    
    	 "chat_id":"oc_286e0a771a76d99f1ec72737ef92ee8d",
    
         "msg_type": "interactive",
    
         "card": {
    
            "elements": [
    
                {
    
                    "tag": "div",
    
                    "text": {
    
                        "tag": "plain_text",
    
                        "content": "Overflow and datePicker features"
    
                    },
    
                    "fields": [
    
                        {
    
                            "is_short": true,
    
                            "text": {
    
                                "tag": "lark_md",
    
                                "content": "**Component:**\noverflow & datePicker"
    
                            }
    
                        },
    
                        {
    
                            "is_short": false,
    
                            "text": {
    
                                "tag": "lark_md",
    
                                "content": "**Feature points:**\n"
    
                            }
    
                        }
    
                    ]
    
                },
    
                {
    
                    "tag": "hr"
    
                },
    
                {
    
                    "tag": "action",
    
                    "actions": [
    
                        {
    
                            "tag": "overflow",
    
                            "confirm": {
    
                                "title": {
    
                                    "tag": "plain_text",
    
                                    "content": "Please check"
    
                                },
    
                                "text": {
    
                                    "tag": "plain_text",
    
                                    "content": "Redirection method"
    
                                }
    
                            },
    
                            "options": [
    
                                {
    
                                    "text": {
    
                                        "tag": "plain_text",
    
                                        "content": "Multi-end redirection"
    
                                    },
    
                                    "multi_url": {
    
                                        "url": "https://www.baidu.com",
    
                                        "android_url": "https://developer.android.com/",
    
                                        "ios_url": "https://developer.apple.com/",
    
                                        "pc_url": "https://www.windows.com"
    
                                    },
    
                                    "value": "james"
    
                                },
    
                                {
    
                                    "text": {
    
                                        "tag": "plain_text",
    
                                        "content": "Specify redirection"
    
                                    },
    
                                    "url": "https://www.baidu.com"
    
                                },
    
                                {
    
                                    "text": {
    
                                        "tag": "plain_text",
    
                                        "content": "Text content"
    
                                    },
    
                                    "value": "joy"
    
                                },
    
                                {
    
                                    "text": {
    
                                        "tag": "plain_text",
    
                                        "i18n": {
    
                                            "zh_cn": "中文文本-james",
    
                                            "en_us": "English text-james",
    
                                            "ja_jp": "日本語文案-james"
    
                                        }
    
                                    },
    
                                    "value": "james"
    
                                }
    
                            ]
    
                        },
    
                        {
    
                            "tag": "date_picker",
    
                            "placeholder": {
    
                                "tag": "plain_text",
    
                                "content": "Select a date (with the Confirm button)"
    
                            },
    
                            "confirm": {
    
                                "title": {
    
                                    "tag": "plain_text",
    
                                    "content": "Please check"
    
                                },
    
                                "text": {
    
                                    "tag": "plain_text",
    
                                    "content": "Redirection method"
    
                                }
    
                            }
    
                        },
    
                        {
    
                            "tag": "date_picker",
    
                            "placeholder": {
    
                                "tag": "plain_text",
    
                                "content": "Select a date"
    
                            },
    
                            "initial_date": "2002-2-22"
    
                        },
    
                        {
    
                            "tag": "picker_time",
    
                            "placeholder": {
    
                                "tag": "plain_text",
    
                                "content": "Select a date (with the Confirm button)"
    
                            },
    
                            "confirm": {
    
                                "title": {
    
                                    "tag": "plain_text",
    
                                    "content": "Please check"
    
                                },
    
                                "text": {
    
                                    "tag": "plain_text",
    
                                    "content": "Redirection method"
    
                                }
    
                            }
    
                        },
    
                        {
    
                            "tag": "picker_time",
    
                            "placeholder": {
    
                                "tag": "plain_text",
    
                                "content": "Select a date"
    
                            },
    
                            "initial_time": "19:09"
    
                        },
    
                        {
    
                            "tag": "picker_datetime",
    
                            "placeholder": {
    
                                "tag": "plain_text",
    
                                "content": "Select a date (with the Confirm button)"
    
                            },
    
                            "confirm": {
    
                                "title": {
    
                                    "tag": "plain_text",
    
                                    "content": "Please check"
    
                                },
    
                                "text": {
    
                                    "tag": "plain_text",
    
                                    "content": "Redirection method"
    
                                }
    
                            }
    
                        },
    
                        {
    
                            "tag": "picker_datetime",
    
                            "placeholder": {
    
                                "tag": "plain_text",
    
                                "content": "Select a date"
    
                            },
    
                            "initial_datetime": "2002-2-22 18:00"
    
                        }
    
                    ]
    
                }
    
            ]
    
        }
    
     }

[Previous:Delay update message card](/document/server-docs/im-v1/message-card/delay-update-message-card)[Next:Delete message cards that are only visible to certain people](/document/server-docs/im-v1/message-card/delete-message-cards-that-are-only-visible-to-certain-people)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Scenarios

Request

Request header

Request body

Request body example

Response

Response body

Response body example

Error code

Request body demo

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=db06f555-9662-418f-97fd-86893d44c3a2&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=c74211f9-a2ec-4810-9ade-355ed65f40d1&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fim-v1%2Fmessage-card%2Fsend-message-cards-that-are-only-visible-to-certain-people&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=db06f555-9662-418f-97fd-86893d44c3a2&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=c74211f9-a2ec-4810-9ade-355ed65f40d1&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fim-v1%2Fmessage-card%2Fsend-message-cards-that-are-only-visible-to-certain-people&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
