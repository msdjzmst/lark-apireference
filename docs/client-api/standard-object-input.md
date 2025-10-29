---
title: Standard Object Input
url: https://open.larksuite.com/document/client-docs/gadget/-web-app-api/standard-object-input
section: client-api
last_updated: Last updated on 2023-02-14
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

[Client API](/document/client-docs/h5/)[Web app/Gadget API](/document/client-docs/h5/)

Standard Object Input

# Standard Object Input

Last updated on 2023-02-14

The contents of this article

Input

Output

Sample code

# Standard object

Defines the standard input and output content of APIs.Most APIs are asynchronous, and the call results are returned through three predefined callback methods.

## Input

Parameter| Data type| Required| Default value| Description  
---|---|---|---|---  
  
success

| 

function

| 

No

| | 

Callback function for successful interface calls  
  
fail

| 

function

| 

No

| | 

Callback function for failed interface calls  
  
complete

| 

function

| 

No

| | 

The callback function for completed interface calls (including both successful and failed calls). This function is executed after `success` and `fail`.  
  
## Output

Basic properties of the `res` object returned in `success`:

Parameter |  Data type |  Description   
---|---|---  
  
errMsg

| 

string

| 

Error message, which is returned in the `${API_NAME}:ok` format

 **Example** : chooseContact:ok  
  
  


Basic properties of the `res` object returned in `fail`:

Parameter |  Data type |  Description   
---|---|---  
  
errCode

| 

number

| 

Error code

 **Example** : 1716201

Only some APIs have error codes. For details, refer to the "error code" description in the API documentation, such as [addTabBarItem](/uYjL24iN/uQjM04CNyQjL0IDN/addtabbaritem).Error codes will be available for more APIs in the future.  
  
errMsg

| 

string

| 

Error message, which is returned in the `${API_NAME}:fail` format

 **Example** : chooseContact:fail  
  
  


Basic properties of the `res` object returned in `complete`:

Parameter |  Data type |  Description   
---|---|---  
  
errMsg

| 

string

| 

Error message. This is same as the `errMsg` object returned in `success` or `fail`  
  
 __

APIs have their own extension properties in addition to the properties predefined in`success`, `fail`, and `complete`. For details, refer to the detailed description of each API, such as [chooseChat](/document/uYjL24iN/uMTN3QjLzUzN04yM1cDN).

## Sample code
    
    
    var someSwitch = 'on';
    
    Page({
    
        oneFunc () {
    
            if (someSwitch === 'on') {
    
                someSwitch = 'off';
    
                
    
                tt.someAPI({
    
                    someattr: somevalue,
    
                    success (res) {
    
                        console.log(res.someattr);
    
                    },
    
                    fail (res) {
    
                        console.log(`run fail`);
    
                    },
    
                    complete (res) {
    
                        console.log(`run done`);
    
                        someSwitch = 'on';
    
                    }
    
                });
    
            }
    
        }
    
    });

[Previous:API Scopes](/document/client-docs/gadget/-web-app-api/api-scopes)[Next:Version compatibility](/document/client-docs/gadget/-web-app-api/version-compatibility)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Input

Output

Sample code

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=86a73acf-4df3-419d-abab-9612446da9ee&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=a55a14b9-0506-49d7-a36a-150050bc6af0&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fclient-docs%2Fgadget%2F-web-app-api%2Fstandard-object-input&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=86a73acf-4df3-419d-abab-9612446da9ee&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=a55a14b9-0506-49d7-a36a-150050bc6af0&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fclient-docs%2Fgadget%2F-web-app-api%2Fstandard-object-input&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
