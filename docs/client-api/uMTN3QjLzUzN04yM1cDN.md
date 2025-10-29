---
title: chooseChat
url: https://open.larksuite.com/document/uYjL24iN/uMTN3QjLzUzN04yM1cDN
section: client-api
last_updated: Last updated on 2024-03-20
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

Search content

Web app/Gadget API

[JSAPI Overview](/document/client-docs/h5/)

[Gadget API list (Not Recommended)](/document/uYjL24iN/ucjL34yN/gadget-api-list)

[Example Code](/document/client-docs/example-code)

[API Overview](/document/client-docs/gadget/-web-app-api/api-overview)

[API Scopes](/document/client-docs/gadget/-web-app-api/api-scopes)

[Standard Object Input](/document/client-docs/gadget/-web-app-api/standard-object-input)

[Version compatibility](/document/client-docs/gadget/-web-app-api/version-compatibility)

[Errno](/document/client-docs/gadget/-web-app-api/errno)

Open Ability

authentication

Login

UserInfo

Chat

[enterChat](/document/client-docs/gadget/-web-app-api/open-ability/chat/enterchat)

[toggleChat](/document/client-docs/gadget/-web-app-api/open-ability/chat/toggleChat)

[chooseChat](/document/client-docs/gadget/-web-app-api/open-ability/chat/choosechat)

[getChatInfo](/document/client-docs/gadget/-web-app-api/open-ability/chat/getchatinfo)

[getBlockActionSourceDetail](/document/client-docs/gadget/-web-app-api/open-ability/chat/getBlockActionSourceDetail)

[enterBot](/document/client-docs/gadget/-web-app-api/open-ability/chat/enterbot)

[sendMessageCard](/document/client-docs/gadget/-web-app-api/open-ability/chat/sendmessagecard)

[onChatBadgeChange](/document/client-docs/gadget/-web-app-api/open-ability/chat/onchatbadgechange)

[offChatBadgeChange](/document/client-docs/gadget/-web-app-api/open-ability/chat/offchatbadgechange)

Contact

Setting

Share

Authorize

Lark Launch Parameters

Security Code Verify

System Authentication

Watermark

Mail

Interface

Device

File

Media

Navigation

Network

Location

Cache

TTML

Update

Docs Add-ons

Base Extension

Blocks

Gadget Basic Components (Not Recommended)

Deprecated Version (Not Recommended)

[Client API](/document/client-docs/h5/)[Web app/Gadget API](/document/client-docs/h5/)[Open Ability](/document/uYjL24iN/uQjMuQjMuQjM/authentication/h5sdkconfig)[Chat](/document/client-docs/gadget/-web-app-api/open-ability/chat/enterchat)

chooseChat

# chooseChat

Last updated on 2024-03-20

The contents of this article

Instructions

Support

Input

Output

Sample code

Error code

# chooseChat(Object object)

chooseChat(Object object) is used to open the select session in the user's session list.

## Instructions

  * Before the gadget calls this API, you need to make sure that [requestAccess](/document/uYjL24iN/uUzMuUzMuUzM/requestaccess) has been called ( if you want to be compatible with Lark V6.9.0 and below, you can use [login](/document/uYjL24iN/uYzMuYzMuYzM) ).
  * Web app need to call this API after [authentication](/document/uYjL24iN/uEzM4YjLxMDO24SMzgjN).



## Support

This API supports calls from gadget and web app, with the corresponding client version support shown below.

App capability| Android| iOS| PC| Preview  
---|---|---|---|---  
  
Gadget

| 

V3.1.0+

| 

V3.1.0+

| 

V3.1.0+

| 

Preview  
  
Web app

| 

V3.44.0+

| 

V3.44.0+

| 

V3.44.0+

| 

Preview  
  
## Input

This API inherits the [Standard object input](/document/uYjL24iN/ukzNy4SO3IjL5cjM) and has the following extended properties.

Name |  Data type |  Required |  Default value |  Description   
---|---|---|---|---  
  
allowCreateGroup

| 

boolean

| 

No

| 

true

| 

Whether to allow creating a group and forwarding within the selected conversation list. Possible values:

  * true: allow
  * false: disallow



 **Note** : This capability is supported starting from version V5.28 of Lark PC.  
  
multiSelect

| 

boolean

| 

No

| 

false

| 

Whether to allow multiple selection. When the value is true, multiple conversations can be selected in the conversation list (up to a maximum of 10). Possible values:

  * true: allow
  * false: disallow

  
  
ignoreSelf

| 

boolean

| 

No

| 

false

| 

Whether to filter self-chat out of the chat list. Possible values:

  * true: filter
  * false: don't filter

  
  
ignoreBot

| 

boolean

| 

No

| 

false

| 

Whether to filter out bots in the conversation list. Possible values:

  * true: filter
  * false: don't filter



 **Note** :

  * Android, iOS: This capability is supported in Lark [V3.9.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later versions.
  * PC: Not supported at the moment.

  
  
selectType

| 

number

| 

No

| 

0

| 

Selection mode. Possible values:

  * `0`: Select single chat or group chat
  * `1`: Select only group chat
  * `2`: Select only single chat (When this mode is enabled, allowCreateGroup will not take effect)

  
  
confirmTitle

| 

string

| 

No

| 

Chosen

| 

The title name of the confirmation dialog box displayed after selecting a conversation. Example value: "Selected".  
  
confirmText

| 

string

| 

No

| 

Send

| 

The confirmation button text in the confirmation dialog box displayed after selecting a conversation.

 **Note** : This capability is supported in Lark [V5.31.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later versions.  
  
confirmDesc

| 

string

| 

No

| | 

The description in the confirmation dialog box displayed after selecting a conversation. When this field is empty, the interface will not display the description box.  
  
externalChat

| 

boolean

| 

No

| 

true

| 

Whether the selected conversation includes external conversations. Possible values:

  * true: include
  * false: don't include



 **Note** : This capability is supported in Lark [V3.30.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later versions.  
  
showMessageInput

| 

boolean

| 

No

| 

false

| 

Whether to display the message input box in the confirmation dialog box after selecting a conversation. Possible values:

  * true: display
  * false: don't display



 **Note** : This capability is supported in Lark [V4.10.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later versions.  
  
## Output

This API inherits [Standard object output](/document/uYjL24iN/ukzNy4SO3IjL5cjM#8c92acb8), the extended properties of the returned `success` object are as follows.

Name |  Data type |  Description   
---|---|---  
  
data

| 

object[]

| 

Chat selection list.  
  
∟ id

| 

string

| 

Chat ID (chat_id). See [Group ID description](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-id-description) for details.  
  
∟ chatType

| 

number

| 

Chat type. Possible values:

  * `0`: Private chat
  * `1`: Group chat

  
  
∟ userType

| 

number

| 

Private chat type, this parameter will be returned only when `chatType` is `0`. Possible values:

  * `0`: user
  * `1`: bot

  
  
∟ avatarUrls

| 

string[]

| 

An array of profile photo urls of members in the chat, with different image resolutions.

 **Permission requirement** :

Read group messages

 **Note** :

  * Android and iOS: Lark [V3.9.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and above versions support this output field.
  * PC: Lark [V3.17.2](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and above versions support this output field.

  
  
∟ name

| 

string

| 

Chat name.

 **Permission requirement** :

Read group messages

 **Note** :

  * Android and iOS: Supported by Lark [V3.9.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and above.
  * PC: Supported by Lark [V3.17.2](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and above.

  
  
∟ i18nNames

| 

object

| 

Internationalized chat name.

 **Permission requirement** :

Read group messages

 **Note** :

  * Android and iOS: Lark [V3.9.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and above versions support this output field.
  * PC: Lark [V3.17.2](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and above versions support this output field.

  
  
∟ zh_cn

| 

string

| 

Chinese name, which may be empty.  
  
∟ en_us

| 

string

| 

English name, which may be empty.  
  
∟ ja_jp

| 

string

| 

Japanese name, which may be empty.  
  
message

| 

string

| 

The message entered by the user will be output only when the input field `showMessageInput` is `true`.

 **Note** : Lark [V4.10.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and above versions support this output field.  
  
## Sample code

Example call:

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget

Preview web app
    
    
    tt.chooseChat({
    
        allowCreateGroup: true,
    
        multiSelect: true,
    
        ignoreSelf: false,
    
        ignoreBot: false,
    
        selectType: 0,
    
        confirmTitle: "Confirmation",
    
        confirmDesc: "Confirm to send?",
    
        externalChat: true,
    
        showMessageInput: true,
    
        success(res) {
    
          console.log(JSON.stringify(res));
    
        },
    
        fail(res) {
    
          console.log(`chooseChat fail: ${JSON.stringify(res)}`);
    
        }
    
    });

Sample return object for `success`:
    
    
    {
    
        "errMsg": "chooseChat:ok",
    
        "message": "",
    
        "data": [
    
            {
    
                "name": "Lark Team",
    
                "i18nNames": {
    
                    "en_us": "Lark Team",
    
                    "zh_cn": "Lark团队",
    
                    "ja_jp": "Lark チーム"
    
                },
    
                "id": "oc_a88923604e75701a65980f8d1a1dxxxx",
    
                "avatarUrls": [
    
                    "https://s3-imfile.feishucdn.com/static-resource/v1/v2_d6e145c6-f7bb-492b-9743-5a0d1d6843eg~?image_size=72x72&cut_type=&quality=&format=png&sticker_format=.webp",
    
                    "https://s1-imfile.feishucdn.com/static-resource/v1/v2_d6e145c6-f7bb-492b-9743-5a0d1d6843eg~?image_size=240x240&cut_type=&quality=&format=png&sticker_format=.webp",
    
                    "https://s3-imfile.feishucdn.com/static-resource/v1/v2_d6e145c6-f7bb-492b-9743-5a0d1d6843eg~?image_size=noop&cut_type=&quality=&format=png&sticker_format=.webp",
    
                    "https://s1-imfile.feishucdn.com/static-resource/v1/v2_d6e145c6-f7bb-492b-9743-5a0d1d6843eg~?image_size=640x640&cut_type=&quality=&format=png&sticker_format=.webp"
    
                ],
    
                "chatType": 0,
    
                "userType": 1
    
            }
    
        ]
    
    }

## Error code

The `fail` return object may contain the errno attribute, indicating the error code. For detailed descriptions of errno error codes and a list of common error codes, see [Errno](/document/uYjL24iN/uAjMuAjMuAjM/errno).

[Previous:toggleChat](/document/client-docs/gadget/-web-app-api/open-ability/chat/toggleChat)[Next:getChatInfo](/document/client-docs/gadget/-web-app-api/open-ability/chat/getchatinfo)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Instructions

Support

Input

Output

Sample code

Error code

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=70c05ec0-edc7-4157-8fce-def2317e79f4&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=a926600a-5ec5-4dfb-b7fb-c0c005e1d20d&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuMTN3QjLzUzN04yM1cDN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=70c05ec0-edc7-4157-8fce-def2317e79f4&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=a926600a-5ec5-4dfb-b7fb-c0c005e1d20d&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuMTN3QjLzUzN04yM1cDN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
