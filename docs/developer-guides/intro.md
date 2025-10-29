---
title: Lark Open Capabilities Introduction
url: https://open.larksuite.com/document/client-docs/intro
section: developer-guides
last_updated: Last updated on 2023-09-13
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

Search content

Platform Introduction

[Lark Open Capabilities Introduction](/document/client-docs/intro)

[Application types](/document/home/app-types-introduction/overview)

[Application capabilities](/document/home/app-types-introduction/robots-web-applications-and-mini-programs)

Basic Concepts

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

SSO&End User Consent

AppLink Protocol

Tools and SDKs

FAQ

Management Practice

Platform Notices

Deprecated Guides

Configure App Entry

[Developer Guides](/document/client-docs/intro)[Platform Introduction](/document/client-docs/intro)

Lark Open Capabilities Introduction

# Lark Open Capabilities Introduction

Last updated on 2023-09-13

The contents of this article

Use Cases

Efficient business message circulation with "bots + message cards"

Rich open capabilities and components that support diverse integration needs of enterprises

Services and Support

# What can Lark's capabilities bring to enterprises?

Lark's comprehensive and in-depth open capabilities serve as a hub of information and an entry point for businesses, integrating with existing IT ecosystems in enterprises. It effectively supports and complements existing IT systems, enhances digital efficiency in enterprises, and assists in building an all-in-one collaborative platform, allowing employees to focus on their work and simplifying their tasks, while enabling IT personnel to develop agilely and enjoy a better user experience.

Integrating enterprise systems with the Lark Open Platform can quickly break down barriers between systems and facilitate more efficient information transmission. Enterprises can utilize multiple Lark module capabilities such as documents, address books, messages, and user cards in both existing and new applications, enabling efficient collaboration beyond Lark.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

We provide diverse integration solutions for enterprises to meet their customization needs and address complex business scenarios. We support integration with CRM, OA, ERP, finance, and other systems, helping bridge the gap between business systems and users, and empowering enterprises to achieve digital transformation.

# Use Cases

## Efficient business message circulation with "bots + message cards"

Lark bots can be integrated with Lark Calendar, Approval, Cloud Documents, third-party mainstream business systems, and enterprise-built systems. By sending message cards to users, various types of application notifications and alerts can be aggregated in Lark. For example, it can integrate with existing business systems in an enterprise to send monitoring alerts, reminders for to-do tasks, company event notifications, daily data reports, stock alerts, and more.

Message cards are a type of message that can contain rich text content and interactive functions. With message cards, you can:

  * Use the rich text styles and graphic layout modules provided by message cards to send visually appealing cards, such as eye-catching notifications and articles with images, ensuring important information reaches users effectively.
  * Use the interactive components provided by message cards to allow users to perform system operations such as approval, voting, and alert handling directly in the chat session without leaving Lark.



Fullscreen Exit fullscreen

Play Pause00:00 00:00

  * 2x
  * 1.5x
  * 1x
  * 0.75x
  * 0.5x



1x

Pop-out

Replay

To help developers visualize the completion of message cards, we provide a [Message Card Builder](https://open.larksuite.com/tool/cardbuilder?from=introdoc) tool. It allows for easy drag-and-drop addition of module components, providing a smooth experience. The tool also offers a rich library of card templates, including templates for various scenarios, enabling one-click activation for convenient and efficient use.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

## Rich open capabilities and components that support diverse integration needs of enterprises

Enterprises can call multiple Lark module capabilities, including Lark Docs, multidimensional spreadsheets, address books, messages, tasks, user cards, and more, in their existing systems and new applications. The opened and supported capabilities can be found in the " **Open Capability List** " on the [Open Platform official website](https://open.larksuite.com/).

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

In addition to the extensive [server API](/document/ukTMukTMukTM/uYTM5UjL2ETO14iNxkTN/server-api-list), Lark also provides the ability to develop various types of applications to suit customized needs.

 __

An Lark application is a carrier for developers to provide services to their users. It is usually presented in the form of **bots, webapps, gadgets** , etc. It also has access to the full scope of the platform, paving the way for more enhanced, custom, and powerful experiences within Lark. Some tips on makeing the choices:

  *  **Bots:** interact with users in chat, retrieve data, send/respond to messages, access Lark OpenAPIs
  *  **Webapp** **:** frequent content updates, existing h5 app migration
  *  **Gadgets/miniapp** : complex modules, require phone/Lark functions, native and smooth user experience



The various applications commonly seen in the **Workbench** are Lark gadgets or Lark web applications, such as approval, and Lark Help Center. Lark can integrate various types of applications:

App Type| Bot| H5| Workbench Block| Gadget  
---|---|---|---|---  
Demo|   
![Image](https://sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/afc3c1bc6fdf70c45f7a20b645c0946f_uSjaO43XKc.png?height=1402&lazyload=true&width=1640)  
|   
![Image](https://sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/f4ee4e1704828844f1f6d83452e92baf_85U7ohcp2P.png?height=1402&lazyload=true&width=1640)  
|   
![Image](https://sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/de7f0b63e628282bebd5a9865cc0012e_GaX9sBQhMC.png?height=864&lazyload=true&width=1052)  
|   
![Image](https://sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/ebbadf923782079e09c466a6d995cef1_JwKQzoIFcY.png?height=1402&lazyload=true&width=1640)  
  
Applicable Scenarios| Applications that interact with users in chat, automatically send messages to users or groups, respond to users' messages and manage groups.| Quickly integrate existing web applications, then users can quickly access them without logging.| Add data charts, text and pictures and other information to the workbench.| Apps that can run in the Lark client and call Lark components to achieve a native-level experience.  
Dev Tools| 

Purely server-side development, with [Message Card Builder](https://open.larksuite.com/tool/cardbuilder?from=introdoc) provided

| 

[Lark Developer Tools IDE](/document/uYjL24iN/ucDOzYjL3gzM24yN4MjN)

| 

[Lark Developer Tools IDE](/document/uYjL24iN/ucDOzYjL3gzM24yN4MjN)

| 

[Lark Developer Tools IDE](/document/uYjL24iN/ucDOzYjL3gzM24yN4MjN)  
  
Dev Resources| 

[Develop a bot](/document/uQjL04CN/uYTMuYTMuYTM)

| 

[H5 JS API](/document/uYjL24iN/uMTMuMTMuMTM/)

| 

[Block introduction](/document/uAjLw4CM/uYjL24iN/block/guide/block-introduction)

| 

[Components](/document/uYjL24iN/uEzMuEzMuEzM) & [APIs](/document/uYjL24iN/uADOy4CM4IjLwgjM)  
  
For more information, refer to the [Introduction to Application Capabilities](/document/home/app-types-introduction/robots-web-applications-and-mini-programs).

# Services and Support

 **Obtain Technical Support** : Click the technical support button at the bottom right of any page on the official website to consult any questions you encounter during development. Technical professionals will assist you one-on-one to solve your problems.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  *  **Provide Feedback on Document Issues** : If you discover any errors in the development documentation, you can directly provide feedback by selecting the text on the document page. The feedback will be sent directly to the document authors, and you will receive notifications from Lark once the issue is resolved.

  *  **Get updates on Lark's open capabilities** : Explore newly released capabilities: [Changelog](https://open.larksuite.com/changelog)

  *  **Join the developer community** : If you want to have access to the latest capabilities for beta testing and connect with other enterprise developers, feel free to join the [Lark Developer Community](https://applink.larksuite.com/client/chat/chatter/add_by_link?link_token=9c9v4db7-e72f-4f7e-9178-daf25279088t).![developer community.png](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/3761071914618705fbcb5bcdbab85d26_99cxiyUvhX.png?height=760&lazyload=true&width=2880)




[Next:Application types](/document/home/app-types-introduction/overview)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Use Cases

Efficient business message circulation with "bots + message cards"

Rich open capabilities and components that support diverse integration needs of enterprises

Services and Support

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=78f3f1de-e875-4588-8fb2-ad227a232215&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=ede0f6c0-2249-4236-94d3-1a6c13d18040&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fclient-docs%2Fintro&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=78f3f1de-e875-4588-8fb2-ad227a232215&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=ede0f6c0-2249-4236-94d3-1a6c13d18040&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fclient-docs%2Fintro&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
