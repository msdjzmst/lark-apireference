---
title: Develop a bot
url: https://open.larksuite.com/document/uQjL04CN/uYTMuYTMuYTM
section: developer-guides
last_updated: Last updated on 2021-05-20
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

# Develop a bot

Last updated on 2021-05-20

The contents of this article

Create an app

1\. Log into Lark to create the app

2\. View app details

Writing the code and launching the service

1\. Write the code

2\. Launch the service

Event Subscriptions

1\. Request URL

2\. Subscribe Event

Release the bot

1\. Version details

2\. Edit the availability settings

3\. Submit for release

Chat with a bot in Lark

1\. Find the bot

2\. Say hello to the bot

3\. Use bots to send messages

# Develop a bot

## Create an app

### 1\. Log into Lark to create the app

Go to [Lark Open Platform > Developer Console](https://open.larksuite.com/app/), log in to your Larkaccount and then create an app called Hello. For more detailedinformation, see [Create a custom app](/document/uQjL04CN/ukzM04SOzQjL5MDN).

### 2\. View app details

You can now see the app you have just created in the custom app list.Click the app to go to the app details page.

![图片名称](//sf16-muse-va.ibytedtos.com/obj/website-oversea/d44b2c35bf6d5d3beb9b575728bf1ff2_3zO1nJrH1g.png)

On the details page, go to **Credentials and Basic Info**. Here you canfind the app's credentials, i.e. the `app\_id and app\_secret` (app key).

![图片名称](//sf16-muse-va.ibytedtos.com/obj/website-oversea/cbf3608c5d2d3530c02de88bd39fa504_pPlN96EXAi.png)

Next, select **Bot** under **Feature** in the menu on the left andenable the bot feature.

![图片名称](//sf16-muse-va.ibytedtos.com/obj/website-oversea/287e7e1fbeb26f21d90fce2321b8441c_1hdnim4CeY.png)

Finally, go to **Event Subscriptions** in the menu on the left to findthe app verification token.

![图片名称](//sf16-muse-va.ibytedtos.com/obj/website-oversea/0c115feef1ec30c0e688fad7cd83940b_2BnC3N8dPF.png)

So far, you have already created an app with bot capabilities and notedyour app ID, app key (the `app\_secret`) and verification token. Nowyou're ready to start writing your backend service code.

## Writing the code and launching the service

The example below is written in Python. The local machine must have aPython runtime environment.

### 1\. Write the code

You can write the code yourself or use the example code we've provided:[echo_bot.py](//sf16-muse-va.ibytedtos.com/obj/website-oversea/093b18e5189ad423a378b616b1bf94c3_jOeXeFc9gK.py)  
If you use the example code, please read the following brief codedescription:

  * The values for `app\_id`, `app\_secret` and `app\_verification\_token` arefound under app details.

  * The `do_POST` function is parsed by the http request package pushedby the Open Platform and processed in accordance with the eventtype.

  * The `handle\_request\_url\_verify` function verifies the request URLwhile the URL is being saved.

  * The `handle\_message` function processes the event pushed by the OpenPlatform.

  * The `get\_tenant\_access\_token` function is used to obtain the`tenant\_access\_token` when the bot send a message to a user.

  * The `send\_message` function is the message sent by the bot.




### 2\. Launch the service

Once the code has been written, launch the service.
    
    
    echo_bot.py

## Event Subscriptions

### 1\. Request URL

After you launch the service, you have to configure the event request URL for your bot.

![图片名称](//sf16-muse-va.ibytedtos.com/obj/website-oversea/661a7b8695f972816bdbc4eae172b2e7_SkVY7g8j4S.png)

The URL must be the IP or domain on the public network, and follow the syntax `http://<yourIP>:<yourPort>` or `https://<yourhostname>/`. After you input the URL, click **Save** , then you can see the **Success** prompt indicating that your URL is valid.

![图片名称](//sf16-muse-va.ibytedtos.com/obj/website-oversea/0ce5d6fdd32033bf86c602a7324580c2_AZVLIDJlc2.png)

### 2\. Subscribe Event

There are several events available to subscribes, and we select **Accept messages**.

![图片名称](//sf16-muse-va.ibytedtos.com/obj/website-oversea/95c52e7ee44ea740bed90b8cd7bdf026_2PMIb1BvWF.png)

## Release the bot

### 1\. Version details

When the bot has been developed, you can prepare it for release. In theapp details interface, select **Version Management & Release** in themenu on the left, and then click **Create version**.

![图片名称](//sf16-muse-va.ibytedtos.com/obj/website-oversea/1e7c2d818404df1732f017ab75d7e722_I1hlEoUQx4.png)

Fill out the app version number, select the minimum compatible versionof Lark for mobile and PC, and add update notes. You can decide who candiscover your app by changing the availability status.

![图片名称](//sf16-muse-va.ibytedtos.com/obj/website-oversea/9c2e912bdc482cf7c670985201140161_xvB3tmP5Rr.png)

### 2\. Edit the availability settings

To edit the availability (i.e. visibility) of your app, choose who inyour organization can see your app---that could be certain users,certain departments, or everybody. The app is visible to the creator bydefault.

![图片名称](//sf16-muse-va.ibytedtos.com/obj/website-oversea/3ceb7dcd1564d229ba92bcd5feb3c141_gK52QL72ue.png)

### 3\. Submit for release

Once the version details and availability settings have been configured,click **Save** and then click **Submit for release**.

![图片名称](//sf16-muse-va.ibytedtos.com/obj/website-oversea/3bde38a4b06138782e7263cebea10d0f_8HTV2BCvYd.png)

## Chat with a bot in Lark

### 1\. Find the bot

When you've finished the steps above, you can open Lark and search foryour bot using the bot name to start a private chat with it. (If the bothasn't yet been released, it is only searchable by the creator. Releasethe bot to allow other users to find it.)

![图片名称](//sf16-muse-va.ibytedtos.com/obj/website-oversea/2dbda71bee353c51f9e2fba2f2503482_arFhR6wdoh.png)

### 2\. Say hello to the bot

Since you have subscribed to the [Receive Message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/events/receive) event, you can enter in the single chat with the robot "Hello", the text content you send will be pushed to the "request URL" you configured through event subscription. Examples are as follows:
    
    
     {
    
        "schema": "2.0",
    
        "header": {
    
            "event_id": "5e3702a84e847582be8db7fb73283c02",
    
            "event_type": "im.message.receive_v1",
    
            "create_time": "1608725989000",
    
            "token": "rvaYgkND1GOiu5MM0E1rncYC6PLtF7JV",
    
            "app_id": "cli_9f5343c580712544",
    
            "tenant_key": "2ca1d211f64f6438"
    
        },
    
        "event": {
    
            "sender": {
    
                "sender_id": {
    
                    "union_id": "on_8ed6aa67826108097d9ee143816345",
    
                    "user_id": "e33ggbyz",
    
                    "open_id": "ou_84aad35d084aa403a838cf73ee18467"
    
                },
    
                "sender_type": "user"
    
            },
    
            "message": {
    
                "message_id": "om_5ce6d572455d361153b7cb51da133945",
    
                "root_id": "om_5ce6d572455d361153b7cb5xxfsdfsdfdsf",
    
                "parent_id": "om_5ce6d572455d361153b7cb5xxfsdfsdfdsf",
    
                "create_time": "1609073151345",
    
                "chat_id": "oc_5ce6d572455d361153b7xx51da133945",
    
                "chat_type": "group",
    
                "message_type": "text",
    
                "content": "{"text":"hello"}",
    
            }
    
        }
    
    }

### 3\. Use bots to send messages

After receiving the event, you can immediately call the [Send Message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/create) API to reply to the user.

![图片名称](//sf16-muse-va.ibytedtos.com/obj/website-oversea/9cf372a7f9d9c83b80f75780d5daa994_l5qzNg4vmu.png)

And that's it - we've created a simple bot that can respond to the word"hello" and a good foundation for future capabilities.

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Create an app

1\. Log into Lark to create the app

2\. View app details

Writing the code and launching the service

1\. Write the code

2\. Launch the service

Event Subscriptions

1\. Request URL

2\. Subscribe Event

Release the bot

1\. Version details

2\. Edit the availability settings

3\. Submit for release

Chat with a bot in Lark

1\. Find the bot

2\. Say hello to the bot

3\. Use bots to send messages

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=1243a4a8-725f-402b-bb8d-e5bc34464144&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=6a142ad9-2955-436a-8116-46f2759ab2a9&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuQjL04CN%2FuYTMuYTMuYTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=1243a4a8-725f-402b-bb8d-e5bc34464144&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=6a142ad9-2955-436a-8116-46f2759ab2a9&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuQjL04CN%2FuYTMuYTMuYTM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
