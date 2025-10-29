---
title: getConnectedWifi
url: https://open.larksuite.com/document/uYjL24iN/ugjNx4CO2EjL4YTM
section: client-api
last_updated: Last updated on 2022-09-28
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

getConnectedWifi

# getConnectedWifi

Last updated on 2022-09-28

The contents of this article

Support

Input

Output

Sample code

# getConnectedWifi(Object object)

Gets the Wi-Fi network connected to a device.

  * User authorization on `scope.userLocation` required before calling this API. For more information about authorization, see [API Permissions](/document/uYjL24iN/uITMuITMuITM).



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

V3.47.0+

| 

Preview  
  
## Input

Inherits [standard object input](/document/uYjL24iN/ukzNy4SO3IjL5cjM), without extension property.

## Output

Extension property of the object returned in `success`:

Name |  Data type |  Description   
---|---|---  
  
SSID

| 

string

| 

SSID of a Wi-Fi network  
  
BSSID

| 

string

| 

BSSID of a Wi-Fi network

PC: not  
  
secure

| 

boolean

| 

Whether a Wi-Fi network is secure

  * iOS: not supported
  * Android 10 or above not supported

  
  
signalStrength

| 

number

| 

Wi-Fi signal strength

iOS: not supported  
  
## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget

Preview web app
    
    
    tt.getConnectedWifi({
    
        success(res) {
    
          console.log(JSON.stringify(res));
    
        },
    
        fail(res) {
    
          console.log(`getConnectedWifi fail: ${JSON.stringify(res)}`);
    
        }
    
    });

Sample return object for `success`:
    
    
    {
    
        "SSID": "Future Inc",
    
        "errMsg": "getConnectedWifi:ok",
    
        "BSSID": "b8:4b:5a:d8:28:d2"
    
    }

[Previous:scanCode](/document/client-docs/gadget/-web-app-api/device/scan-code/scancode)[Next:getWifiStatus](/document/client-docs/gadget/-web-app-api/device/wi-fi/getwifistatus)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=6f55570a-e528-45f0-abd6-dedfe3672add&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=4d3c3fa4-c5f5-473e-87b9-62af7115b117&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FugjNx4CO2EjL4YTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=6f55570a-e528-45f0-abd6-dedfe3672add&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=4d3c3fa4-c5f5-473e-87b9-62af7115b117&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FugjNx4CO2EjL4YTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
