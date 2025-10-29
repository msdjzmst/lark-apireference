---
title: openLocation
url: https://open.larksuite.com/document/uYjL24iN/uQTOz4CN5MjL0kzM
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

openLocation

# openLocation

Last updated on 2022-02-07

The contents of this article

Input

Output

Example code

# `openLocation`

Uses the map embedded in the Gadget to show a device location.

 __

The user needs to authorize scope.userLocation before the API is invoked. **Developers should make the scenario compatible where the user has rejected to authorization.** This page supposes that you have already read the [Gadget API Permissions](/document/uYjL24iN/uITMuITMuITM) page. If you don’t understand the Gadget API permissions, please read this page first.

 __

This API is quite performance-heavy. Do not invoke the API too frequently to avoid causing the device to overheat or depleting the battery too quickly. The Gadget framework will also carry out corresponding processing to reduce mobile data use.

 __

 **The API does not support on PC at this time.**

 __

 **In android, name and address cannot both be empty.**

## Input

Inherits the [Standard object input](/document/uYjL24iN/ukzNy4SO3IjL5cjM). The extension properties are:

Name| Data Type| Property| Default Value| Description  
---|---|---|---|---  
`latitude`| `number`| required| N/A| Latitude, range from `-90` to `90`. Positive numbers indicate north, negative numbers indicate south. The input coordinate system should be `wgs84`.  
`longitude`| `number`| required| N/A| Longitude, range from `-180` to `180`. Positive numbers indicate north, negative numbers indicate south. The input coordinate system should be `wgs84`.  
`scale`| `number`| optional| `18`| Scaling ratio, range from `5` to `18`  
`name`| `string`| optional| ``| Position name  
`address`| `string`| optional| ``| Detailed address description  
  
## Output

 **None of the callback parameters have additional properties.**

## Example code
    
    
    tt.getLocation({
    
        success: function(res) {
    
            var latitude = res.latitude;
    
            var longitude = res.longitude;
    
            tt.openLocation({
    
                latitude: latitude,
    
                longitude: longitude,
    
                scale: 18
    
            });
    
        }
    
    })

[Previous:SocketTask.onMessage](/document/client-docs/gadget/-web-app-api/network/websocket/sockettask/onmessage)[Next:chooseLocation](/document/client-docs/gadget/-web-app-api/location/chooselocation)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=ce1adab2-623e-420a-af8b-6a31b6c5f8ca&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=dc03a7f1-9b05-47c5-b480-d5e5cd9e892f&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuQTOz4CN5MjL0kzM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=ce1adab2-623e-420a-af8b-6a31b6c5f8ca&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=dc03a7f1-9b05-47c5-b480-d5e5cd9e892f&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuQTOz4CN5MjL0kzM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
