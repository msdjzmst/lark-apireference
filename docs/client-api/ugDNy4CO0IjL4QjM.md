---
title: showModal
url: https://open.larksuite.com/document/uYjL24iN/ugDNy4CO0IjL4QjM
section: client-api
last_updated: Last updated on 2024-01-12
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

showModal

# showModal

Last updated on 2024-01-12

The contents of this article

Support

Input

Output

Sample code

Error code

# showModal(Object object)

showModal(Object object) is used to shows the modal pop-up window.

## Support

This API supports calls from gadget and web app, with the corresponding client version support shown below.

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

This API inherits the [Standard object input](/document/uYjL24iN/ukzNy4SO3IjL5cjM) and has the following extended properties.

Name |  Data type |  Required |  Default value |  Description   
---|---|---|---|---  
  
title

| 

string

| 

No

| 

-

| 

The title of the pop-up window. Up to two lines can be displayed.

 **Note** :

  * `title` and `content` cannot be empty at the same time.
  * The display effect is different on each terminal. Please adjust the display effect of each terminal according to the actual content.

  
  
content

| 

string

| 

No

| 

-

| 

The content of the pop-up window.

 **Note** :

  * `title` and `content` cannot be empty at the same time.
  * The display effect is different on each terminal. Please adjust the display effect of each terminal according to the actual content.

  
  
confirmText

| 

string

| 

No

| 

OK

| 

The copy of the **Confirm** button is calculated as 2 characters in Chinese.

Before Lark [V7.8.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility), the maximum length was `8` characters  
  
cancelText

| 

string

| 

No

| 

Cancel

| 

The copy of the **Cancel** button is calculated as 2 characters in Chinese.

Before Lark [V7.8.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility), the maximum length was `8` characters  
  
showCancel

| 

boolean

| 

No

| 

true

| 

Whether to display the **Cancel** button. Value:

  * true: display
  * false: do not display

  
  
## Output

This API inherits [Standard object output](/document/uYjL24iN/ukzNy4SO3IjL5cjM#8c92acb8), the extended properties of the returned `success` object are as follows.

Name |  Data type |  Description   
---|---|---  
  
confirm

| 

boolean

| 

Whether the confirmation button is clicked/tapped.  
  
cancel

| 

boolean

| 

Whether the cancellation button is clicked/tapped.  
  
## Sample code

Example call:

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget

Preview web app
    
    
    tt.showModal({
    
        "title": "Request the location permission",
    
        "content": "The geographic location is used to better recommend local information to you",
    
        "confirmText": "Grant permission",
    
        "cancelText": "Cancel",
    
        "showCancel": true,
    
        success(res) {
    
          console.log(JSON.stringify(res));
    
        },
    
        fail(res) {
    
          console.log(`showModal fail: ${JSON.stringify(res)}`);
    
        }
    
    });

Sample return object for `success`:
    
    
    {
    
        "errMsg": "showModal:ok",
    
        "confirm": true,
    
        "cancel": false
    
    }

## Error code

The `fail` return object may contain the errno attribute, indicating the error code. For detailed descriptions of errno error codes and a list of common error codes, see [Errno](/document/uYjL24iN/uAjMuAjMuAjM/errno).

[Previous:showActionSheet](/document/client-docs/gadget/-web-app-api/interface/interaction-feedback/showactionsheet)[Next:showPrompt](/document/client-docs/gadget/-web-app-api/interface/interaction-feedback/showprompt)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Support

Input

Output

Sample code

Error code

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=d862cf90-72c3-4441-86d5-6be4b81abb33&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=a4c2777c-ad8f-4ec3-9527-49aa4e05d4e4&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FugDNy4CO0IjL4QjM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=d862cf90-72c3-4441-86d5-6be4b81abb33&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=a4c2777c-ad8f-4ec3-9527-49aa4e05d4e4&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FugDNy4CO0IjL4QjM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
