---
title: Lock View Orientation
url: https://open.larksuite.com/document/uYjL24iN/uYDN4IjL2QDOy4iN0gjM
section: client-api
last_updated: Last updated on 2022-03-11
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

# Lock View Orientation

Last updated on 2022-03-11

The contents of this article

Description

Example

Parameters

# Lock View Orientation

## Description

> Locks the current screen view to a specified orientation (horizontal or vertical). After the API has been invoked successfully, the screen view will not react to changes in device orientation.

Client| Android| iOS| PC  
---|---|---|---  
Support| Yes| Yes| No  
Version| 2.8.0| 2.8.0| -  
  
## Example
    
    
    window.h5sdk.device.screen.lockViewOrientation({
    
        toHorizontal: true,
    
        clockwise: true,
    
        onSuccess: function() {
    
            console.log('success');
    
        },
    
        onFail: function(err) {
    
            console.log(err.errorMessage);
    
        }
    
    });

## Parameters

Property| Type| Mandatory| Description  
---|---|---|---  
toHorizontal| Boolean| Yes| Locks the screen view to horizontal  
clockwise| Boolean| Yes| Rotates the screen view clockwise.This string is only valid when the screen is vertical.  
  
Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Description

Example

Parameters

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=7d60b72e-798c-4b9f-b11b-de71c0a54dd9&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=d00c0810-9c06-424d-8ba4-5a3e40728145&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuYDN4IjL2QDOy4iN0gjM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=7d60b72e-798c-4b9f-b11b-de71c0a54dd9&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=d00c0810-9c06-424d-8ba4-5a3e40728145&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuYDN4IjL2QDOy4iN0gjM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
