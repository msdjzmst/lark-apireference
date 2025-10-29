---
title: getSetting
url: https://open.larksuite.com/document/uYjL24iN/uQzMx4CNzEjL0MTM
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

authentication

Login

UserInfo

Chat

Contact

Setting

[openSetting](/document/client-docs/gadget/-web-app-api/open-ability/setting/opensetting)

[getSetting](/document/client-docs/gadget/-web-app-api/open-ability/setting/getsetting)

[AuthSetting](/document/client-docs/gadget/-web-app-api/open-ability/setting/authsetting)

Share

Authorize

Lark Launch Parameters

Security Code Verify

System Authentication

Watermark

Mail

Interface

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

[Client API](/document/client-docs/h5/)[Web app/Gadget API](/document/client-docs/h5/)[Open Ability](/document/uYjL24iN/uQjMuQjMuQjM/authentication/h5sdkconfig)[Setting](/document/client-docs/gadget/-web-app-api/open-ability/setting/opensetting)

getSetting

# getSetting

Last updated on 2022-03-11

The contents of this article

Support

Input

Output

Sample code

# getSetting(Object object)

Obtains the permissions set by the user (both granted and denied)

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

V3.44.0+

| 

Preview  
  
## Input

Inherits [standard object input](/document/uYjL24iN/ukzNy4SO3IjL5cjM), without extension property

## Output

Extension properties of the object returned in `success`:

Name |  Data type |  Description   
---|---|---  
  
authSetting

| 

object

| 

Displays the permissions set by the user (both granted and denied)  
  
∟ [scope.userInfo](/document/uYjL24iN/uYzMx4iNzEjL2MTM)

| 

boolean

| 

Whether the user information permission is granted  
  
∟ [scope.userLocation](/document/uYjL24iN/uYzMx4iNzEjL2MTM)

| 

boolean

| 

Whether the location permission is granted  
  
∟ [scope.record](/document/uYjL24iN/uYzMx4iNzEjL2MTM)

| 

boolean

| 

Whether the microphone permission is granted  
  
∟ [scope.clipboard](/document/uYjL24iN/uYzMx4iNzEjL2MTM)

| 

boolean

| 

Whether the clipboard permission is granted  
  
∟ [scope.writePhotosAlbum](/document/uYjL24iN/uYzMx4iNzEjL2MTM)

| 

boolean

| 

Whether the permission to save to album is granted  
  
## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget

Preview web app
    
    
    tt.getSetting({ 
    
        success(res) {
    
          console.log(JSON.stringify(res));
    
        },
    
        fail(res) {
    
          console.log(`openSetting fail: ${JSON.stringify(res)}`);
    
        }
    
    });

Sample return object for `success`:
    
    
    {
    
        "authSetting": {
    
            "scope.clipboard": true,
    
            "scope.userInfo": true
    
        },
    
        "errMsg": "getSetting:ok"
    
    }

[Previous:openSetting](/document/client-docs/gadget/-web-app-api/open-ability/setting/opensetting)[Next:AuthSetting](/document/client-docs/gadget/-web-app-api/open-ability/setting/authsetting)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=b6b1fb71-b3c4-4ea4-95b2-6e70ab695fc8&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=4afe8d94-5f26-4edd-912f-dad9e38ff491&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuQzMx4CNzEjL0MTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=b6b1fb71-b3c4-4ea4-95b2-6e70ab695fc8&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=4afe8d94-5f26-4edd-912f-dad9e38ff491&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuQzMx4CNzEjL0MTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
