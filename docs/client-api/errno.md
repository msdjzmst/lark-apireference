---
title: Errno
url: https://open.larksuite.com/document/client-docs/gadget/-web-app-api/errno
section: client-api
last_updated: Last updated on 2024-07-04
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

Errno

# Errno

Last updated on 2024-07-04

The contents of this article

What is Errno

Errno Demo

Introduction of Errno

Errno Design Specifications

Errno Dictionary

Errno Best Practices

# Errno

### What is Errno

In the process of using the API/component, when an exception needs to be thrown, we will add errno error code information to the res object returned by the API's fail callback

### Errno Demo
    
    
        tt.API({
    
          success (res) {
    
            console.log('API invoke success');
    
          },
    
          fail (res) {
    
            console.log(res.errno);
    
          }
    
        });

### Introduction of Errno

We hope that the errno error code can not only solve historical problems, but also help developers in the future to better debug and deal with different error scenarios that occur online.。

#### historical issues

  * At present, in our stock API, when returning err information, some APIs only return the errMsg field, and some return the errCode field at the same time, but the format cannot be guaranteed to be uniform.
  * The existing errCode has problems such as insufficient granularity returned, and the information expressed by errMsg is too abstract.
  * At the same time, even for the same API, there are cases where different clients return errCode with different meanings and granularities, such as the same type of error, Android returns a certain errCode, but iOS does not return errCode.



As a result, we have designed a new error code specification: errno to help developers.The errno error code has the following new features:

  * errno has made a unified design specification on the error code format.
  * errno In different client environments, the returned err information is consistent in granularity and meaning.
  * errno uses a consistent error code when expressing common err information in different APIs.
  * The format of errno conforms to certain rules, and skilled developers can quickly locate the API where the problem occurs based on the composition rules of errno.



### Errno Design Specifications

#### Common errno

The Common errno error code is generally three digits, used to identify the "common" err information that may be returned in all APIs, such as

  * 100: Unknown error, Unknown error, generally an unexpected error occurs inside the API, such as the resident environment variable is unavailable, etc.
  * 101: Unknown exception, unknown exception in the API framework, such as an internal variable null pointer exception in the API.



#### Biz errno

Biz errno error code is generally seven digits, of which

  * 1-2 bits are used to identify the first-level category of the API in {Development Documentation - Client Documentation}.
  * 3-4 digits are used to identify the secondary category of the API in {Development Documentation - Client Documentation}.
  * Bits 5-7 are used to identify each specific error type for each API within {Development Documentation - Client Documentation}.



Refer to the existing API directory and take the entire "Development Interface" directory as an example

  * Open interface (first-level category: 10).
  * Login (Secondary Category: 01).
  * login (specific error type 020).
  * User Information (Secondary Category: 02).



Then we can understand that when the API tt.login is called, in an abnormal scenario, the API will return a biz errno like 1001020.

### Errno Dictionary

We provide a dictionary of errno error codes for developers to query. Because of the large number of stock APIs, the dictionary will be updated gradually & continuously

All Errno are planned to be officially supported from Lark V5.15.

 **errno**|  **errString**|  **Belongs**  
---|---|---  
0| ok| Common  
100| unknown error| Common  
101| unknwon exception| Common  
102| internal error| Common  
103| feature not support| Common  
104| invalid parameter| Common  
105| authentication fail| Common  
106| system permission denied| Common  
107| user permission denied| Common  
108| organization permission denied| Common  
301| Network request cancelled| Common  
302| Connection timed out| Common  
303| No network connection| Common  
304| Internal error in network SDK| Common  
305| Network failure| Common  
306| Unable to download file| Common  
307| Network SDK Parameter error| Common  
1000001| server error| login  
1000002| update session failed| login  
1001001| invalid session, please login| getUserInfo  
1001002| get user info failed| getUserInfo  
1100001| invalid title and content| showModal  
1305001| Unable to record. A higher priority media event is being processed(Start)| Media-Recorder  
1305002| Unable to record. A higher priority media event is being processed(Resume)| Media-Recorder  
1305003| OperateRecorder %s failed, reason: %s| Media-Recorder  
1406001| invoke openSchema too fast| openSchema  
1406002| empty schema param| openSchema  
1406003| not in the white list| openSchema  
1406004| schema invalid| openSchema  
1501001| Bluetooth adapter not initialized| Bluetooth  
1501002| Bluetooth adapter not available| Bluetooth  
1501003| Device not found| Bluetooth  
1501004| Connection failed| Bluetooth  
1501005| Service not found| Bluetooth  
1501006| Characteristic not found| Bluetooth  
1501007| Connection lost| Bluetooth  
1501008| Operation not available on this characteristic| Bluetooth  
1501009| System error| Bluetooth  
1501010| BLE not available on this device| Bluetooth  
1501011| Descriptor not found| Bluetooth  
1501012| Invalid data| Bluetooth  
1501013| Operation timed out| Bluetooth  
1503001| Not supported by the device/system| Beacon  
1503002| Search already started| Beacon  
1503003| Search not started yet| Beacon  
1503004| Location service not available| Beacon  
1503005| Bluetooth service not available| Beacon  
1504001| NFC is not avaliable| NFC  
1504003| system NFC switch not opened| NFC  
1504204| Tech already connected| NFC  
1504205| Tech has not connected| NFC  
1504206| NFC tag has not been discoveryed| NFC  
1504208| unavailable tech| NFC  
1504209| function not support| NFC  
1504211| data is null| NFC  
1504212| array buffer is empty| NFC  
1504213| base64 value is empty| NFC  
1504214| base64 decode failed| NFC  
1504215| transceive data failed| NFC  
1504216| nfc type is empty| NFC  
1504217| nfc service dead| NFC  
1801001| exceed storage item max size| setStorage  
1801002| total storage size exceed| setStorage  
1802001| key not found| getStorage  
1804001| clear storage fail| clearStorage  
2400001| not use loading| Block API  
2700001| Unable to get session| [requestAccess](/document/uYjL24iN/uUzMuUzMuUzM/requestaccess)  
2700002| Authorization terminated unexpectedly. Error code: xx; error message: xx ( For meaning, see [Open Platfrom Server Common error codes](/document/ukTMukTMukTM/ugjM14COyUjL4ITN) )| [requestAccess](/document/uYjL24iN/uUzMuUzMuUzM/requestaccess)  
  
### Errno Best Practices

Let's take the tt.login API as an example
    
    
        tt.login({
    
          success (res) {
    
            console.log('API callback success');
    
          },
    
          fail (res) {
    
            if (res.errno == 1001020) {
    
              console.log('errno : ' + res.errno + " des : " + res.errString);
    
            } else if (res.errCode = 20101) {
    
              // process with err code
    
            }
    
          }
    
        });

best practice rules

  * When both errno and errCode exist in the fail callback, we strongly recommend that the errno error code prevail.
  * The errString field is auxiliary information for errno. Generally, it can help developers understand the current error type more directly in the development .environment, but do not use the string information in errString as a dependency for logical judgment.
  * If there are existing errCodes in an API, we will keep the status quo, do not delete or modify them. If the developer's existing codes depend on these errCodes, they can continue to retain these codes as the compatibility logic for the old version of Lark.



[Previous:Version compatibility](/document/client-docs/gadget/-web-app-api/version-compatibility)[Next:h5sdk.config](/document/uYjL24iN/uQjMuQjMuQjM/authentication/h5sdkconfig)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

What is Errno

Errno Demo

Introduction of Errno

Errno Design Specifications

Errno Dictionary

Errno Best Practices

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=b78bac48-7120-49b0-9e32-58764d884b7e&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=e8371686-7a94-4bfe-bbf9-ea38f6e71927&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fclient-docs%2Fgadget%2F-web-app-api%2Ferrno&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=b78bac48-7120-49b0-9e32-58764d884b7e&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=e8371686-7a94-4bfe-bbf9-ea38f6e71927&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fclient-docs%2Fgadget%2F-web-app-api%2Ferrno&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
