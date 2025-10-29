---
title: Server SDK
url: https://open.larksuite.com/document/ukTMukTMukTM/uETO1YjLxkTN24SM5UjN
section: server-api
last_updated: Last updated on 2023-11-10
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

Search content

API Call Guide

Calling Process

[Adjusting API call limits for custom apps](/document/uAjLw4CM/ukTMukTMukTM/api-call-guide/api-billing)

[Server API list](/document/server-docs/getting-started/server-api-list)

[Scope list](/document/server-docs/getting-started/scope-list)

[Server SDK](/document/ukTMukTMukTM/uETO1YjLxkTN24SM5UjN)

[Rate limits](/document/server-docs/getting-started/frequency-control)

[General parameters](/document/server-docs/getting-started/terminology)

[Server Error Codes](/document/server-docs/getting-started/server-error-codes)

Events and callbacks

Authenticate and Authorize

Contacts

Organization

Messaging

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

[Server API](/document/server-docs/getting-started/getting-started)[API Call Guide](/document/server-docs/getting-started/getting-started)

Server SDK

# Server SDK

Last updated on 2023-11-10

The contents of this article

Server SDK Downloads

Go

Python

Java

Node.js

Related Links

# Server SDK

To help developers conveniently develop apps using Lark's open capabilities and simplify the operational flow, the open platform provides a unified server SDK. Developers can use the SDK to develop features quickly and improve development efficiency.

The main capabilities provided by the SDK include:

  * The SDK provides structured input parameters for API requests. For example, for the send message API, the SDK provides structured encapsulation for various types of messages.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  * The SDK provides complete access token lifecycle management capabilities, eliminating the need for developers to obtain and refresh tokens themselves.

  * The SDK provides concise, clear, and easy-to-understand documentation.

    * [Go SDK Documentation](https://github.com/larksuite/oapi-sdk-go/blob/v3_main/README.md)
    * [Python SDK Documentation](https://github.com/larksuite/oapi-sdk-python/blob/v2_main/README.md)
    * [Java SDK Documentation](https://github.com/larksuite/oapi-sdk-java/blob/v2_main/README.md)
    * [NodeJS SDK Documentation](https://github.com/larksuite/node-sdk/blob/main/README.zh.md)
  * The SDK includes text annotations for APIs and events, as well as links to usage demos and official documentation.




Currently, we provide SDKs in four languages: Go, Python, Java, and NodeJS. You can check the details on the GitHub project page. If you encounter any issues while using the SDK, you can submit an issue to us or join the discussion group.

 **GitHub Projects**|  **Issues**|  **Demo**|  **Language**  
---|---|---|---  
[oapi-sdk-go](https://github.com/larksuite/oapi-sdk-go)| [Issues](https://github.com/larksuite/oapi-sdk-go/issues)| [oapi-sdk-go-demo](https://github.com/larksuite/oapi-sdk-go-demo)| Golang >= 1.5  
[oapi-sdk-python](https://github.com/larksuite/oapi-sdk-python)| [Issues](https://github.com/larksuite/oapi-sdk-python/issues)| [oapi-sdk-python-demo](https://github.com/larksuite/oapi-sdk-python-demo)| Python >= 3.8  
[oapi-sdk-java](https://github.com/larksuite/oapi-sdk-java)| [Issues](https://github.com/larksuite/oapi-sdk-java/issues)| [oapi-sdk-java-demo](https://github.com/larksuite/oapi-sdk-java-demo)| Java >= 1.8  
[oapi-sdk-nodejs](https://github.com/larksuite/node-sdk)| [Issues](https://github.com/larksuite/node-sdk/issues)| -| NodeJS  
  
## Server SDK Downloads

You can refer to the content of this section to download the SDK for various platforms.

### Go

Execute the following command to install the latest version of the Go SDK
    
    
    go get -u github.com/larksuite/oapi-sdk-go/v3

### Python

Use pip to install the latest version of Python SDK
    
    
    pip install lark-oapi -U

### Java

Add the following dependency to the pom.xml file:
    
    
    <dependency>
    
        <groupId>com.larksuite.oapi</groupId>
    
        <artifactId>oapi-sdk</artifactId>
    
        <version>{latest version}</version>
    
    </dependency>

 __

You can check the latest version[here](https://mvnrepository.com/artifact/com.larksuite.oapi/oapi-sdk).

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

### Node.js

  * Installation using npm
    
        npm install @larksuiteoapi/node-sdk

  * Installation using yarn
    
        yarn add @larksuiteoapi/node-sdk




## Related Links

  * [Server API List](/document/ukTMukTMukTM/uYTM5UjL2ETO14iNxkTN/server-api-list)



[Previous:Scope list](/document/server-docs/getting-started/scope-list)[Next:Rate limits](/document/server-docs/getting-started/frequency-control)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Server SDK Downloads

Go

Python

Java

Node.js

Related Links

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=2b1f98d3-bba4-4ad6-ae10-939215cd8c1b&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=34848d8f-dbbd-4881-a80c-ac252ba785ef&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FukTMukTMukTM%2FuETO1YjLxkTN24SM5UjN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=2b1f98d3-bba4-4ad6-ae10-939215cd8c1b&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=34848d8f-dbbd-4881-a80c-ac252ba785ef&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FukTMukTMukTM%2FuETO1YjLxkTN24SM5UjN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
