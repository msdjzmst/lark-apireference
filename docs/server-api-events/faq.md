---
title: FAQ
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/event-subscription-guide/event-subscriptions/faq
section: server-api-events
last_updated: Last updated on 2024-06-19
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

[Server API](/document/server-docs/getting-started/getting-started)[Events and callbacks](/document/server-docs/event-subscription/overview-of-event-subscription)

FAQ

# FAQ

Last updated on 2024-06-19

The contents of this article

Q: What should I do if an error occurs when configuring the event subscription request address and the request cannot be saved?

Q: When configuring the event subscription request address, the prompt "Please enter valid HTTP/HTTPS URL" is displayed. How to deal with it?

# FAQ

This article summarizes the frequently asked questions related to event subscription.

## Q: What should I do if an error occurs when configuring the event subscription request address and the request cannot be saved?

You can follow the steps below to check if there is a problem with the configuration.

  1. The request address must be a request address that is accessible to the public network using the IPv4 protocol (must start with `http://` or `https://`).

For example, if the request address is generated using an intranet penetration tool, the development platform will not be able to connect to the request address you configured because the tool is unstable or the local enterprise has set up a firewall.

  2. The server where the request address is located can successfully receive the HTTP POST request sent by the open platform to verify the legitimacy of the request address, and must return the received challenge value in JSON format to the open platform within 1 second.

If the application is configured with an Encrypt Key, it needs to be decrypted first, and then the challenge value must be extracted from the decrypted content, and the value must be returned as a response within 1 second. You can refer to the steps in the **Send Events to Developer Server** section of this article to check if there is a problem with the configuration.




You can use the following curl command line tool to test whether the configured request address can successfully return the challenge value.
    
    
    # Note that when using the following command to test, please make sure that the application is not configured with an encryption key. If the application is configured with an encryption key, the HTTP request packet will be encrypted.
    
    curl -v --location '{YOUR_CALLBACK_URL}' \
    
    --header 'Content-Type: application/json' \
    
    --data '{
    
    "challenge": "<test code>",
    
    "type": "url_verification",
    
    "token": "<your verification token>"
    
    }'

Where:

  * `{YOUR_CALLBACK_URL}`: Replace with the request address you configured, starting with `http://` or `https://`.

  * `<test code>`: Replace with the challenge code used for testing, such as `ajls384kdj1234`.

  * `<your verification token>`: Replace with the **Verification Token** value in the [Developer Console](https://open.larksuite.com/app) > **Application Details Page** > **Events & Callbacks** > **Encryption Strategy** page.




The successful return result is shown in the figure below.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

## Q: When configuring the event subscription request address, the prompt "Please enter valid HTTP/HTTPS URL" is displayed. How to deal with it?

 **Problem phenomenon**

As shown in the figure below, after configuring the event subscription request address, the prompt "Please enter valid HTTP/HTTPS URL" is displayed when saving.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

 **Troubleshooting suggestions**

 __

When you configure the server for receiving event subscriptions locally, it is recommended to print out the HTTP POST request from the open platform directly to confirm whether the server has received the request and what the specific content of the request contains.

  1. First use the following curl command line tool to test whether the configured request address can successfully return the challenge value.
    
        # Note that when using the following command to test, please confirm that the application is not configured with an Encrypt Key. If the application is configured with an Encrypt Key, the HTTP request packet will be encrypted.
    
    curl -v --location '{YOUR_CALLBACK_URL}' \
    
    --header 'Content-Type: application/json' \
    
    --data '{
    
    "challenge": "<test code>",
    
    "type": "url_verification",
    
    "token": "<your verification token>"
    
    }'

Where:

    * `{YOUR_CALLBACK_URL}`: Replace with the request address you configured, starting with `http://` or `https://`.

    * `<test code>`: Replace with the challenge code used for testing, such as `ajls384kdj1234`.

    * `<your verification token>`: Replace with the **Verification Token** value in the [Developer Console](https://open.larksuite.com/app) > **Application Details Page** > **Events & Callbacks** > **Encryption Strategy** page.

The successful return result is shown in the figure below.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  2. If the test command can return the same challenge code as in the request body, then:

    * Check whether the request from the open platform has accessed the callback server corresponding to the request address. If there is no record of accessing the callback server, please check whether the callback server is inaccessible due to the configuration of the firewall policy.
    * Check whether the configured request address is accessible from the public network. For example, you can use another external network device to re-execute the curl command in step 1 to test whether the challenge value can be returned normally.
  3. If the test command cannot return the same challenge code as in the request body, please refer to the [Configure Subscription Method](/document/ukTMukTMukTM/uYDNxYjL2QTM24iN0EjN/event-subscription-configure-/request-url-configuration-case) document first, write the correct code, and then try again.

  4. If the application is configured with Encrypt Key, the open platform will push the encrypted POST request. In the callback server corresponding to the request address, you need to follow the [Event Decryption](/document/ukTMukTMukTM/uYDNxYjL2QTM24iN0EjN/event-subscription-configure-/encrypt-key-encryption-configuration-case#679e4309) document to decrypt and then return the challenge code in the message body.
    
        # When the application is configured with Encrypt Key, the challenge code initiated by the open platform is encrypted.
    
    # Developers need to decrypt according to the event decryption document.
    
    {
    
        "encrypt": "ds3da3sj32421lkkld4xxxx" // Encrypted string
    
    }




[Previous:Step 3: Receive callbacks](/document/uAjLw4CM/ukTMukTMukTM/event-subscription-guide/callback-subscription/receive-and-handle-callbacks)[Next:Resource introduction](/document/uAjLw4CM/ukTMukTMukTM/passport-v1/session/usum)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Q: What should I do if an error occurs when configuring the event subscription request address and the request cannot be saved?

Q: When configuring the event subscription request address, the prompt "Please enter valid HTTP/HTTPS URL" is displayed. How to deal with it?

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=8c9d3c99-d4b7-445e-b571-e9d0edbef062&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=45a32399-8653-4aaf-a1b0-1718b1b04d0e&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Fevent-subscription-guide%2Fevent-subscriptions%2Ffaq&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=8c9d3c99-d4b7-445e-b571-e9d0edbef062&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=45a32399-8653-4aaf-a1b0-1718b1b04d0e&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Fevent-subscription-guide%2Fevent-subscriptions%2Ffaq&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
