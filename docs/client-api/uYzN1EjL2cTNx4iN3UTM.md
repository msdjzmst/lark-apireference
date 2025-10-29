---
title: Scan
url: https://open.larksuite.com/document/uYjL24iN/uYzN1EjL2cTNx4iN3UTM
section: client-api
last_updated: Last updated on 2022-03-11
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

# Scan

Last updated on 2022-03-11

The contents of this article

Description

Example

Parameters

# Scan

## Description

Client| Android| iOS| PC  
---|---|---|---  
Support| Yes| Yes| No  
Version| 1.10.0| 1.10.0| -  
  
## Example
    
    
    window.h5sdk.biz.util.scan({
    
        type: "qrCode",
    
        onSuccess: function(result) {
    
            console.log(result);
    
        }
    
    });

## Parameters

Property| Type| Mandatory| Description  
---|---|---|---  
type| String| Yes| Scan type  
barCodeInput| boolean| No| Whether to display barcode input  
  
`Scan type`include：

Type| Description  
---|---  
`qrCode`| QR code  
`barCode`| Bar code  
  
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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=5c826648-4336-4d5e-9648-3ab2f71770c3&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=cac72a37-cd3a-4590-b1cc-153c29e45f8d&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuYzN1EjL2cTNx4iN3UTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=5c826648-4336-4d5e-9648-3ab2f71770c3&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=cac72a37-cd3a-4590-b1cc-153c29e45f8d&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuYzN1EjL2cTNx4iN3UTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
