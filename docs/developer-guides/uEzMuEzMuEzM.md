---
title: text
url: https://open.larksuite.com/document/uYjL24iN/uEzMuEzMuEzM
section: developer-guides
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

Docs Add-ons

Base Extension

Blocks

Gadget Basic Components (Not Recommended)

View Container

Basic Content

[icon](/document/client-docs/gadget/component-component/basic-component/basic-content/icon)

[text](/document/client-docs/gadget/component-component/basic-component/basic-content/text)

[rich-text](/document/client-docs/gadget/component-component/basic-component/basic-content/rich-text)

[progress](/document/client-docs/gadget/component-component/basic-component/basic-content/progress)

Form

Navigator

Media

Map

Other

Deprecated Version (Not Recommended)

[Client API](/document/client-docs/h5/)[Gadget Basic Components (Not Recommended)](/document/client-docs/gadget/component-component/basic-component/view-container/view)[Basic Content](/document/client-docs/gadget/component-component/basic-component/basic-content/icon)

text

# text

Last updated on 2022-03-11

The contents of this article

Sample code

# text

Text.

Property| Type| Default value| Description| Minimum version  
---|---|---|---|---  
selectable| Boolean| false| Whether text can be selected|   
space| String| | Whether to display consecutive spaces. Valid values: `ensp`, `emsp`, and `nbsp`|   
decode| Boolean| false| Whether to escape the text|   
  
 __

  * Only the text in text components can be selected by long press;
  * Only `<text/>` can be nested in `<text/>` elements;
  * `\n` wraps the text around.



 __

The`<text/>` component underperforms the text node. We recommend using plain text nodes (in which text is not wrapped by the text component) whenever possible.

## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN?lang=en-US)

Scan QR code to preview

TTML

JS

TTSS

JSON

More
    
    
    <view class="text-box">
    
      <view><text>{{demo_text}}</text></view>
    
      <view><text selectable>{{select_texts}}</text></view>
    
      <view><text decode>&nbsp; &lt; &gt; &amp; &apos; &ensp; &emsp;</text></view>
    
      <view><text space="ensp">{{spaces}}</text></view>
    
      <view><text space="nbsp">{{spaces}}</text></view>
    
      <view><text space="emsp">{{spaces}}</text></view>
    
      <view><text>hello\nworld</text></view>
    
    </view>

[Previous:icon](/document/client-docs/gadget/component-component/basic-component/basic-content/icon)[Next:rich-text](/document/client-docs/gadget/component-component/basic-component/basic-content/rich-text)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Sample code

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=9988a9ef-a31a-4e7f-b9a0-d61f4510e3d4&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=05cf68e9-1acf-43b7-8ac4-74e903c6dd00&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuEzMuEzMuEzM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=9988a9ef-a31a-4e7f-b9a0-d61f4510e3d4&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=05cf68e9-1acf-43b7-8ac4-74e903c6dd00&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuEzMuEzMuEzM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
