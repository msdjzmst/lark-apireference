---
title: API Scopes
url: https://open.larksuite.com/document/client-docs/gadget/-web-app-api/api-scopes
section: client-api
last_updated: Last updated on 2024-01-31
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

API Scopes

# API Scopes

Last updated on 2024-01-31

The contents of this article

Overview

Default behaviors

Permission scopes

Authorization validity

System permissions

# API permissions

## Overview

To strictly protect user information, certain client-side APIs can’t be called without user authorization. **Please ensure compatibility with the scenario where a user refuses the authorization**. This guide describes how to deal with authorization requests, and properly call these APIs.

Each of these APIs belongs to a permission scope. Users can authorize a scope to use all the APIs in this scope.

## Default behaviors

  * If the permission is not authorized, a pop-up window asking for permission will be displayed. After authorization, the subsequent logic of the API will be executed.
  * If the API has been authorized, the API logic is executed directly.
  * If the user has refused the authorization, the fail callback will be executed, and a pop-up window will be displayed to direct the user to the permission settings page.



![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

## Permission scopes

scope| API| Permission| Description| Authorization to the client is required  
---|---|---|---|---  
`scope.userInfo`| [getUserInfo](/document/uYjL24iN/ucjMx4yNyEjL3ITM)| User Information| Gets your basic information (nickname, profile photo, gender, region, etc.).| ✓( **Effective for Lark 5.2 and later** )  
`scope.userLocation`| [openLocation](/document/uYjL24iN/uQTOz4CN5MjL0kzM)| Location| Accesses your location information| ✓  
`scope.record`| [getRecorderManager](/document/uYjL24iN/uQDOx4CN4EjL0gTM)| Microphone| Accesses your microphone| ✓  
`scope.writePhotosAlbum`| [saveImageToPhotosAlbum](/document/uYjL24iN/uUTMx4SNxEjL1ETM)| Save to album| Saves images or videos to your album| ✓  
`scope.clipboard`| [getClipboardData](/document/uYjL24iN/uczNx4yN3EjL3cTM)| Clipboard| Accesses your clipboard| ✓  
`scope.bluetooth`| [openBluetoothAdapter](/document/uYjL24iN/ugzNxYjL4cTM24CO3EjN)| Bluetooth| Accesses your bluetooth| ✓  
  
## Authorization validity

If a user has approved or refused authorization, the authorization information is logged. In Lark 3.5 or later, the authorization information is synced to the server. No reauthorization is required when a user changes a device or reinstalls after uninstallation.

## System permissions

System permissions are required for some APIs. When calling these APIs, users need to turn the permission on for Lark.

The permission settings of different operating systems are similar, but you should know that they may vary.

 __

When calling an API that requires both gadget and system permissions, the gadget authorization pop-up window may appear first before the system authorization pop-up window.

[ Previous:API Overview](/document/client-docs/gadget/-web-app-api/api-overview)[Next:Standard Object Input](/document/client-docs/gadget/-web-app-api/standard-object-input)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Overview

Default behaviors

Permission scopes

Authorization validity

System permissions

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=63dbf0ab-b744-41b7-9718-6e0a61eed7dd&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=65926680-6920-4b24-a8d2-76ce835d937d&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fclient-docs%2Fgadget%2F-web-app-api%2Fapi-scopes&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=63dbf0ab-b744-41b7-9718-6e0a61eed7dd&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=65926680-6920-4b24-a8d2-76ce835d937d&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fclient-docs%2Fgadget%2F-web-app-api%2Fapi-scopes&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
