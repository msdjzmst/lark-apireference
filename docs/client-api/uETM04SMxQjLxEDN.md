---
title: filePicker
url: https://open.larksuite.com/document/uYjL24iN/uETM04SMxQjLxEDN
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

filePicker

# filePicker

Last updated on 2022-11-07

The contents of this article

Support

Input

Output

Sample code

# filePicker(Object object)

Opens attachment selection list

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
  
maxNum

| 

number

| 

No

| | 

Maximum number of attachments that can be selected

 **Example value** : 10  
  
isSystem

| 

boolean

| 

No

| 

false

| 

Whether to use the system's file picker

 **Optional values** :

  * `true`: The system's file picker is used, you can select files in the system file system, and the maxNum parameter is set to 1
  * `false`: Lark's file picker is used, you can select Lark files



  * Android/iOS: Lark [V3.8.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later
  * PC: not

  
  
pickerTitle

| 

string

| 

No

| 

Select a file

| 

Custom title of the file picker, which only applies to Lark file picker

Requires Lark [V3.37.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) or later  
  
pickerConfirm

| 

string

| 

No

| 

Confirm

| 

Custom select button text for the component, which only applies to Lark file picker

  * Android/iOS: Lark [V3.37.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later
  * PC: Lark [V3.37](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility)–[V3.40](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility)

  
  
## Output

Extension property of the object returned in `success`:

Name |  Data type |  Description   
---|---|---  
  
list

| 

object[]

| 

File list  
  
∟ path

| 

string

| 

File path  
  
∟ name

| 

string

| 

File name  
  
∟ size

| 

string

| 

File size  
  
## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget 

Preview web app
    
    
    tt.filePicker({
    
      maxNum: 10,
    
      pickerTitle: "Select a file",
    
      pickerConfirm: "Confirm",
    
      isSystem: false,
    
      success(res) {
    
        console.log(JSON.stringify(res));
    
      },
    
      fail(res) {
    
        console.log(`filePicker fail: ${JSON.stringify(res)}`);
    
      },
    
    });

Sample return object for `success`:
    
    
    {
    
      "errMsg": "filePicker:ok",
    
      "list": [
    
        {
    
          "path": "ttfile://temp/311d60f2-9a56-4f43-8758-92aa7378fad8-app.js",
    
          "name": "app.js",
    
          "size": 40
    
        }
    
      ]
    
    }

[Previous:saveFileAs](/document/client-docs/gadget/-web-app-api/file/savefileas)[Next:docsPicker](/document/client-docs/gadget/-web-app-api/file/docspicker)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=e0e634bf-d316-454f-9855-c6013599480b&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=f3cd2a2a-aa6e-4056-afd9-5b996013716d&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuETM04SMxQjLxEDN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=e0e634bf-d316-454f-9855-c6013599480b&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=f3cd2a2a-aa6e-4056-afd9-5b996013716d&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuETM04SMxQjLxEDN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
