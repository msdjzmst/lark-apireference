---
title: docsPicker
url: https://open.larksuite.com/document/uYjL24iN/ukTN3UjL5UzN14SO1cTN
section: client-api
last_updated: Last updated on 2022-11-07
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

[File System](/document/client-docs/gadget/-web-app-api/file/file-system)

[saveFile](/document/client-docs/gadget/-web-app-api/file/savefile)

[saveFileAs](/document/client-docs/gadget/-web-app-api/file/savefileas)

[filePicker](/document/client-docs/gadget/-web-app-api/file/filepicker)

[docsPicker](/document/client-docs/gadget/-web-app-api/file/docspicker)

[openDocument](/document/client-docs/gadget/-web-app-api/file/opendocument)

[getFileSystemManager](/document/client-docs/gadget/-web-app-api/file/tt_get_file_system_manager)

FileSystemManager

Stats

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

[Client API](/document/client-docs/h5/)[Web app/Gadget API](/document/client-docs/h5/)[File](/document/client-docs/gadget/-web-app-api/file/file-system)

docsPicker

# docsPicker

Last updated on 2022-11-07

The contents of this article

Support

Input

Output

Sample code

# docsPicker(Object object)

Opens Docs selection list

## Support

App capability| Android| iOS| PC| Preview  
---|---|---|---|---  
  
Gadget

| 

V3.12.0+

| 

V3.12.0+

| 

V3.13.0+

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
  
maxNum

| 

number

| 

No

| 

10

| 

Maximum number of docs that can be selected  
  
pickerTitle

| 

string

| 

No

| 

Select Docs

| 

Custom component title  
  
pickerConfirm

| 

string

| 

No

| 

Select

| 

Custom select button text  
  
## Output

Extension property of the object returned in `success`:

Name |  Data type |  Description   
---|---|---  
  
fileList

| 

object[]

| 

File list  
  
∟ filePath

| 

string

| 

Docs file URL  
  
∟ fileName

| 

string

| 

Docs file name  
  
## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget 

Preview web app
    
    
    tt.docsPicker({
    
      maxNum: 5,
    
      pickerTitle: "Select Docs",
    
      pickerConfirm: "Select",
    
      success(res) {
    
        console.log(JSON.stringify(res));
    
      },
    
      fail(res) {
    
        console.log(`docsPicker fail: ${JSON.stringify(res)}`);
    
      },
    
    });

Sample return object for `success`:
    
    
    {
    
      "errMsg": "docsPicker:ok",
    
      "fileList": [
    
        {
    
          "filePath": "https://bytedance.feishu.cn/base/bascn**************",
    
          "fileName": "Sample File 1"
    
        },
    
        {
    
          "filePath": "https://bytedance.feishu.cn/docx/doxcn**************",
    
          "fileName": "Sample File 2"
    
        }
    
      ]
    
    }

[Previous:filePicker](/document/client-docs/gadget/-web-app-api/file/filepicker)[Next:openDocument](/document/client-docs/gadget/-web-app-api/file/opendocument)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=ea1f5307-3868-46a3-bc3d-586e86366600&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=fed1e441-1411-4f5f-a319-a58a9f8f86ef&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FukTN3UjL5UzN14SO1cTN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=ea1f5307-3868-46a3-bc3d-586e86366600&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=fed1e441-1411-4f5f-a319-a58a9f8f86ef&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FukTN3UjL5UzN14SO1cTN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
