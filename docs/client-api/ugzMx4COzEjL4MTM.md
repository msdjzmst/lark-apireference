---
title: authorize
url: https://open.larksuite.com/document/uYjL24iN/ugzMx4COzEjL4MTM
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

[authorize](/document/client-docs/gadget/-web-app-api/open-ability/authorize/authorize)

[getTenantAppScopes](/document/uYjL24iN/uczMx4yNzEjL3MTM/gettenantappscopes)

[applyTenantAppScope](/document/uYjL24iN/uczMx4yNzEjL3MTM/applytenantappscope)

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

[Client API](/document/client-docs/h5/)[Web app/Gadget API](/document/client-docs/h5/)[Open Ability](/document/uYjL24iN/uQjMuQjMuQjM/authentication/h5sdkconfig)[Authorize](/document/client-docs/gadget/-web-app-api/open-ability/authorize/authorize)

authorize

# authorize

Last updated on 2022-03-11

The contents of this article

Support

Input

Output

Sample code

# authorize(Object object)

Asks users to authorize [permissions](/document/uYjL24iN/uITMuITMuITM)

Notes:

  * If a user has not set permissions, a pop-up window will appear to ask the user whether to grant the permissions;
  * If a user has set permissions, relevant results will be directly returned.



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

Inherits [standard object input](/document/uYjL24iN/ukzNy4SO3IjL5cjM), and has the following extension properties:

Name |  Data type |  Required |  Default value |  Description   
---|---|---|---|---  
  
[scope](/document/uYjL24iN/uITMuITMuITM#28328ff6)

| 

string

| 

Yes

| | 

The permission name that need to be set by a user

 **Example value** : scope.record  
  
## Output

Inherits [standard object output](/document/uYjL24iN/ukzNy4SO3IjL5cjM#8c92acb8), without extension property

## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget

Preview web app
    
    
    tt.authorize({
    
        scope: "scope.record",
    
        success(res) {
    
          console.log(JSON.stringify(res));
    
        },
    
        fail(res) {
    
          console.log(`authorize fail: ${JSON.stringify(res)}`);
    
        }
    
    });

Sample return object for `success`:
    
    
    {
    
        "errMsg": "authorize:ok"
    
    }

[Previous:hideShareMenu](/document/client-docs/gadget/-web-app-api/open-ability/share/hidesharemenu)[Next:getTenantAppScopes](/document/uYjL24iN/uczMx4yNzEjL3MTM/gettenantappscopes)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=71c534b1-fd7d-4241-832e-8ba25bdf3e7d&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=79fdb73d-6277-463e-8e5a-0af586444aab&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FugzMx4COzEjL4MTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=71c534b1-fd7d-4241-832e-8ba25bdf3e7d&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=79fdb73d-6277-463e-8e5a-0af586444aab&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FugzMx4COzEjL4MTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
