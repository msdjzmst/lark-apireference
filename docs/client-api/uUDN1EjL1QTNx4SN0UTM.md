---
title: chooseLocation
url: https://open.larksuite.com/document/uYjL24iN/uUDN1EjL1QTNx4SN0UTM
section: client-api
last_updated: Last updated on 2022-02-07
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

File

Media

Navigation

Network

Location

[openLocation](/document/client-docs/gadget/-web-app-api/location/openlocation)

[chooseLocation](/document/client-docs/gadget/-web-app-api/location/chooselocation)

[getLocation](/document/client-docs/gadget/-web-app-api/location/getlocation)

Cache

TTML

Update

Docs Add-ons

Base Extension

Blocks

Gadget Basic Components (Not Recommended)

Deprecated Version (Not Recommended)

[Client API](/document/client-docs/h5/)[Web app/Gadget API](/document/client-docs/h5/)[Location](/document/client-docs/gadget/-web-app-api/location/openlocation)

chooseLocation

# chooseLocation

Last updated on 2022-02-07

The contents of this article

Input

Output

Example code

# `chooseLocation`

Open a map and select a location.

 __

The user needs to authorize scope.userLocation before the API is invoked. **Developers should make the scenario compatible where the user has rejected to authorization.** This page supposes that you have already read the [Gadget API Permissions](/document/uYjL24iN/uITMuITMuITM) page. If you don’t understand the Gadget API permissions, please read this page first.

 __

This API requires a system permission to be invoked. The location accuracy and invoking time will differ depending on the device.

 __

 **The API does not support on PC at this time.**

## Input

Inherits the [Standard object input](/document/uYjL24iN/ukzNy4SO3IjL5cjM). **No extension properties**

## Output

The extension properties for the success callback object parameters are:

Name| Data Type| Description  
---|---|---  
`name`| `string`| Location name  
`address`| `string`| Detailed address  
`latitude`| `string`| Latitude; float; range: -90-90; negative indicates southern latitude. The returned coordinate system is `wgs84`.  
`longitude`| `string`| Longitude; float; range: -180-180; negative indicates western longitude. The returned coordinate system is `wgs84`.  
  
## Example code
    
    
    tt.chooseLocation({
    
        success (res) {
    
            console.log(res);
    
        },
    
        fail (res) {
    
            console.log(`Failed to invoke chooseLocation`);
    
        }
    
    });

[Previous:openLocation](/document/client-docs/gadget/-web-app-api/location/openlocation)[Next:getLocation](/document/client-docs/gadget/-web-app-api/location/getlocation)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=a941a637-a07b-46e7-bfdc-f9fb518e188f&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=df482813-bf6c-4ef0-b2f3-2e3898bfe33b&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuUDN1EjL1QTNx4SN0UTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=a941a637-a07b-46e7-bfdc-f9fb518e188f&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=df482813-bf6c-4ef0-b2f3-2e3898bfe33b&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuUDN1EjL1QTNx4SN0UTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
