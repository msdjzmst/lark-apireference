---
title: getImageInfo
url: https://open.larksuite.com/document/uYjL24iN/ugjNwEjL4YDMx4CO2ATM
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

getImageInfo

# getImageInfo

Last updated on 2022-03-11

The contents of this article

Support

Input

Output

Sample code

# getImageInfo(Object object)

Gets image information.

## Support

App capability| Android| iOS| PC| Preview  
---|---|---|---|---  
  
Gadget

| 

V2.4.0+

| 

V2.4.0+

| 

V2.4.0+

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
  
src

| 

string

| 

Yes

| | 

Image path, support network path and gadget file system path (user path, temp path, package path), refer to [getFileSystemManager](/document/uYjL24iN/uETOuETOuETO/tt_get_file_system_manager)

 **Example value** :

https://sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/33e4ae2ff215314046c51ee1d3008d89_p1QpEy0jkK.png  
  
## Output

Extension property of the object returned in `success`:

Name |  Data type |  Required |  Default value |  Description   
---|---|---|---|---  
  
width

| 

number

| 

Yes

| | 

The original width of an image (unrotated)  
  
height

| 

number

| 

Yes

| | 

The original height of an image (unrotated)  
  
path

| 

string

| 

Yes

| | 

The local path to an image.  
  
## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget

Preview web app
    
    
    tt.getImageInfo({
    
      src: "https://sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/33e4ae2ff215314046c51ee1d3008d89_p1QpEy0jkK.png",
    
      success(res) {
    
        console.log(res);
    
      },
    
      fail (res) {
    
        console.log(`getImageInfo fail`);
    
      }
    
    })

Sample return object for `success`:
    
    
    {
    
      "width": 1640,
    
      "height": 1296,
    
      "errMsg": "getImageInfo:ok",
    
      "path": "ttfile://temp/1637490835010.png"
    
    }

[Previous:compressImage](/document/client-docs/gadget/-web-app-api/media/image/compressimage)[Next:saveVideoToPhotosAlbum](/document/client-docs/gadget/-web-app-api/media/video/savevideotophotosalbum)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=7b51a631-f1f5-4c25-bec1-85489733dbe2&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=279980e0-2d95-43f0-b9ea-645537f6205d&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FugjNwEjL4YDMx4CO2ATM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=7b51a631-f1f5-4c25-bec1-85489733dbe2&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=279980e0-2d95-43f0-b9ea-645537f6205d&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FugjNwEjL4YDMx4CO2ATM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
