---
title: Rate limits
url: https://open.larksuite.com/document/server-docs/getting-started/frequency-control
section: server-api
last_updated: Last updated on 2023-11-10
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

Search content

API Call Guide

Calling Process

[Adjusting API call limits for custom apps](/document/uAjLw4CM/ukTMukTMukTM/api-call-guide/api-billing)

[Server API list](/document/server-docs/getting-started/server-api-list)

[Scope list](/document/server-docs/getting-started/scope-list)

[Server SDK](/document/ukTMukTMukTM/uETO1YjLxkTN24SM5UjN)

[Rate limits](/document/server-docs/getting-started/frequency-control)

[General parameters](/document/server-docs/getting-started/terminology)

[Server Error Codes](/document/server-docs/getting-started/server-error-codes)

Events and callbacks

Authenticate and Authorize

Contacts

Organization

Messaging

Group Chat

Lark Card

Feed

Docs

Calendar

Video Conferencing

Minutes

Attendance

Approval

Bot

Tasks v2

Email

App Information

Company Information

Personal Settings

AI

Admin

Moments

OKR

Security and Compliance

Workplace

Feishu Master Data Management

Deprecated Version (Not Recommended)

[Server API](/document/server-docs/getting-started/getting-started)[API Call Guide](/document/server-docs/getting-started/getting-started)

Rate limits

# Rate limits

Last updated on 2023-11-10

The contents of this article

Response for limitations

Handling limitation scenarios

Frequency control strategy levels

How to improve API frequency control for apps and organizations

# Rate limits

Lark Open Platform has set different levels of frequency control strategies for different OpenAPIs to ensure system stability and provide developers with optimal performance and a premium development experience. The specific limitations for different frequency control levels are listed in this article, along with instructions on how to handle frequency control limitations when calling OpenAPI.

## Response for limitations

When the limit threshold is exceeded, Lark will respond with an HTTP status code 429, which restricts further operations from the client for a specific duration. The suggested waiting time will be provided in the response header of the failed request.

In case of limitations, the HTTP response will resemble the following examples.
    
    
    HTTP/1.1 429 Too Many Requests
    
    Content-Type: application/json
    
    x-ogw-ratelimit-limit: 100 //Window period limit, unit: second
    
    x-ogw-ratelimit-reset: 52 //Recovery period for limit, unit: second
    
    {
    
        "code": 99991400,
    
        "msg": "request trigger frequency limit"
    
    }

For some older versions of OpenAPIs, you may receive a slightly different HTTP response (HTTP status code 400). An example is shown below:
    
    
    HTTP/1.1 400 Bad Request
    
    Content-Type: application/json
    
    x-ogw-ratelimit-limit: 100 //Window period limit, unit: second
    
    x-ogw-ratelimit-reset: 52 //Recovery period for limit, unit: second
    
    {
    
        "code": 99991400,
    
        "msg": "request trigger frequency limit"
    
    }

## Handling limitation scenarios

When handling errors, you can use the HTTP 429 error code to identify the occurrence of rate limiting. The response header of the failed request includes `x-ogw-ratelimit-reset`, which can be used to delay the subsequent request and effectively lift the rate limit.

Follow these steps to handle rate limiting:

  1. Wait for the specified number of seconds indicated in `x-ogw-ratelimit-reset`.
  2. Retry the request.
  3. If the request fails again with an HTTP 429 error code, the rate limit is still in effect. Continue to delay and retry the request using the recommended x-ogw-ratelimit-reset value until the request succeeds.



## Frequency control strategy levels

In general, frequency control strategy levels are applied on a per-API, per-application, and per-tenant basis. Different operations on the same resource may have varying frequency control levels depending on the scenario. For instance, write interfaces may have a slightly lower frequency control level compared to read interfaces, ensuring the system's overall reliability.

 __

  * Custom apps have different frequency control levels depending on the package provided by the associated organization. Store apps, being independent of the hosting organization, follow their own frequency control policies.
  * Custom bots have different frequency control limits: 100 times per minute and 5 times per second.
  * Most OpenAPIs are categorized under standard frequency control strategy levels. However, certain OpenAPIs are more complex and fall outside the scope of standard frequency control strategies. In such cases, please contact technical support to obtain specific frequency control strategies.
  * Exceeding the maximum request rate (QPS or QPM) of different time periods (e.g., 1000 times/minute & 50 times/second) will trigger rate limiting.
  * The specific limitation values for each frequency control strategy level are subject to change. Any updates will be communicated through the Lark Open Platform changelog.



Level| Description| Custom app limit（Basic Edition）| Custom app limit (Business Edition)| Store app limit  
---|---|---|---|---  
1| The current API has a limit of 10 times per application and tenant per minute| 10 times/min| 10 times/min| 10 times/min  
2| The current API has a limit of 20 times per application and tenant per minute| 20 times/min| 20 times/min| 20 times/min  
3| The current API has a limit of 100 times per application and tenant per minute| 100 times/min| 100 times/min| 100 times/min  
4| The current API has a limit of 1000 times per minute and 50 times per second per application and tenant| 1000 times/min & 50 times/sec| 1000 times/min & 50 times/sec| 1000 times/min & 50 times/sec  
5| The current API has a limit of 1 time per second per application and tenant| 1 time/sec| 1 time/sec| 1 time/sec  
6| The current API has a limit of 5 times per second per application and tenant| 5 times/sec| 5 times/sec| 5 times/sec  
7| The current API has a limit of 10 times per second per application and tenant| 10 times/sec| 10 times/sec| 10 times/sec  
8| The current API has a limit of 20 times per second per application and tenant| 20 times/sec| 20 times/sec| 20 times/sec  
9| The current API has a limit of 50 times per second per application and tenant| 50 times/sec| 50 times/sec| 50 times/sec  
10| The current API has a limit of 50 times per second per application and tenant| 50 times/sec| 100 times/sec| 50 times/sec  
11| The current API has a limit of 100 times per second per application and tenant| 100 times/sec| 100 times/sec| 100 times/sec  
Special Frequency Control| Non-standard frequency control. Please click on "Technical Support" in the bottom right corner to learn about specific configurations.| | |   
  
## How to improve API frequency control for apps and organizations

At present, Lark Open Platform does not provide a self-adjustment feature for API interface frequency control. However, if you require a temporary increase in frequency control for scenarios such as data migration or large-scale activities, you can contact your designated CSM (customer success manager) to submit a request.

 __

The frequency control feature is currently not available for[Message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/introduction), [Group](/document/uAjLw4CM/ukTMukTMukTM/group/overview), [Base](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/bitable-overview) businesses.

[Previous:Server SDK](/document/ukTMukTMukTM/uETO1YjLxkTN24SM5UjN)[Next:General parameters](/document/server-docs/getting-started/terminology)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Response for limitations

Handling limitation scenarios

Frequency control strategy levels

How to improve API frequency control for apps and organizations

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=bae4d6be-4bae-49e5-bb2d-cf34efd71cab&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=0716865a-ee5f-42c0-aec0-fae57160f67b&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgetting-started%2Ffrequency-control&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=bae4d6be-4bae-49e5-bb2d-cf34efd71cab&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=0716865a-ee5f-42c0-aec0-fae57160f67b&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgetting-started%2Ffrequency-control&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
