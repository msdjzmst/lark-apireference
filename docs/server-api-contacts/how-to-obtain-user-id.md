---
title: How to Obtain User ID
url: https://open.larksuite.com/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-user-id
section: server-api-contacts
last_updated: Last updated on 2024-03-18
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

How to Obtain User ID

# How to Obtain User ID

Last updated on 2024-03-18

The contents of this article

Prerequisites

1\. Open the API debugger and find the "Obtain user ID via email or mobile number" API

2\. Get the authentication credentials and set the parameters

3\. Debug and get User ID

# How do I get my User ID?

## Prerequisites

  * [You have enabled the "Get User ID via cell phone number or email" permission (`contact:user.id:readonly`)](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-fix-the-99991672-error)

  * [Enabled "Get User ID" permission (`contact:user.employee_id:readonly`)](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-fix-the-99991672-error)




## 1\. Open the API debugger and find the "Obtain user ID via email or mobile number" API

Open Lark Open Platform [API debugging console](https://open.larksuite.com/api-explorer?from=op_doc_tab), and find "Get user ID by cell phone number or email" under "Address Book" in the left API directory, click it to switch the current debugging API to "Obtain user ID via email or mobile number" Get user ID by mobile phone number or email".

> You can enter "Obtain user ID via email or mobile number" in the search box at the top of the API list to locate it quickly.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

## 2\. Get the authentication credentials and set the parameters

  1. Click "Click to get" in tenant_access_token in "View Authentication Credentials" on the left side of the API debugger (if you have already gotten it before, you can click the Refresh button to refresh the authentication credentials.

  2. Click the parameter list on the right, and set the _user_id_type_ parameter in the query parameter Tab to _user_id_.

  3. Switch to the Request Body Tab, delete the ID from the request body, and change the _mobiles_ parameter to your own cell phone number.




![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

### 3\. Debug and get User ID

Click "Start Debugging" on the right to invoke the interface. When the call is successful, you can get your User ID in the response body below.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

[Previous:How to Obtain Union ID](/document/faq/trouble-shooting/how-to-obtain-union-id)[Next:How to Obtain App ID](/document/faq/trouble-shooting/how-to-obtain-app-id)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Prerequisites

1\. Open the API debugger and find the "Obtain user ID via email or mobile number" API

2\. Get the authentication credentials and set the parameters

3\. Debug and get User ID

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=a97a0474-bd50-48a6-b2a7-b453c2c454c7&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=2728936d-3998-4cb7-b748-34d82419df82&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FugTN1YjL4UTN24CO1UjN%2Ftrouble-shooting%2Fhow-to-obtain-user-id&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=a97a0474-bd50-48a6-b2a7-b453c2c454c7&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=2728936d-3998-4cb7-b748-34d82419df82&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FugTN1YjL4UTN24CO1UjN%2Ftrouble-shooting%2Fhow-to-obtain-user-id&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
