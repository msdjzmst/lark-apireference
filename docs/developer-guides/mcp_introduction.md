---
title: OpenAPI MCP overview
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction
section: developer-guides
last_updated: Last updated on 2025-07-01
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

Search content

OpenAPI MCP Integration

[OpenAPI MCP overview](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)

Agent Development Demo

[(Recommended) Call Lark MCP Server in Remote Mode (Beta)](/document/mcp_open_tools/call-feishu-mcp-server-in-remote-mode)

[Install and use OpenAPI MCP locally](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_installation)

[Advanced configuration](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/advanced-configuration)

[FAQs](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/use_cases)

Development document search MCP Integration

[MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)[OpenAPI MCP Integration](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)

OpenAPI MCP overview

# OpenAPI MCP overview

Last updated on 2025-07-01

The contents of this article

Features

Typical use cases

Supported openAPI

MCP tool naming scheme

# OpenAPI MCP overview

OpenAPI MCP Tool (hereinafter referred to as "MCP Tool") can help you quickly integrate AI agents with Lark's open capabilities, enabling automated scenarios such as document processing, conversation management, and calendar scheduling based on agents.

## Features

The MCP Tool uses the MCP (Model Context Protocol) protocol to connect with the Lark Open Platform, providing a rich set of OpenAPI tools that cover Lark's core functions (such as messages, groups, calendars, Base apps, etc.). It also supports application access tokens (tenant_access_token) and user access tokens (user_access_token) to ensure secure and controllable API calls. The features of the MCP Tool are as follows:

  * Provides a simple and easy-to-use command line interface for quick configuration and startup.
  * Supports various configuration methods, adapting to different usage scenarios.
  * Seamlessly integrates with mainstream AI tools (such as Trae, Cursor, Claude).
  * After configuring the application information, the application access credentials can be obtained automatically; after logging into the MCP and completing user authentication, the user access credentials can be obtained automatically, with support for automatic refresh.



## Typical use cases

 __

AI will plan based on the actual input prompt and invoke different OpenAPIs, so the permissions that the application needs to open may vary.

Scenario Example| Pre-Configuration| Trae Running Example  
---|---|---  
  
Initialize Project Management Base apps

![](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/e763ca644ad632e885f20d1d80f60de6_CGxGWcgjAM.png?height=794&lazyload=true&width=2942)

| 

  *  **Application Capability** : Bot

  *  **Application Permissions** :

View, comment, edit and manage Base apps


| ![](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/45cf375d108b0cb4f5b80136eef3976a_l9NBQNq4rC.png)  
  
Create Group Chat, Add Members and Send Lark Card

![](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/eec39a6faf84b3765eae879ea4a909ae_yTTJpUYttB.png?height=956&lazyload=true&width=2200)

| 

  *  **Application Capability** : Bot

  *  **Application Permissions** :

Retrieve and update group information

Send messages as an application

  *  **Others** : Ensure all members in the group are within the application's visibility scope. Refer to [Configure Application Availability](/document/home/introduction-to-scope-and-authorization/availability).


| 

![](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/59c41e3c875be942657e919a695ab97f_bi16LO7rpC.png?height=2733&lazyload=true&width=916)  
  
Summarize Group Messages and Record in Base apps

![](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/36a7064b38a3c8b6cc4b7776c0544fb6_ITU9vTQq2o.png?height=738&lazyload=true&width=2940)

| 

  *  **Application Capability** : Bot

  *  **Application Permissions** :

Retrieve all messages in the group (sensitive permission)

Create Base apps

Add new data tables

Add new records

  *  **Others** : Bot is in the group chat


| ![](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/052954c82a65def5f1afb542b0aad414_oDH1Yt4Wwe.png)  
  
Grant Base apps Permissions to Group Members

![](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/a2101550741a329390785af5f816b568_Y13tzod8mE.png?height=704&lazyload=true&maxWidth=240&width=982)

| 

  *  **Application Capability** : Enable bot capability

  *  **Application Permissions** :

View group members

View, comment, edit and manage Base apps

  *  **Others** : Bot in group chat; Bot has management permissions for the Base apps


| 

![](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/ad21cc6d25ed2f54d034a7133c315b2d_o9lWLB0Qli.png?height=1798&lazyload=true&width=924)  
  
## Supported openAPI

You can check [tools](https://github.com/larksuite/lark-openapi-mcp/tree/main/docs) to get the list of OpenAPI supported by the MCP Tool on the Lark Open Platform. You can also determine if an API is supported within the MCP Tool through the API documentation. For example, open an API development document, such as [Send Message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/create). If there is a **"Try it out"** button, it indicates that the API is available within the MCP Tool.

 __

  * APIs in grayscale (i.e., APIs marked as **Limited access** at the beginning of the API documentation) are temporarily not supported in the MCP tool.
  * APIs related to image or file upload/download are temporarily not supported within the MCP tool.



![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

## MCP tool naming scheme

The MCP Tool follows the naming scheme of `biz.version.resource.method`, consistent with the method naming of the server-side Node SDK. You can obtain the name of an OpenAPI in the MCP Tool in the following way:

In the API documentation, click **Try it out** and check the **Node SDK** sample code. The function after the `client` method is the name of the API in the MCP Tool. For example, as shown in the figure below, the name of the Send Message API is `im.v1.message.create`.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

[Previous:requestAuthCode](/document/client-docs/gadget/-web-app-api/open-ability/login/20220308)[Next:Develop OpenAPI MCP smart assistant](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/develop-mcp-intelligent-assistant-bot)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Features

Typical use cases

Supported openAPI

MCP tool naming scheme

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=9823960e-888b-49b0-b156-167b4325de1c&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=a0fd0d3e-b9cd-4f28-bba6-b4cfd83e56fb&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Fmcp_integration%2Fmcp_introduction&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=9823960e-888b-49b0-b156-167b4325de1c&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=a0fd0d3e-b9cd-4f28-bba6-b4cfd83e56fb&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Fmcp_integration%2Fmcp_introduction&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
