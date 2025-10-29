---
title: openSchema
url: https://open.larksuite.com/document/uYjL24iN/ukzN4IjL5cDOy4SO3gjM
section: client-api
last_updated: Last updated on 2023-06-30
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

[navigateTo](/document/client-docs/gadget/-web-app-api/navigation/navigateto)

[navigateBack](/document/client-docs/gadget/-web-app-api/navigation/navigateback)

[redirectTo](/document/client-docs/gadget/-web-app-api/navigation/redirectto)

[switchTab](/document/client-docs/gadget/-web-app-api/navigation/switchtab)

[reLaunch](/document/client-docs/gadget/-web-app-api/navigation/relaunch)

[exitMiniProgram](/document/client-docs/gadget/-web-app-api/navigation/exitminiprogram)

[openSchema](/document/client-docs/gadget/-web-app-api/navigation/openschema)

[closeWindow (Web app)](/document/uYjL24iN/uYTOuYTOuYTO/closewindow)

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

[Client API](/document/client-docs/h5/)[Web app/Gadget API](/document/client-docs/h5/)[Navigation](/document/client-docs/gadget/-web-app-api/navigation/navigateto)

openSchema

# openSchema

Last updated on 2023-06-30

The contents of this article

Support

Input

Output

Sample code

# openSchema(Object object)

Redirects to an app other than the gadget.

Notes:

  * If the redirection fails, check whether the schema is in the [allowlist](/document/uYjL24iN/uEjMxYjLxITM24SMyEjN).The allowlist can be configured in "Security Settings" of the corresponding App in "Developer Console" (Web app do not need to configure the allowlist).
  * For version 3.41.0 and later of Lark on the PC, it is required to configure an allowlist for the web pages that can be opened in the built-in separate window. You can configure `*:*` to allow any link to be opened.



## Support

App capability| Android| iOS| PC| Preview  
---|---|---|---|---  
  
Gadget

| 

V3.1.0+

| 

V3.1.0+

| 

V3.1.0+

| 

Preview  
  
Web app

| 

V3.44+

| 

V3.44+

| 

V3.47+

| 

Preview  
  
## Input

Inherits [standard object input](/document/uYjL24iN/ukzNy4SO3IjL5cjM), and has the following extension properties:

Name| Data type| Required| Default value| Description  
---|---|---|---|---  
  
schema

| 

string

| 

Yes

| | 

Specifies the schema of the app, which needs to meet the URI protocol.

 **Example value** : https://open.larksuite.com  
  
external

| 

boolean

| 

No

| 

false

| 

Whether to redirect to an app other than Lark(browser or other application). Internal apps (such as Doc/Gadget) are not restricted by this parameter.

 **Example value** : false

  * PC: Lark [V3.38.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later. Use the built-in separate window to open the web page by specifying external as false. You can also use the options parameter to specify the window size.
  * Android/iOS: Lark [V3.1.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later

  
  
options

| 

object

| 

No

| | 

Specifies the objects of additional parameters

 **Example value** : {"width":1200,"height":700}

  * PC: Lark [V3.38.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later
  * Android/iOS: Not supported

  
  
∟ width

| 

number

| 

No

| 

640

| 

Specifies the width of the open container, which takes effect only when external is false.

 **Minimum value** ：640  
 **Maximum value** ：screen width  
 **Default** ：width of current Lark window

Lark [V5.12.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later, the minimum width is adjusted from 1200 to 640  
  
∟ height

| 

number

| 

No

| 

480

| 

Specifies the height of the open container, which takes effect only when external is false.

 **Minimum value** ：480  
 **Maximum value** ：screen height  
 **Default** ：height of current Lark window

Lark [V5.12.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later, the minimum height is adjusted from 700 to 480  
  
target

| 

string

| 

No

| 

inline

| 

Specify the mode of [sidebar mode](/document/uYjL24iN/uIjNzUjLyYzM14iM2MTN) gadget (A) calling the openSchema interface to open another gadget (B) of [sidebar mode](/document/uYjL24iN/uIjNzUjLyYzM14iM2MTN)

 **Optional values** :

  * `inline`: When opening a new gadget (B), the current gadget (A) will remain. When the current gadget (A) is closed, the new gadget (B) will be closed together
  * `replace`: When opening a new gadget (B), the current gadget (A) will be closed



  * PC: Supported By Lark[V5.13.0](/document/uYjL24iN/uAjMuAjMuAjM/version-compatibility) and later
  * iOS/Android: Not supported

  
  
## Output

Inherits [standard object output](/document/uYjL24iN/ukzNy4SO3IjL5cjM#8c92acb8), without extension property

## Sample code

[Download sample code](/document/uYjL24iN/uYDM04iNwQjL2ADN)

Preview gadget

Preview web app
    
    
    tt.openSchema({
    
        schema: "https://larksuite.com/",
    
        external: true,
    
        success(res) {
    
          console.log(JSON.stringify(res));
    
        },
    
        fail(res) {
    
          console.log(`openSchema fail: ${JSON.stringify(res)}`);
    
        }
    
    });

Sample return object for `success`:
    
    
    {
    
        "errMsg": "openSchema:ok"
    
    }

[Previous:exitMiniProgram](/document/client-docs/gadget/-web-app-api/navigation/exitminiprogram)[Next:closeWindow (Web app)](/document/uYjL24iN/uYTOuYTOuYTO/closewindow)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Support

Input

Output

Sample code

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=46443d94-f509-4c0c-8c51-3bd1fc224a45&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=379456b7-44b9-4c97-a708-98e0bf335b5d&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FukzN4IjL5cDOy4SO3gjM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=46443d94-f509-4c0c-8c51-3bd1fc224a45&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=379456b7-44b9-4c97-a708-98e0bf335b5d&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FukzN4IjL5cDOy4SO3gjM&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
