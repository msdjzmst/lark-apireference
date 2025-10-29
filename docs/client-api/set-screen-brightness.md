---
title: setScreenBrightness
url: https://open.larksuite.com/document/uYjL24iN/uIjNx4iM2EjLyYTM/set-screen-brightness
section: client-api
last_updated: Last updated on 2023-09-11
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

Clipboard

Network Status

Screen Brightness

[setScreenBrightness](/document/client-docs/gadget/-web-app-api/device/screen-brightness/set-screen-brightness)

[getScreenBrightness](/document/client-docs/gadget/-web-app-api/device/screen-brightness/get-screen-brightness)

[setKeepScreenOn](/document/client-docs/gadget/-web-app-api/device/screen-brightness/setkeepscreenon)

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

[Client API](/document/client-docs/h5/)[Web app/Gadget API](/document/client-docs/h5/)[Device](/document/client-docs/gadget/-web-app-api/device/system-information/getsysteminfo)[Screen Brightness](/document/client-docs/gadget/-web-app-api/device/screen-brightness/set-screen-brightness)

setScreenBrightness

# setScreenBrightness

Last updated on 2023-09-11

The contents of this article

Support

Input

Output

Sample code

# setScreenBrightness(Object object)

Sets the screen brightness.

 __

For Android devices, this API only works in the gadget or web application; for iOS devices, this API still works even if you leave the gadget or web application.

## Support

App capability| Android| iOS| PC| Preview  
---|---|---|---|---  
  
Gadget

| 

V3.42.0+

| 

V3.42.0+

| 

 **X**

| 

Preview  
  
Web app

| 

V3.44.0+

| 

V3.44.0+

| 

 **X**

| 

Preview  
  
## Input

Inherits [standard object input](/document/uYjL24iN/ukzNy4SO3IjL5cjM), and has the following extension properties:

Name |  Data type |  Required |  Default value |  Description   
---|---|---|---|---  
  
value

| 

number

| 

Yes

| | 

Screen brightness to be set, ranging from 0-1. 0: darkest; 1: brightest.

 **Example value** : `0.8`

 **Minimum value** : `0`

 **Maximum value** : `1`  
  
## Output

Inherits [standard object output](/document/uYjL24iN/ukzNy4SO3IjL5cjM#8c92acb8), without extension property

## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget

Preview web app
    
    
    tt.setScreenBrightness({
    
        "value": 0.8,
    
        success(res) {
    
          console.log(JSON.stringify(res));
    
        },
    
        fail(res) {
    
          console.log(`setScreenBrightness fail: ${JSON.stringify(res)}`);
    
        }
    
    });

Sample return object for `success`:
    
    
    {
    
        "errMsg": "setScreenBrightness:ok"
    
    }

[Previous:onNetworkQualityChange](/document/client-docs/gadget/-web-app-api/device/network-status/onnetworkqualitychange)[Next:getScreenBrightness](/document/client-docs/gadget/-web-app-api/device/screen-brightness/get-screen-brightness)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Support

Input

Output

Sample code

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=13ef6de6-8319-40e2-887f-81585143fc66&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=af824c50-4678-4cfc-92be-202c6519fb89&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuIjNx4iM2EjLyYTM%2Fset-screen-brightness&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=13ef6de6-8319-40e2-887f-81585143fc66&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=af824c50-4678-4cfc-92be-202c6519fb89&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuIjNx4iM2EjLyYTM%2Fset-screen-brightness&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
