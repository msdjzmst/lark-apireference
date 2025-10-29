---
title: setKeepScreenOn
url: https://open.larksuite.com/document/uYjL24iN/ukzNx4SO3EjL5cTM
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

setKeepScreenOn

# setKeepScreenOn

Last updated on 2022-03-11

The contents of this article

Support

Input

Output

Sample code

# setKeepScreenOn(Object object)

Sets whether to keep the screen on

 __

This API only works in the gadget.

## Support

App capability| Android| iOS| PC| Preview  
---|---|---|---|---  
  
Gadget

| 

 **✓**

| 

 **✓**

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
  
keepScreenOn

| 

boolean

| 

No

| 

true

| 

Indicates whether to keep the screen on  
  
## Output

Inherits [standard object output](/document/uYjL24iN/ukzNy4SO3IjL5cjM#8c92acb8), without extension property

## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget

Preview web app
    
    
    tt.setKeepScreenOn({
    
        "keepScreenOn": true,
    
        success(res) {
    
          console.log(JSON.stringify(res));
    
        },
    
        fail(res) {
    
          console.log(`setKeepScreenOn fail: ${JSON.stringify(res)}`);
    
        }
    
    });

Sample return object for `success`:
    
    
    {
    
        "errMsg": "setKeepScreenOn:ok"
    
    }

[Previous:getScreenBrightness](/document/client-docs/gadget/-web-app-api/device/screen-brightness/get-screen-brightness)[Next:onUserCaptureScreen](/document/client-docs/gadget/-web-app-api/device/user-screenshot-event/onusercapturescreen)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=bef4043d-19eb-47ac-91d2-fea8fd332383&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=ac31683b-722d-42ca-a5fb-b12ed80baf8b&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FukzNx4SO3EjL5cTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=bef4043d-19eb-47ac-91d2-fea8fd332383&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=ac31683b-722d-42ca-a5fb-b12ed80baf8b&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FukzNx4SO3EjL5cTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
