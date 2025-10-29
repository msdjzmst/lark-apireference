---
title: mailto
url: https://open.larksuite.com/document/uYjL24iN/uAjNwEjLwYDMx4CM2ATM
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

Watermark

Mail

[mailto](/document/client-docs/gadget/-web-app-api/open-ability/mail/mailto)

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

[Client API](/document/client-docs/h5/)[Web app/Gadget API](/document/client-docs/h5/)[Open Ability](/document/uYjL24iN/uQjMuQjMuQjM/authentication/h5sdkconfig)[Mail](/document/client-docs/gadget/-web-app-api/open-ability/mail/mailto)

mailto

# mailto

Last updated on 2022-03-11

The contents of this article

Support

Input

Output

Sample code

# mailto(Object object)

Sends emails through system calls. The result is returned immediately after the mail program is called. Afterwards, no callbacks happen in the cases of login, account switching, mailing, editing, cancellation and failure.

## Support

App capability| Android| iOS| PC| Preview  
---|---|---|---|---  
  
Gadget

| 

V2.2.0+

| 

V2.2.0+

| 

 **X**

| 

Preview  
  
Web app

| 

V3.44+

| 

V3.44+

| 

 **X**

| 

Preview  
  
## Input

Inherits [standard object input](/document/uYjL24iN/ukzNy4SO3IjL5cjM), and has the following extension properties:

Name | Data type | Required | Default value| Description  
---|---|---|---|---  
  
to

| 

string[]

| 

No

| | 

Recipients' email addresses

 **Example value** : ["test@gmail.com"]  
  
cc

| 

string[]

| 

No

| | 

CC email addresses

 **Example value** : ["test.cc@gmail.com", "test.cc2@gmail.com"]  
  
bcc

| 

string[]

| 

No

| | 

BCC email addresses

 **Example value** : ["test.bcc@gmail.com"]  
  
subject

| 

string

| 

No

| | 

Subject

 **Example value** : test  
  
body

| 

string

| 

No

| | 

Email content

 **Example value** : test  
  
## Output

Inherits [standard object output](/document/uYjL24iN/ukzNy4SO3IjL5cjM#8c92acb8), without extension property

## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget

Preview web app
    
    
    tt.mailto({
    
        to: [
    
            "test@gmail.com"
    
        ],
    
        cc: [
    
            "test.cc@gmail.com",
    
            "test.cc2@gmail.com"
    
        ],
    
        bcc: [
    
            "test.bcc@gmail.com"
    
        ],
    
        subject: "test",
    
        body: "test",
    
        success(res) {
    
          console.log(JSON.stringify(res));
    
        },
    
        fail(res) {
    
          console.log(`mailto fail: ${JSON.stringify(res)}`);
    
        }
    
    });

Sample return object for `success`:
    
    
    {
    
        "errMsg": "mailto:ok"
    
    }

[Previous:checkWatermark](/document/client-docs/gadget/-web-app-api/open-ability/watermark/checkwatermark)[Next:showActionSheet](/document/client-docs/gadget/-web-app-api/interface/interaction-feedback/showactionsheet)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=90d0cd87-1514-4af8-b6ea-220786370675&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=e5beb4e2-5ce0-4e2f-92ed-b362c39caf0c&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuAjNwEjLwYDMx4CM2ATM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=90d0cd87-1514-4af8-b6ea-220786370675&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=e5beb4e2-5ce0-4e2f-92ed-b362c39caf0c&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuAjNwEjLwYDMx4CM2ATM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
