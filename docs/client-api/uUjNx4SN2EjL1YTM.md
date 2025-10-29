---
title: getSystemInfoSync
url: https://open.larksuite.com/document/uYjL24iN/uUjNx4SN2EjL1YTM
section: client-api
last_updated: Last updated on 2022-03-11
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

[getSystemInfo](/document/client-docs/gadget/-web-app-api/device/system-information/getsysteminfo)

[getSystemInfoSync](/document/client-docs/gadget/-web-app-api/device/system-information/getsysteminfosync)

NFC

Bluetooth

BLE

Beacon

Scan Code

Wi-Fi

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

[Client API](/document/client-docs/h5/)[Web app/Gadget API](/document/client-docs/h5/)[Device](/document/client-docs/gadget/-web-app-api/device/system-information/getsysteminfo)[System Information](/document/client-docs/gadget/-web-app-api/device/system-information/getsysteminfo)

getSystemInfoSync

# getSystemInfoSync

Last updated on 2022-03-11

The contents of this article

Support

Input

Output

Sample code

Known issues

# getSystemInfoSync()

Obtains system information

## Support

App capability| Android| iOS| PC| Preview  
---|---|---|---|---  
  
Gadget

| 

 **✓**

| 

 **✓**

| 

 **✓**

| 

Preview  
  
Web app

| 

 **X**

| 

 **X**

| 

 **X**

| 

/  
  
## Input

None

## Output

Return value is of the `object` type, whose properties are the same as the extension properties of the object returned in `success` by an asynchronous method  
Refer to [getSystemInfo](/document/uYjL24iN/uQjNx4CN2EjL0YTM)

## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget
    
    
    try {
    
        let result = tt.getSystemInfoSync();
    
        console.log(`getSystemInfoSync success: ${JSON.stringify(result)}`);
    
    } catch (error) {
    
        console.log(`getSystemInfoSync fail: ${JSON.stringify(error)}`);
    
    }

Sample return object for `success`:
    
    
    {
    
      "errMsg": "getSystemInfo:ok",
    
      "system": "11.4.0",
    
      "platform": "darwin",
    
      "appName": "Lark",
    
      "version": "5.1.0",
    
      "language": "zh_CN",
    
      "SDKVersion": "1.9.56",
    
      "screenWidth": 1322,
    
      "screenHeight": 913,
    
      "windowWidth": 1322,
    
      "windowHeight": 913,
    
      "pixelRatio": 2,
    
      "statusBarHeight": 0,
    
      "safeArea": {
    
        "left": 0,
    
        "right": 1322,
    
        "top": 0,
    
        "bottom": 913,
    
        "width": 1322,
    
        "height": 913
    
      },
    
      "navigationBarSafeArea": {
    
        "left": 0,
    
        "right": 1268,
    
        "top": 0,
    
        "bottom": 36,
    
        "width": 1268,
    
        "height": 36
    
      },
    
      "brand": "PC",
    
      "model": "PC",
    
      "fontSizeSetting": 12
    
    }

## Known issues

Refer to [getSystemInfo](/document/uYjL24iN/uQjNx4CN2EjL0YTM)

[Previous:getSystemInfo](/document/client-docs/gadget/-web-app-api/device/system-information/getsysteminfo)[Next:NFC integration](/document/client-docs/gadget/-web-app-api/device/nfc/nfc-development-guide)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Support

Input

Output

Sample code

Known issues

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=ad081253-c297-451b-bc0d-6d712be86c24&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=15a99f49-9db7-449b-bdcb-1039b5306e87&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuUjNx4SN2EjL1YTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=ad081253-c297-451b-bc0d-6d712be86c24&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=15a99f49-9db7-449b-bdcb-1039b5306e87&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuUjNx4SN2EjL1YTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
