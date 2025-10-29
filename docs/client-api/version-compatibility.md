---
title: Version compatibility
url: https://open.larksuite.com/document/client-docs/gadget/-web-app-api/version-compatibility
section: client-api
last_updated: Last updated on 2022-03-11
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

Version compatibility

# Version compatibility

Last updated on 2022-03-11

The contents of this article

Gadget compatibility

1\. Compare version numbers

2\. Check API existence

Web app compatibility

# Version compatibility

New gadget and the web app features are not supported in old versions of Lark. Therefore, version compatibility needs to be considered when new features are used.

You can make your code backwards compatible in the following ways:

## Gadget compatibility

### 1\. Compare version numbers

You can compare the version numbers of Lark and the base library of the gadget to address compatibility issues.

  *  **Lark version number** : indicates the version of Lark, in the format of Major.Minor.Patch (major version, minor version, patch version), such as `5.0.2`. It is the same as the version number shown in the app store. You can get the version number through the `version` field returned by [tt.getSystemInfo()](/document/uYjL24iN/uQjNx4CN2EjL0YTM).
  *  **Gadget base library version number** : indicates the version of the base library of the gadget, in the format of Major.subMajor.Minor.Patch (major version, sub-major version, client-side version, patch version), such as `1.9.55.2`. It is updated with the Lark version number. You can get the base library version number through the `SDKVersion` field returned by [tt.getSystemInfo()](/document/uYjL24iN/uQjNx4CN2EjL0YTM).



The lowest **Lark version number** required by each feature is in the description page for the component and API.

You can obtain the Lark version number of the current gadget by calling [tt.getSystemInfo()](/document/uYjL24iN/uQjNx4CN2EjL0YTM) or [tt.getSystemInfoSync()](/document/uYjL24iN/uUjNx4SN2EjL1YTM), and run compatible code if the version is too low.

Comparison of version numbers applies to all cases. In some scenarios, the following method also works.

 **Note: Do not compare the version numbers with a simple string comparison.**

Refer to the following code for version number comparison:
    
    
    function compareVersion(v1, v2) {
    
      v1 = v1.split('.')
    
      v2 = v2.split('.')
    
      const len = Math.max(v1.length, v2.length)
    
      while (v1.length < len) {
    
        v1.push('0')
    
      }
    
      while (v2.length < len) {
    
        v2.push('0')
    
      }
    
      for (let i = 0; i < len; i++) {
    
        const num1 = parseInt(v1[i])
    
        const num2 = parseInt(v2[i])
    
        if (num1 > num2) {
    
          return 1
    
        } else if (num1 < num2) {
    
          return -1
    
        }
    
      }
    
      return 0
    
    }
    
    compareVersion('1.11.0', '1.9.9') // 1
    
    
    const version = tt.getSystemInfoSync().version
    
    if (compareVersion(version, '3.38') >= 0) {
    
      let adapter = tt.getNFCAdapter()
    
      // TODO
    
    } else {
    
      // To guide users to use the latest Lark for your gadget, pop up a prompt like this:
    
      tt.showModal({
    
        title: 'prompt',
    
        content: 'Your Lark version is too old to support this feature. Upgrade to the latest version and try again.'
    
      })
    
    }

### 2\. Check API existence

For a new API, you can determine whether the base library version supports it by checking whether the API exists. For example:
    
    
    if (tt.getNFCAdapter) {
    
      let adapter = tt.getNFCAdapter()
    
    } else {
    
      // To guide users to use the latest Lark for your gadget, pop up a prompt like this:
    
      tt.showModal({
    
        title: 'prompt',
    
        content: 'Your Lark version is too old to support this feature. Upgrade to the latest version and try again.'
    
      })
    
    }

## Web app compatibility

The `H5SDK` version and the Lark version need to be compared for web apps.

 **H5SDK version number** : indicates the SDK version of the web app, in the format of Major.Minor.Patch (major version, minor version, patch version), such as `1.5.11`. You can get the version number through the src attribute in the [Web app development guide](/document/uYjL24iN/uITO4IjLykDOy4iM5gjM).

The SDK version number in the link below is `1.5.11`.

`https://lf1-cdn-tos.bytegoofy.com/goofy/ee/lark/h5jssdk/lark/js_sdk/h5-js-sdk-1.5.11.js`

  *  **Lark version** can be obtained by using the UA (navigator.userAgent) in the web app or through the [getSystemInfo](/document/uYjL24iN/uQjNx4CN2EjL0YTM) API in [JS API overview](/document/uYjL24iN/uMTMuMTMuMTM/).
  * The H5SDK version is the version included in the link. We recommend you to always use [the latest H5SDK version](/document/uYjL24iN/uITO4IjLykDOy4iM5gjM) to ensure that the newest features are available.



[Previous:Standard Object Input](/document/client-docs/gadget/-web-app-api/standard-object-input)[Next:Errno](/document/client-docs/gadget/-web-app-api/errno)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Gadget compatibility

1\. Compare version numbers

2\. Check API existence

Web app compatibility

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=907b28c3-ad51-4185-b0ad-252306245498&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=46fb02fa-aba0-46fc-ad97-152637d7335c&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fclient-docs%2Fgadget%2F-web-app-api%2Fversion-compatibility&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=907b28c3-ad51-4185-b0ad-252306245498&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=46fb02fa-aba0-46fc-ad97-152637d7335c&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fclient-docs%2Fgadget%2F-web-app-api%2Fversion-compatibility&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
