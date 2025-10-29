---
title: saveVideoToPhotosAlbum
url: https://open.larksuite.com/document/uYjL24iN/ucDOx4yN4EjL3gTM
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

saveVideoToPhotosAlbum

# saveVideoToPhotosAlbum

Last updated on 2022-03-11

The contents of this article

Support

Input

Output

Sample code

# saveVideoToPhotosAlbum(Object object)

Saves videos to the system album.

Notes:

  * User authorization on `scope.writePhotosAlbum` is required before calling this API from **iOS and Android**. To learn about authorization, see [API Permissions](/document/uYjL24iN/uITMuITMuITM).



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

V3.44.0+

| 

V3.44.0+

| 

V3.47.0+

| 

Preview  
  
## Input

Inherits [standard object input](/document/uYjL24iN/ukzNy4SO3IjL5cjM), and has the following extension properties:

Name |  Data type |  Required |  Default value |  Description   
---|---|---|---|---  
  
filePath

| 

string

| 

Yes

| | 

Video file path. Network addresses are not supported.

 **Example value** : ttfile://temp/1637482384392.mp4  
  
## Output

Inherits [standard object output](/document/uYjL24iN/ukzNy4SO3IjL5cjM#8c92acb8), without extension property

## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget

Preview web app
    
    
    tt.chooseVideo({
    
      sourceType: ['album'],
    
      compressed: true,
    
      success(res) {
    
        tt.saveVideoToPhotosAlbum({
    
          filePath: res.tempFilePath,
    
          success(res) {
    
            console.log(res);
    
          },
    
          fail(res) {
    
            console.log(`saveVideoToPhotosAlbum failed`);
    
          }
    
        });
    
      },
    
      fail(res) {
    
        console.log(`chooseVideo failed`);
    
      }
    
    });

Sample return object for `success`:
    
    
    {
    
        "errMsg": "saveVideoToPhotosAlbum:ok"
    
    }

[Previous:getImageInfo](/document/client-docs/gadget/-web-app-api/media/image/getimageinfo)[Next:chooseVideo](/document/client-docs/gadget/-web-app-api/media/video/choosevideo)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=6adc6aa5-9f12-40d8-b366-20477d4e29a9&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=0385dc4a-9f53-4f4d-b9b1-c22d48eaeb6f&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FucDOx4yN4EjL3gTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=6adc6aa5-9f12-40d8-b366-20477d4e29a9&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=0385dc4a-9f53-4f4d-b9b1-c22d48eaeb6f&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FucDOx4yN4EjL3gTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
