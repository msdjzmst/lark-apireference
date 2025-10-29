---
title: How to choose which type of Token to use
url: https://open.larksuite.com/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-choose-which-type-of-token-to-use
section: server-api-approval
last_updated: Last updated on 2023-08-01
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

SSO&End User Consent

AppLink Protocol

Tools and SDKs

FAQ

Trouble Shooting

[How to choose which type of Token to use](/document/faq/trouble-shooting/how-to-choose-which-type-of-token-to-use)

[How to Obtain OpenID](/document/faq/trouble-shooting/how-to-obtain-openid)

[How to Obtain Union ID](/document/faq/trouble-shooting/how-to-obtain-union-id)

[How to Obtain User ID](/document/faq/trouble-shooting/how-to-obtain-user-id)

[How to Obtain App ID](/document/faq/trouble-shooting/how-to-obtain-app-id)

[How to enable Bot Ability](/document/faq/trouble-shooting/how-to-enable-bot-ability)

[How to request the required scope for the application](/document/faq/trouble-shooting/how-to-fix-the-99991672-error)

[How to resolve tenant token invalid (999991663) error](/document/faq/trouble-shooting/how-to-fix-99991663-error)

[How to resolve the authorization page 20029 error](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-resolve-the-authorization-page-20029-error)

Server-side develop

[Other](/document/faq/others)

[Gadget](/document/faq/gadget)

[Devtools](/document/faq/devtools)

[App management and publishing](/document/faq/app-management-and-publishing)

[Questions related to ISV](/document/faq/questions-related-to-isv)

[Authorization credential](/document/faq/authorization-credential)

[App permission](/document/faq/app-permission)

[Event subscriptions](/document/faq/event-subscriptions)

Management Practice

Platform Notices

Deprecated Guides

Configure App Entry

[Developer Guides](/document/client-docs/intro)[FAQ](/document/faq/trouble-shooting/how-to-choose-which-type-of-token-to-use)[Trouble Shooting](/document/faq/trouble-shooting/how-to-choose-which-type-of-token-to-use)

How to choose which type of Token to use

# How to choose which type of Token to use

Last updated on 2023-08-01

The contents of this article

Tenant Access Token

User Access Token

# How to choose which type of Token to use

When you call OpenAPI on Lark Open Platform, some interfaces support both Tenant Access Token and User Access Token, for different types of Token, you can check [Get Access Credentials](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM) for more details.

## Tenant Access Token

Tenant Access Token represents the use of **application's identity** to operate OpenAPI, the scope of data resources that the API can operate is limited by the scope of resources that **application's identity can operate**.

If your business logic does not need to operate the user's data resources, but only the resources owned by the application (such as creating cloud documents under the application's own document directory space), it is recommended to use the Tenant Access Token without additional authorization.

## User Access Token

The User Access Token represents the identity of the user using the **application** to operate the OpenAPI. The scope of data resources that the API can operate is limited by the scope of resources that the **user's identity can operate**.

If your business logic requires manipulation of the user's data resources (e.g., you need to create cloud documents under the user's document directory space), it is recommended to use User Access Token without additional authorization request. If you use Tenant Access Token, you will need to additionally add the appropriate authorization at the resource level for the application.

[Previous:API Explorer Guide](/document/tools-and-resources/api-explorer-guide)[Next:How to Obtain OpenID](/document/faq/trouble-shooting/how-to-obtain-openid)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Tenant Access Token

User Access Token

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=28abad4e-be94-4b17-a22d-1d6f12b2343d&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=da4e684b-821c-463e-b174-ce0ad4560e53&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FugTN1YjL4UTN24CO1UjN%2Ftrouble-shooting%2Fhow-to-choose-which-type-of-token-to-use&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=28abad4e-be94-4b17-a22d-1d6f12b2343d&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=da4e684b-821c-463e-b174-ce0ad4560e53&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FugTN1YjL4UTN24CO1UjN%2Ftrouble-shooting%2Fhow-to-choose-which-type-of-token-to-use&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
