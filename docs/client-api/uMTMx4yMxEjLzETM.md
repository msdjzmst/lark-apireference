---
title: chooseImage
url: https://open.larksuite.com/document/uYjL24iN/uMTMx4yMxEjLzETM
section: client-api
last_updated: Last updated on 2022-05-31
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

chooseImage

# chooseImage

Last updated on 2022-05-31

The contents of this article

Supported capabilities

Input

Output

Sample code

# chooseImage(Object object)

Selects an image from the system photo album or uses the camera to take a photo.

## Supported capabilities

App capabilities | Android| iOS| PC| Preview  
---|---|---|---|---  
  
gadget

| 

 **✓**

| 

 **✓**

| 

 **✓**

| 

Preview  
  
webApp

| 

V3.44.0+

| 

V3.44.0+

| 

V3.47.0+

| 

Preview  
  
## Input

It inherits [Standard input objects](/document/uYjL24iN/ukzNy4SO3IjL5cjM). The extension properties are:

Name| Data type| Required| Default value| Description  
---|---|---|---|---  
  
sourceType

| 

string[]

| 

optional

| 

["album", "camera"]

| 

Specify the image source as an album or/and camera

 **Optional values** :

  * `["album"]`: album
  * `["camera"]`: camera
  * `["album", "camera"]`: album or/and camera



  * PC: Not currently supported，the default is the local file system
  * iOS: Does not currently support selecting an image from both the album and the camera. Only one of the two can be selected.

  
  
count

| 

number

| 

optional

| 

9

| 

The maximum number of files can be selected, and multiple pictures can be selected. **This field is invalid when using the camera to take pictures**

 **Minimum value** : `1`

 **Maximum value** : `20`  
  
sizeType

| 

string[]

| 

optional

| 

["original","compressed"]

| 

Indicates whether to select the original image or compress the image quality.

 **Optional values** :

  * `["original"]`: original image
  * `["compressed"]`: compressed image
  * `["original","compressed"]`: Compression is enabled by default, but you can manually select the original image



  * Android/iOS/PC: Supported by Lark[V3.38.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility)



  * PC: `["original","compressed"]` is not supported, the default is `["original"]`

  
  
cameraDevice

| 

string

| 

optional

| 

back

| 

The default camera taken by the camera is only supported by iOS and takes effect when the sourceType is camera

 **Optional values** :

  * `front`: Front camera
  * `back`: Rear camera



  * iOS: Supported by Lark[V3.8.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and above
  * PC/Android: Not currently

  
  
isSaveToAlbum

| 

string

| 

No

| 

0

| 

Indicate whether image is saved to album after being taken with camera. Supported only on iOS and Android and valid only when sourceType is camera.

 **Valid values** ：

  * `"0"`：Not save
  * `"1"`：Save



  * iOS: Lark [V5.13.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and above
  * Android: Lark [V5.13.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and above
  * PC: Not

  
  
## Output

The extension properties of the returned object of `success` are:

Name| Data type| Description  
---|---|---  
  
tempFiles

| 

object[]

| 

The array of image info  
  
∟ path

| 

string

| 

Image path  
  
∟ size

| 

number

| 

Image size, the unit is byte  
  
tempFilePaths

| 

string[]

| 

The array of image path  
  
## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget

Preview web app
    
    
    tt.chooseImage({
    
      sourceType: ['album', 'camera'],
    
      count: 10,
    
      sizeType:['compressed'],
    
      cameraDevice: 'front',
    
      isSaveToAlbum: '0',
    
      success (res) {
    
        console.log(res.tempFilePaths, res.tempFiles);
    
      },
    
      fail (res) {
    
        console.log(`chooseImage failed`);
    
      }
    
    });

Example of the returned object of `success`:
    
    
    {
    
      "tempFilePaths": ["ttfile://temp/1637489223734.jpg"],
    
      "tempFiles": [
    
        {
    
          "path": "ttfile://temp/1637489223734.jpg",
    
          "size": 14247
    
        }
    
      ],
    
      "errMsg": "chooseImage:ok"
    
    }

[Previous:saveImageToPhotosAlbum](/document/client-docs/gadget/-web-app-api/media/image/saveimagetophotosalbum)[Next:previewImage](/document/client-docs/gadget/-web-app-api/media/image/previewimage)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Supported capabilities

Input

Output

Sample code

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=41050aa0-5ac8-40d5-8cfd-e7b03c11c17d&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=8b0548c0-56dd-4dfe-8f95-064f02704063&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuMTMx4yMxEjLzETM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=41050aa0-5ac8-40d5-8cfd-e7b03c11c17d&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=8b0548c0-56dd-4dfe-8f95-064f02704063&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuMTMx4yMxEjLzETM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
