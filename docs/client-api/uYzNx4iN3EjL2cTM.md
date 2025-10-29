---
title: scanCode
url: https://open.larksuite.com/document/uYjL24iN/uYzNx4iN3EjL2cTM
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

[scanCode](/document/client-docs/gadget/-web-app-api/device/scan-code/scancode)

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

[Client API](/document/client-docs/h5/)[Web app/Gadget API](/document/client-docs/h5/)[Device](/document/client-docs/gadget/-web-app-api/device/system-information/getsysteminfo)[Scan Code](/document/client-docs/gadget/-web-app-api/device/scan-code/scancode)

scanCode

# scanCode

Last updated on 2022-03-11

The contents of this article

Support

Input

Output

Sample code

Known issues

# scanCode(Object object)

Scans a code and returns the result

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
  
scanType

| 

string[]

| 

No

| 

['qrCode','barCode']

| 

Code scanning type. You can input multiple types of codes as follows:

  * `qrCode`: QR code
  * `barCode`: Bar code
  * `datamatrix`: Data matrix code
    * Supported only on iOS devices
  * `pdf417`: PDF417 bar code
    * Supported only on iOS devices

  
  
barCodeInput

| 

boolean

| 

No

| 

false

| 

Indicates whether to allow manual input of a bar code

Supported by Lark [V3.14.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later  
  
## Output

Extension property of the object returned in `success`:

Name |  Data type |  Description   
---|---|---  
  
result

| 

string

| 

Scanning result  
  
## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget

Preview web app
    
    
    tt.scanCode({
    
        scanType: [
    
            "barCode",
    
            "qrCode"
    
        ],
    
        barCodeInput: true,
    
        success(res) {
    
          console.log(JSON.stringify(res));
    
        },
    
        fail(res) {
    
          console.log(`scanCode fail: ${JSON.stringify(res)}`);
    
        }
    
    });

Sample return object for `success`:
    
    
    {
    
        "result": "sslocal://microapp?app_id=cli_xxx&version_type=preview&token=xxx&isdev=1&start_page=pages%2FscanCode%2Findex",
    
        "errMsg": "scanCode:ok"
    
    }

## Known issues

  * For a QR code encoded with `GBK`, unreadable code may occur.



[Previous:offBeaconServiceChange](/document/uYjL24iN/uQTOuQTOuQTO/ibeacon/offbeaconservicechange)[Next:getConnectedWifi](/document/client-docs/gadget/-web-app-api/device/wi-fi/getconnectedwifi)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=df4bf37c-3b8c-4620-94b2-4309db289c00&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=cbfa70be-8f36-4195-b82f-7c44582cfd6d&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuYzNx4iN3EjL2cTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=df4bf37c-3b8c-4620-94b2-4309db289c00&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=cbfa70be-8f36-4195-b82f-7c44582cfd6d&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuYzNx4iN3EjL2cTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
