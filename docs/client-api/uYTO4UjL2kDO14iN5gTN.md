---
title: showPrompt
url: https://open.larksuite.com/document/uYjL24iN/uYTO4UjL2kDO14iN5gTN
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

showPrompt

# showPrompt

Last updated on 2022-03-11

The contents of this article

Support

Input

Output

Sample code

# showPrompt(Object object)

Shows the pop-up window in which input is allowed.

## Support

App capability| Android| iOS| PC| Preview  
---|---|---|---|---  
  
Gadget

| 

V3.17.0+

| 

V3.17.0+

| 

V3.17.0+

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
  
title

| 

string

| 

No

| | 

Title

 **Maximum length** : `30` characters  
  
placeholder

| 

string

| 

No

| 

Please enter your content here

| 

Prompt text when the input box is empty  
  
maxLength

| 

number

| 

No

| 

140

| 

Maximum input length. The value of -1 means no maximum length limit  
  
confirmText

| 

string

| 

No

| 

OK

| 

Text of the confirmation button

 **Maximum length** : `8` characters  
  
cancelText

| 

string

| 

No

| 

Cancel

| 

Text of the cancellation button

 **Maximum length** : `8` characters  
  
## Output

Extension properties of the object returned in `success`:

Name |  Data type |  Description   
---|---|---  
  
confirm

| 

boolean

| 

Whether the confirmation button is clicked/tapped  
  
cancel

| 

boolean

| 

Whether the cancellation button is clicked/tapped  
  
inputValue

| 

string

| 

User's input when "confirm" is "true"  
  
## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget

Preview web app
    
    
    tt.showPrompt({
    
        "title": "This is an input pop-up window",
    
        "placeholder": "Please enter your content here",
    
        "maxLength": 50,
    
        "confirmText": "OK",
    
        "cancelText": "Cancel",
    
        success(res) {
    
          console.log(JSON.stringify(res));
    
        },
    
        fail(res) {
    
          console.log(`showPrompt fail: ${JSON.stringify(res)}`);
    
        }
    
    });

Sample return object for `success`:
    
    
    {
    
        "errMsg": "showPrompt:ok",
    
        "confirm": true,
    
        "cancel": false,
    
        "inputValue": "Sample content"
    
    }

[Previous:showModal](/document/client-docs/gadget/-web-app-api/interface/interaction-feedback/showmodal)[Next:showLoading](/document/client-docs/gadget/-web-app-api/interface/interaction-feedback/showloading)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=e3838ea1-0a6c-4bd5-9b0c-7a14627149f3&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=4cddd4ff-e20c-4689-8908-e7ff408bbe95&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuYTO4UjL2kDO14iN5gTN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=e3838ea1-0a6c-4bd5-9b0c-7a14627149f3&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=4cddd4ff-e20c-4689-8908-e7ff408bbe95&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuYTO4UjL2kDO14iN5gTN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
