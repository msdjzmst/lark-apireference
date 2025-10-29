---
title: FAQs
url: https://open.larksuite.com/document/server-docs/im-v1/faq
section: server-api-messaging
last_updated: Last updated on 2024-06-05
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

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

[Server API](/document/server-docs/getting-started/getting-started)[Messaging](/document/server-docs/im-v1/introduction)

FAQs

# FAQs

Last updated on 2024-06-05

The contents of this article

Notes before development

ID

Bot

Message

Message card

Group

Event

Troubleshooting

Others

# FAQs

This article lists the problems that users may encounter when using the 「Messages and Groups」 APIs to help you solve problems quickly.

## Notes before development

 **Q: How should I use Lark OpenAPI?**

Lark OpenAPI relies on RESTful APIs to provide services, please refer to [How to call server-side APIs](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM).  
  
  


 **Q: What are the differences between a company custom app and a store app (ISV app)?**

  * A company custom app can be used only by users within the same tenant, which is recommended for a company to meet all its needs.
  * A store app (ISV app) can be used by multiple tenants registered in the App Store. You need to make an application to create a store app. For details, refer to [Apply to become an ISV](https://open.larksuite.com/isv/).



 __

For different tenants with the same appID or clientID, different tenantKey are used to obtain tenantToken. botID is uniquely identified by using appID and tenantKey for different tenants.

For details about custom apps and store apps, refer to [Custom apps and store apps](/document/home/app-types-introduction/self-built-apps-and-store-apps).  
  
  
 **Q: How can I debug the codes before releasing them to the production environment?**

Lark OpenAPI relies on RESTful APIs to provide services. To make it easier for developers to debug and test APIs, Lark provides [API Explorer](https://open.larksuite.com/api-explorer) to debug the API. If the interface debugging is correct, the parameters are filled correctly.  
  
  


# ID

 **Q: How to obtain "App ID" and "App Secret" ?**

  1. Open the [Lark Open Platform homepage](https://open.larksuite.com/?lang=en-US), go to [Developer Console](https://open.larksuite.com/app?lang=en-US), and select your own bot.
  2. Click "Credentials & Basic Info" in the left navigation bar to view the app information.



![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  
  
  


 **Q: How to obtain a group ID (chat_id)?**

You can obtain chat_id by using the following open APIs:

  1. [Create a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/create)
  2. [Search for groups visible to a user or bot](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/search)



For details about the usage scenarios and steps of chat_id, refer to [Group ID description](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-id-description).

 __

The[Search for groups visible to a user or bot](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/search) API is applicable only to group chats.

  
  
  


# Bot

 **Q: Why can't I find my bot?**

After applying for a bot, you need to do the following to find your bot:

  1. Enable the bot capability.



Open the [Lark Open Platform homepage](https://open.larksuite.com/?lang=en-US), go to [Developer Console](https://open.larksuite.com/app?lang=en-US), and select your own bot app. Select Features > Bot in the left navigation bar, and then click "Enable bot".

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  2. Release the app, and then you can find it.



 __

Be sure to select the correct bot and environment (BOE/online/overseas).

  
  
  


 **Q: How can I configure the visibility of my bot (error message: the bot is invisible to the user)?**

Visibility of a bot can be configured when you release an app version on the console.

  1. Open the [Lark Open Platform homepage](https://open.larksuite.com/?lang=en-US), go to [Developer Console](https://open.larksuite.com/app?lang=en-US), and select your own bot.



![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  2. Select "Version Management & Release" from the left navigation bar, and then click "Create a version" in the upper right corner.



![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  3. Click "Edit" under "Availability" to edit the app visibility to a specific user.



![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  4. Click "Save" and "Submit for release". The visibility configuration takes effect immediately after the version is approved for release.  
  
  




 **Q: What is a Webhook custom rot? How can I use it to send messages?**

A **custom bot** in a group and the **bot app** developed by you are different in the following aspects:

  * A custom bot can only be used to automatically send notifications in a group chat. It is unable to reply to messages @mentioning it sent by users, or obtain any user or tenant information.

  * A custom bot can be used in an external group, while a bot app can be used only within an internal group.

  * For details about how to use a custom bot, refer to [Custom bot guide](/document/ukTMukTMukTM/ucTM5YjL3ETO24yNxkjN).

  * For usage scenarios of a bot, refer to the development tutorial in [Overview](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/introduction).  
  
  





 **Q: Why can't I see a chat box in my bot after I configure the bot in the Developer Console?**

Your app must be configured with an event callback URL before the dialog box will appear.

  
  
  


 **Q: How can I make a bot @mention a user (@mention all or @mention a specific user)?**

You can use the `at` tag in plain text messages (text), rich text messages (post), or message cards (interactive) to @mention a user.

Sample requests are shown below:  


 **(1) @mention specific users or @mention all in[plain text messages](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/create):**  


Sample code for `at` tag
    
    
    // @mention a specific user
    
    <at user_id="ou_xxx">Name</at> //You can fill in open_id, union_id or user_id to @mention a specific user.
    
    // @mention all
    
    <at user_id="all">Everyone</at>

Sample code for request `content`:
    
    
    {
    
    	"content": " {\"text\":\"<at user_id=\\\"ou_xxxxxxxx\\\">Tom</at> text content\"}"
    
    }

 **(2) @mention specific users or @mention all in[rich text messages](/document/uAjLw4CM/ukTMukTMukTM/im-v1/message/create_json#45e0953e):**  


Sample code for `at` tag
    
    
    // @mention a specific user
    
    {
    
    	"tag": "at",
    
    	"user_id": "ou_xxxxxxx",//You can fill in open_id, union_id or user_id to @mention a specific user.
    
    	"user_name": "tom"
    
    }
    
    // at everyone
    
    {
    
    	"tag": "at",
    
    	"user_id": "all",//Use "all" to @mention all.
    
    	"user_name": "all"
    
    }

Sample code for request `content`:
    
    
    {
    
      "zh_cn": {
    
        "title": "Title",
    
        "content": [
    
          [
    
            {
    
              "tag": "text",
    
              "text": "The first line:"
    
            },
    
            {
    
              "tag": "at",
    
              "user_id": "ou_xxxxxx",//You can fill in open_id, union_id or user_id to @mention a specific user.
    
              "user_name": "tom"
    
            }
    
          ],
    
          [
    
            {
    
              "tag": "text",
    
              "text": "The second line:"
    
            },
    
            {
    
              "tag": "at",
    
              "user_id": "all",
    
              "user_name": "all"//Use "all" to @mention all.
    
            }
    
          ]
    
        ]
    
      }
    
    }

 **(3) @mention specific users or @mention all in[message cards](/document/ukTMukTMukTM/uczM3QjL3MzN04yNzcDN):**  
You can use the @ tag of the [Markdown](/document/ukTMukTMukTM/uADOwUjLwgDM14CM4ATN) module to @mention users. Sample code:
    
    
    // @mention a specific user
    
    	<at id=ou_xxx></at> //Use open_id to @mention a specific user
    
    	<at id=b6xxxxg8></at> //Use user_id to @mention a specific user
    
    	<at email=test@email.com></at> //Use email to @mention a specific user
    
    // at everyone
    
    	<at id=all></at>

Sample code for request `content`:
    
    
    {
    
      "config": {
    
        "wide_screen_mode": true
    
      },
    
      "header": {
    
        "title": {
    
          "tag": "plain_text",
    
          "content": "Card title"
    
        },
    
        "template": "blue"
    
      },
    
      "elements": [
    
        {
    
          "tag": "div",
    
          "text": {
    
            "content": "@mention all<at id=all></at> \n@mention a specific user<at id=ou_xxxxxx></at>",
    
            "tag": "lark_md"
    
          }
    
        }
    
      ]
    
    }

 **Note:**

  * For custom bots, please refer to [Custom bot usage guide](/document/ukTMukTMukTM/ucTM5YjL3ETO24yNxkjN).
  * If the group owner enables the `"Only group owner and admin can @mention all"` permission, a bot can't @mention all if they are not the group owner or admin.



![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  
  
  


 **Q: Does the text parameter of the custom bot webhook request has a length requirement?**

We recommend that the length of a JSON string should not be more than 30 KB, the serialized Protobuf (pb) size should not be more than 100 KB, and the image size should be less than 10 MB.  
  
  


 **Q: Can I use the same custom bot in different groups?**

No. A custom bot can be used only in a single group.  
  
  


# Message

 **Q: Is there any size limit on a message to be sent?**

We recommend that the length of a JSON string should not be more than 30 KB, the serialized Protobuf (pb) size should not be more than 100 KB, and the image size should be less than 10 MB.  
  
  


 **Q: Can I change messages already pushed?**

  * Message card (Interactive) type messages: refer to the [Interaction module](/document/ukTMukTMukTM/uYjNwUjL2YDM14iN2ATN) documentation to see how to change

  * Text, rich text type messages: refer to [Edit message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/update) documentation




Other types of messages do not support changes yet.

  
  
  


 **Q: Are there any restrictions on images uploaded via APIs?**

  * Supported formats of images uploaded: JPEG, PNG, WEBP, GIF, TIFF, BMP, and ICO
  * Supported formats of output images: PNG, JPG, HEIC, WEBP, and WEBP
  * Resolution of images uploaded should be no more than 200 MB (width x height), and the image size should be no more than 150 MB.
  * Maximum size of profile photos uploaded: 4096 x 4096  
  
  




 **Q: Can I send messages to external contacts via APIs?**

Not supported.  
  
  


 **Q: How can I @mention all when sending messages?**

Refer to [Sent message content](/document/uAjLw4CM/ukTMukTMukTM/im-v1/message/create_json). Specify <at user_id="all"></at> to @mention all.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  
  
  


 **Q: Is idempotence supported for sending messages?**

Not supported.  
  
  


 **Q: Can I obtain the resource files in messages sent by others via the API for obtaining resource files in messages?**

Yes. You can obtain the resource files in any message visible to you.  
  
  


# Message card

 **Q: Can I send message cards to multiple people in batches?**

Yes. You can refer to the API [Send messages in batches](/document/ukTMukTMukTM/ucDO1EjL3gTNx4yN4UTM).  
Note:  


  * For the request parameters, the value of `msg_type` should be `interactive`, and `content` should be the `card:{}` object.
  * Message cards sent in batches do not support update and callback interaction.  
  
  




 **Q: Can I @mention a specific user in a message card?**

Yes. For the specific syntax, refer to [Use the markdown tag](/document/ukTMukTMukTM/uADOwUjLwgDM14CM4ATN).  
  
  


 **Q: What is the timeout interval of the message card callback?**

The callback timeout interval of the message card is **3 sec** , which cannot be changed. If a response can't be returned within 3 seconds, {} can be returned first, and the token in the callback can be used to [update the card asynchronously](/document/ukTMukTMukTM/uMDO1YjLzgTN24yM4UjN).  
  
  


# Group

 **Q: Can I search for external groups from the group list of a user?**

External groups can be searched via the [Search for groups visible to a user or bot]](/ssl:ttdoc/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/search) API, and cannot be searched via the 「 **Search for groups of a user** 」 (older version).

The older versions are no longer maintained. We recommend that you use the new version.  
  
  


# Event

 **Q: Why did I receive an empty message event?**

A message event is empty when the message is recalled.  
  
  


 **Q: What is the difference between new and old versions of events?**

The new version is updated based on the old version and uses a new protocol.

These two versions are incompatible. The old version will still be available but not be maintained any more. We recommend that you use the new version.  
  
  


# Troubleshooting

 **Q: What are the reasons for error codes returned during API calls?**

  1. Error code descriptions and troubleshooting suggestions are provided in each API documentation.
  2. All API error codes are listed in [Server-side error codes](/document/ukTMukTMukTM/ugjM14COyUjL4ITN), which can also be found in this document.  
  
  




 **Q: I have requested a scope, but why is a no scope message displayed?**

  1. After requesting the scope, you need to release an app version to make the scope configuration take effect.
  2. To make scope configuration of an ISV app take effect, you need to not only release an app version but also authorize the scope in [Tenant Management Background](https://admin.larksuite.com/).  
  
  




 **Q: Rate-limiting policies have been triggered during API calls. How do the policies work?**

Rate-limiting policies are used to ensure the stability of background services.

For details, refer to [Rate-limiting Policies - Server-side Docs](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN).  
  
  


 **Q: What are the mapping relationship between an error code and a rate-limiting policy triggered?**

Error code| Rate-limiting policy| Suggestion  
---|---|---  
230020| The message sending API (V1) triggers throttling for sending messages in a group.| QPS for sending messages in a single group must be no more than 5. For details, refer to [Rate-limiting policies](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN).  
11232| The message sending API (V4) triggers throttling of the IM system.| Try again later.  
11233| The message sending API (V4) triggers throttling for sending messages in a group.| QPS for sending messages in a single group must be no more than 5. For details, refer to [Rate-limiting policies](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN).  
11247| The API for sending messages in batches triggers daily quota limit.| No more than 500,000 messages can be sent by a single app via this API. Please control the quantity of messages sent in batches.  
99991400| Triggers API rate-limiting.| Too many requests. Frequency not higher than [Rate-limiting policies](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN)  
  
  
  
  


 **Q: When I call the API for sending messages, a message appeared indicating message content errors in the request. What should I do?**

Rules of converting JSON to strings for rich text messages are provided in [Sent message content](/document/uAjLw4CM/ukTMukTMukTM/im-v1/message/create_json). Here are the key points:

  1. Conclude the entire JSON content with " ".
  2. Use "`\`" for escaping.
  3. If you want to implement the newline function in the message content, you should add escape on the basis of "\n". For details, refer to [Sent message content ](/document/uAjLw4CM/ukTMukTMukTM/im-v1/message/create_json#c9e08671).



Example:
    
    
    {
    
    "receive_id":"14f76322",
    
    "msg_type": "post",
    
    "content":"{\"zh_cn\":{\"title\":\"Title\",\"content\":[[{\"tag\":\"text\",\"text\":\"First row:\"},{\"tag\":\"a\",\"href\":\"[http://www.larksuite.com](http://www.larksuite.com/)\",\"text\":\"Hyperlink\"},{\"tag\":\"at\",\"user_id\":\"14f76322\",\"user_name\":\"tom\"}]]}}"
    
    }
    
     

  4. A string must not contain [unicode](https://zh.wikipedia.org/wiki/Unicode).
  5. It is recommended to use the [JSON compressing and escaping tool](https://www.sojson.com/yasuo.html).
  6. To send special characters, use Markdown syntax. For details, refer to: [Lark Open Platform > Developer Documentation > Common Capability > Markdown module](/document/ukTMukTMukTM/uADOwUjLwgDM14CM4ATN).  
  
  
  




# Others

 **Q: How do I distinguish overseas OpenAPI from domestic OpenAPI?**

They are distinguished by the domain name.

For overseas OpenAPI, the domain name is https://open.larksuite.com/.

Take the [Send messages](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/create) API as an example:

  * CN -url: https://open.larksuite.com/open-apis/im/v1/messages
  * US -url: https://open.larksuite.com/open-apis/im/v1/messages  
  
  




 **Q: How should I set contentType?**

You need to set contentType to "application/json; charset=utf-8". Other formats may not be supported.

  
  
  
  
 **For more questions, refer to[Developer Documentation - FAQs](/document/ugTN1YjL4UTN24CO1UjN/uEjN1YjLxYTN24SM2UjN).**

[Previous:Overview](/document/server-docs/im-v1/introduction)[Next:Resource introduction](/document/server-docs/im-v1/message/intro)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Notes before development

ID

Bot

Message

Message card

Group

Event

Troubleshooting

Others

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=0f3bf0a1-ba0b-4353-b4ef-275a42409cfd&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=215d1401-b75b-4289-b0a1-8000e6e16dcb&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fim-v1%2Ffaq&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=0f3bf0a1-ba0b-4353-b4ef-275a42409cfd&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=215d1401-b75b-4289-b0a1-8000e6e16dcb&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fim-v1%2Ffaq&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
