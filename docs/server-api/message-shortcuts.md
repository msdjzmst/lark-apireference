---
title: Message Shortcuts
url: https://open.larksuite.com/document/client-docs/extensions/message-shortcuts
section: server-api
last_updated: Last updated on 2023-07-27
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

Search content

Platform Introduction

Develop Process

Quick Starts

Develop Bots

Develop Web Apps

Develop Gadgets (Not Recommended)

Develop Docs Add-ons

Develop Base Extensions

Develop Workplace Blocks

Development link preview

Message cards

SSO&End User Consent

AppLink Protocol

Tools and SDKs

FAQ

Management Practice

Platform Notices

Deprecated Guides

Configure App Entry

[APP shortcut](/document/client-docs/extensions/app-shortcut)

[Message Field Shortcuts (“+”)](/document/client-docs/extensions/message-field-shortcuts-\(“+”\))

[Message Shortcuts](/document/client-docs/extensions/message-shortcuts)

[Developer Guides](/document/client-docs/intro)[Configure App Entry](/document/client-docs/extensions/app-shortcut)

Message Shortcuts

# Message Shortcuts

Last updated on 2023-07-27

The contents of this article

What are message shortcuts?

How to configure message shortcuts?

Create an app and design a landing page

Enable ability

Scene Identify

Gadgets Scene Identify

WebApps Scene Identity

Obtain messages

Gadgets

Web App

# How to configure Message shortcuts

# What are message shortcuts?

"Message shortcuts" is an open capability of Lark to connect messages with apps. Through this capability, developers can make their apps appear in the message menu, and users can quickly open the app and pass the message content to the app.

Through "message shortcuts," the function of message can be greatly enriched and the efficiency can be improved. For example, you can:

  * Create a to-do list based on conversation content.
  * Collect data in a tool based on issues reported in conversations.
  * Synchronize images posted to groups to a corporate culture album.
  * Select multiple conversation messages at a time and synchronize them as context to task comments so that all the relevant parties can understand the context.



![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

 __

  * "Message Shortcut" has currently supported **text, rich text, images, files, videos, and card messages** :
    * When a user triggers the above message types, you can access the complete message content;
    * When a user triggers any other message types, you can be aware that it is an unsupported message and clearly distinguish it.
  * When selecting multiple messages for Message Shortcut, the number of messages cannot exceed 20



# How to configure message shortcuts?

## Create an app and design a landing page

As mentioned above, users can quickly open an app and pass the message through the message shortcuts. Therefore, creating an app and designing a landing page is an important step:

  1. First of all, developers need to **enable[Gadget](/document/uQjL04CN/ukjL54SO) or [Web app ]/ssl:ttdoc/uQjL04CN/uAzM3QjLwMzN04CMzcDN)capability.**

  2. Secondly, developers need to **design a landing page**.Different from opening the app from the workplace, opening the app through message shortcuts often has a clear scenario. Therefore, it is necessary to design the landing page to display the content in combination with the user's use scenario, for example:




>   * A ticket tool can use the **ticket creation page** as the continuation page so that user-selected messages are written to ticket content by default.
>   * A reminder tool can use the **reminder task setup page** as the continuation page so that user-selected message text is automatically filled in on the page.
> 


  3. In addition to designing the landing page, developers also need to effectively process the messages delivered by users. For details of how to obtain and process messages, it will be explained in the "Get Message" .



## Enable ability

After completing the design of the landing page, **goto Developer Console > Features > Extensions to enable message shortcuts** and fill in the action name and [applink](/document/uYjL24iN/ucjN1UjL3YTN14yN2UTN) ofthe landing page.

> On PCs, apps must be opened in chats. Therefore, set the accessmode of the applink of a PC-based gadget to sidebar-semi and set the access mode to sidebar for a web app.
> 
>  **Example** : https://applink.larksuite.com/client/mini_program/open?appId=cli_9e2c876453ee900e&mode=sidebar-semi&path=pages/plus/index

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

Once the ability is enabled and a new version is released, users with the app's availability can see the app's actions.

## Scene Identify

Developers need to call the corresponding Api according to different scenarios to complete the function. The following will explain how to determine whether the application is opened through Message shortcut operations

### Gadgets Scene Identify

Use [getLaunchOptionsSync](/document/uYjL24iN/uAzM1YjLwMTN24CMzUjN) Api to get LaunchOptions，Then judge by the [scene](/document/uYjL24iN/uQzMzUjL0MzM14CNzMTN)

Sample code：
    
    
    var options = tt.getLaunchOptionsSync() 
    
    boolean isFromMessageAction = options.scene == 1516

### WebApps Scene Identity

  1. Obtain current page`s Url
  2. Check whether the application is opened through Message shortcut operations


  * Pc: Get the value of the `from` parameter from the url, and determine whether the `from` is a `message_action`
  * Mobile：Obtain `required_launch_ability` from the url, and determine whether `required_launch_ability` is `message_action`



Sample code
    
    
    const searchParams = new URLSearchParams(location.search)
    
    const launchAbility = searchParams.get('required_launch_ability')
    
    const from = searchParams.get('from')
    
    var isFromAction = false
    
    console.log(`launchAbility${launchAbility}`)
    
    console.log(`from${from}`)
    
    boolean fromPc = ...// check ua
    
    boolean fromMobile = ...// check ua
    
    if (fromMobile && launchAbility) {
    
      isFromAction = launchAbility == 'message_action'
    
    }
    
    if (fromPc && from) {
    
      isFromAction = from == 'message_action'
    
    }

## Obtain messages

> When the user selects the message in Lark and triggers the operation of the app, the platform will transmit information to the app through the following interface, please do a good job in advance to facilitate the complete acquisition of the message.

### Gadgets

Gadgets provide message shortcuts and can obtain messages in the following way:

#### Obtain triggerCode

Call [tt.getHostLaunchQuery](/document/uYjL24iN/ugzM4UjL4MDO14COzgTN) to obtain triggerCode.
    
    
    tt.getHostLaunchQuery({ 
    
        success (res) {
    
            let triggerCode = JSON.parse(decodeURIComponent(res.launchQuery)). __trigger_id__
    
            console.log(`triggerCode`); 
    
        }, 
    
        fail (res) { 
    
            console.log(`Failed to obtain parameters`); 
    
        } 
    
    }); 

#### Obtaining message details

Call [tt.getBlockActionSourceDetail](/document/getBlockActionSourceDetail) to obtain message details.

 __

`tt.getTriggerContext` is not supported in Message shortcuts case

#### Suggestions

Currently, you can only obtain details for 6 message types. Therefore, we recommend that you first determine the value of "support" when you process messages.

  * When "support" is "false", a string is returned in content.
  * When "support" is "true", a JSON string is returned in content.



#### Sample code
    
    
    // Sample code
    
    tt.getHostLaunchQuery({
    
        success(res) {
    
            if (res.launchQuery) {
    
                let json = JSON.parse(res.launchQuery)
    
                if (json && json.__trigger_id__) {
    
                    // Call getHostLaunchQuery to obtain triggerCode
    
                    tt.getBlockActionSourceDetail({
    
                        triggerCode: json.__trigger_id__,
    
                        success(res) {
    
                            console.log('success', res)
    
                        },
    
                        fail(res) {
    
                            console.log('fail', res)
    
                        }
    
                    })
    
                } else {
    
                    tt.showToast({title: 'get code fail'})
    
                }
    
            } else {
    
                tt.showToast({title: 'get code fail'})
    
            }
    
        },
    
    }); 

### Web App

> If you have not developed any web apps in Lark, first go to thefollowing link to read the developer documentation:/ssl:ttdoc/uYjL24iN/uITO4IjLykDOy4iM5gjM.

#### Authenticate an API

Complete authentication before you call an HTML5 API. Use a fixedalgorithm to generate a signature string based on the page URL and pass the signature and other parameters to the **h5sdk.config** method for authentication.

> For more information about how to generate a signature and completeauthentication, see [H5JSSDK - Authenticate API](/document/uYjL24iN/uEzM4YjLxMDO24SMzgjN)Based on the instructions in this document, you can implement a backendinterface to obtain a signature from an HTML5 page.Note: The generated signature **must contain the page URL-specific query** , including the ? and all the following content.

#### Obtain triggerCode

Web apps obtain messages in a similar way to gadgets. The difference is that the H5 JS SDK does not provide the tt.getHostLaunchQuery method. Therefore, **you must manually obtain triggerCode from the URL**.
    
    
    let launchQuery = new URLSearchParams(location.search).get("bdp_launch_query");
    
    if (!launchQuery) {
    
        console.log("bdp_launch_query not found in URL");
    
        return;
    
    }
    
    launchQuery = JSON.parse(launchQuery);
    
    const triggerCode = launchQuery.__trigger_id__; 

#### Obtaining message details

Then, Call [tt.getBlockActionSourceDetail](/document/getBlockActionSourceDetail) to obtain message details. The method is similar to that used by gadgets. See the following example.

 __

`tt.getTriggerContext` is not supported in Message shortcuts case

#### Sample code

 **Introduce the H5 JS SDK**

After the H5 JS SDK is introduced to the page, two global objects,window.h5sdk and window.tt exist. **Note: Thepreceding two objects only exist on the built-in web pages of Lark.**
    
    
     <!-- In an HTML document -->
    
    <script type="text/javascript" src="https://s3.bytecdn.cn/ee/lark/js_sdk/h5-js-sdk-1.4.13.js"></script> 

**JS logic**
    
    
     const urlObj = new URL(location.href);
    
    // Note: With the query const
    
    const pageUrl = encodeURIComponent(urlObj.origin + urlObj.pathname + urlObj.search);
    
    // Obtain the signature. Note: Replace the request URL with the URL of your backend interface.
    
    const getSignPromise = window.fetch(`https://xxxx?url=${url}`);
    
    getSignPromise
    
    .then(res => res.json())
    
    .then(res => {
    
      // Fill in your app ID. 
    
      return Object.assign({ appId: 'cli_xxxxx' }, res.data);
    
    })
    
    .then(res => {
    
      if (window.h5sdk) {
    
        // Authenticate the API.
    
        window.h5sdk.config({
    
          // The following four fields are returned by the backend interface that generates the signature. 
    
          appId: res.appId,
    
          timestamp: +res.timestamp,
    
          nonceStr: res.noncestr,
    
          signature: res.signature,
    
          jsApiList: [
    
            // Declare the name of the method used.
    
            'getBlockActionSourceDetail'
    
          ],
    
          onSuccess: (res) => console.log(`config: success ${JSON.stringify(res)}`)
    
        });
    
        window.h5sdk.error(err => {
    
          console.error('config error', JSON.stringify(err));
    
        });
    
        window.h5sdk.ready(() => {
    
          // Obtain triggerCode from the page URL. 
    
          let launchQuery = new URLSearchParams(location.search).get("bdp_launch_query");
    
          if (!launchQuery) {
    
            console.log("bdp_launch_query not found in URL");
    
            return;
    
          }
    
          launchQuery = JSON.parse(launchQuery);
    
          const triggerCode = launchQuery.__trigger_id__;
    
          
    
          // Call the method to pass triggerCode and obtain the message content. 
    
          tt.getBlockActionSourceDetail({
    
             triggerCode: triggerCode,
    
             success(res) {
    
               console.log('success', res)
    
             },
    
             fail(res) {
    
               console.log('fail', res)
    
             }
    
          });
    
        });
    
      }
    
    });
    
     

**Note:The sidebar mode for PC-based web apps is only available in v3.37 and later.**

[ Previous:Message Field Shortcuts (“+”)](/document/client-docs/extensions/message-field-shortcuts-\(“+”\))[Next:Process overview](/document/server-docs/getting-started/getting-started)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

What are message shortcuts?

How to configure message shortcuts?

Create an app and design a landing page

Enable ability

Scene Identify

Gadgets Scene Identify

WebApps Scene Identity

Obtain messages

Gadgets

Web App

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=a72ac873-c68b-487c-963a-6fc06f429c68&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=20ab8da0-154a-4d41-ad3b-d23f18563406&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fclient-docs%2Fextensions%2Fmessage-shortcuts&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=a72ac873-c68b-487c-963a-6fc06f429c68&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=20ab8da0-154a-4d41-ad3b-d23f18563406&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fclient-docs%2Fextensions%2Fmessage-shortcuts&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
