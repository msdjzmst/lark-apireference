---
title: getScreenBrightness
url: https://open.larksuite.com/document/uYjL24iN/uIjNx4iM2EjLyYTM/get-screen-brightness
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

getScreenBrightness

# getScreenBrightness

Last updated on 2022-03-11

The contents of this article

Support

Input

Output

Sample code

Known issues

# getScreenBrightness(Object object)

Gets the screen brightness

 __

For iOS devices, brightness of the system screen is returned; for Android devices, brightness of the gadget screen is returned.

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

Inherits [standard object input](/document/uYjL24iN/ukzNy4SO3IjL5cjM), without extension property:

## Output

Extension property of the object returned in `success`:

Name |  Data type |  Description   
---|---|---  
  
value

| 

number

| 

Screen brightness to be set, ranging from 0-1. 0: darkest; 1: brightest  
  
## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget

Preview web app
    
    
    tt.getScreenBrightness({ 
    
        success(res) {
    
          console.log(JSON.stringify(res));
    
        },
    
        fail(res) {
    
          console.log(`getScreenBrightness fail: ${JSON.stringify(res)}`);
    
        }
    
    });

Sample return object for `success`:
    
    
    {
    
        "errMsg": "getScreenBrightness:ok",
    
        "value": 0.8206081986427307
    
    }

## Known issues

For Android devices, if the screen brightness has never been configured, the API returns the default value in the system, which may be greater than 1.

[Previous:setScreenBrightness](/document/client-docs/gadget/-web-app-api/device/screen-brightness/set-screen-brightness)[Next:setKeepScreenOn](/document/client-docs/gadget/-web-app-api/device/screen-brightness/setkeepscreenon)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=373dfac3-6f0b-4847-8175-1b41f8563a10&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=7394a7f6-058c-4738-a366-fac83c2cc550&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuIjNx4iM2EjLyYTM%2Fget-screen-brightness&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=373dfac3-6f0b-4847-8175-1b41f8563a10&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=7394a7f6-058c-4738-a366-fac83c2cc550&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuIjNx4iM2EjLyYTM%2Fget-screen-brightness&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
