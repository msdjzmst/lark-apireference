---
title: Example Code
url: https://open.larksuite.com/document/client-docs/example-code
section: client-api
last_updated: Last updated on 2024-05-06
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

Search content

Web app/Gadget API

[JSAPI Overview](/document/client-docs/h5/)

[Gadget API list (Not Recommended)](/document/uYjL24iN/ucjL34yN/gadget-api-list)

[Example Code](/document/client-docs/example-code)

[API Overview](/document/client-docs/gadget/-web-app-api/api-overview)

[API Scopes](/document/client-docs/gadget/-web-app-api/api-scopes)

[Standard Object Input](/document/client-docs/gadget/-web-app-api/standard-object-input)

[Version compatibility](/document/client-docs/gadget/-web-app-api/version-compatibility)

[Errno](/document/client-docs/gadget/-web-app-api/errno)

Open Ability

Interface

Device

File

Media

Navigation

Network

Location

Cache

TTML

Update

Docs Add-ons

Base Extension

Blocks

Gadget Basic Components (Not Recommended)

Deprecated Version (Not Recommended)

[Client API](/document/client-docs/h5/)[Web app/Gadget API](/document/client-docs/h5/)

Example Code

# Example Code

Last updated on 2024-05-06

The contents of this article

Instructions on using the gadget sample code package

Instructions on using the web app sample code package

# Sample Code

We provide developers with sample codes for gadgets and web apps. Please feel free to download:  


Parameter| Code package download| Instructions  
---|---|---  
Gadget (API and Component)| [microapp-demo.zip](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/c73e19d3c910e185c0b76831e8773004_PP9jXkOARb.zip)| [Instructions](/document/uYjL24iN/uYDM04iNwQjL2ADN)  
Web app (API)| [h5-sdk-demo.zip](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/93323479bf225067f9c709511af36651_rZ8ypRWcmS.zip)| [Instructions](/document/uYjL24iN/uYDM04iNwQjL2ADN#1757f090)  
  
## Instructions on using the gadget sample code package

  1. Click "Gadget" > "Code Package Download" to download the zip package, and then unpack the file.
  2. Download and install [Lark Developer Tools](/document/uYjL24iN/ucDOzYjL3gzM24yN4MjN).
  3. Open Lark Developer Tools, click "Login" at the bottom left corner, select "Lark" for the login environment, and scan the QR code to log in.
  4. Select "Gadget" in the left navigation bar, and click "Import Project" at the upper right corner to select the unzipped sample code package.



![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  5. Upon successful import, you can see the IDE as follows:



![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

If you click "Preview" or "Real Device Debugging", an error will occur:

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

This is because we haven't associated the sample code with an app. Hence, we need to create a Lark app.

  6. To create a Lark app, see "Create an app" in [Quick gadget development](/document/home/develop-a-gadget-in-5-minutes/create-a-custom-app).

  7. After creating the app, open the "project.config.json" file, replace "app_id" with the app_id of the app you created, and save the file.




![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  8. Re-click "Preview" or "Real Device Debugging", and the app will run successfully.



![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  9. For a quick understanding of the meaning and structure of the files in the gadget sample code package, how to call the gadget components and APIs, and how to debug and publish the gadget, please refer to the tutorial [Quick gadget development](/document/home/develop-a-gadget-in-5-minutes/create-a-custom-app).



## Instructions on using the web app sample code package

  1. Click "Web App" > "Code Package Download" to download the zip package, and then unpack the file.
  2. The import of web app items in [Lark Developer Tools](/document/uYjL24iN/ucDOzYjL3gzM24yN4MjN) is not supported. You can import the files into a compiler to view them.
  3. Use [Lark Developer Tools](/document/uYjL24iN/ucDOzYjL3gzM24yN4MjN) to write your web app. To learn about how to develop a web app, see the beginner's tutorial [Rapidly Integrate a Web App](/document/home/integrating-web-apps-in-5-minutes/create-app-and-configuration).



[Previous:Gadget API list (Not Recommended)](/document/uYjL24iN/ucjL34yN/gadget-api-list)[Next:API Overview](/document/client-docs/gadget/-web-app-api/api-overview)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Instructions on using the gadget sample code package

Instructions on using the web app sample code package

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=769901f2-9824-4403-970a-6d004a01dec7&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=c42de505-1713-4bcc-951b-d705c8d3fc5f&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fclient-docs%2Fexample-code&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=769901f2-9824-4403-970a-6d004a01dec7&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=c42de505-1713-4bcc-951b-d705c8d3fc5f&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fclient-docs%2Fexample-code&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
