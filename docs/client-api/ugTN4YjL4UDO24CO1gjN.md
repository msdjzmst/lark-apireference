---
title: NFC integration
url: https://open.larksuite.com/document/uYjL24iN/ugTN4YjL4UDO24CO1gjN
section: client-api
last_updated: Last updated on 2024-03-07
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

System Information

NFC

[NFC integration](/document/client-docs/gadget/-web-app-api/device/nfc/nfc-development-guide)

[NFC error codes](/document/client-docs/gadget/-web-app-api/device/nfc/nfc-error-codes)

[getNFCAdapter](/document/client-docs/gadget/-web-app-api/device/nfc/getnfcadapter)

NFCAdapter

NfcA

NfcV

MifareClassic

Bluetooth

BLE

Beacon

Scan Code

Wi-Fi

Clipboard

Network Status

Screen Brightness

User Screenshot Event

Accelerometer

Make a Phone Call

Vibrate

Compass

performance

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

[Client API](/document/client-docs/h5/)[Web app/Gadget API](/document/client-docs/h5/)[Device](/document/client-docs/gadget/-web-app-api/device/system-information/getsysteminfo)[NFC](/document/client-docs/gadget/-web-app-api/device/nfc/nfc-development-guide)

NFC integration

# NFC integration

Last updated on 2024-03-07

The contents of this article

Usage restrictions

Basic procedure

# NFC integration

The web app or gadget of the open platform support the integration of Near Field Communication (NFC) technology. In this article, you can learn about the usage restrictions of NFC functionality on the open platform and the basic steps to integrate NFC.

## Usage restrictions

Dimension| Description  
---|---  
  
Client version

| 

The range of Lark versions that support NFC reading and writing (that is, the mobile phone can be used as a card reader) is as follows:

  * Android: Lark client V3.38 and above.
  * iOS: Lark App V5.25.0 and above.

  
  
Read-write mode

| 

Support Reader/Writer mode, which supports NFC devices to read and write passive NFC tags and stickers.  
  
Applicable models

| 

  * iPhone: iPhone 7 and later, phones running iOS 13.0 and above.
  * Android: phones that support NFC and whose system version is Android 5.0 and above.

  
  
Scope of application

| 

-Android:

  * Supports reading and writing of NFC-A (ISO 14443-3A) standard.

  * Support NFC-V (ISO 15693) standard reading and writing (V5.14.0+).

  * (Some Android phones) Support reading and writing of MIFARE Classic/MIFARE Ultralight tags.

  * Supports reading and writing of NDEF data on NFC tags in NDEF format.

  * iOS: Support NFC-A (ISO 14443-3A) standard reading and writing (V5.25.0+).


  
  
## Basic procedure

This section describes the basic steps to integrate NFC using NFC-A card commands as an example.

  1. Call [tt.getNFCAdapter()](/document/uYjL24iN/ukzM4YjL5MDO24SOzgjN) to get an instance of the NFC adapter.

  2. Register the card swiping callback by calling [NFCAdapter.onDiscovered(function callback)](/document/uYjL24iN/uUDN4YjL1QDO24SN0gjN).

  3. Start card swiping by calling [NFCAdapter.startDiscovery(Object object)](/document/uYjL24iN/uIDN4YjLyQDO24iM0gjN).

  4. Swipe the card and trigger the onDiscovered callback.

    1. Match the NFC-A standard on the card based on the `techs` field of the `res` object in the onDiscovered callback.
    2. Get an instance of NfcA by calling [NFCAdapter.getNfcA()](/document/uYjL24iN/ugzM4YjL4MDO24COzgjN).
  5. Perform read/write operations using the NfcA instance.

    1. Establish a connection between the NFC card and the NfcA instance by calling [NfcA.connect()](/document/uYjL24iN/ucDN4YjL3QDO24yN0gjN).
    2. Write commands to the NFC card and receive the card's response data by calling [NfcA.transceive(Object object)](/document/uYjL24iN/uITN4YjLyUDO24iM1gjN).
    3. When the read/write operations are completed, disconnect the connection by calling [NfcA.close()](/document/uYjL24iN/uYDN4YjL2QDO24iN0gjN).
  6. End the card swiping process by calling [NFCAdapter.stopDiscovery(Object object)](/document/uYjL24iN/uMDN4YjLzQDO24yM0gjN).




[Previous:getSystemInfoSync](/document/client-docs/gadget/-web-app-api/device/system-information/getsysteminfosync)[Next:NFC error codes](/document/client-docs/gadget/-web-app-api/device/nfc/nfc-error-codes)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Usage restrictions

Basic procedure

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=73a119d6-4869-49e9-b40f-240eb03417ed&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=248fd340-3501-4430-bcb7-823b455934db&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FugTN4YjL4UDO24CO1gjN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=73a119d6-4869-49e9-b40f-240eb03417ed&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=248fd340-3501-4430-bcb7-823b455934db&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FugTN4YjL4UDO24CO1gjN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
