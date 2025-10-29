---
title: API Overview
url: https://open.larksuite.com/document/uYjL24iN/uADOy4CM4IjLwgjM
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

API Overview

# API Overview

Last updated on 2022-03-11

The contents of this article

Sample code

# Overview

A gadget offers various APIs to expose such client functionalities as accessing user information and local storage. The APIs fall into sync APIs and async APIs. An async API returns a result through a callback, while a sync API directly returns a result.

 __

 **Supported API version on PC: 3.8.0+**

## Sample code
    
    
    tt.API({
    
        success (res) {
    
            console.log(`API call succeeded ${res}`);
    
        },
    
        fail (res) {
    
            console.log(`API call failed`);
    
        }
    
    });
    
    
    try {
    
        var res = tt.APISync();
    
        console.log(`API call succeeded ${res}`);
    
    } catch (error) {
    
        console.log(`API call failed`);
    
    }

[Previous:Example Code](/document/client-docs/example-code)[Next:API Scopes](/document/client-docs/gadget/-web-app-api/api-scopes)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=31863b3e-def5-4edf-913e-e8bdd9fa350f&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=89c69ebc-1553-45fd-a0da-cd139a822b3b&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuADOy4CM4IjLwgjM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=31863b3e-def5-4edf-913e-e8bdd9fa350f&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=89c69ebc-1553-45fd-a0da-cd139a822b3b&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuADOy4CM4IjLwgjM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
