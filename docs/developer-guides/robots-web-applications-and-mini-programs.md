---
title: Application capabilities
url: https://open.larksuite.com/document/home/app-types-introduction/robots-web-applications-and-mini-programs
section: developer-guides
last_updated: Last updated on 2024-12-05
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

Application capabilities

# Application capabilities

Last updated on 2024-12-05

The contents of this article

Bots

Advantages of bots

Types of bots

Web apps

Advantages and disadvantages of web apps

Capabilities of web apps

Gadgets(Not Recommended)

Advantages of gadgets

Capabilities of gadgets

Workplace blocks

Advantages of workplace blocks

Capabilities of workplace blocks

How to choose the right application capability?

# Application capabilities

According to the capability forms, Lark applications can be divided into **Bot, Web app, Gadget, and Workplace Block**. The various applications commonly seen in Lark Workplace are Gadgets, Web apps, and Workplace Blocks.

App Form| Gadget (Not Recommended) | Web App| Bot| Workplace Block  
---|---|---|---|---  
Feature Overview|   
![Image](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/6ca00944e8d485de40a53c5f2580da4a_N9PkRs14OK.png?height=1402&lazyload=true&width=1640)  
|   
![Image](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/01ff6bd29d04d8bd68c87405f3d95a02_OJbNuOq1Tl.png?height=1402&lazyload=true&width=1640)  
|   
![Image](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/e6ce49efd5e6b4fdb7ddbd5d7025f2d4_Cz2vyPtaqe.png?height=864&lazyload=true&width=1052)  
|   
![Image](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/ed7c60cfd8fec443d0103f3b1156e921_Iclm4UjNpF.png?height=1402&lazyload=true&width=1640)  
  
Scenarios| Applications that can run on Lark clients, can call Lark components to realize an experience at the **native level**.| Quickly integrate existing web apps, allowing users to quickly access them through the Lark client without logging in.| Applications that **interact with users in chat** , can automatically send messages to users or groups, respond to user messages, and manage groups.| Add information like **data charts, text and pictures** , to the workplace. ****  
Development Tools| [Lark Developer Tools](/document/uYjL24iN/ucDOzYjL3gzM24yN4MjN)| [Lark Developer Tools](/document/uYjL24iN/ucDOzYjL3gzM24yN4MjN)| Pure server-side development, provide [Message Card Builder ](https://open.larksuite.com/tool/cardbuilder?lang=zh-CN)| [Lark Developer Tools](/document/uYjL24iN/ucDOzYjL3gzM24yN4MjN)  
Supports Server API| Yes| Yes| Yes| Yes  
Integration Methods| Support [components library](/document/uYjL24iN/uEzMuEzMuEzM) and [Gadget API](/document/uYjL24iN/ucjL34yN/gadget-api-list)| [H5-JS-SDK](/document/uYjL24iN/uMTMuMTMuMTM/introduction#3dde05bd)| [Develop robot applications](/document/home/develop-a-bot-in-5-minutes/create-an-app)| [Workplace Block API](/document/uAjLw4CM/uYjL24iN/block/api/api-introduction)  
Supports App Store| Yes| Yes| Yes| No  
  
# Bots

A bot is an application that can interact with users based on conversations. It is the most commonly used channel to reach users. Lark bots can integrate with Lark applications such as Calendar, Approvals, Docs, third-party mainstream business systems, and enterprise-built systems. They can send message cards to users in Lark, aggregating various types of application notifications, such as sending monitoring alarms, to-do reminders, company event notifications, data report pushes, inventory alerts, and more.

## Advantages of bots

  *  **Embedded Experience** : Bots can complete content delivery, monitoring, and response operations within conversations. With bot capabilities, you can integrate your enterprise systems into Lark and get a one-stop system usage experience within Lark. You can use bot capabilities to automatically send messages, have simple interactions in chats, and perform automated group management.

  *  **Relatively low development cost** : Only server-side development is required to realize friendly and interactive bots. And once developed, it can be easily used by other members within the enterprise.

  *  **Supports a variety of message types** : Not only can you use bots to send text, images, files, and video messages, but you can also send more user-friendly and interactive message cards, making the pushed content better reach users.

  *  **Supports rich server-side capabilities** : Bots can call a variety of server-side capabilities to achieve workflow automation. For example, use a bot to collect user feedback in topic groups, sync them to Base tables with one click, efficiently collecting sporadic information in Lark groups.




## Types of bots

Lark supports two types of bots: **App Bots** and **Custom Bots**. The capabilities and usage of these two types differ slightly, and you can choose the bot type that fits your business scenario.

Bot Type| Supported Capabilities| Scenarios| Development Method| Usage Method| Availability Scope  
---|---|---|---|---|---  
App Bots| After being approved by the tenant admin, app bots can call Lark's rich open APIs to access and use user and tenant resources| Integrate external systems into Lark, allowing bots to interact and manage groups. ![](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/49f537f41ba36119cdb328115f362166_FuCUbKdHcG.png)| Create an app bot in the [Developer Console](https://open.larksuite.com/app), complete server-side development, apply for release and after approval by the tenant admin, you can use it. You can refer to the tutorial [ Bot Auto Sends Group Alarm](/document/home/message-development-tutorial/introduction) to learn the development process of a bot that can interact directly in chat.| After the server-side development is released online, users within the app availability scope can find the bot in Lark's workplace, search bar, and message conversation list. Users can chat directly with the bot you created or add the bot to a group chat in the **Group Settings > Group Bots** panel. | The availability scope is controlled by the tenant admin. App bots cannot be added to external groups.   
Custom Bots| Custom bots can only send one-way messages to group chats and do not support calling Lark's rich open APIs or accessing user and tenant data. For interactive message cards, only [message cards with link redirection](/document/hukTMukTMukTM/uYjNwUjL2YDM14iN2ATN#7f69ddbb) are supported.| Temporary messaging in group chats with relatively fixed message delivery requirements.![](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/7b44392edfda5f30887017b14c18f61e_epio9EuJV4.png)| Create a custom bot quickly in the **Group Settings > Group Bots** panel without the need for approval from the tenant admin. You can complete message pushing in the current group chat by calling the webhook address. The configuration is more convenient. For details, refer to the [Custom Bot Guide](/document/client-docs/bot-v3/add-custom-bot).| By calling the webhook address on the server side, external system notification messages can be pushed to the group chat in real time. We also provide three dimensions of security configuration: custom keywords, IP whitelist and signature to control the calling scope of webhooks. For example, the curl request is as follows: 
    
    
    HTTP curl -X POST -H "Content-Type: application/json" \  
    -d '{"msg_type":"text","content":{"text":"request example"}}' \
    https://open.larksuite.com/open-apis/bot/v2/hook/xxxxxxxxxxxxxxxxx

|  Can only be used in the added group chat.   
Cannot have direct one-on-one conversations with users.   
can be added to external group chats.  
  
# Web apps

Lark's client web apps refer to applications developed in H5 mode that can run within Lark's client. Web apps can call Lark client open APIs, also known as JSAPIs, including mobile system functions, contacts, cloud docs, and other client-side features. They can also enjoy client-side performance optimization, enabling web apps to achieve a native experience.

## Advantages and disadvantages of web apps

Advantages of Web Apps| Disadvantages of Web Apps  
---|---  
  
  * Fast development speed, developed once and run on multiple platforms.
  * No need to release new versions, can be dynamically updated with low development costs for scenarios requiring frequent content changes, such as for operational activities.
  * The cost of migrating to Lark's workplace from a web app is very low, only requiring simple configuration and minimal development to use it normally.

| 

  * Since both the rendering layer and data layer need to be maintained on the server side and are loaded into the client when opening the app, the interaction response is slower than native apps.
  * It requires a relatively high quality network connection; no network or weak network greatly affects availability. 

  
  
## Capabilities of web apps

Web apps provide the following development capabilities:

  *  **Authorization-free Login Support** : Integrating Lark's login with your app's user system, refer to [Step 3: Authorization-Free Login Process (Optional)](/document/uYjL24iN/uMTMuMTMuMTM/development-guide/step-3).

  *  **SDK Toolkit** : By introducing the H5 SDK, you can call Lark's native capabilities. Refer to the [Web App Development Guide](/document/uYjL24iN/uMTMuMTMuMTM/introduction#3dde05bd).

  *  **Open Capabilities** : Provides container open capabilities such as web-meta, [navigation bar control](/document/uYjL24iN/uYjMy4iNyIjL2IjM/setnavigationbar), and also provides a list of [JSAPIs](/document/uYjL24iN/uMTMuMTMuMTM/) that web apps can call.

  *  **Low-Cost Migration** : In the [Developer Console](https://open.larksuite.com/app), you can configure home page addresses for **mobile** and **desktop** separately. If you already have a large number of H5 office apps, it is very cost-effective to migrate them to Lark's workplace using web apps. It only requires simple configuration and minimal development to use them normally.




![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

# Gadgets(Not Recommended)

 __

Gadget will no longer undergo upgrades and iterations. It is recommended to choose web app capabilities.

Gadgets are lightweight applications that do not require downloading and can be used immediately. They have rich framework capabilities and excellent user experiences. Developers provide services based on them and benefit from convenient sharing and dissemination.

Lark gadgets run on the Lark client,including both PC and mobile. The client provides the runtime environment and various capabilities required for running and operating gadgets. We call this environment the **host environment**. Through the various capabilities provided by the host environment, gadgets can achieve functions that web apps cannot and provide a smoother experience and better interaction.

Gadgets are divided into logic layer and view layer in the framework. The logic layer loads the JavaScript scripts of the gadget application and handles business logic. The view layer is responsible for rendering the TTML templates and TTSS style to display the pages. For more details, please refer to Mini Program Introduction.

The logic layer and view layer of a gadget are managed by two independent threads. A gadget application has only one JSCore thread and multiple Webview threads.

  * The logic layer thread starts the JSCore engine to execute JavaScript scripts and handles business logic.
  * Each page of the view layer uses a Webview for rendering. Multiple pages correspond to multiple Webviews.



![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

## Advantages of gadgets

Compared with web apps, mini programs have more technical innovations:

  *  **Cross-Platform compatibility** : One codebase can run on Android, iOS, and PC. Different from the prevailing gadget solutions in the industry, Lark gadgets unify the mini-program engines across different clients, so gadgetss developed for mobile can run directly on the desktop client without requiring additional adaptation, providing multiple modes of operation (Window mode, Sidebar mode, App Center mode), as shown in the diagram below. For more details, refer to [PC Gadget Introduction](/document/uYjL24iN/uIjNzUjLyYzM14iM2MTN#37991f21).

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  *  **Smooth experience** : Gadgets are essentially developed in native client technology, providing a user experience comparable to native apps and offering smoother performance.

  *  **Easy to start** : The framework and syntax are similar to WeChat mini programs, making it easy to get started.

  *  **Easy to manage** : Gadgets code is an indivisible whole, eliminating concerns of resource collision on CDNs and the need to add hashes to resources.




## Capabilities of gadgets

Compared to web apps, gadgets have more open capabilities and offer better overall user experience.

Gadgets are also an outlet for Lark to continuously expose the original capabilities of the Lark client. Lark primarily provides mobile-native capabilities and capabilities related to the Lark ecosystem in the form of open components and mini program interfaces.

  * For the components supported by gadgets, refer to [Components](/document/uYjL24iN/uEzMuEzMuEzM).
  * For the API capabilities of gadgets, refer to [API Overview](/document/uYjL24iN/uADOy4CM4IjLwgjM).



# Workplace blocks

 **Blocks** are lightweight functional units unique to Lark, defined as an information unit carrier that integrates rendering, interaction, and data in a smooth manner within the Lark suite for efficient flow and consumption of information.

As an information unit carrier, blockss are not dependent on other entities. Like gadgets, bots, and web apps, they can be published as independent applications. The scenes within the Lark suite that are open to host blockss are called hosts. Blocks can be added to specified locations within hosts.

 **Workplace block** is a form of application presentation in the Lark workplace. They use functional modules to present core content of applications or enterprise modules to users in real time. Compared with apps, blocks provide a more efficient and convenient way to present content. Users can quickly grasp important information by glancing at the blocks displayed in the workplace. For more details, refer to the [Workplace Block Overview](/document/uAjLw4CM/uYjL24iN/block/guide/hosting-scenario-introduction/workplace).

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

## Advantages of workplace blocks

You can design and develop blocks according to your needs, add them to the workplace, and customize the enterprise's personalized workplace.

  *  **More intuitive information integration** : No need to open third-party apps, blocks can be displayed as view blocks in the workplace.
  *  **More convenient data flow** : No need to switch between multiple apps, blocks can interact as functional blocks in the workplace.
  *  **One-time learning, multi-host development** : There is no need for continuous learning of high thresholds. When a new host appears, developers only need to understand the new business scenarios and related interfaces.



## Capabilities of workplace blocks

The design of the Block inherits Lark gadgets DSL language to reduce the learning curve for developers:

  * The block framework contains many basic components, refer to [Basic Components](/document/uAjLw4CM/uYjL24iN/block/component/basic-components).

  * The block framework provides a series of API interfaces, refer to [API Introduction](/document/uAjLw4CM/uYjL24iN/block/api/api-introduction).




# How to choose the right application capability?

When choosing to enable different application capabilities, you can refer to the following principles:

 **Choose Web Apps** :

  * If your application already has a version implemented using H5 technology frameworks and you want to migrate it to Lark with a tight development schedule, you can consider using web apps with enabled authorization-free login functionality for rapid implementation.
  * If your application requires frequent content updates, focuses on operational content, and needs to be disseminated outside of Lark, you can consider using web apps.



 **Choose Gadgets** :

  * If your application is frequently used by users and requires deep integration with mobile or Lark capabilities, and you want to provide an experience close to a native app, we recommend using the gadget framework.
  * If you are developing a store app and want to publish it on Lark to be used by more external tenants, user experience should be the top priority, and using the gadge framework is the preferred choice.



 **Choose Blocks** :

  * If you need to add information such as **data charts, graphics** to the workplace and present them to users in real time through functional modules.



 **Choose Bots** :

  * If you need to interact with users in chats, automatically send messages to users or groups, respond to user messages, and manage groups.



 **Combinations** : Lark's application capabilities can be used in combination. You can enable bot capability for **Gadget/H5** to better interact with users. For example:

  * Combine event subscriptions to send business notifications triggered by gadgets/web apps to Lark conversations or group chats.

  * Use bots with message card capabilities for notification delivery or allow users to interact lightly with the application.




[Previous:Application types](/document/home/app-types-introduction/overview)[Next:App Authentication](/document/home/introduction-to-scope-and-authorization/overview)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Bots

Advantages of bots

Types of bots

Web apps

Advantages and disadvantages of web apps

Capabilities of web apps

Gadgets(Not Recommended)

Advantages of gadgets

Capabilities of gadgets

Workplace blocks

Advantages of workplace blocks

Capabilities of workplace blocks

How to choose the right application capability?

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=d1e3fd17-8ad5-45ed-9e10-254ffed934ae&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=54ea037d-818a-4d91-86ac-d204bf137639&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fhome%2Fapp-types-introduction%2Frobots-web-applications-and-mini-programs&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=d1e3fd17-8ad5-45ed-9e10-254ffed934ae&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=54ea037d-818a-4d91-86ac-d204bf137639&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fhome%2Fapp-types-introduction%2Frobots-web-applications-and-mini-programs&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
