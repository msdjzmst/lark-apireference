---
title: openDocument
url: https://open.larksuite.com/document/uYjL24iN/ukTN24SO1YjL5UjN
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

openDocument

# openDocument

Last updated on 2022-03-11

The contents of this article

Support

Input

Output

Sample code

# openDocument(Object object)

Opens a document in a new page

Only files with a valid file extension described in the fileType parameter can be opened.

## Support

App capability| Android| iOS| PC| Preview  
---|---|---|---|---  
  
Gadget

| 

V2.6.0+

| 

V2.6.0+

| 

V2.6.0+

| 

Preview  
  
Web app

| 

V3.44.0+

| 

V3.44.0+

| 

V3.44.0+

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

File path

 **Minimum length** : `1` character  
  
fileType

| 

string

| 

No

| | 

File type of the document. If the `filePath` is a Docs link, set the file type to `cloudFile`.

 **Valid values** :

  * `doc`: doc format
  * `docx`: docx format
  * `xls`: xls format
  * `xlsx`: xlsx format
  * `ppt`: ppt format
  * `pptx`: pptx format
  * `pdf`: pdf format
  * `zip`: zip format
    * Android: Lark [V5.2.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later
    * iOS: Lark [V5.1.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later
  * `cloudFile`: Lark Docs, including all document types and folders in Lark Docs
    * Gadget: Lark [V3.12.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later
    * Web app: Lark [V3.44.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later

  
  
showMenu

| 

boolean

| 

No

| 

true

| 

Whether to display the upper-right menu and bottom Open in External App buttons

  * Android/iOS
    * Gadget: Lark [V3.35.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later
    * Web app: Lark [V3.44.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later
  * PC: not supported

  
  
## Output

Inherits [standard object output](/document/uYjL24iN/ukzNy4SO3IjL5cjM#8c92acb8), without extension property

## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget

Preview web app
    
    
    tt.filePicker({
    
      success(res) {
    
        const filePath = res.list[0].path;
    
        tt.openDocument({
    
          filePath,
    
          showMenu: true,
    
          success(res) {
    
            console.log(JSON.stringify(res));
    
          },
    
          fail(res) {
    
            console.log(`openDocument fail: ${JSON.stringify(res)}`);
    
          },
    
        });
    
      },
    
    });

Sample return object for `success`:
    
    
    { "errMsg": "openDocument:ok" }

[Previous:docsPicker](/document/client-docs/gadget/-web-app-api/file/docspicker)[Next:getFileSystemManager](/document/client-docs/gadget/-web-app-api/file/tt_get_file_system_manager)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=9aa3d99e-f2a2-4ff0-8131-64628fcaf8a0&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=0cc7fbdd-5542-4e10-a9ba-6141332de18e&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FukTN24SO1YjL5UjN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=9aa3d99e-f2a2-4ff0-8131-64628fcaf8a0&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=0cc7fbdd-5542-4e10-a9ba-6141332de18e&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FukTN24SO1YjL5UjN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
