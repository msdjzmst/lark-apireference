---
title: Resource introduction
url: https://open.larksuite.com/document/server-docs/im-v1/message-card/overview
section: server-api-lark-card
last_updated: Last updated on 2024-06-05
---



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Messaging](/document/server-docs/im-v1/introduction)[Message card](/document/server-docs/im-v1/message-card/overview)

Resource introduction

# Resource introduction

Last updated on 2024-06-05

The contents of this article

Resource definition

Field description

Data example

Example of sending a message card

Preview a card

# Resource introduction

## Resource definition

Lark message cards are messages containing rich text, images, and interactive components.With message cards, you can:

  * Use the rich text style and image-text layout modules to send exquisite cards, such as eye-catching notifications and article lists with images and texts. In this way, it's easier for users to catch important information.
  * Submit information with just one click on the card with the interactive components. In this way, users can perform system actions such as OA approval, vote statistics, and alarm processing in the chat window.



  
No client-side development experience is required to realize the above functions. Lark defines structured components and styles for card messages. Users can build exquisite and interactive message cards through JSON description on the server. For more information, see [Introduction to message cards>>](/document/ukTMukTMukTM/uczM3QjL3MzN04yNzcDN).

## Field description

Parameter| Type| Required| Description  
---|---|---|---  
  
content

| 

string

| 

Yes

| 

Message content. The data is the card structure in JSON format and is converted into String. For the description of each field of the card structure, please refer to [Card Structure Introduction](/document/ukTMukTMukTM/uEjNwUjLxYDM14SM2ATN)  
  
### Data example

The following sample code can be copied to the [message card builder](https://open.larksuite.com/tool/cardbuilder?from=howtoguide) for editing.
    
    
    {
    
      "config": {
    
        "wide_screen_mode": true
    
      },
    
      "header": {
    
        "title": {
    
          "tag": "plain_text",
    
          "content": "A leave request requires your approval"
    
        }
    
      },
    
      "elements": [
    
        {
    
          "tag": "div",
    
          "fields": [
    
            {
    
              "is_short": true,
    
              "text": {
    
                "tag": "lark_md",
    
                "content": "**Applicant**\nWang Xiaolei"
    
              }
    
            },
    
            {
    
              "is_short": true,
    
              "text": {
    
                "tag": "lark_md",
    
                "content": "**Leave type:**\nAnnual leave"
    
              }
    
            },
    
            {
    
              "is_short": false,
    
              "text": {
    
                "tag": "lark_md",
    
                "content": ""
    
              }
    
            },
    
            {
    
              "is_short": false,
    
              "text": {
    
                "tag": "lark_md",
    
                "content": "**Duration:**\nFrom 2020-4-8 to 2020-4-10 (3 days in total)"
    
              }
    
            },
    
            {
    
              "is_short": false,
    
              "text": {
    
                "tag": "lark_md",
    
                "content": ""
    
              }
    
            },
    
            {
    
              "is_short": true,
    
              "text": {
    
                "tag": "lark_md",
    
                "content": "**Notes**\nReturn to hometown for a family emergency"
    
              }
    
            }
    
          ]
    
        },
    
        {
    
          "tag": "hr"
    
        },
    
        {
    
          "tag": "action",
    
          "layout": "bisected",
    
          "actions": [
    
            {
    
              "tag": "button",
    
              "text": {
    
                "tag": "plain_text",
    
                "content": "Approve"
    
              },
    
              "type": "primary",
    
              "value": {
    
                "chosen": "approve"
    
              }
    
            },
    
            {
    
              "tag": "button",
    
              "text": {
    
                "tag": "plain_text",
    
                "content": "Reject"
    
              },
    
              "type": "primary",
    
              "value": {
    
                "chosen": "decline"
    
              }
    
            }
    
          ]
    
        }
    
      ]
    
    }

### Example of sending a message card

To send the approved message card shown in the preceding figure to a group, you can call the [Send a message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/create) API. The cURL sample code is as follows:
    
    
    curl --location --request POST 'https://open.larksuite.com/open-apis/im/v1/messages?receive_id_type=chat_id' \
    
    --header 'Authorization: Bearer t-XXX' \
    
    --header 'Content-Type: application/json; charset=utf-8' \
    
    --data-raw '{
    
        "receive_id": "oc_84983ff6516d731e5b5f68d4ea2e1da5",
    
        "content": "{\"config\":{\"wide_screen_mode\":true},\"header\":{\"title\":{\"tag\":\"plain_text\",\"content\":\"A leave request requires your approval\"}},\"elements\":[{\"tag\":\"div\",\"fields\":[{\"is_short\":true,\"text\":{\"tag\":\"lark_md\",\"content\":\"**Applicant**\\nWang Xiaolei\"}},{\"is_short\":true,\"text\":{\"tag\":\"lark_md\",\"content\":\"**Leave type:**\\nAnnual leave\"}},{\"is_short\":false,\"text\":{\"tag\":\"lark_md\",\"content\":\"\"}},{\"is_short\":false,\"text\":{\"tag\":\"lark_md\",\"content\":\"**Time:**\\nApril 8, 2020 to April 10, 2020 (3 days)\"}},{\"is_short\":false,\"text\":{\"tag\":\"lark_md\",\"content\":\"\"}},{\"is_short\":true,\"text\":{\"tag\":\"lark_md\",\"content\":\"**Notes**\\nReturn to hometown for a family emergency\"}}]},{\"tag\":\"hr\"},{\"tag\":\"action\",\"layout\":\"bisected\",\"actions\":[{\"tag\":\"button\",\"text\":{\"tag\":\"plain_text\",\"content\":\"Approve\"},\"type\":\"primary\",\"value\":{\"chosen\":\"approve\"}},{\"tag\":\"button\",\"text\":{\"tag\":\"plain_text\",\"content\":\"Reject\"},\"type\":\"primary\",\"value\":{\"chosen\":\"decline\"}}]}]}",
    
        "msg_type": "interactive"
    
    }'

### Preview a card

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

[Previous:Get pins in group](/document/server-docs/im-v1/pin/list)[Next:Update the message card sent by the app](/document/server-docs/im-v1/message-card/patch)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Resource definition

Field description

Data example

Example of sending a message card

Preview a card

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=2fa675e5-172e-44f5-993a-55216ea9f403&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=1a548d19-0950-4459-b9c2-ee276fc7110d&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fim-v1%2Fmessage-card%2Foverview&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=2fa675e5-172e-44f5-993a-55216ea9f403&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=1a548d19-0950-4459-b9c2-ee276fc7110d&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fim-v1%2Fmessage-card%2Foverview&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
