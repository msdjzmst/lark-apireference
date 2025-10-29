---
title: onGetWifiList
url: https://open.larksuite.com/document/uYjL24iN/uYDO4UjL2gDO14iN4gTN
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

onGetWifiList

# onGetWifiList

Last updated on 2021-05-23

The contents of this article

Input

Demo

# `onGetWifiList`

Callback for getWifiList

## Input

function callback

callback function for getWifiList

callback args

Name| DataType| Description  
---|---|---  
`wifiList`| `wifiInfo`| Wi-Fi List  
  
wifiInfo

Name| DataType| Description  
---|---|---  
`SSID`| `string`| Wi-Fi SSID  
`BSSID`| `string`| Wi-Fi BSSID  
`secure`| `boolean`| Wi-Fi security  
`signalStrength`| `number`| Wi-Fi signalStrength  
  
## Demo
    
    
    var callback = function(res){
    
    	console.log(res)
    
    }
    
    tt.onGetWifiList(callback)
    
    tt.offGetWifiList(callback)

[Previous:getWifiList](/document/client-docs/gadget/-web-app-api/device/wi-fi/getwifilist)[Next:offGetWifiList](/document/client-docs/gadget/-web-app-api/device/wi-fi/offgetwifilist)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=b50e0b80-aaa7-44b5-b0f1-a0888c600b4d&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=79557e42-af94-476c-ac4f-3fa721aa7283&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuYDO4UjL2gDO14iN4gTN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=b50e0b80-aaa7-44b5-b0f1-a0888c600b4d&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=79557e42-af94-476c-ac4f-3fa721aa7283&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuYDO4UjL2gDO14iN4gTN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
