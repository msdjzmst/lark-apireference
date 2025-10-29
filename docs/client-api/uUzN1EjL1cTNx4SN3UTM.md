---
title: Share
url: https://open.larksuite.com/document/uYjL24iN/uUzN1EjL1cTNx4SN3UTM
section: client-api
last_updated: Last updated on 2022-03-11
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

# Share

Last updated on 2022-03-11

The contents of this article

Instructions for use

Description

Parameters

Example

# Share

## Instructions for use

After calling the API, users can send your predefined sharing content through the sharing card.

![image.png](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/0aaef50de42b1429704ab91d85168a0c_TZ2CprZlOX.png)

 **Attention**

Starting from version 3.40 of Lark, the adjusted sharing result is a sharing card. You can customize the title, description, picture, and redirect URL information on the card.

For Lark versions before 3.40, the sharing result after calling is a bare URL link.

If you want to maintain the original sharing effect on the client of the version before 3.40, please make the version adaptation on the web page.

## Description

Client| Android| iOS| PC  
---|---|---|---  
Support| Yes| Yes| No  
Version| 1.10.0| 1.10.0| 3.47.0  
  
## Parameters

Property| Type| Mandatory| Description  
---|---|---|---  
url| String| Yes| The shared URL  
title| String| Yes| The shared title  
image| String| No| The URL of image element  
content| String| No| Descriptive text on sharing card, up to 3 lines  
  
## Example
    
    
    window.h5sdk.biz.util.share({
    
        url: "https://open.larksuite.com",
    
        title: "Open platform",
    
        image: "…/example.png",   
    
        content: "Quickly develop apps and introduce services with a user-friendly IDE",
    
        onSuccess: function(result) {
    
            console.log(result);
    
        }
    
    });

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Instructions for use

Description

Parameters

Example

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=5d31a709-b64e-4020-bd88-8cd470a70fd7&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=c9a0f2cc-68ab-49be-a7b0-f93ea2157b00&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuUzN1EjL1cTNx4SN3UTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=5d31a709-b64e-4020-bd88-8cd470a70fd7&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=c9a0f2cc-68ab-49be-a7b0-f93ea2157b00&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuUzN1EjL1cTNx4SN3UTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
