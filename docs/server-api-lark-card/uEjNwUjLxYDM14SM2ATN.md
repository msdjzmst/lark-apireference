---
title: Understand the card structure
url: https://open.larksuite.com/document/ukTMukTMukTM/uEjNwUjLxYDM14SM2ATN
section: server-api-lark-card
last_updated: Last updated on 2024-07-24
---



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

[Developer Guides](/document/client-docs/intro)[Message cards](/document/common-capabilities/message-card/introduction-of-message-cards)[Build card content](/document/common-capabilities/message-card/getting-started/card-structure/card-content)

Understand the card structure

# Understand the card structure

Last updated on 2024-07-24

The contents of this article

Parameter Description

Card example

# Understand the card structure

Lark open platform defines structured components and styles for message cards. You can define beautifully styled and interactive card content through JSON description. In the JSON description of the message card, it mainly consists of the card title `header`, card content `elements|i18n_elements`, card attribute `config` and card jump link`card_link` consists of four parameters. This article mainly introduces the parameter information used to define the card structure.

## Parameter Description

The parameters included in the message card JSON description are as follows:

Parameters| Required| Example value| Description  
---|---|---|---  
  
header

| 

No

| 
    
    
    {
    
         "header": {
    
             "title": {
    
                 "tag": "plain_text",
    
                 "content": "This is header"
    
             },
    
             "template": "red"
    
         }
    
    }

| 

Used to configure the title of the card. For details on the title component, see [title](/document/ukTMukTMukTM/ukTNwUjL5UDM14SO1ATN).  
  
elements  
i18n_elements

| 

Yes

| 
    
    
    {
    
         "elements": [
    
             {
    
                 "tag": "div",
    
                 "text": {
    
                     "tag": "lark_md",
    
                     "content": "**🗳Work order source:**\nReport for repair"
    
                 }
    
             },
    
             {
    
                 "tag": "div",
    
                 "text": {
    
                     "content": "This is a normal text😄",
    
                     "tag": "plain_text"
    
                 }
    
             },
    
             {
    
                 "tag": "hr"
    
             },
    
             {
    
                 "tag": "img",
    
                 "img_key": "img_v2_041b28e3-5680-48c2-9af2-497ace79333g",
    
                 "alt": {
    
                     "tag": "plain_text",
    
                     "content": ""
    
                 },
    
                 "mode": "fit_horizontal",
    
                 "preview": true
    
             },
    
             {
    
                 "tag": "markdown",
    
                 "content": "markdown text"
    
             },
    
             {
    
                 "tag": "note",
    
                 "elements": [
    
                     {
    
                         "tag": "plain_text",
    
                         "content": "Remarks information"
    
                     }
    
                 ]
    
             },
    
             {
    
                 "tag": "column_set",
    
                 "flex_mode": "none",
    
                 "background_style": "grey",
    
                 "columns": [
    
                     {
    
                         "tag": "column",
    
                         "width": "weighted",
    
                         "weight": 1,
    
                         "vertical_align": "top",
    
                         "elements": []
    
                     }
    
                 ]
    
             }
    
         ]
    
    }

| 

The main content of the card supports multi-language configuration. If you need to configure a multi-language environment, you need to replace `elements` with `i18n_elements`, and you also need to configure the card title in multiple languages at the same time. For details, see [Configure Card Multilingual Content](/document/ukTMukTMukTM/uYzM3QjL2MzN04iNzcDN/configure-multilingual-content).

In the body content of the card, the following attributes are supported:  
  
config

| 

No

| 
    
    
    {
    
         "config": {
    
             "enable_forward": true,
    
             "update_multi":true
    
         }
    
    }

| 

Used to configure the properties of the card, including whether it is allowed to be forwarded, whether it is a shared card, etc. For details, see [Configuring Card Properties](/document/ukTMukTMukTM/uAjNwUjLwYDM14CM2ATN).  
  
card_link

| 

No

| 
    
    
    {
    
       "card_link": {
    
           "url": "https://www.baidu.com",
    
           "android_url": "https://developer.android.com/",
    
           "ios_url": "https://developer.apple.com/",
    
           "pc_url": "https://www.windows.com"
    
       }
    
    }

| 

Used to specify the jump link of the entire card. See [Message card jump link](/document/ukTMukTMukTM/uYzM3QjL2MzN04iNzcDN/component-list/common-components-and-elements#2bd83f48) for details.  
  
## Card example

A sample message card JSON configuration containing the `header`, `elements`, `config` and `card_link` parameters is provided below.

 __

The following configurations are examples only. During actual use, attention should be paid to modifying the content to actual values. For example, the`img_key` field of the image element.
    
    
    {
    
       "config": {
    
         "enable_forward": true
    
       },
    
       "card_link": {
    
         "url": "https://www.baidu.com",
    
         "android_url": "https://developer.android.com/",
    
         "ios_url": "https://developer.apple.com/",
    
         "pc_url": "https://www.windows.com"
    
       },
    
       "header": {
    
         "title": {
    
           "tag": "plain_text",
    
           "content": "Title"
    
         },
    
         "template": "blue"
    
       },
    
       "elements": [
    
         {
    
           "tag": "div",
    
           "text": {
    
             "tag": "plain_text",
    
             "content": "This is a text."
    
           }
    
         },
    
         {
    
           "tag": "note",
    
           "elements": [
    
             {
    
               "tag": "img",
    
               "img_key": "img_v2_041b28e3-5680-48c2-9af2-497ac1234",
    
               "alt": {
    
                 "tag": "plain_text",
    
                 "content": ""
    
               }
    
             },
    
             {
    
               "tag": "plain_text",
    
               "content": "Click on the card to jump"
    
             }
    
           ]
    
         }
    
       ]
    
    }

The corresponding card content is shown below:

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

[Previous:Configure multi-language content](/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/configure-multi-language-content)[Next:Create message card](/document/ukTMukTMukTM/uYzM3QjL2MzN04iNzcDN/create-message-card)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Parameter Description

Card example

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=e300f4af-2ce5-49d1-a929-46346f36bff7&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=28ac3904-0639-4473-a0a9-fb1dc6893292&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FukTMukTMukTM%2FuEjNwUjLxYDM14SM2ATN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=e300f4af-2ce5-49d1-a929-46346f36bff7&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=28ac3904-0639-4473-a0a9-fb1dc6893292&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FukTMukTMukTM%2FuEjNwUjLxYDM14SM2ATN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
