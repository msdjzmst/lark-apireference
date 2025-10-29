---
title: Application types
url: https://open.larksuite.com/document/home/app-types-introduction/overview
section: developer-guides
last_updated: Last updated on 2024-07-19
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

Application types

# Application types

Last updated on 2024-07-19

The contents of this article

What is an application?

Application types

Custom app development process

Store app development process

# Introduction to Application Types

## What is an application?

Applications are the means by which developers provide services to internal or external users. They are typically manifested as robots, web pages, mini-programs, and other forms, and serve as the vehicle for developers to access the open capabilities provided by Lark.

After joining the Lark Open Platform, developers need to create applications and obtain relevant permissions to access various capabilities. They can customize the development through API calls or embedding of SDKs, integrating a wealth of Lark's open capabilities. This enables the development of personalized office applications according to actual needs, thereby creating efficient working methods.

## Application types

According to the method of deployment, applications can be divided into two types:

  *  **Custom Apps** : Developed by internal personnel or authorized developers within an enterprise, these apps can only be published and used within the same enterprise.

  *  **Store Apps** : Developed by third-party service providers, these apps are published in the [Lark App Directory](https://app.larksuite.com/) and can be installed and used by all Lark tenants.




 __

  * If your application is intended for use only by users within the same tenant and does not need to be shared outside the tenant, you can choose to create a custom app.
  * If you want to list the application you developed in the app directory and make it available to different Lark tenants, you can choose to create a store app.



 **Application Type**|  **Developer**|  **User**|  **Supported Features**|  **Supports Listing in Application Directory**  
---|---|---|---|---  
Custom Apps| Internal developers of the enterprise or authorized service providers| Internal personnel of the enterprise| Gadgets, Web apps, Bots, Blocks| No  
Store Apps| Independent service providers| Enterprise internal personnel who purchase and enable the app| Gadgets, Web apps, Bots, Blocks| Yes, must meet listing requirements. For the listing process, please refer to [App Store Application Listing Process](/document/uMzNwEjLzcDMx4yM3ATM/ugzNwEjL4cDMx4CO3ATM#5c6489f5).  
  
## Custom app development process

Custom apps are developed by internal personnel or authorized developers, released and used by internal staff within an enterprise. Enterprises or organizations on Lark can independently develop custom apps based on Lark's open capabilities to meet personalized requirements in office scenarios. These applications do not require review by the Lark team and can be used once approved by the tenant admin.

 __

  * Custom apps are limited to development, review, and usage within a single tenant. The developers, administrators, and users of the application all belong to the same tenant and are not visible to external parties. No custom apps can be used by other organizations.
  * Lark official and third-party entities do not participate in the management process of custom apps.



The development and deployment process for a custom app is as follows. For a details, please refer to the [Development Process Overview](/document/home/introduction-to-custom-app-development/self-built-application-development-process).

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  1.  **Join a tenant** : Developers [create](https://www.larksuite.com/hc/en-US/articles/360023713853) or [join](https://www.larksuite.com/hc/en-US/articles/360043257294) a Lark tenant.

  2.  **Develop an app** : Developers create a custom app in the [Developer Console](https://open.larksuite.com/app) and complete frontend and backend development.

  3.  **Release and review** : Developers submit a version release application in the [Developer Console](https://open.larksuite.com/app), and the custom app goes through **tenant admin** review. Refer to the [Custom app review guide](https://www.larksuite.com/hc/en-US/articles/360048488346) for more information.

  4.  **Use the Application** : After the application is approved in the release process, members within the tenant's [availability](/document/home/introduction-to-scope-and-authorization/availability) range can find and use the application in the Lark client's search, workplace, message list, and other entry points.




## Store app development process

Store apps are developed by Independent Software Vendors (ISVs) based on Lark's open capabilities and listed in the [Lark App Directory](https://app.larksuite.com/) for enterprises on Lark to use.

Store apps are suitable for ISVs to develop and provide general-purpose product applications. ISVs can promote their unique capabilities to a wide range of users through the Lark platform, facilitating widespread dissemination. Store apps require review by the Lark official team before being listed in the app directory.

 __

Enterprise administrators and users can easily find and install applications through the Lark App Directory. As an app developer, the Lark App Directory can help you gain enterprise customers and revenue from within the country.

The development and listing process for a store app is as follows. For more details, please refer to [Process Overview](/document/uMzNwEjLzcDMx4yM3ATM/ugzNwEjL4cDMx4CO3ATM).

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  1.  **Settlement and verification** : Any organization wishing to develop a store app and list it in the [Lark App Directory](https://app.larksuite.com/) must pass ISV verification. Refer to [ISV Entry](/document/uMzNwEjLzcDMx4yM3ATM/uUzNwEjL1cDMx4SN3ATM) for details.

  2.  **Develop an app** : Developers create a store app in the [Developer Console](https://open.larksuite.com/app) and complete frontend and backend development.

  3.  **Listing review** : The listing of Store apps requires strict review by the official Lark operation. Refer to [Develop and List Store Apps](/document/uMzNwEjLzcDMx4yM3ATM/uYzNwEjL2cDMx4iN3ATM).

  4.  **Installation and use** : After the store app passes the listing review, any Lark tenant can find and install the application in the [Lark App Directory](https://app.larksuite.com/). After the tenant admin authorizes the application in the application market, this application will appear on the Lark workplace of the enterprise members, and they can start using it.




 __

  * To install a store app, a tenant must go through the review and configuration process by the tenant admin in the[Lark Admin Console](https://larksuite.com/admin).
  * The tenant admin is responsible for reviewing and approving application installation and usage requests from regular members.
  * A store app can be installed in multiple tenants.
  * Store apps need to hold the enterprise's [access token](/document/home/quickly-develop-three-party-approvals/creating-applications-and-requesting-permissions) , and then access the enterprise's data on Lark with the authorization credentials.



[Previous:Lark Open Capabilities Introduction](/document/client-docs/intro)[Next:Application capabilities](/document/home/app-types-introduction/robots-web-applications-and-mini-programs)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

What is an application?

Application types

Custom app development process

Store app development process

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=99cac81e-2248-4b10-b092-ee4de275d120&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=e4a87c05-0b53-4302-af7f-2fe77ec90a70&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fhome%2Fapp-types-introduction%2Foverview&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=99cac81e-2248-4b10-b092-ee4de275d120&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=e4a87c05-0b53-4302-af7f-2fe77ec90a70&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fhome%2Fapp-types-introduction%2Foverview&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
