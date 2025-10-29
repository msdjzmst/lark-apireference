---
title: Unlock View Orientation
url: https://open.larksuite.com/document/uYjL24iN/ucDN4IjL3QDOy4yN0gjM
section: client-api
last_updated: Last updated on 2022-03-11
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

# Unlock View Orientation

Last updated on 2022-03-11

The contents of this article

Description

Example

# Unlock View Orientation

## Description

> Removes the behavior lock generated for the screen view when the device.screen.lockViewOrientation API is invoked. This API needs to be used in conjunction with device.screen.lockViewOrientation. Invoking it on its own will not generate an outcome.

Client| Android| iOS| PC  
---|---|---|---  
Support| Yes| Yes| No  
Version| 2.8.0| 2.8.0| -  
  
## Example
    
    
    window.h5sdk.device.screen.unlockViewOrientation({
    
        onSuccess: function() {
    
            console.log('success');
    
        },
    
        onFail: function(err) {
    
            console.log(err.errorMessage);
    
        }
    
    });

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Description

Example

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=0228db67-8fc0-4f06-9d87-093d8adae386&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=2f3f5e13-7c49-4df3-a72c-21fbf2a07f7e&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FucDN4IjL3QDOy4yN0gjM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=0228db67-8fc0-4f06-9d87-093d8adae386&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=2f3f5e13-7c49-4df3-a72c-21fbf2a07f7e&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FucDN4IjL3QDOy4yN0gjM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
