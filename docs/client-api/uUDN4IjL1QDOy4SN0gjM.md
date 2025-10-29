---
title: Remove Listener on Screenshots
url: https://open.larksuite.com/document/uYjL24iN/uUDN4IjL1QDOy4SN0gjM
section: client-api
last_updated: Last updated on 2022-03-11
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

# Remove Listener on Screenshots

Last updated on 2022-03-11

The contents of this article

Description

Example

Parameters

# Remove listener on screenshots

## Description

> The cancel listening callback and listen callback must be the same function

Client| Android| iOS| PC  
---|---|---|---  
Support| Yes| Yes| No  
Version| 2.5.0| 2.5.0| -  
  
## Example
    
    
    window.h5sdk.device.base.offUserCaptureScreen(() => {
    
        console.log('Capture screen success');
    
    });

## Parameters

Property| Type| Mandatory| Description  
---|---|---|---  
callback| Function| Yes| The screenshot callback function you need to cancel  
  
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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=511171e8-c71a-46ed-9336-faf255241b83&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=0b1d07cc-f82b-4801-8f8d-8e7fcdc71bbd&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuUDN4IjL1QDOy4SN0gjM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=511171e8-c71a-46ed-9336-faf255241b83&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=0b1d07cc-f82b-4801-8f8d-8e7fcdc71bbd&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuUDN4IjL1QDOy4SN0gjM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
