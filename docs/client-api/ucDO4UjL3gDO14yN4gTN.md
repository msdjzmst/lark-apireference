---
title: offGetWifiList
url: https://open.larksuite.com/document/uYjL24iN/ucDO4UjL3gDO14yN4gTN
section: client-api
last_updated: Last updated on 2021-05-23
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

System Information

NFC

Bluetooth

BLE

Beacon

Scan Code

Wi-Fi

[getConnectedWifi](/document/client-docs/gadget/-web-app-api/device/wi-fi/getconnectedwifi)

[getWifiStatus](/document/client-docs/gadget/-web-app-api/device/wi-fi/getwifistatus)

[getWifiList](/document/client-docs/gadget/-web-app-api/device/wi-fi/getwifilist)

[onGetWifiList](/document/client-docs/gadget/-web-app-api/device/wi-fi/ongetwifilist)

[offGetWifiList](/document/client-docs/gadget/-web-app-api/device/wi-fi/offgetwifilist)

Clipboard

Network Status

Screen Brightness

User Screenshot Event

Accelerometer

Make a Phone Call

Vibrate

Compass

performance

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

[Client API](/document/client-docs/h5/)[Web app/Gadget API](/document/client-docs/h5/)[Device](/document/client-docs/gadget/-web-app-api/device/system-information/getsysteminfo)[Wi-Fi](/document/client-docs/gadget/-web-app-api/device/wi-fi/getconnectedwifi)

offGetWifiList

# offGetWifiList

Last updated on 2021-05-23

The contents of this article

Input

Demo

# `offGetWifiList`

cancel callback for getWifiList

## Input

function callbackcallback function for getWifiList

## Demo
    
    
    var callback = function(res){
    
    	console.log(res)
    
    }
    
    tt.onGetWifiList(callback)
    
    tt.offGetWifiList(callback)

[Previous:onGetWifiList](/document/client-docs/gadget/-web-app-api/device/wi-fi/ongetwifilist)[Next:setClipboardData](/document/client-docs/gadget/-web-app-api/device/clipboard/setclipboarddata)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Input

Demo

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=7b8cdb48-d017-4551-b851-ed545ac37591&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=f055a745-f714-4fab-bb27-cf37bb96730f&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FucDO4UjL3gDO14yN4gTN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=7b8cdb48-d017-4551-b851-ed545ac37591&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=f055a745-f714-4fab-bb27-cf37bb96730f&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FucDO4UjL3gDO14yN4gTN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
