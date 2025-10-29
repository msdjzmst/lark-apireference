---
title: Process overview
url: https://open.larksuite.com/document/server-docs/getting-started/getting-started
section: developer-guides
last_updated: Last updated on 2024-02-18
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

[Process overview](/document/server-docs/getting-started/getting-started)

[Obtain access tokens](/document/server-docs/getting-started/api-access-token/app-access-token-development-guide)

[Apply for API permission](/document/server-docs/getting-started/overview-of-app-scopes)

[Configure app data permissions](/document/home/introduction-to-scope-and-authorization/configure-app-data-permissions)

[Set IP allowlist](/document/server-docs/getting-started/ip-allowlist)

[Calling APIs](/document/server-docs/getting-started/api-access-token/get-)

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

[Server API](/document/server-docs/getting-started/getting-started)[API Call Guide](/document/server-docs/getting-started/getting-started)[Calling Process](/document/server-docs/getting-started/getting-started)

Process overview

# Process overview

Last updated on 2024-02-18

# Process overview

The APIs provided by Lark Open Platform follow the RESTful style, and the format of the request URL is as follows:

![](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/379b0797ca0cd9ed086efce6fd4d0b46_umwPiqSjkc.png?height=256&lazyload=true&maxWidth=750&width=2044)

The process of calling server APIs is illustrated in the following diagram:

![](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/767cf78bcf0d9ebcec219621b0f0a3b0_ryI2fGTexu.png?height=214&lazyload=true&maxWidth=800&width=2920)

  * Create apps. In the [Developer Console](https://open.larksuite.com/app), create custom apps or store apps according to actual needs.



 __

Only users with ISV qualifications can create store apps. For more information , see[How to join Lark Open Platform as an ISV](/document/uMzNwEjLzcDMx4yM3ATM/uUzNwEjL1cDMx4SN3ATM).

  * [Obtain an access token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM). Lark Open Platform provides various types of access tokens, which represent different resource access permissions. When calling APIs, the access token needs to be included in the HTTP header to access resources within the defined permissions.

  * [Apply for API scopes](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN). If you want to call the API, you must get the scope to call the interface first. If it involves accessing sensitive fields, you also need to get the scope to access sensitive fields.

  * [(Optional) Configure data permissions](/document/home/introduction-to-scope-and-authorization/configure-app-data-permissions). When an app requests permissions for certain APIs (e.g., Contacts, Lark HR Enterprise Edition), it needs to configure the corresponding data permissions and submit them for review. The permissions take effect after the review is approved, enabling successful data retrieval through API calls. Otherwise, an authorization error will be returned when invoking the API.

  * [(Optional) Set IP whitelist](/document/ukTMukTMukTM/ucTMxYjL3ETM24yNxEjN). To enhance app security, you can set an IP whitelist for your app. Only requests originating from whitelisted IP addresses will be responded to by the Lark Open Platform. Otherwise, the requests will be rejected.

  * [Call the API](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/get-). After completing the above steps, you can call the open API. Users can refer to the API documentation to understand the specific functions of the API.




[Previous:Message Shortcuts](/document/client-docs/extensions/message-shortcuts)[Next:Obtain access tokens](/document/server-docs/getting-started/api-access-token/app-access-token-development-guide)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=2d18ae7e-76b1-49f8-aaa7-e17a291d7c22&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=2edf8f8e-18cc-457e-b019-0f126ca7488e&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgetting-started%2Fgetting-started&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=2d18ae7e-76b1-49f8-aaa7-e17a291d7c22&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=2edf8f8e-18cc-457e-b019-0f126ca7488e&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgetting-started%2Fgetting-started&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
