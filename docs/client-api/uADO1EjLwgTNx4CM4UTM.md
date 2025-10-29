---
title: Confirm
url: https://open.larksuite.com/document/uYjL24iN/uADO1EjLwgTNx4CM4UTM
section: client-api
last_updated: Last updated on 2022-03-11
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

# Confirm

Last updated on 2022-03-11

The contents of this article

Description

Example

Parameters

Success Callback

# Confirm

## Description

> Confirm window.

Client| Android| iOS| PC  
---|---|---|---  
Support| Yes| Yes| Yes  
Version| 1.10.0| 1.10.0| 1.19.0  
  
## Example
    
    
    window.h5sdk.device.notification.confirm({
    
        message: "成功 confirm",
    
        title: "confirm",
    
        buttonLabels: ["取消", "好的"],
    
        onSuccess: ({ buttonIndex: number }) => {
    
            console.log(buttonIndex);
    
        }
    
    });

## Parameters

Property| Type| Mandatory| Description  
---|---|---|---  
title| String| Yes| Title  
message| String| Yes| Content  
buttonLabels| Array| Yes| Button label list  
  
## Success Callback

Property| Type| Mandatory| Description  
---|---|---|---  
buttonIndex| Number| Yes| The buttonLabels index corresponding to the buttons  
  
Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Description

Example

Parameters

Success Callback

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=ba2c65d3-d05c-4467-9cde-868d8cf13218&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=e20dcd1c-6799-4b9c-9f93-34e28093fda4&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuADO1EjLwgTNx4CM4UTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=ba2c65d3-d05c-4467-9cde-868d8cf13218&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=e20dcd1c-6799-4b9c-9f93-34e28093fda4&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuADO1EjLwgTNx4CM4UTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
