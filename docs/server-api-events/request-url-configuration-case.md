---
title: Configure the request address
url: https://open.larksuite.com/document/ukTMukTMukTM/uYDNxYjL2QTM24iN0EjN/event-subscription-configure-/request-url-configuration-case
section: server-api-events
last_updated: Last updated on 2025-06-16
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

# Configure the request address

Last updated on 2025-06-16

The contents of this article

Introduction

Procedure

Response Handling Example

Encrypt Key Not Configured

Encrypt Key Configured

# Configuration Request Address

 __

This article is no longer maintained. For the latest content, please see[Step 1: Configure event subscription request URL](/document/ukTMukTMukTM/uYDNxYjL2QTM24iN0EjN/event-subscription-configure-/choose-a-subscription-mode/send-notifications-to-developers-server).

## Introduction

The request address is used to receive event messages that the open platform pushes to the application. When an event subscribed by the application occurs, the open platform sends a corresponding HTTP POST request to the request address.

 __

In the message card functionality, if interactive features are required, the card request URL also needs to be configured. For details, please refer to[Card Callback Address](/document/ukTMukTMukTM/uYzMxEjL2MTMx4iNzETM).

## Procedure

  1. Log in to the [Developer Console](https://open.larksuite.com/app).
  2. Click on the specific application in the application list to enter the application management details page.
  3. Go to the **Event Subscription** page. Locate the **Request Address Configuration** section and click the **Edit** button.



 __

  * Each application can only configure one request address, and all events subscribed by the application will be sent to this request address.

  * The request address must be a public network address.




![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  4. After entering the request address, click **Save**.

After clicking Save, Lark's server will push an `application/json` format POST request to the request address to verify the legitimacy of the configured request address. This POST request will carry a `challenge` field, and the application needs to return the received `challenge` value as the response to Lark Open Platform within 1 second. Please refer to the following response handling example for details.




## Response Handling Example

The processing method of the application varies depending on the configuration of the Encrypt Key.

### Encrypt Key Not Configured

If the Encrypt Key is not set, Lark Open Platform will push a plain-text POST request.

Request body example:
    
    
    { 
    
        "challenge": "ajls384kdjx98XX", // The value that the application needs to return in the response 
    
        "token": "xxxxxx",              // Verification Token
    
        "type": "url_verification"      // Indicates that this is a verification request 
    
    }

When the request address receives the POST verification request pushed by the open platform, it needs to parse the `challenge` value and return the value as the response within 1 second.
    
    
    { 
    
        "challenge": "ajls384kdjx98XX"
    
    }

### Encrypt Key Configured

If the Encrypt Key is configured, Lark Open Platform will push an encrypted POST request.
    
    
    {
    
        "encrypt": "ds3da3sj32421lkkld4s5ao" // Encrypted string
    
    }

The application needs to decrypt first, then extract the `challenge` value from the decrypted content, and return the value as the response within 1 second. For detailed decryption method, please refer to [Receiving and Handling Events](/document/ukTMukTMukTM/uYDNxYjL2QTM24iN0EjN/event-subscription-configure-/encrypt-key-encryption-configuration-case#679e4309).

Decrypted POST request example:
    
    
    { 
    
        "challenge": "ajls384kdjx98XX", // The value that the application needs to return in the response 
    
        "token": "xxxxxx",              // Verification Token
    
        "type": "url_verification"      // Indicates that this is a verification request 
    
    }

Response example:
    
    
    { 
    
        "challenge": "ajls384kdjx98XX"
    
    }
    
    +

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Introduction

Procedure

Response Handling Example

Encrypt Key Not Configured

Encrypt Key Configured

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=7d21b6d7-04c6-424b-98bc-4c109d558e02&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=b9a7de39-2e4b-4c9f-bb8f-97a7a68085dc&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FukTMukTMukTM%2FuYDNxYjL2QTM24iN0EjN%2Fevent-subscription-configure-%2Frequest-url-configuration-case&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=7d21b6d7-04c6-424b-98bc-4c109d558e02&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=b9a7de39-2e4b-4c9f-bb8f-97a7a68085dc&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FukTMukTMukTM%2FuYDNxYjL2QTM24iN0EjN%2Fevent-subscription-configure-%2Frequest-url-configuration-case&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
