---
title: Event Callback Optimization Guide
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/event-subscription-guide/event-callback-optimization-guide
section: server-api-events
last_updated: Last updated on 2023-11-13
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

Search content

API Call Guide

Events and callbacks

Event subscriptions

[Event Overview](/document/server-docs/event-subscription/overview-of-event-subscription)

[Event List](/document/server-docs/event-subscription/event-list)

Subscription Process

[Get event's outbound IP](/document/server-docs/event-subscription/outbound_ip/list)

[Event Callback Optimization Guide](/document/uAjLw4CM/ukTMukTMukTM/event-subscription-guide/event-callback-optimization-guide)

Callback Subscription

[FAQ](/document/uAjLw4CM/ukTMukTMukTM/event-subscription-guide/event-subscriptions/faq)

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

[Server API](/document/server-docs/getting-started/getting-started)[Events and callbacks](/document/server-docs/event-subscription/overview-of-event-subscription)[Event subscriptions](/document/server-docs/event-subscription/overview-of-event-subscription)

Event Callback Optimization Guide

# Event Callback Optimization Guide

Last updated on 2023-11-13

The contents of this article

Why am I receiving notifications?

Optimization strategies

# Event callback optimization guide

## Why am I receiving notifications?

To help developers better use Lark's open capabilities, the open platform provides developers with the ability to monitor the health of event callbacks. In cases where the success rate of event callbacks is less than 100%, developers will receive card messages through the developer assistant to remind them to optimize their services.

You received a notification because your event callbacks failed to process successfully after four retries in the past week.

## Optimization strategies

You can refer to the following strategies to optimize your event callback service.

  1.  **Use servers located in mainland China**

Lark's event callback service requires you to respond with an HTTP 200 status code within 3 seconds to determine the success of the request. Using servers located in mainland China can effectively reduce the time consumed on the network, provide margin for internal service processing, and thus reduce the possibility of your server timing out in response.

  2.  **Handle time-consuming operations asynchronously**

For certain time-consuming operations, you may not be able to respond to the request within 3 seconds, causing the event callback to consider the request as a failure and make another request. You can convert certain time-consuming operations into asynchronous processing, respond with HTTP 200 first, and handle the request in subsequent asynchronous logic.

  3.  **Unsubscribe from unused event callbacks**

Subscribing to too many events will result in your event callback service processing a larger number of requests. Unsubscribing from events that are no longer needed can help reduce the number of events processed by your service, reduce the service load, and improve the overall performance of the system.




[Previous:Get event's outbound IP](/document/server-docs/event-subscription/outbound_ip/list)[Next:Callback overview](/document/uAjLw4CM/ukTMukTMukTM/event-subscription-guide/callback-subscription/callback-overview)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Why am I receiving notifications?

Optimization strategies

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=37cd901c-56fa-4139-9ab3-f6a4e501af6b&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=95e3d320-538d-4a13-baaa-5dda2ce4f060&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Fevent-subscription-guide%2Fevent-callback-optimization-guide&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=37cd901c-56fa-4139-9ab3-f6a4e501af6b&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=95e3d320-538d-4a13-baaa-5dda2ce4f060&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Fevent-subscription-guide%2Fevent-callback-optimization-guide&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
