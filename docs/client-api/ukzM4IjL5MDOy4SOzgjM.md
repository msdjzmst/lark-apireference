---
title: Locate
url: https://open.larksuite.com/document/uYjL24iN/ukzM4IjL5MDOy4SOzgjM
section: client-api
last_updated: Last updated on 2022-03-11
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

# Locate

Last updated on 2022-03-11

The contents of this article

Description

Example

Parameters

# Locate

## Description

> Gets location information.

Client| Android| iOS| PC  
---|---|---|---  
Support| Yes| Yes| No  
Version| 1.10.0| 1.10.0| -  
  
## Example
    
    
    window.h5sdk.device.geolocation.get({
    
        useCache: true,
    
        onSuccess: function(locationData) {
    
            console.log(locationData);
    
        },
    
        onFail: function(errorMsg) {
    
            console.log(errorMsg && errorMsg.message || "error");
    
        }
    
    });

## Parameters

Property| Type| Mandatory| Description  
---|---|---|---  
useCache| Boolean| Yes| Use cache  
  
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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=2920ba05-87e2-4ef3-8c75-2a216a6c7e68&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=82d9516a-11cb-4229-8edf-8f586677068e&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FukzM4IjL5MDOy4SOzgjM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=2920ba05-87e2-4ef3-8c75-2a216a6c7e68&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=82d9516a-11cb-4229-8edf-8f586677068e&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FukzM4IjL5MDOy4SOzgjM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
