---
title: Introduction of Message cards
url: https://open.larksuite.com/document/ukTMukTMukTM/uczM3QjL3MzN04yNzcDN
section: server-api-messaging
last_updated: Last updated on 2024-11-14
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

Search content

Platform Introduction

Develop Process

Quick Starts

Develop Bots

Develop Web Apps

Develop Gadgets (Not Recommended)

Develop Docs Add-ons

Develop Base Extensions

Develop Workplace Blocks

Development link preview

Message cards

[Introduction of Message cards](/document/common-capabilities/message-card/introduction-of-message-cards)

[Overview of message card builder](/document/ukTMukTMukTM/uYzM3QjL2MzN04iNzcDN/message-card-builder)

Quick Start

Component

Build card with JSON

Build card content

Configuring card callbacks

[Preview and publish cards](/document/ukTMukTMukTM/uYzM3QjL2MzN04iNzcDN/preview-and-save-cards)

Send message card

[Update Feishu card](/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/update-feishu-card)

Resources

Message Card Example

SSO&End User Consent

AppLink Protocol

Tools and SDKs

FAQ

Management Practice

Platform Notices

Deprecated Guides

Configure App Entry

[Developer Guides](/document/client-docs/intro)[Message cards](/document/common-capabilities/message-card/introduction-of-message-cards)

Introduction of Message cards

# Introduction of Message cards

Last updated on 2024-11-14

The contents of this article

What is a message card

Typical Case

Function introduction

How to send a message card

# Introduction of Message cards

Lark message card is a lightweight push notification application that can help you achieve one-to-many information reach and improve work efficiency.

## What is a message card

Lark message cards are a feature in Lark that allows users to send and receive messages in a structured (JSON) way through a bot or app.

## Typical Case

  *  **Static message card**

The Lark message card can automatically adjust the content layout according to the size of the chat window to ensure the utilization of the display space. In static content, it supports presentation capabilities including text format and graphics-text mixed layout. It also supports configuring the corresponding international language version according to the user's Lark language environment. For details, please refer to [Build static cards](/document/home/build-a-beautiful-message-card-in-5-minutes/build-static-cards).



  *  **Interactive message card**

Through the interaction function of the message card, you can realize the simple interaction of **click to complete the operation** in the chat window, including jump links, form submission, dynamic display of information and other operations. In addition, you can also use the ability to update the message card. After the user submits the operation, refresh the content of the card and give the user feedback in time. For details, please refer to [Interaction Module](/document/ukTMukTMukTM/uYjNwUjL2YDM14iN2ATN).



  *  **Visible only message card**

When interacting with a robot in a group chat, some in-process operations only need to be visible to the user, which will disturb other members of the group.At this point, you can send a message card that only the operator can see to avoid disturbing other group members with messages in the process. For details, please refer to [Interaction mode](/document/ukTMukTMukTM/uYjNwUjL2YDM14iN2ATN#63845cf2).



  *  **Open the form page in the sidebar**

If you want the user to complete more complex form filling in the session after receiving the message card pushed by your app.You can use the opening capability of Lark's sidebar to configure the form address on the jump interaction of the message card through the AppLink protocol, so as to open ordinary web pages, web applications, and applet pages in the chat sidebar. For details, please refer to [AppLink protocol](/document/uYjL24iN/ucjN1UjL3YTN14yN2UTN).




## Function introduction

Message cards usually include elements such as titles, descriptions, pictures, buttons, etc., so that message recipients can more intuitively understand and process the received information. These cards can contain various types of content, such as system operations such as OA approval, voting statistics, alarm processing, etc., as well as eye-catching notifications, illustrated article lists, etc.

  *  **content module** : The message card provides rich content presentation elements, such as Markdown text format, graphic layout, GIF animation, color title, etc. You can freely combine these elements to create message content and greatly enhance the expressive power of the information.

![](https://sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/8860ca18075fc467a2c813982576b50b_xfcMiHnFwd.png?lazyload=true&width=1640&height=1093)

  *  **Interaction ability** : Message cards are interactive. Users can submit information directly on the card to have a conversation with your business system.

If you want to initiate **approval flow** , the approver received in the chat **Approval reminder** At the same time, approval can be quickly completed directly on the message card.

![](https://sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/03a9d5b6dac0d3b59906a68db88fba4c_Ef2tzRTGLH.png?lazyload=true&width=1640&height=995)

If you are the organizer of a project, you can quickly initiate it directly in the chat. **vote** , showing the results in real time, eliminating the need for debate.

![](https://sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/1363bcd0bc6d6dfba4c7b3b44966a011_CxRGBMDcUo.png?lazyload=true&width=1640&height=943)

If you are an operation and maintenance engineer, you can push it in time through the card. **Operation and maintenance alarm** , and directly submit the alarm processing and shield the alarm operation on the card.

![](https://sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/5d640926750de087ad9e387e30b3cdb8_gX70cyfuVu.png?lazyload=true&width=1640&height=868)




## How to send a message card

You can refer to the following flow chart, select the message card sending method and then send the message card. For detailed operation steps, please refer to [How to send a message card](/document/ukTMukTMukTM/uAzMxEjLwMTMx4CMzETM).

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

[Previous:Pull link preview data](/document/uAjLw4CM/ukzMukzMukzM/development-link-preview/pull-link-preview-data-callback-structure)[Next:Overview of message card builder](/document/ukTMukTMukTM/uYzM3QjL2MzN04iNzcDN/message-card-builder)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

What is a message card

Typical Case

Function introduction

How to send a message card

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=d0822258-c9bb-4dce-b7ef-0fb5c7aa7594&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=0cc3ada4-aa3e-453d-a173-51992766f628&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FukTMukTMukTM%2FuczM3QjL3MzN04yNzcDN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=d0822258-c9bb-4dce-b7ef-0fb5c7aa7594&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=0cc3ada4-aa3e-453d-a173-51992766f628&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FukTMukTMukTM%2FuczM3QjL3MzN04yNzcDN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
