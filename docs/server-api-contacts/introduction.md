---
title: User identification concepts
url: https://open.larksuite.com/document/home/user-identity-introduction/introduction
section: server-api-contacts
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

[App Authentication](/document/home/introduction-to-scope-and-authorization/overview)

User Identification

[User identification concepts](/document/home/user-identity-introduction/introduction)

[Application example](/document/home/user-identity-introduction/larkid)

[How to choose ID](/document/home/user-identity-introduction/user-id)

[How to get ID](/document/home/user-identity-introduction/open-id)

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

[Developer Guides](/document/client-docs/intro)[Platform Introduction](/document/client-docs/intro)[Basic Concepts](/document/home/introduction-to-scope-and-authorization/overview)[User Identification](/document/home/user-identity-introduction/introduction)

User identification concepts

# User identification concepts

Last updated on 2023-09-13

The contents of this article

Different Types of User IDs

# Introduction to User Identity

User identity is an important concept to understand when developing apps for Lark. In Lark, there are multiple IDs that identify user identity. This article will quickly explain the concepts behind these IDs and their underlying design logic, helping you find the most appropriate usage.

 __

Data of applications under different tenants is always isolated.

![](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/49886d133004ba8c1d5d311af0a15c86_bd6uUjtqFB.png?height=645&lazyload=true&maxWidth=750&width=1280)

## Different Types of User IDs

Lark isolates user identity at different levels to ensure data security. Overall, user identity has the following types:

  * Physical user identity (`lark_id`), also known as the global ID.

  * User identity within a tenant (`user_id`)

  * User identity within an app (`open_id`)

  * Unified identity across multiple applications developed by the same app provider (`union_id`)




ID| Definition| Generation Method| Notes  
---|---|---|---  
  
lark_id

| 

Global ID, the physical user identity. Newly registered Lark users belong to personal identity, and you can see the label "Lark Personal Edition" in the Lark app.

 __

Lark Personal Edition cannot access the enterprise's admin console for organization management. You can become a member within a tenant by clicking " **Join Team** " on the client interface, which refers to the **tenant** in Lark.

| 

When a user registers and logs in to Lark using a mobile phone number, a global lark_id is generated in Lark.

| 

lark_id is not visible to developers or regular Lark users, and developers do not need to pay attention to it.  
  
user_id

| 

User identity within a tenant. The user_id of the same Lark user in tenant A and tenant B is different.

 __

user_id is also known as employee_id, and in most cases, these two concepts are completely equivalent (except for Lark's recruitment business).

| 

User_id can be directly specified when an employee is hired by calling the [Create User](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/create) API. It can also be specified by the enterprise administrator when adding a user.  
  
It is recommended for enterprises to use meaningful fields such as email prefix, employee ID, or mobile phone number as the user_id for employees. This helps maintain consistency with the enterprise's existing business systems in user identity.  
  
If the user_id field is not specified when calling the Create User API, the system will generate a random string as the user_id for that user.

| 

A Lark user can join multiple tenants at the same time, and their identities within each tenant are logically independent and isolated at the data level.  
In scenarios where users "leave and rejoin" an organization, a well-designed rule for user_id is beneficial for maintaining the account system.  
  
open_id

| 

User identity within an app. The open_id for the same user_id in different apps is different and the value is prefixed with ou_, for example, `ou_c99c5f35d542efc7ee492afe11af19ef`.

| 

open_id is an identity identifier that exists only within a specific app for a user. Its generation is assigned by the system when the user first enables the app. This field is "read-only" for developers.

| 

 **Do not use open_id for data communication between applications**. A common mistake is to obtain the user's open_id using the authentication credentials of app A and directly use it in app B. This situation will prompt an error message for cross-application operations, as shown in the following figure:![](https://sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/b105d490d0f8176ceabc5db079745057_3MqIXgraZ2.png?height=357&lazyload=true&width=1280)  
  
union_id

| 

Unified identity of the user across multiple apps provided by the same app provider.  
  
Allows the app developer to associate the same user (identified by user_id) across multiple apps. In scenarios requiring cross-app user ID association, developers can use the union_id provided by the Lark Open Platform. The union_id is prefixed with on_, for example, `on_cad4860e7af114fb4ff6c5d496d1dd76`.

| 

union_id is also an identity identifier that exists only within a specific app for a user. Its generation is assigned by the system when the user first enables the app. This field is "read-only" for developers.

| 

An app provider is an organizational concept, not a developer-oriented concept.  
  
[Previous:App Authentication](/document/home/introduction-to-scope-and-authorization/overview)[Next:Application example](/document/home/user-identity-introduction/larkid)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Different Types of User IDs

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=7a34e3be-3010-47e1-a842-d9f8e0796be2&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=0c08305a-2644-4da4-ada0-d0e5e8444eaa&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fhome%2Fuser-identity-introduction%2Fintroduction&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=7a34e3be-3010-47e1-a842-d9f8e0796be2&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=0c08305a-2644-4da4-ada0-d0e5e8444eaa&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fhome%2Fuser-identity-introduction%2Fintroduction&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
