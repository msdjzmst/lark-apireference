---
title: saveFile
url: https://open.larksuite.com/document/uYjL24iN/ugDOz4CO4MjL4gzM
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

saveFile

# saveFile

Last updated on 2022-11-07

The contents of this article

Support

Input

Output

Sample code

Known issues

# saveFile(Object object)

Deprecated API. We recommend you use [FileSystemManager.saveFile(Object object)](/document/uYjL24iN/uETOuETOuETO/file_system_manager/file_system_manager_save_file) instead.

Saves a temporary file to a local permanent directory

The API moves the temporary file to a permanent directory(limited to 200 MB). The file can't be accessed with the original file path after the call succeeds.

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
  
tempFilePath

| 

string

| 

Yes

| | 

Path of the temporary file

 **Example value** ：ttfile://temp/5c5fdd01-03bd-42cf-9938-31fb8b769a19-2863810ed1844e79f1b9bb880acb38d0.png  
  
filePath

| 

string

| 

No

| | 

File path with a format of ttfile://user/feishu.png, where ttfile://user/ is the fixed format and feishu.png is the file name. If this field is empty, the path is chosen randomly. **Network addresses are not supported.**

 **Example value** : ttfile://user/feishu.png

  * Android/iOS
    * Web app: Lark [V3.44.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later
  * PC: not supported

  
  
## Output

Extension property of the object returned in `success`:

Name |  Data type |  Description   
---|---|---  
  
savedFilePath

| 

string

| 

File path to which the file is saved  
  
## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget

Preview web app
    
    
    tt.chooseImage({
    
      success(res) {
    
        const tempFilePath = res.tempFilePaths[0];
    
        tt.saveFile({
    
          tempFilePath,
    
          filePath: "ttfile://user/feishu.png",
    
          success(res) {
    
            console.log(`${JSON.stringify(res)}`);
    
          },
    
          fail(res) {
    
            console.log(`saveFile fail: ${JSON.stringify(res)}`);
    
          },
    
        });
    
      },
    
    });

Sample return object for `success`:
    
    
    {
    
        "savedFilePath": "ttfile://user/feishu.png",
    
        "errMsg": "saveFile:ok"
    
    }

## Known issues

  * iOS and Android local file storage is limited to 200 MB.
  * On PC, a dialog box is shown for users to select the storage path in versions older than 3.10.0. This feature has been removed in version 3.10.0. If you need to pop up a dialog box in Lark 3.10.0 and later, refer to [saveFileAs](/document/uYjL24iN/uQjN3UjL0YzN14CN2cTN).



[Previous:File System](/document/client-docs/gadget/-web-app-api/file/file-system)[Next:saveFileAs](/document/client-docs/gadget/-web-app-api/file/savefileas)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Support

Input

Output

Sample code

Known issues

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=8d0c569b-5b8a-495c-b5c1-f838530c1f09&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=5ef45a60-e4c5-4669-8ce3-15297aec7464&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FugDOz4CO4MjL4gzM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=8d0c569b-5b8a-495c-b5c1-f838530c1f09&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=5ef45a60-e4c5-4669-8ce3-15297aec7464&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FugDOz4CO4MjL4gzM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
