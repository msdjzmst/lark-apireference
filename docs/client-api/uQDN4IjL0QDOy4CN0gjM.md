---
title: Add Listener on Screenshots
url: https://open.larksuite.com/document/uYjL24iN/uQDN4IjL0QDOy4CN0gjM
section: client-api
last_updated: Last updated on 2022-03-11
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

# Add Listener on Screenshots

Last updated on 2022-03-11

The contents of this article

Description

Example

Parameters

# Add listener on screenshots

## Description

Client| Android| iOS| PC  
---|---|---|---  
Support| Yes| Yes| No  
Version| 2.5.0| 2.5.0| -  
  
## Example
    
    
    window.h5sdk.device.base.onUserCaptureScreen(() => {
    
        console.log('Capture screen success');
    
    });

## Parameters

Property| Type| Mandatory| Description  
---|---|---|---  
callback| Function| Yes| Callback function for successful screenshot  
  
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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=86271ce5-28a0-4095-8a0a-af5d4255c9c6&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=91d332ef-6d3b-4de0-b19c-4c93685d0902&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuQDN4IjL0QDOy4CN0gjM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=86271ce5-28a0-4095-8a0a-af5d4255c9c6&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=91d332ef-6d3b-4de0-b19c-4c93685d0902&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuQDN4IjL0QDOy4CN0gjM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
