---
title: Configure encrypt key
url: https://open.larksuite.com/document/ukTMukTMukTM/uYDNxYjL2QTM24iN0EjN/event-subscription-configure-/configure-encrypt-key
section: server-api-events
last_updated: Last updated on 2025-06-16
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

# Configure encrypt key

Last updated on 2025-06-16

The contents of this article

Introduction

Applicable scenarios

Procedure

# Configure encrypt key

 __

This article is no longer maintained. For the latest content, please see[Step 1: Configure event subscription request URL](/document/ukTMukTMukTM/uYDNxYjL2QTM24iN0EjN/event-subscription-configure-/choose-a-subscription-mode/send-notifications-to-developers-server).

## Introduction

After configuring an encrypt key, Lark Open Platform will push the encrypted event to the specified [request address](/document/ukTMukTMukTM/uYDNxYjL2QTM24iN0EjN/event-subscription-configure-/request-url-configuration-case). Encrypting the event push enhances data security, and it is recommended to configure the encrypt key. The following is an example of an encrypted event push:

The following is an example of an encrypted event push:
    
    
    {
    
        "encrypt": "FIAfJPGRmFZWkaxPQ1XrJZVbv2JwdjfLk4jx0k/U1deAqYK3AXOZ5zcHt/cC4ZNTqYwWUW/EoL+b2hW/C4zoAQQ5CeMtbxX2zHjm+E4nX/Aww+FHUL6iuIMaeL2KLxqdtbHRC50vgC2YI7xohnb3KuCNBMUzLiPeNIpVdnYaeteCmSaESb+AZpJB9PExzTpRDzCRv+T6o5vlzaE8UgIneC1sYu85BnPBEMTSuj1ZZzfdQi7ZW992Z4dmJxn9e8FL2VArNm99f5Io3c2O4AcNsQENNKtfAAxVjCqc3mg5jF0nKabA+u/5vrUD76flX1UOF5fzJ0sApG2OEn9wfyPDRBsApn9o+fceF9hNrYBGsdtZrZYyGG387CGOtKsuj8e2E8SNp+Pn4E9oYejOTR+ZNLNi+twxaXVlJhr6l+RXYwEiMGQE9zGFBD6h2dOhKh3W84p1GEYnSRIz1+9/Hp66arjC7RCrhuW5OjCj4QFEQJiwgL45XryxHtiZ7JdAlPmjVsL03CxxFZarzxzffryrWUG3VkRdHRHbTsC34+ScoL5MTDU1QAWdqUC1T7xT0lCvQELaIhBTXAYrznJl6PlA83oqlMxpHh0gZBB1jFbfoUr7OQbBs1xqzpYK6Yjux6diwpQB1zlZErYJUfCqK7G/zI9yK/60b4HW0k3M+AvzMcw=" 
    
    }

After receiving the encrypted event, the app server needs to perform decryption processing. The decrypted event is shown below as an example. For detailed information on the decryption method, see [Receive and process events](/document/ukTMukTMukTM/uYDNxYjL2QTM24iN0EjN/event-subscription-configure-/encrypt-key-encryption-configuration-case).
    
    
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
    
                "content": "{"text":"@_user_1 hello"}",
    
                "mentions": [
    
                    {
    
                        "key": "@_user_1",
    
                        "id": {
    
                            "union_id": "on_8ed6aa67826108097d9ee143816345",
    
                            "user_id": "e33ggbyz",
    
                            "open_id": "ou_84aad35d084aa403a838cf73ee18467"
    
                        },
    
                        "name": "Tom"
    
                    }
    
                ]
    
            }
    
        }
    
    }

## Applicable scenarios

Encrypted push is suitable for the following application scenarios.

  * The app verifies events received originate from Lark Open Platform, not forged.

  * The app is protected from replay attacks.

Replay attacks occur when a third party intercepts events Lark Open Platform pushes to the app and resends them multiple times unchanged. This may compromise app data security and performance.




Configuring an encrypt key enables the app server to perform signature verification ensuring received events are legitimate pushes from Lark Open Platform. Refer to [signature verification in receiving and handling events](/document/ukTMukTMukTM/uYDNxYjL2QTM24iN0EjN/event-subscription-configure-/encrypt-key-encryption-configuration-case) for details.

## Procedure

  1. Login to the [Developer Console](https://open.larksuite.com/app).
  2. Select the specific app from the app list to access the app management details page.
  3. Go to the **Event Subscriptions** page. Locate the **Event Subscriptions** area.
    * Click the **Edit** button under Encrypt Key to customize the encrypt key.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

    * Click the **Reset** button below the Encrypt Key and the system will automatically reset the key.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)




Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Introduction

Applicable scenarios

Procedure

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=59b1d85b-9337-4bee-a661-cb7218e13758&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=1a23dd40-0a82-4ad3-9f84-068cb417c4fe&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FukTMukTMukTM%2FuYDNxYjL2QTM24iN0EjN%2Fevent-subscription-configure-%2Fconfigure-encrypt-key&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=59b1d85b-9337-4bee-a661-cb7218e13758&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=1a23dd40-0a82-4ad3-9f84-068cb417c4fe&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FukTMukTMukTM%2FuYDNxYjL2QTM24iN0EjN%2Fevent-subscription-configure-%2Fconfigure-encrypt-key&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
