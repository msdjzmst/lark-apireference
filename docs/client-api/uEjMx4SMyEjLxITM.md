---
title: chooseVideo
url: https://open.larksuite.com/document/uYjL24iN/uEjMx4SMyEjLxITM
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

File

Media

Image

Video

[saveVideoToPhotosAlbum](/document/client-docs/gadget/-web-app-api/media/video/savevideotophotosalbum)

[chooseVideo](/document/client-docs/gadget/-web-app-api/media/video/choosevideo)

[chooseMedia](/document/client-docs/gadget/-web-app-api/media/video/choosemedia)

[createVideoContext](/document/client-docs/gadget/-web-app-api/media/video/createvideocontext)

VideoContext

Audio

BackgroundAudio

Record

Camera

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

[Client API](/document/client-docs/h5/)[Web app/Gadget API](/document/client-docs/h5/)[Media](/document/client-docs/gadget/-web-app-api/media/image/saveimagetophotosalbum)[Video](/document/client-docs/gadget/-web-app-api/media/video/savevideotophotosalbum)

chooseVideo

# chooseVideo

Last updated on 2022-03-11

The contents of this article

Support

Input

Output

Sample code

# chooseVideo(Object object)

Selects a video from the system album or takes a video using the camera.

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

Preview  
  
Web app

| 

V3.44+

| 

V3.44+

| 

V3.47+

| 

Preview  
  
## Input

Inherits [standard object input](/document/uYjL24iN/ukzNy4SO3IjL5cjM), and has the following extension properties:

Name| Data type| Required| Default value| Description  
---|---|---|---|---  
  
sourceType

| 

string[]

| 

No

| 

['album', 'camera']

| 

Specifies the video source, which can be album and/or camera

 **Example value** : ['album']

 **Optional values** :

  * `['album']`
  * `['camera']`
  * `['album','camera']`



"camera" is not supported on PC  
  
maxDuration

| 

number

| 

No

| 

60

| 

The maximum duration of a selected video, in seconds

 **Example value** : 80

 **Maximum value** : `180`

  * PC: You can select videos as long as you like.
  * iOS
    * When `compressed` is set to `true`, `maxDuration` defaults to 60s. Videos not longer than 180s can be selected.
    * When `compressed` is set to `false`, `maxDuration` defaults to 60s. Videos of any length can be selected.
  * Android
    * `maxDuration` defaults to 60s. Videos not longer than 180s can be selected.

  
  
compressed

| 

boolean

| 

No

| 

true

| 

Sets whether to compress the selected videos

 **Example value** : true

  * iOS: Supported on Lark [v3.37](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later. The default value indicates videos are not compressed. `false` indicates videos are not compressed and transcoded, but it may take some time to export the videos from the album.
  * Android/PC: Not supported (Videos are not compressed)

  
  
## Output

Extension property of the object returned in `success`:

Name |  Data type |  Description   
---|---|---  
  
duration

| 

number

| 

Video duration, in seconds

PC: not supported  
  
tempFilePath

| 

string

| 

Video path  
  
size

| 

number

| 

Video size, in bytes  
  
width

| 

number

| 

Video width

PC: not supported  
  
height

| 

number

| 

Video height

PC: not supported  
  
## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget

Preview web app
    
    
    tt.chooseVideo({
    
        sourceType: [
    
            "album"
    
        ],
    
        maxDuration: 80,
    
        compressed: true,
    
        success(res) {
    
          console.log(JSON.stringify(res));
    
        },
    
        fail(res) {
    
          console.log(`chooseVideo fail: ${JSON.stringify(res)}`);
    
        }
    
    });

Sample return object for `success`:
    
    
    {
    
        "duration": 8,
    
        "height": 600,
    
        "size": 594655,
    
        "tempFilePath": "ttfile://temp/1637482384392.mp4",
    
        "width": 600,
    
        "errMsg": "chooseVideo:ok"
    
    }

[Previous:saveVideoToPhotosAlbum](/document/client-docs/gadget/-web-app-api/media/video/savevideotophotosalbum)[Next:chooseMedia](/document/client-docs/gadget/-web-app-api/media/video/choosemedia)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=e12050b6-bb05-4a81-b678-b0a512531011&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=3e829aa8-66f4-49e4-8c48-c8c0288180d5&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuEjMx4SMyEjLxITM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=e12050b6-bb05-4a81-b678-b0a512531011&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=3e829aa8-66f4-49e4-8c48-c8c0288180d5&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuEjMx4SMyEjLxITM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
