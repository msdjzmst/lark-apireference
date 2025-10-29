---
title: getSystemInfo
url: https://open.larksuite.com/document/uYjL24iN/uQjNx4CN2EjL0YTM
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

getSystemInfo

# getSystemInfo

Last updated on 2022-03-11

The contents of this article

Support

Input

Output

Sample code

Known issues

Notes

model

# getSystemInfo(Object object)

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

preview  
  
Web app

| 

V3.43.0+

| 

V3.43.0+

| 

V3.47.0+

| 

Preview  
  
## Input

Inherits [standard object input](/document/uYjL24iN/ukzNy4SO3IjL5cjM), without extension property:

## Output

Extension property of the object returned in `success`:

Parameter |  Data type |  Description   
---|---|---  
  
system

| 

string

| 

Operating system (OS) version  
  
platform

| 

string

| 

OS type. ("darwin" indicates Mac while "windows_nt" indicates windows)  
  
brand

| 

string

| 

Phone brand. The value is set to `PC` on PCs.  
  
model

| 

string

| 

Phone model. The value is set to `PC` on PCs.  
  
version

| 

string

| 

Lark app version number  
  
SDKVersion

| 

string

| 

Base library version of the client  
  
screenWidth

| 

number

| 

Screen width  
  
screenHeight

| 

number

| 

Screen height  
  
windowWidth

| 

number

| 

Available window width  
  
windowHeight

| 

number

| 

Available window height  
  
pixelRatio

| 

number

| 

Device pixel ratio  
  
statusBarHeight

| 

number

| 

Status bar height

PC: not supported in web apps.  
  
language

| 

string

| 

Language in Lark  
  
fontSizeSetting

| 

number

| 

Font size  
  
appName

| 

string

| 

App name

Supported by Lark [V3.5.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later  
  
safeArea

| 

object

| 

Safe area on the portrait screen

PC: not supported in web apps.  
  
∟ left

| 

number

| 

Horizontal coordinate of the upper left corner of the safe area  
  
∟ right

| 

number

| 

Horizontal coordinate of the upper right corner of the safe area  
  
∟ top

| 

number

| 

Vertical coordinate of the upper left corner of the safe area  
  
∟ bottom

| 

number

| 

Vertical coordinate of the lower left corner of the safe area  
  
∟ width

| 

number

| 

Width of the safe area  
  
∟ height

| 

number

| 

Height of the safe area  
  
navigationBarSafeArea

| 

object

| 

Horizontal and vertical coordinates of the safe area of the navigation bar, which will be returned when custom navigation is specified. This allows users to customize the layout of elements in this area.

  * Android/iOS: Lark [V3.33.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later
  * PC
    * Gadget: Lark [V3.35.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later
    * Web app: not supported

  
  
∟ left

| 

number

| 

Horizontal coordinate of the upper left corner of the safe area for the navigation bar  
  
∟ right

| 

number

| 

Horizontal coordinate of the upper right corner of the safe area for the navigation bar  
  
∟ top

| 

number

| 

Vertical coordinate of the upper left corner of the safe area for the navigation bar  
  
∟ bottom

| 

number

| 

Vertical coordinate of the lower right corner of the safe area for the navigation bar  
  
∟ width

| 

number

| 

Width of the safe area for the navigation bar  
  
∟ height

| 

number

| 

Height of the safe area for the navigation bar  
  
theme

| 

string

| 

The current system theme, which is returned only when [DarkMode is available in the Gadget](/document/uYjL24iN/uQTM5UjL0ETO14CNxkTN/darkmode).

 **Example value** : light

 **Valid values** :

  * `light`: Light theme
  * `dark`: Dark theme



  * Supported by Lark [V5.3.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later versions
  * Web app: not supported

  
  
## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget

Preview web app
    
    
    tt.getSystemInfo({ 
    
        success(res) {
    
          console.log(JSON.stringify(res));
    
        },
    
        fail(res) {
    
          console.log(`getSystemInfo fail: ${JSON.stringify(res)}`);
    
        }
    
    });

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
    
      "fontSizeSetting": 12,
    
      "theme": "light"
    
    }

## Known issues

  * For few `iOS` devices, values such as `iPod7,1` may be returned for `model`.



## Notes

### model

For iPhone 12 and later models, the device model identifier will be returned for `model`; for models before iPhone 12, the mapping name of the device model identifier will be returned instead. The following table lists the return values for different device models:
    
    
    {
    
        "iPhone 2G":"iPhone 2G",
    
        "iPhone 3G":"iPhone 3G",
    
        "iPhone 3GS":"iPhone 3GS",
    
        "iPhone 4":"iPhone 4",
    
        "iPhone 4S":"iPhone 4S",
    
        "iPhone 5":"iPhone 5",
    
        "iPhone 5c":"iPhone 5c",
    
        "iPhone 5s":"iPhone 5s",
    
        "iPhone 6 Plus":"iPhone 6 Plus",
    
        "iPhone 6":"iPhone 6",
    
        "iPhone 6s":"iPhone 6s",
    
        "iPhone 6s Plus":"iPhone 6s Plus",
    
        "iPhone SE":"iPhone SE",
    
        "iPhone 7":"iPhone 7",
    
        "iPhone 7 Plus":"iPhone 7 Plus",
    
        "iPhone 8":"iPhone 8",
    
        "iPhone 8 Plus":"iPhone 8 Plus",
    
        "iPhone X":"iPhone X",
    
        "iPhone XS":"iPhone XS",
    
        "iPhone XS Max":"iPhone XS Max",
    
        "iPhone XR":"iPhone XR",
    
        "iPhone 11":"iPhone 11",
    
        "iPhone 11 Pro":"iPhone 11 Pro",
    
        "iPhone 11 Pro Max":"iPhone 11 Pro Max",
    
        "iPhone SE2" : "iPhone12,8",
    
        "iPhone 12 mini":"iPhone13,1",
    
        "iPhone 12": "iPhone13,2",
    
        "iPhone 12 Pro":"iPhone13,3",
    
        "iPhone 12 Pro Max":"iPhone13,4"
    
    }

[Previous:offThemeChange](/document/client-docs/gadget/-web-app-api/interface/darkmode/offthemechange)[Next:getSystemInfoSync](/document/client-docs/gadget/-web-app-api/device/system-information/getsysteminfosync)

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

Notes

model

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=3a591268-d33e-4eea-a901-ae2c9d480e38&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=07e8c1cd-e4ee-4910-ac9a-0fa3dc57c17c&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuQjNx4CN2EjL0YTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=3a591268-d33e-4eea-a901-ae2c9d480e38&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=07e8c1cd-e4ee-4910-ac9a-0fa3dc57c17c&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuQjNx4CN2EjL0YTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
