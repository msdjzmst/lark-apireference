---
title: Step 2: Add events
url: https://open.larksuite.com/document/ukTMukTMukTM/uYDNxYjL2QTM24iN0EjN/event-subscription-configure-/subscription-event-case
section: server-api-events
last_updated: Last updated on 2025-06-16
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

[Step 1: Configure the event subscription request address](/document/ukTMukTMukTM/uYDNxYjL2QTM24iN0EjN/event-subscription-configure-/choose-a-subscription-mode/send-notifications-to-developers-server)

[Step 2: Add events](/document/server-docs/event-subscription/event-subscription-configure-/subscription-event-case)

[Step 3: Receive events](/document/server-docs/event-subscription/event-subscription-configure-/encrypt-key-encryption-configuration-case)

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

[Server API](/document/server-docs/getting-started/getting-started)[Events and callbacks](/document/server-docs/event-subscription/overview-of-event-subscription)[Event subscriptions](/document/server-docs/event-subscription/overview-of-event-subscription)[Subscription Process](/document/ukTMukTMukTM/uYDNxYjL2QTM24iN0EjN/event-subscription-configure-/choose-a-subscription-mode/send-notifications-to-developers-server)

Step 2: Add events

# Step 2: Add events

Last updated on 2025-06-16

The contents of this article

Event versions

Subscription identity

Procedure

# Step 2: Add events

After adding the events to subscribe to, the open platform will push event information to the application when events occur, enabling the application to respond quickly.

## Event versions

The Lark Open Platform provides two versions of events: v2.0 and v1.0. The v2.0 version of the events is more comprehensive and reasonable. If you subscribe to the same event in different versions simultaneously, the application will receive duplicate events. Therefore, it is recommended to only subscribe to v2.0 events and unsubscribe from v1.0 events. For details on the event structures of different versions, refer to [Event structure](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM#d040d74d).

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

## Subscription identity

To enhance the security of open capabilities, the Lark Open Platform has designed an access token mechanism. When calling APIs to get application resources, the identity of the caller needs to be authenticated using an access token, informing Lark who the current caller is and what tenant data they are accessing. For details on how to choose and obtain different types of access tokens, refer to [Get access token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM). Similarly, when adding events, the access token mechanism is required, using different identities to subscribe to events.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

Introduction to Subscription Identities:

Subscription identity type| Description| Scenario example  
---|---|---  
  
Tenant Token-Based Subscription

| 

Subscribe to events using [tenant_access_token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM#5aa2e490). This does not require user login and directly obtains event data using the application identity. The scope of accessible data is determined by the application's own data permissions.

| 

Suppose there is an application named "My bot." When the application [subscribes to cloud document events](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file/subscribe) with a tenant_access_token subscription, it can only subscribe to document changes where "My bot" is the owner or administrator, and it cannot perceive changes in other documents.  
  
User Token-Based Subscription

| 

Subscribe to events using [user_access_token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM#5aa2e490). This requires user login and application authorization, and the scope of accessible event data is determined by the user’s own data permissions.

| 

Suppose there is an application named "My bot." When the application [subscribes to cloud document events](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file/subscribe) with a user_access_token subscription, and the token represents a user named "Li Jian," it can only subscribe to document changes where "Li Jian" is the owner or administrator, and it cannot perceive changes in other documents.  
  
Most events require subscribing using application identity. The scenarios that require subscribing using user identity are as follows:

  *  **[Docs](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file/subscribe)** : This service’s events support subscription through either application identity or user identity. You need to choose the appropriate identity according to the actual scenario.
  *  **[Calendar](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar/subscription)** : This service’s events only support user identity subscriptions.
  *  **[Email](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-event/subscribe)** : The events for this service only support subscription through user identity (event subscription for email is currently in beta testing; please be patient if you cannot use it).



## Procedure

  1. Go to the [Developer Console](https://open.larksuite.com/app).

  2. In the application list, click on the specified application to go to the application details page.

  3. Go to **Events & Callbacks > Event Configuration** page, in the **Add Events** area, click **Add Event**.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  4. In the **Add Event** dialog box, choose **Tenant Token-Based Subscription** or **User Token-Based Subscription**.

  5. After selecting the events you want to subscribe to, click **Confirm**.

    * Click **Add Scopes** to enable the required permissions for the events with one click.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

    * If you choose **Maybe Later** , you can return to the **Event Configuration** tab later, go to the **Events added** area, click the required permissions for the event, and then click **Add**.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  6. Publish the application.

 __

Even if the relevant permissions have already been enabled (approved or exemption permissions obtained), you still need to publish the application for the configuration to take effect after filling in the event subscription method and adding events.

    1. In the left navigation bar, choose **App Versions > Version Management & Release**, then click **Create a version** at the top right of the page.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

    2. On the **Version Details** page, complete the application version number, default capabilities, update descriptions, and available range configurations as needed.

    3. Click **Save** at the bottom of the page, then click **Submit for release** in the pop-up dialog box.

After successfully initiating the application, you need to wait for the enterprise administrator to complete the application review. Once approved, the application will be automatically released, and the event subscription configurations will take effect.




[Previous:Step 1: Configure the event subscription request address](/document/ukTMukTMukTM/uYDNxYjL2QTM24iN0EjN/event-subscription-configure-/choose-a-subscription-mode/send-notifications-to-developers-server)[Next:Step 3: Receive events](/document/server-docs/event-subscription/event-subscription-configure-/encrypt-key-encryption-configuration-case)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Event versions

Subscription identity

Procedure

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=d2b5a732-e186-4cf1-a5b0-61840449f24e&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=d9a0b139-3588-42f1-bf55-09658fe69f53&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FukTMukTMukTM%2FuYDNxYjL2QTM24iN0EjN%2Fevent-subscription-configure-%2Fsubscription-event-case&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=d2b5a732-e186-4cf1-a5b0-61840449f24e&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=d9a0b139-3588-42f1-bf55-09658fe69f53&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FukTMukTMukTM%2FuYDNxYjL2QTM24iN0EjN%2Fevent-subscription-configure-%2Fsubscription-event-case&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
