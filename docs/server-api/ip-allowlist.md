---
title: Set IP allowlist
url: https://open.larksuite.com/document/server-docs/getting-started/ip-allowlist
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

Set IP allowlist

# Set IP allowlist

Last updated on 2023-11-10

The contents of this article

Introduction

Restrictions

Procedure

# Set IP allowlist

## Introduction

In order to improve the security of app access, developers can set the IP allowlist that are allowed to access the Lark server APIs. Requests from IP addresses that are not in the allowlist will be rejected and error messages will be returned. The error code is `99991401`. For details about this error code, see [Common error codes](/document/ukTMukTMukTM/ugjM14COyUjL4ITN).

 __

  * IP allowlist does not take effect on access_token related interfaces.
  * It takes effect immediately after the IP allowlist is configured.
  * Multiple IP addresses can be configured.
  * The IP allowlist function is disabled by default. It needs to be manually configured to be enabled.



## Restrictions

  * IP addresses can only be IPv4 addresses, not IPv6 addresses, and must be public IP addresses.

To learn how to obtain a public IP address, you can refer to the troubleshooting suggestions for error code `99991401` in the [Common error codes](/document/ukTMukTMukTM/ugjM14COyUjL4ITN).

  * Only a single IP address can be configured, not an IP segment. For example, you cannot configure `172.170.0.0`, which means setting the `172.170.x.x` range as an IP whitelist.




## Procedure

  1. Log in to the [Developer Console](https://open.larksuite.com/app).

  2. In the app list, click the specified app to enter the app details page.

  3. Click **Security Settings** and set it to **IP allowlist** section.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  4. Fill in a valid IPv4 address and click **Add**.




[Previous:Configure app data permissions](/document/home/introduction-to-scope-and-authorization/configure-app-data-permissions)[Next:Calling APIs](/document/server-docs/getting-started/api-access-token/get-)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Introduction

Restrictions

Procedure

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=aabf30eb-84eb-4a6a-9010-4e45ba4d318a&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=ec9cd8ac-9ea1-4788-ae58-e485f6730c7f&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgetting-started%2Fip-allowlist&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=aabf30eb-84eb-4a6a-9010-4e45ba4d318a&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=ec9cd8ac-9ea1-4788-ae58-e485f6730c7f&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgetting-started%2Fip-allowlist&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
