---
title: getChatInfo
url: https://open.larksuite.com/document/uYjL24iN/uEDN2UjLxQjN14SM0YTN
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

getChatInfo

# getChatInfo

Last updated on 2024-03-20

The contents of this article

Support

Input

Output

Sample code

# getChatInfo(Object object)

Obtains the information of a chat

Before the gadget calls this API, you need to make sure that [requestAccess](/document/uYjL24iN/uUzMuUzMuUzM/requestaccess) has been called ( if you want to be compatible with Lark V6.9.0 and below, you can use [login](/document/uYjL24iN/uYzMuYzMuYzM) )

## Support

App capability| Android| iOS| PC| Preview  
---|---|---|---|---  
  
Gadget

| 

V3.10.0+

| 

V3.10.0+

| 

V3.10.0+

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

Inherits [standard object input](/document/uYjL24iN/ukzNy4SO3IjL5cjM), and has the following extension properties:

Name |  Data type |  Required |  Default value |  Description   
---|---|---|---|---  
  
openChatId

| 

string

| 

Yes

| | 

[open_chat_id](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-id-description) of the chat whose information is to be obtained

 **Example value** : oc_1965ed81fc91d3b73d68c4ca4cfc110a  
  
chatType

| 

number

| 

Yes

| | 

Chat type

 **Example value** : 0

 **Valid values** :

  * `0`: Private chat
  * `1`: Group chat

  
  
userType

| 

number

| 

No

| | 

User type in the private chat

 **Example value** : 0

 **Valid values** :

  * `0`: User
  * `1`: Bot



This parameter is required when chatType is 0  
  
## Output

Extension properties of the object returned in `success`:

Name |  Data type |  Description   
---|---|---  
  
i18nNames

| 

object

| 

Internationalized chat name (may be empty)

 **Permission requirement** :

Read group messages  
  
∟ zh_cn

| 

string

| 

Chinese name, which may be empty  
  
∟ en_us

| 

string

| 

English name, which may be empty  
  
∟ ja_jp

| 

string

| 

Japanese name, which may be empty  
  
name

| 

string

| 

Chat name

 **Permission requirement** :

Read group messages  
  
avatarUrls

| 

string[]

| 

An array of profile photo URLs of members in the chat, with different image resolutions

 **Permission requirement** :

Read group messages  
  
atCount

| 

number

| 

Number of @mentions received

 **Permission requirement** :

Read group messages

Supported by Lark [V3.12.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later  
  
badge

| 

number

| 

Number of unread messages

 **Permission requirement** :

Read group messages  
  
## Sample code
    
    
    tt.getChatInfo(
    
      {
    
        openChatId: 'oc_1965ed81fc91d3b73d68c4ca4cfc110a',
    
        chatType:  0,
    
        userType:  0,
    
        success (res) {
    
            console.log(JSON.stringify(res));
    
        },
    
        fail (res) {
    
            console.log(`getChatInfo fail:${JSON.stringify(res)}`);
    
        }
    
      }
    
    )

Sample return object for `success`:
    
    
    {
    
      "atCount": 0,
    
      "avatarUrls": [
    
        "https://s3-imfile.feishucdn.com/static-resource/v1/f8836d60-07cb-4fd4-92ce-01e54952f79g~?image_size=72x72&cut_type=&quality=&format=png&sticker_format=.webp",
    
        "https://s3-imfile.feishucdn.com/static-resource/v1/f8836d60-07cb-4fd4-92ce-01e54952f79g~?image_size=240x240&cut_type=&quality=&format=png&sticker_format=.webp",
    
        "https://s3-imfile.feishucdn.com/static-resource/v1/f8836d60-07cb-4fd4-92ce-01e54952f79g~?image_size=noop&cut_type=&quality=&format=png&sticker_format=.webp",
    
        "https://s3-imfile.feishucdn.com/static-resource/v1/f8836d60-07cb-4fd4-92ce-01e54952f79g~?image_size=640x640&cut_type=&quality=&format=png&sticker_format=.webp"
    
      ],
    
      "badge": 0,
    
      "i18nNames": {
    
        "en_us": "Lark meeting",
    
        "zh_cn": "Lark会议"
    
      },
    
      "name": "Lark meeting",
    
      "errMsg": "getChatInfo:ok"
    
    }

(keywords：chatid, chat_id, chat id)

[Previous:chooseChat](/document/client-docs/gadget/-web-app-api/open-ability/chat/choosechat)[Next:getBlockActionSourceDetail](/document/client-docs/gadget/-web-app-api/open-ability/chat/getBlockActionSourceDetail)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Support

Input

Output

Sample code

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=9ee51e1a-bf4c-440c-be62-c80e6cc1ee8a&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=9017d060-0b87-4f0a-b9a8-13b885692a9c&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuEDN2UjLxQjN14SM0YTN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=9ee51e1a-bf4c-440c-be62-c80e6cc1ee8a&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=9017d060-0b87-4f0a-b9a8-13b885692a9c&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuEDN2UjLxQjN14SM0YTN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
