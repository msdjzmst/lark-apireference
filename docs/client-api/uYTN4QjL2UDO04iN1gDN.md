---
title: getWifiStatus
url: https://open.larksuite.com/document/uYjL24iN/uYTN4QjL2UDO04iN1gDN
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

getWifiStatus

# getWifiStatus

Last updated on 2021-05-23

The contents of this article

Input

Output

Example code

# `getWifiStatus`

Get Wi-Fi status.

 __

Status is 'on', Wi-Fi may be not connected.

## Input

Inherits the [Standard object input](/document/uYjL24iN/ukzNy4SO3IjL5cjM). **No extension properties**.

## Output

`The extension properties of the object parameters returned by`success` are:

Name| Data Type| Description  
---|---|---  
`status`| `string`| Wi-Fi status  
  
## Example code
    
    
    tt.getWifiStatus({
    
    	success(res){
    
            console.log(res);
    
    	},
    
        fail(res){
    
            console.log(res)
    
    	}
    
    })

[Previous:getConnectedWifi](/document/client-docs/gadget/-web-app-api/device/wi-fi/getconnectedwifi)[Next:getWifiList](/document/client-docs/gadget/-web-app-api/device/wi-fi/getwifilist)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Input

Output

Example code

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=870b1a0b-f5fd-4bbc-92d0-87fd2e7a6544&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=c16f90a0-0a01-4388-bbbf-3b9d93e196ad&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuYTN4QjL2UDO04iN1gDN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=870b1a0b-f5fd-4bbc-92d0-87fd2e7a6544&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=c16f90a0-0a01-4388-bbbf-3b9d93e196ad&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuYTN4QjL2UDO04iN1gDN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
