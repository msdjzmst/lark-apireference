---
title: startDeviceCredential
url: https://open.larksuite.com/document/uYjL24iN/uIDN14iM0UjLyQTN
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

Share

Authorize

Lark Launch Parameters

Security Code Verify

System Authentication

[startDeviceCredential](/document/client-docs/gadget/-web-app-api/open-ability/system-authentication/startdevicecredential)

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

[Client API](/document/client-docs/h5/)[Web app/Gadget API](/document/client-docs/h5/)[Open Ability](/document/uYjL24iN/uQjMuQjMuQjM/authentication/h5sdkconfig)[System Authentication](/document/client-docs/gadget/-web-app-api/open-ability/system-authentication/startdevicecredential)

startDeviceCredential

# startDeviceCredential

Last updated on 2022-03-11

The contents of this article

Support

Input

Output

Sample code

Error code

# startDeviceCredential(Object object)

Opens the system unlock screen

## Support

App capability| Android| iOS| PC| Preview  
---|---|---|---|---  
  
Gadget

| 

 **✓**

| 

 **✓**

| 

 **X**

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

Name| Data type| Required| Default value| Description  
---|---|---|---|---  
  
authContent

| 

string

| 

Yes

| | 

Verification description, which is the dialog prompt displayed on the screen during verification

 **Example value** : Unlock screen  
  
## Output

Inherits [standard object output](/document/uYjL24iN/ukzNy4SO3IjL5cjM#8c92acb8), without extension property

## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget

Preview web app
    
    
    tt.startDeviceCredential({
    
        authContent: "Unlock screen",
    
        success(res) {
    
          console.log(JSON.stringify(res));
    
        },
    
        fail(res) {
    
          console.log(`startDeviceCredential fail: ${JSON.stringify(res)}`);
    
        }
    
    });

Sample return object for `success`:
    
    
    {
    
        "errMsg": "startDeviceCredential:ok"
    
    }

## Error code

If a `fail` object is returned, an [errCode property](/document/uYjL24iN/ukzNy4SO3IjL5cjM#a825f4c8) that indicates the error code will be contained. For error codes, refer to the following table.

Error Code| Description  
---|---  
`40000`| Lock screen password not set  
`40002`| Unlock failed  
`40003`| authContent cannot be empty  
  
[Previous:startPasswordVerify](/document/client-docs/gadget/-web-app-api/open-ability/security-code-verify/startpasswordverify)[Next:checkWatermark](/document/client-docs/gadget/-web-app-api/open-ability/watermark/checkwatermark)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=23b70143-7831-437d-9bfd-25c5dd7a98d7&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=1bc0f6bc-23c8-4fc8-b1bb-b8dae2a66953&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuIDN14iM0UjLyQTN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=23b70143-7831-437d-9bfd-25c5dd7a98d7&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=1bc0f6bc-23c8-4fc8-b1bb-b8dae2a66953&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuIDN14iM0UjLyQTN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
