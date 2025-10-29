---
title: showToast
url: https://open.larksuite.com/document/uYjL24iN/ugzMy4COzIjL4MjM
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

showToast

# showToast

Last updated on 2022-03-11

The contents of this article

Support

Input

Output

Sample code

Known issues

# showToast(Object object)

Shows the prompt box with a gray background.

Notes:

  * When multiple toast or loading components pop up in turn, the one pops up later will immediately override the previous one.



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
  
title

| 

string

| 

Yes

| | 

Message content.

 **Example value** : Added to cart successfully

Since version 3.39, "title" can contain up to 7 characters on mobile devices when an icon is set to be shown, and can contain up to 2 lines in other cases

  * When an icon is displayed, "title" can contain up to 7 characters
  * When no icon is displayed, "title" can contain up to 2 lines

  
  
duration

| 

number

| 

No

| 

1500

| 

Display time of the prompt box in ms  
  
icon

| 

string

| 

No

| 

success

| 

Icon type

 **Valid values** :

  * `success`: Success
  * `loading`: Loading
  * `none`: Display no icon (unavailable for PC)
  * `error`: Error (only for PC)
  * `info`: Prompt (only for PC)
  * `warning`: Warning (only for PC)

  
  
mask

| 

boolean

| 

No

| 

false

| 

Whether to apply a transparent mask to prevent touch through events

  * Android/iOS: Lark [V2.5.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later
  * PC: not supported

  
  
## Output

Inherits [standard object output](/document/uYjL24iN/ukzNy4SO3IjL5cjM#8c92acb8), without extension property

## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget

Preview web app
    
    
    tt.showToast({
    
        "title": "Added to cart successfully",
    
        "duration": 3000,
    
        "icon": "success",
    
        "mask": false,
    
        success(res) {
    
          console.log(JSON.stringify(res));
    
        },
    
        fail(res) {
    
          console.log(`showToast fail: ${JSON.stringify(res)}`);
    
        }
    
    });

Sample return object for `success`:
    
    
    {
    
      errMsg: "showToast:ok"
    
    }

## Known issues

  * The `mask` parameter is unavailable for PC
  * `icon` can't be set to `none` for PC



[Previous:hideLoading](/document/client-docs/gadget/-web-app-api/interface/interaction-feedback/hideloading)[Next:hideToast](/document/client-docs/gadget/-web-app-api/interface/interaction-feedback/hidetoast)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=5353e62d-8e54-4234-891f-518756a94203&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=1059d862-049f-4376-a0ce-e927926df094&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FugzMy4COzIjL4MjM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=5353e62d-8e54-4234-891f-518756a94203&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=1059d862-049f-4376-a0ce-e927926df094&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FugzMy4COzIjL4MjM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
