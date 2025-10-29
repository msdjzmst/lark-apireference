---
title: getUserInfo
url: https://open.larksuite.com/document/uYjL24iN/ucjMx4yNyEjL3ITM
section: client-api
last_updated: Last updated on 2024-03-20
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

authentication

Login

UserInfo

[UserInfo](/document/client-docs/gadget/-web-app-api/open-ability/userinfo/userinfo)

[Processing Sensitive Data](/document/client-docs/gadget/-web-app-api/open-ability/userinfo/processing-sensitive-data)

[enterProfile](/document/client-docs/gadget/-web-app-api/open-ability/userinfo/enterprofile)

[getUserInfo](/document/client-docs/gadget/-web-app-api/open-ability/userinfo/getuserinfo)

Chat

Contact

Setting

Share

Authorize

Lark Launch Parameters

Security Code Verify

System Authentication

Watermark

Mail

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

[Client API](/document/client-docs/h5/)[Web app/Gadget API](/document/client-docs/h5/)[Open Ability](/document/uYjL24iN/uQjMuQjMuQjM/authentication/h5sdkconfig)[UserInfo](/document/client-docs/gadget/-web-app-api/open-ability/userinfo/userinfo)

getUserInfo

# getUserInfo

Last updated on 2024-03-20

The contents of this article

Precautions

Support

Input

Output

Sample code

Error code

# getUserInfo(Object object)

getUserInfo(Object object) is used to obtain basic information or special information of logged in users.

## Precautions

  * Before the gadget calls this API, you need to make sure that [requestAccess](/document/uYjL24iN/uUzMuUzMuUzM/requestaccess) has been called ( if you want to be compatible with Lark V6.9.0 and below, you can use [login](/document/uYjL24iN/uYzMuYzMuYzM) ).

  * The web app needs to call this API after [Authentication](/document/uYjL24iN/uEzM4YjLxMDO24SMzgjN).

  * If your Lark version is [V5.2.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) or above, user authorization `scope.userInfo` is required before calling this API.

    * To learn how to authorize, see [API Permissions](/document/uYjL24iN/uITMuITMuITM).
    * As an app developer, you need to be compatible with scenarios where users refuse authorization.



## Support

This API supports calls to gadget and web app, and the corresponding client version support is as follows.

App capability| Android| iOS| PC| Preview  
---|---|---|---|---  
  
Gadget

| 

 **✓**

| 

 **✓**

| 

 **✓**

| 

Preview  
  
Web app

| 

V3.44.0+

| 

V3.44.0+

| 

V3.44.0+

| 

Preview  
  
## Input

This API inherits the [Standard object input](/document/uYjL24iN/ukzNy4SO3IjL5cjM) and has the following extended properties.

Name |  Data type |  Required |  Default value |  Description   
---|---|---|---|---  
  
withCredentials

| 

boolean

| 

No

| 

false

| 

Whether sensitive data needs to be returned. Value:

  * true: required
  * false: not required



This field is not supported in web applications. For how web applications obtain sensitive user information, please refer to [Build login-free system](/document/uYjL24iN/ukTO4UjL5kDO14SO5gTN#6efde855).  
  
## Output

This API inherits [Standard object output](/document/uYjL24iN/ukzNy4SO3IjL5cjM#8c92acb8), the extended properties of the returned `success` object are as follows.

Name |  Data type |  Description   
---|---|---  
  
userInfo

| 

object

| 

User information.  
  
∟ nickName

| 

string

| 

The user’s nickname.  
  
∟ avatarUrl

| 

string

| 

The user’s avatar.  
  
∟ gender

| 

string

| 

The user’s gender. Possible values:

  * `''`: Unknown
  * `male`: Male
  * `female`: Female

  
  
∟ country

| 

string

| 

The user’s country or region.  
  
∟ city

| 

string

| 

The user’s city.  
  
∟ language

| 

string

| 

The language used in the user’s region. Possible values:

  * `en_US`: English
  * `zh_CN`: Chinese

  
  
rawData

| 

string

| 

userInfo in JSON format.  
  
signature

| 

string

| 

Used to verify whether user information has been tampered with.

The value of this field is sensitive data and can be obtained when the input withCredentials is true.  
  
encryptedData

| 

string

| 

Encrypted user data including sensitive information (e.g. openId, unionId, email, employee_id, watermark, etc.).

The value of this field is sensitive data and can be obtained when the input withCredentials is true.  
  
iv

| 

string

| 

Encryption algorithm parameters.

The value of this field is sensitive data and can be obtained when the input withCredentials is true.  
  
## Sample code

Example call:

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget

Preview web app
    
    
    tt.getUserInfo({
    
        withCredentials: true,
    
        success(res) {
    
          console.log(JSON.stringify(res));
    
        },
    
        fail(res) {
    
          console.log(`getUserInfo fail: ${JSON.stringify(res)}`);
    
        }
    
    });

Sample return object for `success`:
    
    
    {
    
        "userInfo": {
    
            "avatarUrl": "https://s1-imfile.feishucdn.com/static-resource/v1/c8a42593-e88f-4fdb-8c70-631xxxxxx~?image_size=72x72&cut_type=&quality=&format=png&sticker_format=.webp",
    
            "city": "Wuhan",
    
            "country": "CN",
    
            "gender": "male",
    
            "language": "",
    
            "nickName": "Zhang San"
    
        },
    
        "signature": "383292bbece2bc4d0b7591xxxxxxxxxx",
    
        "encryptedData": "sJbpFAqEo1xjI+gzhQDLqXxxxxxxxxx",
    
        "rawData": "{\"nickName\":\"Zhang San\",\"avatarUrl\":\"https://s1-imfile.feishucdn.com/static-resource/v1/c8a42593-e88f-4fdb-8c70-631xxxxxx~?image_size=72x72\\u0026cut_type=\\u0026quality=\\u0026format=png\\u0026sticker_format=.webp\",\"gender\":\"male\",\"city\":\"Wuhan\",\"country\":\"CN\",\"language\":\"\",\"i18nName\":{\"en_us\":\"Zhang San\",\"ja_jp\":\"\",\"zh_cn\":\"\"}}",
    
        "iv": "bd49a34ccf1e415da113bxxxxxxx",
    
        "errMsg": "getUserInfo:ok"
    
    }

## Error code

The `fail` return object may contain the errno attribute, indicating the error code. For detailed descriptions of errno error codes and a list of common error codes, see [Errno](/document/uYjL24iN/uAjMuAjMuAjM/errno).

[Previous:enterProfile](/document/client-docs/gadget/-web-app-api/open-ability/userinfo/enterprofile)[Next:enterChat](/document/client-docs/gadget/-web-app-api/open-ability/chat/enterchat)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Precautions

Support

Input

Output

Sample code

Error code

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=2c26bf7c-43c4-4ba7-9413-2ab70f0db455&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=21a3ca6c-45f3-49ee-9a79-08a5f549d276&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FucjMx4yNyEjL3ITM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=2c26bf7c-43c4-4ba7-9413-2ab70f0db455&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=21a3ca6c-45f3-49ee-9a79-08a5f549d276&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FucjMx4yNyEjL3ITM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
