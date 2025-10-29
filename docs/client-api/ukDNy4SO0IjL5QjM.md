---
title: showActionSheet
url: https://open.larksuite.com/document/uYjL24iN/ukDNy4SO0IjL5QjM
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

Interaction Feedback

[showActionSheet](/document/client-docs/gadget/-web-app-api/interface/interaction-feedback/showactionsheet)

[showModal](/document/client-docs/gadget/-web-app-api/interface/interaction-feedback/showmodal)

[showPrompt](/document/client-docs/gadget/-web-app-api/interface/interaction-feedback/showprompt)

[showLoading](/document/client-docs/gadget/-web-app-api/interface/interaction-feedback/showloading)

[hideLoading](/document/client-docs/gadget/-web-app-api/interface/interaction-feedback/hideloading)

[showToast](/document/client-docs/gadget/-web-app-api/interface/interaction-feedback/showtoast)

[hideToast](/document/client-docs/gadget/-web-app-api/interface/interaction-feedback/hidetoast)

Tab Bar

Navigation

Window

Pull Down to Refresh

Page Position

Canvas Drawing

Animation

Customized Input

Pad

DarkMode

Device

File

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

[Client API](/document/client-docs/h5/)[Web app/Gadget API](/document/client-docs/h5/)[Interface](/document/client-docs/gadget/-web-app-api/interface/interaction-feedback/showactionsheet)[Interaction Feedback](/document/client-docs/gadget/-web-app-api/interface/interaction-feedback/showactionsheet)

showActionSheet

# showActionSheet

Last updated on 2022-03-11

The contents of this article

Support

Input

Output

Sample code

Known issues

# showActionSheet(Object object)

Shows the operation menu.

The "Cancel" option will be added to the operation menu when this API is called on iOS, and Android 3.37 and later.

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

 **X**

| 

Preview  
  
## Input

Inherits [standard object input](/document/uYjL24iN/ukzNy4SO3IjL5cjM), and has the following extension properties:

Name |  Data type |  Required |  Default value |  Description   
---|---|---|---|---  
  
itemList

| 

string[]

| 

Yes

| | 

Menu options. A maximum of **6** options are supported  
  
## Output

Extension property of the object returned in `success`:

Name |  Data type |  Description   
---|---|---  
  
tapIndex

| 

number

| 

User's click/tap sequence, counting from `0`  
  
## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget

Preview web app
    
    
    tt.showActionSheet({
    
        "itemList": [
    
            "item1",
    
            "item2",
    
            "item3",
    
            "item4"
    
        ],
    
        success(res) {
    
          console.log(JSON.stringify(res));
    
        },
    
        fail(res) {
    
          console.log(`showActionSheet fail: ${JSON.stringify(res)}`);
    
        }
    
    });

Sample return object for `success`:
    
    
    {
    
        "errMsg": "showActionSheet:ok",
    
        "tapIndex": 1
    
    }

## Known issues

  * Option text length limit:
    * Android: No limit. The overflow content will be displayed as an ellipsis;
    * iOS: Each option holds `1` line of text with up to `36` characters.



[Previous:mailto](/document/client-docs/gadget/-web-app-api/open-ability/mail/mailto)[Next:showModal](/document/client-docs/gadget/-web-app-api/interface/interaction-feedback/showmodal)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=b699f3c8-d4ab-421b-8c4c-8020ebfed48c&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=9d59cc4d-8baa-4ae7-9dfc-6762772b78fa&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FukDNy4SO0IjL5QjM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=b699f3c8-d4ab-421b-8c4c-8020ebfed48c&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=9d59cc4d-8baa-4ae7-9dfc-6762772b78fa&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FukDNy4SO0IjL5QjM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
