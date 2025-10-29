---
title: compressImage
url: https://open.larksuite.com/document/uYjL24iN/uMjN24yM2YjLzYjN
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

[saveImageToPhotosAlbum](/document/client-docs/gadget/-web-app-api/media/image/saveimagetophotosalbum)

[chooseImage](/document/client-docs/gadget/-web-app-api/media/image/chooseimage)

[previewImage](/document/client-docs/gadget/-web-app-api/media/image/previewimage)

[compressImage](/document/client-docs/gadget/-web-app-api/media/image/compressimage)

[getImageInfo](/document/client-docs/gadget/-web-app-api/media/image/getimageinfo)

Video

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

[Client API](/document/client-docs/h5/)[Web app/Gadget API](/document/client-docs/h5/)[Media](/document/client-docs/gadget/-web-app-api/media/image/saveimagetophotosalbum)[Image](/document/client-docs/gadget/-web-app-api/media/image/saveimagetophotosalbum)

compressImage

# compressImage

Last updated on 2022-03-11

The contents of this article

Support

Input

Output

Sample code

# compressImage(Object object)

Compresses images to different quality levels.

## Support

App capability| Android| iOS| PC| Preview  
---|---|---|---|---  
  
Gadget

| 

V2.0.0+

| 

V2.0.0+

| 

V2.0.0+

| 

preview  
  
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

Parameter |  Data type |  Required |  Default value |  Description   
---|---|---|---|---  
  
src

| 

string

| 

Yes

| | 

Image path, which can be a relative path, temp file path, or storage file path

 **Example value** :

ttfile://temp/1637489223734.jpg  
  
quality

| 

number

| 

No

| 

80

| 

Compression quality. Available values: 0 to 100 (excluding 0). A smaller value indicates lower quality and higher compression ratio. This field is only available for JPG images.

 **Minimum value** : `0`

 **Maximum value** : `100`  
  
## Output

Extension property of the object returned in `success`:

Parameter |  Data type |  Description   
---|---|---  
  
tempFilePath

| 

string

| 

Path to a compressed image  
  
## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget

Preview web app
    
    
    tt.chooseImage({
    
      count: 1,
    
      sourceType: ['album', 'camera'],
    
      success: (result) => {
    
        tt.compressImage({
    
          src: result.tempFilePaths[0],
    
          quality: 50,
    
          success: (res) => {
    
            console.log(res);
    
          },
    
          fail: (res) => {
    
            console.error('compressImage failed')
    
          }
    
        })
    
      }
    
    });

Sample return object for `success`:
    
    
    {
    
      "errMsg": "compressImage:ok",
    
      "tempFilePath": "ttfile://temp/668fbc22-638f-42f3-8e15-cadcbe1bc8d0-e95788e6-2949-4fde-b253-14b6b4c57e15-f9c3d20d141d0e6f32eea6c240b59544.png"
    
    }

[Previous:previewImage](/document/client-docs/gadget/-web-app-api/media/image/previewimage)[Next:getImageInfo](/document/client-docs/gadget/-web-app-api/media/image/getimageinfo)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=5c6dc02f-8e46-4d96-9b7d-e1d969cbb8d8&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=56868a3d-4090-4652-a330-121f999da170&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuMjN24yM2YjLzYjN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=5c6dc02f-8e46-4d96-9b7d-e1d969cbb8d8&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=56868a3d-4090-4652-a330-121f999da170&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuMjN24yM2YjLzYjN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
