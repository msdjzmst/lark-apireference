---
title: getLocation
url: https://open.larksuite.com/document/uYjL24iN/uUTOz4SN5MjL1kzM
section: client-api
last_updated: Last updated on 2022-06-20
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

getLocation

# getLocation

Last updated on 2022-06-20

The contents of this article

Support

Input

Output

Sample code

Error code

# getLocation(Object object)

Gets the current location of the device.

Notes:

  * User authorization on `scope.userLocation` is required before calling the API. For details about authorization, see [API Permissions](/document/uYjL24iN/uITMuITMuITM).
  * This API requires the administrator to turn on the GPS switch in the background.
  * Grant location permission for Lark client in the phone system to call the API. The location precision and call time vary from device to device.



 __

The API consumes a certain amount of performance. Don't call the API frequently to prevent the device from overheating and consuming too much power. The gadget framework also implements throttling.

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
  
type

| 

string

| 

No

| 

wgs84

| 

Coordinate system type

 **Valid values** :

  * `wgs84`: WGS-84 coordinate system
  * `gcj02`: GCJ-02 coordinate system



For Lark [V5.2.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and earlier, to use the return value in [openLocation](/document/uYjL24iN/uQTOz4CN5MjL0kzM), it is recommended to specify the coordinate system as `gcj02` to ensure accurate display of the map  
  
timeout

| 

number

| 

No

| 

5

| 

Positioning timeout in seconds. If a value not within the allowed range is input, 10 s is used in high accuracy mode and 3 s is used in highest accuracy mode

 **Minimum value** : `3`

 **Maximum value** : `180`  
  
cacheTimeout

| 

number

| 

No

| 

0

| 

Positioning cache timeout in seconds. The current positioning data is cached and a timestamp is recorded. When the next call is within cacheTimeout, the cached data is returned. If cacheTimeout is less than 0 or greater than 60 s, cache is not used

 **Minimum value** : `0`

 **Maximum value** : `60`  
  
accuracy

| 

string

| 

No

| 

high

| 

Specifies the desired accuracy from high and best. The expected accuracy value is 100 m when high is specified, and 20 m when best is specified. When the positioning accuracy obtained does not meet the condition, positioning will continue until timeout to obtain the required result.

 **Valid values** :

  * `high`: Expected accuracy value is 100 m
  * `best`: Expected accuracy value is 20 m

  
  
## Output

Extension property of the object returned in `success`:

Name |  Data type |  Description   
---|---|---  
  
latitude

| 

number

| 

Latitude, in the range of –90~90. A positive number indicates north, and a negative number indicates south  
  
longitude

| 

number

| 

Longitude, in the range of –180~180. A positive number indicates east, and a negative number indicates west  
  
accuracy

| 

number

| 

Location accuracy

Return horizontal accuracy for Android and iOS  
  
verticalAccuracy

| 

number

| 

Vertical accuracy in m

Return 0 for Android  
  
horizontalAccuracy

| 

number

| 

Horizontal accuracy in m  
  
authorizationAccuracy

| 

string

| 

Indicates the level of location accuracy that the app is authorized to use.

 **Valid values** :

  * `reduced`: Inaccurate location authorization
  * `full`: Accurate location authorization



iOS14 and Lark [V3.36.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later  
  
timestamp

| 

number

| 

Timestamp of the positioning data in ms  
  
## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget

Preview web app
    
    
    tt.getLocation({
    
        "type": "gcj02",
    
        "timeout": 5,
    
        "cacheTimeout": 30,
    
        "accuracy": "best",
    
        success(res) {
    
          console.log(JSON.stringify(res));
    
        },
    
        fail(res) {
    
          console.log(`getLocation fail: ${JSON.stringify(res)}`);
    
        }
    
    });

Sample return object for `success`:
    
    
    {
    
        "authorizationAccuracy": "full",
    
        "latitude": 30.48318898654514,
    
        "errMsg": "getLocation:ok",
    
        "longitude": 120.03518184678819,
    
        "accuracy": 148,
    
        "horizontalAccuracy": 148,
    
        "verticalAccuracy": 13.574329376220703,
    
        "timestamp": 1637490791204
    
    }

## Error code

If a `fail` object is returned, an [errCode property](/document/uYjL24iN/ukzNy4SO3IjL5cjM#a825f4c8) that indicates the error code will be contained. For error codes, refer to the following table:

Error code| Description| Possible cause and suggestion  
---|---|---  
  
1000001

| 

The GPS switch is off in tenant background.

| 

Please contact the tenant administrator.  
  
[Previous:chooseLocation](/document/client-docs/gadget/-web-app-api/location/chooselocation)[Next:Local Data Cache](/document/client-docs/gadget/-web-app-api/cache/local-data-cache)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Support

Input

Output

Sample code

Error code

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=aaf9f5f2-635b-448e-b6c0-63780235501e&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=7ebe9b51-78bc-4a36-8a56-8f265bf0ed80&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuUTOz4SN5MjL1kzM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=aaf9f5f2-635b-448e-b6c0-63780235501e&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=7ebe9b51-78bc-4a36-8a56-8f265bf0ed80&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuUTOz4SN5MjL1kzM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
