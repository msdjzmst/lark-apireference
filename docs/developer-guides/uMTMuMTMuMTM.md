---
title: JSAPI Overview
url: https://open.larksuite.com/document/uYjL24iN/uMTMuMTMuMTM/
section: developer-guides
last_updated: Last updated on 2021-06-07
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

JSAPI Overview

# JSAPI Overview

Last updated on 2021-06-07

The contents of this article

API List

Device

Media

Open API

UI

Location

bizAPI list (old version)

# JSAPI Overview

## API List

The following interfaces are recommended for H5 application development.

### Device

#### Clipboard

JSAPI| Interface description| Android| Supported version| iOS| Supported version| PC| Supported version  
---|---|---|---|---|---|---|---  
[getClipboardData](/document/uYjL24iN/uczNx4yN3EjL3cTM)| Get system clipboard content| Support| 3.41| Support| 3.41| Support| 3.41  
[setClipboardData](/document/uYjL24iN/ugzNx4CO3EjL4cTM)| Set system clipboard content| Support| 3.41| Support| 3.41| Support| 3.41  
  
#### System Info

JSAPI| Interface description| Android| Supported version| iOS| Supported version| PC| Supported version  
---|---|---|---|---|---|---|---  
[getSystemInfo](/document/uYjL24iN/uQjNx4CN2EjL0YTM)| Get system Info| Support| 3.43| Support| 3.43| Support| 3.47  
[getSystemInfoSync](/document/uYjL24iN/uUjNx4SN2EjL1YTM)| Get system Info(Sync)| Support| 3.43| Support| 3.43| Support| 3.47  
  
#### Network Status

JSAPI| Interface description| Android| Supported version| iOS| Supported version| PC| Supported version  
---|---|---|---|---|---|---|---  
[getNetworkType](/document/uYjL24iN/uYjNx4iN2EjL2YTM)| Get device's network type| Support| 3.44| Support| 3.44| Support| 3.47  
  
#### Wi-Fi

JSAPI| Interface description| Android| Supported version| iOS| Supported version| PC| Supported version  
---|---|---|---|---|---|---|---  
[getConnectedWifi](/document/uYjL24iN/ugjNx4CO2EjL4YTM)| Get current connected wifi| Support| 3.44| Support| 3.44| Support| 3.47  
[getWifiStatus](/document/uYjL24iN/uYTN4QjL2UDO04iN1gDN)| Request to access wifi on/off state| Support| 3.44| Support| 3.44| Not support|   
[onGetWifiList](/document/uYjL24iN/uYDO4UjL2gDO14iN4gTN)| Listening to wifi list| Support| 3.44| Support| 3.44| Not support|   
[offGetWifiList](/document/uYjL24iN/ucDO4UjL3gDO14yN4gTN)| Cancel listen to wifi list| Support| 3.44| Support| 3.44| Not support|   
  
#### Accelerometer

JSAPI| Interface description| Android| Supported version| iOS| Supported version| PC| Supported version  
---|---|---|---|---|---|---|---  
[startAccelerometer](/document/uYjL24iN/ukjNx4SO2EjL5YTM)| Start listening to accelerometer| Support| 3.44| Support| 3.44| Not support|   
[stopAccelerometer](/document/uYjL24iN/uAzNx4CM3EjLwcTM)| Stop listen to accelerometer| Support| 3.44| Support| 3.44| Not support|   
[onAccelerometerChange](/document/uYjL24iN/uEzNx4SM3EjLxcTM)| On accelerometer data change| Support| 3.44| Support| 3.44| Not support|   
  
#### Screen Bright

JSAPI| Interface description| Android| Supported version| iOS| Supported version| PC| Supported version  
---|---|---|---|---|---|---|---  
[getScreenBrightness](/document/uYjL24iN/uIjNx4iM2EjLyYTM/get-screen-brightness)| Get screen brightness| Support| 3.44| Support| 3.44| Not support|   
[setScreenBrightness](/document/uYjL24iN/uIjNx4iM2EjLyYTM/set-screen-brightness)| Set screen brightness| Support| 3.44| Support| 3.44| Not support|   
[setKeepScreenOn](/document/uYjL24iN/ukzNx4SO3EjL5cTM)| Keep screen on| Support| 3.44| Support| 3.44| Not support|   
  
#### Capture Screen

JSAPI| Interface description| Android| Supported version| iOS| Supported version| PC| Supported version  
---|---|---|---|---|---|---|---  
[onUserCaptureScreen](/document/uYjL24iN/uMjNwEjLzYDMx4yM2ATM)| Listen to capture screen event| Support| 3.44| Support| 3.44| Not support|   
[offUserCaptureScreen](/document/uYjL24iN/uQjNwEjL0YDMx4CN2ATM)| Cancel screen capture event listening| Support| 3.44| Support| 3.44| Not support|   
  
#### Compass

JSAPI| Interface description| Android| Supported version| iOS| Supported version| PC| Supported version  
---|---|---|---|---|---|---|---  
[startCompass](/document/uYjL24iN/uIzNx4iM3EjLycTM)| Start listening compass| Support| 3.44| Support| 3.44| Not support|   
[stopCompass](/document/uYjL24iN/uMzNx4yM3EjLzcTM)| Stop listening compass| Support| 3.44| Support| 3.44| Not support|   
  
#### Phone

JSAPI| Interface description| Android| Supported version| iOS| Supported version| PC| Supported version  
---|---|---|---|---|---|---|---  
[makePhoneCall](/document/uYjL24iN/uUzNx4SN3EjL1cTM)| Make phone call| Support| 3.44| Support| 3.44| Not support|   
  
#### Vibrate

JSAPI| Interface description| Android| Supported version| iOS| Supported version| PC| Supported version  
---|---|---|---|---|---|---|---  
[vibrateLong](/document/uYjL24iN/uEDOx4SM4EjLxgTM)| Vibrate long| Support| 3.44| Support| 3.44| Not support|   
[vibrateShort](/document/uYjL24iN/uADOx4CM4EjLwgTM)| Vibrate short| Support| 3.44| Support| 3.44| Not support|   
  
#### Scan Code

JSAPI| Interface description| Android| Supported version| iOS| Supported version| PC| Supported version  
---|---|---|---|---|---|---|---  
[scanCode](/document/uYjL24iN/uYzNx4iN3EjL2cTM)| Scan Code| Support| 3.44| Support| 3.44| Not support|   
  
#### NFC

JSAPI| Interface description| Android| Supported version| iOS| Supported version| PC| Supported version  
---|---|---|---|---|---|---|---  
[nfcConnect](/document/uYjL24iN/ugTN4YjL4UDO24CO1gjN)| Connect NfcA type tags| Support| 3.41| Not support| | Not support|   
[nfcClose](/document/uYjL24iN/ugTN4YjL4UDO24CO1gjN)| Disconnect the connection with the NfcA tag| Support| 3.41| Not support| | Not support|   
[nfcGetSak](/document/uYjL24iN/ugTN4YjL4UDO24CO1gjN)| Get SAK Information| Support| 3.41| Not support| | Not support|   
[nfcGetAtqa](/document/uYjL24iN/ugTN4YjL4UDO24CO1gjN)| Get ATQA Information| Support| 3.41| Not support| | Not support|   
[NFC Development Guide](/document/uYjL24iN/ugTN4YjL4UDO24CO1gjN)| Get the maximum transmission length| Support| 3.41| Not support| | Not support|   
[NFC Development Guide](/document/uYjL24iN/ugTN4YjL4UDO24CO1gjN)| Send data to NFCA type tags| Support| 3.41| Not support| | Not support|   
[NFC Development Guide](/document/uYjL24iN/ugTN4YjL4UDO24CO1gjN)| Set timeout time| Support| 3.41| Not support| | Not support|   
[NFC Development Guide](/document/uYjL24iN/ugTN4YjL4UDO24CO1gjN)| Start scanning for NFC tags| Support| 3.41| Not support| | Not support|   
[NFC Development Guide](/document/uYjL24iN/ugTN4YjL4UDO24CO1gjN)| Turn off NFC tag scanning| Support| 3.41| Not support| | Not support|   
  
### Media

#### Image

JSAPI| Interface description| Android| Supported version| iOS| Supported version| PC| Supported version  
---|---|---|---|---|---|---|---  
[chooseImage](/document/uYjL24iN/uMTMx4yMxEjLzETM)| Choose image from album or take a photo| Support| 3.44| Support| 3.44| Support| 3.47  
[getImageInfo](/document/uYjL24iN/ugjNwEjL4YDMx4CO2ATM)| Get image info| Support| 3.44| Support| 3.44| Support| 3.47  
[compressImage](/document/uYjL24iN/uMjN24yM2YjLzYjN)| Compress image| Support| 3.44| Support| 3.44| Support| 3.47  
[saveImageToPhotosAlbum](/document/uYjL24iN/uUTMx4SNxEjL1ETM)| Save image to photos album| Support| 3.44| Support| 3.44| Support| 3.47  
  
#### Video

JSAPI| Interface description| Android| Supported version| iOS| Supported version| PC| Supported version  
---|---|---|---|---|---|---|---  
[chooseVideo](/document/uYjL24iN/uEjMx4SMyEjLxITM)| Choose video from album or shoot a video| Support| 3.44| Support| 3.44| Support| 3.47  
[saveVideoToPhotosAlbum](/document/uYjL24iN/ucDOx4yN4EjL3gTM)| Save video to photos album| Support| 3.44| Support| 3.44| Support| 3.47  
  
### Open API

#### User Info

JSAPI| Interface description| Android| Supported version| iOS| Supported version| PC| Supported version  
---|---|---|---|---|---|---|---  
[getUserInfo](/document/uYjL24iN/ucjMx4yNyEjL3ITM)| Get current logged in user's info| Support| 3.44| Support| 3.44| Support| 3.44  
  
#### Authorization

JSAPI| Interface description| Android| Supported version| iOS| Supported version| PC| Supported version  
---|---|---|---|---|---|---|---  
[authorize](/document/uYjL24iN/ugzMx4COzEjL4MTM)| Request authorization| Support| 3.44| Support| 3.44| Support| 3.44  
  
#### Email

JSAPI| Interface description| Android| Supported version| iOS| Supported version| PC| Supported version  
---|---|---|---|---|---|---|---  
[mailto](/document/uYjL24iN/uAjNwEjLwYDMx4CM2ATM)| Send email| Support| 3.44| Support| 3.44| Not support|   
  
#### Device Credential

JSAPI| Interface description| Android| Supported version| iOS| Supported version| PC| Supported version  
---|---|---|---|---|---|---|---  
[startDeviceCredential](/document/uYjL24iN/uIDN14iM0UjLyQTN)| Open device credential| Support| 3.44| Support| 3.44| Not support|   
  
#### Watermark

JSAPI| Interface description| Android| Supported version| iOS| Supported version| PC| Supported version  
---|---|---|---|---|---|---|---  
[checkWatermark](/document/uYjL24iN/ukTM1EjL5ETNx4SOxUTM)| Check if showing global watermark| Support| 3.44| Support| 3.44| Support| 3.47  
  
#### Chat

JSAPI| Interface description| Android| Supported version| iOS| Supported version| PC| Supported version  
---|---|---|---|---|---|---|---  
[getChatInfo](/document/uYjL24iN/uEDN2UjLxQjN14SM0YTN)| Get chat info| Support| 3.44| Support| 3.44| Support| 3.44  
[chooseChat](/document/uYjL24iN/uMTN3QjLzUzN04yM1cDN)| Choose chat from chat list| Support| 3.44| Support| 3.44| Support| 3.44  
  
#### Setting

JSAPI| Interface description| Android| Supported version| iOS| Supported version| PC| Supported version  
---|---|---|---|---|---|---|---  
[getSetting](/document/uYjL24iN/uQzMx4CNzEjL0MTM)| Get Setting| Support| 3.44| Support| 3.44| Support| 3.44  
[openSetting](/document/uYjL24iN/uUzMx4SNzEjL1MTM)| Open Setting| Support| 3.44| Support| 3.44| Support| 3.44  
  
#### Navigation

JSAPI| Interface description| Android| Supported version| iOS| Supported version| PC| Supported version  
---|---|---|---|---|---|---|---  
[openSchema](/document/uYjL24iN/ukzN4IjL5cDOy4SO3gjM)| Navigate to certain URL| Support| 3.44| Support| 3.44| Support| 3.47  
  
#### File

JSAPI| Interface description| Android| Supported version| iOS| Supported version| PC| Supported version  
---|---|---|---|---|---|---|---  
[docsPicker](/document/uYjL24iN/ukTN3UjL5UzN14SO1cTN)| Open docs picker| Support| 3.44| Support| 3.44| Support| 3.47  
[filePicker](/document/uYjL24iN/uETM04SMxQjLxEDN)| Open file picker| Support| 3.44| Support| 3.44| Support| 3.47  
[saveFile](/document/uYjL24iN/ugDOz4CO4MjL4gzM)| Save file to local path| Support| 3.44| Support| 3.44| Support| 3.47  
[openDocument](/document/uYjL24iN/ukTN24SO1YjL5UjN)| Open document in new page| Support| 3.44| Support| 3.44| Support| 3.44  
  
### UI

JSAPI| Interface description| Android| Supported version| iOS| Supported version| PC| Supported version  
---|---|---|---|---|---|---|---  
[hideToast](/document/uYjL24iN/ukzMy4SOzIjL5MjM)| hide toast| Support| 3.44| Support| 3.44| Support| 3.47  
[showToast](/document/uYjL24iN/ugzMy4COzIjL4MjM)| Show toast| Support| 3.44| Support| 3.44| Support| 3.47  
[showActionSheet](/document/uYjL24iN/ukDNy4SO0IjL5QjM)| Show actionsheet| Support| 3.44| Support| 3.44| Not support|   
[showModal](/document/uYjL24iN/ugDNy4CO0IjL4QjM)| Show modal| Support| 3.44| Support| 3.44| Support| 3.47  
[showPrompt](/document/uYjL24iN/uYTO4UjL2kDO14iN5gTN)| Show prompt support user input| Support| 3.44| Support| 3.44| Support| 3.47  
  
### Location

JSAPI| Interface description| Android| Supported version| iOS| Supported version| PC| Supported version  
---|---|---|---|---|---|---|---  
[getLocation](/document/uYjL24iN/uUTOz4SN5MjL1kzM)| Get device's current location| Support| 3.44| Support| 3.44| Not support|   
[chooseLocation](/document/uYjL24iN/uUDN1EjL1QTNx4SN0UTM)| Open map to choose location| Support| 3.44| Support| 3.44| Not support|   
[openLocation](/document/uYjL24iN/uQTOz4CN5MjL0kzM)| Use builtin map to open location| Support| 3.44| Support| 3.44| Not support|   
  
## bizAPI list (old version)

Disclaimer: The biz version interface will no longer be maintained in the future.

JSAPI| Description  
---|---  
[biz.navigation.close](/document/uYjL24iN/ugjN1EjL4YTNx4CO2UTM)| Close current window.  
[biz.util.previewImage](/document/uYjL24iN/ukDN4IjL5QDOy4SO0gjM)| Invokes the image preview component.  
[biz.util.openLink](/document/uYjL24iN/uczN1EjL3cTNx4yN3UTM)| Opens a link.  
[biz.util.copyText](/document/uYjL24iN/uMDN4IjLzQDOy4yM0gjM)| Copies text.  
[biz.util.share](/document/uYjL24iN/uUzN1EjL1cTNx4SN3UTM)| Shares.  
[biz.util.scan](/document/uYjL24iN/uYzN1EjL2cTNx4iN3UTM)| Scans.  
[device.geolocation.get](/document/uYjL24iN/ukzM4IjL5MDOy4SOzgjM)| Get location  
[device.geolocation.start](/document/uYjL24iN/uADN4IjLwQDOy4CM0gjM)| Locate continuously.  
[device.geolocation.stop](/document/uYjL24iN/uEDN4IjLxQDOy4SM0gjM)| Stop locating  
[device.notification.showPreloader](/document/uYjL24iN/uQDO1EjL0gTNx4CN4UTM)| Show ProgressHUD  
[device.notification.hidePreloader](/document/uYjL24iN/uUDO1EjL1gTNx4SN4UTM)| Hide ProgressHUD  
[device.notification.confirm](/document/uYjL24iN/uADO1EjLwgTNx4CM4UTM)| confirm popup  
[device.notification.alert](/document/uYjL24iN/ukzN1EjL5cTNx4SO3UTM)| alert popup  
[device.notification.toast](/document/uYjL24iN/uMDO1EjLzgTNx4yM4UTM)| toast popup  
[device.notification.prompt](/document/uYjL24iN/uEDO1EjLxgTNx4SM4UTM)| prompt popup  
[device.notification.vibrate](/document/uYjL24iN/uIDO1EjLygTNx4iM4UTM)| vibrate  
[device.base.onUserCaptureScreen](/document/uYjL24iN/uQDN4IjL0QDOy4CN0gjM)| add listener on screenshots  
[device.base.offUserCaptureScreen](/document/uYjL24iN/uUDN4IjL1QDOy4SN0gjM)| remove listener on screenshots  
[device.screen.lockViewOrientation](/document/uYjL24iN/uYDN4IjL2QDOy4iN0gjM)| Locks the current screen view to a specified orientation  
[device.screen.unlockViewOrientation](/document/uYjL24iN/ucDN4IjL3QDOy4yN0gjM)| Removes the behavior lock generated for the screen view when the device.screen.lockViewOrientation API is invoked  
[device.geolocation.get](/document/uYjL24iN/ukzM4IjL5MDOy4SOzgjM)| Get user location information  
[device.geolocation.start](/document/uYjL24iN/uADN4IjLwQDOy4CM0gjM)| Turn on continuous positioning  
[device.geolocation.stop](/document/uYjL24iN/uEDN4IjLxQDOy4SM0gjM)| Turn off continuous positioning  
  
[Previous:Events](/document/server-docs/historic-version/im-chat/group-chat/events)[Next:Gadget API list (Not Recommended)](/document/uYjL24iN/ucjL34yN/gadget-api-list)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

API List

Device

Media

Open API

UI

Location

bizAPI list (old version)

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=1e260dc0-80e0-4c6e-b2b4-047096b3daa3&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=2a6ffe8b-cb14-4c73-9e43-ac36156ce0c7&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuMTMuMTMuMTM%2F&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=1e260dc0-80e0-4c6e-b2b4-047096b3daa3&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=2a6ffe8b-cb14-4c73-9e43-ac36156ce0c7&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FuMTMuMTMuMTM%2F&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
