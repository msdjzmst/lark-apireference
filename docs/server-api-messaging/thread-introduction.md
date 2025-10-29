---
title: Thread Introduction
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/thread-introduction
section: server-api-messaging
last_updated: Last updated on 2024-06-05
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

Authenticate and Authorize

Contacts

Organization

Messaging

[Overview](/document/server-docs/im-v1/introduction)

[FAQs](/document/server-docs/im-v1/faq)

Message management

[Resource introduction](/document/server-docs/im-v1/message/intro)

[Thread Introduction](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/thread-introduction)

[Send message](/document/server-docs/im-v1/message/create)

[Reply message](/document/server-docs/im-v1/message/reply)

[Edit message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/update)

[Recall message](/document/server-docs/im-v1/message/delete)

[Forward a message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/forward)

[Merge forward messages](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/merge_forward)

[Forward a thread](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/thread/forward)

[Query the read status of message](/document/server-docs/im-v1/message/read_users)

[Get chat history](/document/server-docs/im-v1/message/list)

[Obtain resource files in messages](/document/server-docs/im-v1/message/get)

[Obtain the content of the specified message](/document/server-docs/im-v1/message/get-2)

Message content introduction

Events

Batch message

Images message

File message

Buzz message

Message reaction

Pin

Message card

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

[Server API](/document/server-docs/getting-started/getting-started)[Messaging](/document/server-docs/im-v1/introduction)[Message management](/document/server-docs/im-v1/message/intro)

Thread Introduction

# Thread Introduction

Last updated on 2024-06-05

The contents of this article

What is "thread"?

What is a "topic mode" group and what are its application scenarios?

Thread ID description

What are the APIs capabilities related to "thread"?

FAQ

# Thread Introduction

## What is "thread"?

 __

Learn more:[Reply to messages in a thread](https://www.larksuite.com/hc/en-US/articles/622032823229-reply-to-messages-in-a-thread).

You can create a thread for a message in a group and then reply. All discussions under that thread will stay within the thread so other group members aren't disturbed by notifications that are not relevant to them.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  *  **Focused conversations** : Your discussions will become more focused. You'll also be able to find all information related to a single discussion within the thread without having to search through group messages.
  *  **Fewer disturbances** : Members who aren't interested in the topic won't receive any notifications, cutting down on irrelevant notifications.



Message Form| Example| Features  
---|---|---  
Thread| ![img_v3_026u_1548640f-4459-4ef0-81ae-d13edff5fe5g.jpg](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/6d51657d39dd98e1ffe7843308d48a9a_243RGtQV8x.jpg?height=946&lazyload=true&width=1032)| All message discussions are aggregated in the replies of the thread.  
Messages| ![img_v3_026u_0be8678f-87e4-43ee-a531-68dab033962g.jpg](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/60f48f2c0de16a50505f863a56ba2179_DXrg5Tx4ga.jpg?height=706&lazyload=true&width=1344)| Tile display of each message.  
  
## What is a "topic mode" group and what are its application scenarios?

 **"Topic Mode"** **Group** : If you want to create a "product feedback collection group", "sales experience sharing group", or "work order information synchronization group" to keep relevant personnel information synchronized, you can upgrade the ordinary group to a "thread mode group". All messages in the group will be sent in the form of threads, and all replies can only be replied in the form of threads.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

 **Application Scenarios** :

  * In the work order management scenario, the information discussion of each work order can be precipitated through topic mode groups. Each topic corresponds to a work order information, and the work order information can be sent to the topic mode group through the interface. The contextual discussion of the work order revolves around the topic.
  * Similarly, in scenarios such as project management, content management, and user feedback collection and discussion, managing each project, content, and feedback information through topics can make the discussion more focused.



## Thread ID description

Each thread has a unique `thread_id`. The format of `thread_id` is a string starting with `omt_`, for example: omt_d4be107c616a. Through `thread_id`, you can operate on the thread, such as getting all the messages in a thread, forwarding a thread, etc.

  
 **How to get thread_id?**

`thread_id` can be obtained through the message resource. If the `thread_id` field exists in the message resource, it means that it is a message in a thread;

  *  **Method 1** : In the thread mode group, call [Send message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/create), [Reply message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/reply), [Forward a message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/forward) and other APIs to obtain `thread_id` from the response body;

  *  **Method 2** : In the chat mode group, call the [Reply Message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/reply) API and fill in the parameter `"reply_in_thread": "true"` to obtain `thread_id` from the response body;

  *  **Method 3** : Listen to the [Receive message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/events/receive) event. If the message is a thread message, the `thread_id` field of the message entity can be obtained from the event body;

  *  **Method 4** : Call [Obtain the content of the specified message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/get) or [Get chat history](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/list) API, if the message is a thread message, the `thread_id` field can be obtained from the response body;




  


## What are the APIs capabilities related to "thread"?

  1.  **Set the group as a thread mode group**

    * Synchronously set the group to topic mode when creating a group: When calling the [Create a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/create) API, fill in the parameter `"group_message_type": "thread"`;
    * Set the existing group to thread mode: when calling the [Update group information](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/update) API, fill in the parameter `"group_message_type": "thread "`;
  2.  **Query group message type**

    * Call the [Obtain group information](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/get) API. If the `group_message_type` in the response body is `thread`, it is the thread mode group. If this field is not returned, , indicating that the group chat does not currently support the setting of group message type;
  3.  **Reply in thread (create a topic)**

    * When calling the [Reply message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/reply) API, fill in the parameter `"reply_in_thread": "true"`;
  4.  **Forwarding or merged forwarding**

    * Forward a thread to other group: call the [Forward a thread](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/thread/forward) API;
    * Forward a message to a thread: When calling the [Forward a message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/forward) API, fill in the parameters `"receive_id_type": "thread_id"`;
    * Merge and forward multiple messages into a thread: When calling [Merge forward a message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/merge_forward), fill in the parameters `"receive_id_type": "thread_id"`;
  5.  **Query topic information:**

    * Get all messages in the thread: Call the [Get chat history](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/list) API, fill in the parameter `"container_id_type": "thread"` and fill in the thread_id in `container_id` to get all the messages in the thread in pages;
    * Get all messages in the thread mode group:
      1. Call the [Get chat history](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/list) API, fill in the parameter `"container_id_type": "chat"` and fill in the chat_id in `container_id`, you can get all the root messages in the group in pages;
      2. According to each thread root message (the `thread_id` field exists in the message resource) obtained in a , call [Get chat history](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/list) API, fill in the parameter `"container_id_type": "thread"` and fill in the thread_id in `container_id`, you can get all the messages in the thread in pages;
  6.  **Event notification:**

    * Notify me when the group mode changes: Subscribe to the [Group configuration changed](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/events/updated) event and you can monitor whether the group message type has changed.



## FAQ

  1.  **Topic Visibility**

If the group has "New members can see chat history" turned off and the thread was created before the operator entered the group, the topic requires passive subscription by the operator to be visible, for example, other users in the group @ the operator in the thread.

  2.  **The difference between topic groups and thread mode groups**

 __

It is recommended to use thread mode groups.

A topic group is a group whose `chat_mode` is `topic`, while a thread mode group refers to an ordinary conversation group whose group message format `group_message_type` is `thread` and `chat_mode` is `group`. The former only supports sending topics after creation, while the latter supports switching between "chat" and "thread". The [Create a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/create) API only supports the creation of ordinary conversation groups, and the group message mode can be specified during setting.




[Previous:Resource introduction](/document/server-docs/im-v1/message/intro)[Next:Send message](/document/server-docs/im-v1/message/create)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

What is "thread"?

What is a "topic mode" group and what are its application scenarios?

Thread ID description

What are the APIs capabilities related to "thread"?

FAQ

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=4d2451fa-3434-47f4-be5f-c6ac89a1a95f&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=99cad90e-8a8a-4727-986d-fe00e658bfcc&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fim-v1%2Fmessage%2Fthread-introduction&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=4d2451fa-3434-47f4-be5f-c6ac89a1a95f&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=99cad90e-8a8a-4727-986d-fe00e658bfcc&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fim-v1%2Fmessage%2Fthread-introduction&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
