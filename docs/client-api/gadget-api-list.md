---
title: Gadget API list (Not Recommended)
url: https://open.larksuite.com/document/uYjL24iN/ucjL34yN/gadget-api-list
section: client-api
last_updated: Last updated on 2025-02-20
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

Gadget API list (Not Recommended)

# Gadget API list (Not Recommended)

Last updated on 2025-02-20

The contents of this article

Open API

UI

Device

Files

Media

Navigation

Network

Location

Data Caching

TTML

Update

# Gadget API Overview

 __

[The Gadget](/document/uYjL24iN/uUDNzUjL1QzM14SN0MTN) feature is being deprecated on the Open Platform. We recommend developers transition to [Web Apps](/document/uYjL24iN/uMTMuMTMuMTM/introduction) for new projects.  


From March 3rd to March 6th, 2025, we'll be phasing out the ability to create new Gadgets for organizationsthat have not previously developed them.  


Organizations with existing Gadgets can continue to create and develop them without changes.

Scan the QR code with Lark to preview| Sample code  
---|---  
  
![图片名称](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/ark/acb2395e3e575b81f2352bd209525b10.png?height=155&lazyload=true&width=155)

| 

  * Download sample code: [microapp-demo.zip](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/c73e19d3c910e185c0b76831e8773004_PP9jXkOARb.zip)
  * Import and debug sample code: [Instructions](/document/uYjL24iN/uYDM04iNwQjL2ADN)

  
  
## Open API

#### Login

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[login](/document/uYjL24iN/uYzMuYzMuYzM)

| 

Obtains temporary login credentials.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[checkSession](/document/uYjL24iN/ukTMx4SOxEjL5ETM)

| 

Checks whether the session status of the user is valid.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
#### User information

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[enterProfile](/document/uYjL24iN/ucDM04yNwQjL3ADN)

| 

Opens the profile page.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[getUserInfo](/document/uYjL24iN/ucjMx4yNyEjL3ITM)

| 

Obtains the basic information or special information of logged-in users.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
#### Chat

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[enterChat](/document/uYjL24iN/ukDM04SOwQjL5ADN)

| 

Opens a specific chat.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[toggleChat](/document/uYjL24iN/ugDM04COwQjL4ADN/toggleChat)

| 

Opens or closes a chat in the sidebar.

| 

 **X**

| 

 **X**

| 

 **✓**  
  
[chooseChat](/document/uYjL24iN/uMTN3QjLzUzN04yM1cDN)

| 

Opens the user chat list for chat selection. Before calling this API, make sure that the user is logged in.

| 

3.1.0

| 

3.1.0

| 

3.1.0  
  
[getChatInfo](/document/uYjL24iN/uEDN2UjLxQjN14SM0YTN)

| 

Obtains the information of a chat.

| 

3.10.0

| 

3.10.0

| 

3.10.0  
  
[getBlockActionSourceDetail](/document/getBlockActionSourceDetail)

| 

Obtains block business details by entering an app from a block action.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[enterBot](/document/uYjL24iN/uAjM1EjLwITNx4CMyUTM)

| 

Opens the bot chat page.

| 

2.7.0

| 

2.7.0

| 

2.7.0  
  
[sendMessageCard](/document/uYjL24iN/uUjN5UjL1YTO14SN2kTN)

| 

Sends a message card to the specified chat.

| 

3.19.0

| 

3.19.0

| 

3.19.0  
  
[onChatBadgeChange](/document/uYjL24iN/uQDN2UjL0QjN14CN0YTN)

| 

Listens on changes in the number of unread messages in a group. Before calling this API, make sure that the user is logged in.

| 

3.10.0

| 

3.10.0

| 

3.10.0  
  
[offChatBadgeChange](/document/uYjL24iN/ugDM04COwQjL4ADN/offchatbadgechange)

| 

Cancels listening on changes in the number of unread messages in a group.

| 

3.10.0

| 

3.10.0

| 

3.10.0  
  
#### Contacts

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[chooseContact](/document/uYjL24iN/uMTM04yMxQjLzEDN)

| 

Opens the user contact list for selection.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
#### Settings

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[openSetting](/document/uYjL24iN/uUzMx4SNzEjL1MTM)

| 

Opens the settings page, displays the permission scopes set by the user (both granted and denied permission scopes), and returns the authorization results set by the user.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[getSetting](/document/uYjL24iN/uQzMx4CNzEjL0MTM)

| 

Obtains the permission scopes set by the user (both granted and denied).

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
#### Share

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[share](/document/uYjL24iN/ugDM04COwQjL4ADN/thirdShare)

| 

Shares content to third-party apps.

| 

3.47.0

| 

3.47.0

| 

 **X**  
  
[showShareMenu](/document/uYjL24iN/ugjN24CO2YjL4YjN)

| 

Shows the share button of the current page.

| 

2.2.0

| 

2.2.0

| 

2.2.0  
  
[hideShareMenu](/document/uYjL24iN/ukjN24SO2YjL5YjN)

| 

Hides the share button of the current page.

| 

2.2.0

| 

2.2.0

| 

2.2.0  
  
#### Authorization

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[authorize](/document/uYjL24iN/ugzMx4COzEjL4MTM)

| 

Asks a user for authorization. If a user has not authorized permission scopes, a pop-up window will appear to ask the user whether to authorize the permission scopes; if a user rejects the authorization, the settings page will appear (except for the appBadge permission); if a user allows the authorization, a success result will be returned.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
#### Lark startup parameters

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[getLaunchOptionsSync](/document/uYjL24iN/uAzM1YjLwMTN24CMzUjN)

| 

Obtains gadget startup parameters.

| 

3.22

| 

3.22

| 

3.22  
  
[getHostLaunchQuery](/document/uYjL24iN/ugzM4UjL4MDO14COzgTN)

| 

Obtains the parameters passed in ringdu startup.

| 

3.1

| 

3.1

| 

3.1  
  
#### Security password verification

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[startPasswordVerify](/document/uYjL24iN/ugTO3IjL4kzNy4CO5cjM)

| 

Calls the Lark security password verification page.

| 

3.1.0

| 

3.1.0

| 

3.1.0  
  
#### System authentication

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[startDeviceCredential](/document/uYjL24iN/uIDN14iM0UjLyQTN)

| 

Opens the system unlock screen.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
#### Watermark

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[checkWatermark](/document/uYjL24iN/ukTM1EjL5ETNx4SOxUTM)

| 

Checks whether global watermark is displayed on the host.

| 

2.7.0

| 

2.7.0

| 

2.7.0  
  
#### Email

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[mailto](/document/uYjL24iN/uAjNwEjLwYDMx4CM2ATM)

| 

Sends emails through system calls.

| 

2.2.0

| 

2.2.0

| 

 **X**  
  
## UI

#### Interactive feedback

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[showActionSheet](/document/uYjL24iN/ukDNy4SO0IjL5QjM)

| 

Shows the actions menu.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[showModal](/document/uYjL24iN/ugDNy4CO0IjL4QjM)

| 

Shows the modal pop-up window.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[showPrompt](/document/uYjL24iN/uYTO4UjL2kDO14iN5gTN)

| 

Shows the pop-up window in which input is allowed.

| 

3.17.0

| 

3.17.0

| 

3.17.0  
  
[showLoading](/document/uYjL24iN/uMDNy4yM0IjLzQjM)

| 

Shows the loading prompt box with a gray background.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[hideLoading](/document/uYjL24iN/uYDNy4iN0IjL2QjM)

| 

Shows the loading prompt box with a gray background.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[showToast](/document/uYjL24iN/ugzMy4COzIjL4MjM)

| 

Shows the prompt box with a gray background.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[hideToast](/document/uYjL24iN/ukzMy4SOzIjL5MjM)

| 

Hides the prompt box with a gray background.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
#### Tab Bar

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[showTabBar](/document/uYjL24iN/uATN04CM1QjLwUDN)

| 

Shows tabBar.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[hideTabBar](/document/uYjL24iN/ukDN04SO0QjL5QDN)

| 

Hides tabBar.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[setTabBarItem](/document/uYjL24iN/uETN04SM1QjLxUDN)

| 

Dynamically sets a specific item on the tab bar.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[addTabBarItem](/document/uYjL24iN/uQjM04CNyQjL0IDN/addtabbaritem)

| 

Increases tab bars for the gadget.

| 

5.1.0

| 

5.1.0

| 

5.1.0  
  
[removeTabBarItem](/document/uYjL24iN/uQjM04CNyQjL0IDN/removetabbaritem)

| 

Deletes the target item of the tab bar.

| 

4.2.0

| 

4.2.0

| 

4.2.0  
  
[setTabBarStyle](/document/uYjL24iN/uITN04iM1QjLyUDN)

| 

Dynamically sets the overall style of the tabBar.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[setTabBarBadge](/document/uYjL24iN/uUjM04SNyQjL1IDN)

| 

Adds text to the upper right corner of a specific item on the tab bar.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[removeTabBarBadge](/document/uYjL24iN/ucjM04yNyQjL3IDN)

| 

Removes the text on the upper-right corner of a specific item on the tab bar.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[showTabBarRedDot](/document/uYjL24iN/uYjM04iNyQjL2IDN)

| 

Shows the red dot on the upper-right corner of a specific item on the tab bar at the bottom as a reminder.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[hideTabBarRedDot](/document/uYjL24iN/ugjM04COyQjL4IDN)

| 

Hides the red dot on the upper-right corner of a specific item on the tab bar.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
#### Navigation bar

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[setNavigationBarTitle](/document/uYjL24iN/uATNy4CM1IjLwUjM)

| 

Sets the navigation bar title.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
#### Window

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[setWindowSize](/document/uYjL24iN/uEDO3UjLxgzN14SM4cTN/setwindowsize)

| 

Adjusts the size and position of a separate window in a gadget in window and window-semi modes.

| 

 **X**

| 

 **X**

| 

4.3.0  
  
[onWindowResize](/document/uYjL24iN/uADO3UjLwgzN14CM4cTN)

| 

Listens on window size change events.

| 

 **✓**

| 

 **✓**

| 

3.13.0  
  
[offWindowResize](/document/uYjL24iN/uIDO3UjLygzN14iM4cTN)

| 

Cancels listening on window size change events.

| 

 **✓**

| 

 **✓**

| 

3.13.0  
  
#### Pull-to-refresh

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[Page.onPullDownRefresh](/document/uYjL24iN/uQTNy4CN1IjL0UjM)

| 

Registers the listener for pull-to-refresh in a page, which will be called when a user pulls to refresh.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[startPullDownRefresh](/document/uYjL24iN/uYTNy4iN1IjL2UjM)

| 

Enables pull-to-refresh.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[stopPullDownRefresh](/document/uYjL24iN/ugTNy4CO1IjL4UjM)

| 

Disables pull-to-refresh on current page.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
#### Page location

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[pageScrollTo](/document/uYjL24iN/uITNy4iM1IjLyUjM)

| 

Scrolls the page to a specific position.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
#### Canvas drawing

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[createCanvasContext](/document/uYjL24iN/uMTNy4yM1IjLzUjM)

| 

Creates and returns the drawing context according to canvasId.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[canvasToTempFilePath](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvastotempfilepath)

| 

Exports the specified area of the current canvas, generate an image, and returns the file path.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[canvasPutImageData](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvasputimagedata)

| 

Updates canvas pixel data.

| 

3.45.0

| 

3.45.0

| 

3.45.0  
  
[canvasGetImageData](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvasgetimagedata)

| 

Obtains canvas pixel data.

| 

3.45.0

| 

3.45.0

| 

3.45.0  
  
[CanvasContext.createPattern](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-createPattern)

| 

Creates radial gradient management objects.

| 

3.45.0

| 

3.45.0

| 

3.45.0  
  
[CanvasContext.createCircularGradient](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-createCircularGradient)

| 

Creates circular gradient management objects.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.translate](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-translate)

| 

Translates the coordinate matrix.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.transform](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-transform)

| 

Superimposes coordinate transformation matrices. Each time when this API is called, the previous transformation matrix will be multiplied.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.strokeText](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-strokeText)

| 

Draws the text path.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.strokeRect](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-strokeRect)

| 

Draws the rectangle path, which is not added to the current path.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.stroke](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-stroke)

| 

Draws the current path.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.setTransform](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-setTransform)

| 

Sets the coordinate transformation matrix.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.setTextBaseline](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-setTextBaseline)

| 

Sets the alignment baseline of the font.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.setTextAlign](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-setTextAlign)

| 

Sets text alignment.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.setStrokeStyle](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-setStrokeStyle)

| 

Sets the drawing line style.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.setShadow](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-setShadow)

| 

Sets shadow.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.setMiterLimit](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-setMiterLimit)

| 

Sets the miter limit ratio of the line join rendering.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.setLineWidth](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-setLineWidth)

| 

Sets the width of lines.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.setLineJoin](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-setLineJoin)

| 

Sets the line join style.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.setLineDash](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-setLineDash)

| 

Sets the dashed line.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.setLineCap](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-setLineCap)

| 

Sets the line endpoint style.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.setGlobalAlpha](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-setGlobalAlpha)

| 

Sets the global opacity.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.setFillStyle](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-setFillStyle)

| 

Sets the fill style.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.scale](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-scale)

| 

Scales the coordinate points.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.save](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-save)

| 

Creates a drawing context and saves the previous context in the stack.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.rotate](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-rotate)

| 

Rotates around the coordinate point.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.restore](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-restore)

| 

Restores the context stored in the stack.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.rect](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-rect)

| 

Adds a rectangle to the current path.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.quadraticCurveTo](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-quadraticCurveTo)

| 

Adds a quadratic Bézier curve to the path.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.moveTo](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-moveTo)

| 

Moves the drawing point.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.measureText](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-measureText)

| 

Measures text width.

| 

3.9.0

| 

3.9.0

| 

3.9.0  
  
[CanvasContext.lineTo](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-lineTo)

| 

Moves and adds line segments to the path.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.fillText](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-fillText)

| 

Fills text.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.fillRect](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-fillRect)

| 

Fills the rectangle without adding to the current path.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.fill](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-fill)

| 

Fills the current path.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.drawImage](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-drawImage)

| 

Draws images.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.createLinearGradient](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-createLinearGradient)

| 

Creates a linear gradient object.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.closePath](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-closePath)

| 

Closes the current path.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.clip](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-clip)

| 

Crops the current path to limit subsequent rendering range.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.clearRect](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-clearRect)

| 

Clears the rectangular area on​the canvas.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.bezierCurveTo](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-bezierCurveTo)

| 

Adds a cubic Bézier curve to the path.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.beginPath](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-beginPath)

| 

Creates a subpath.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.arcTo](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-arcTo)

| 

Moves and adds arcs to the current path.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.arc](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-arc)

| 

Adds arcs to the current path.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[CanvasContext.draw](/document/uYjL24iN/ukjMy4SOyIjL5IjM/canvascontext/canvascontext-draw)

| 

Draws all actions to the Canvas.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
#### Animation

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[createAnimation](/document/uYjL24iN/uETNy4SM1IjLxUjM)

| 

Creates an animation instance. You can describe the animation by calling the instance, and export the animation data by using the export method and pass the data to the animation property of the component.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.backgroundColor](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_backgroundcolor)

| 

Sets the background color.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.bottom](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_bottom)

| 

Sets the bottom value.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.export](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_export)

| 

Exports the animation queue. The previous animation operation will be cleared after the export method is called.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.height](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_height)

| 

Sets the height.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.left](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_left)

| 

Sets the left value.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.matrix](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_matrix)

| 

Same as transform-function matrix

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.matrix3d](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_matrix3d)

| 

Same as transform-function matrix3d

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.opacity](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_opacity)

| 

Sets the transparency.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.right](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_right)

| 

Sets the right value.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.rotate](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_rotate)

| 

Rotates an element clockwise by an angle around the origin.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.rotate3d](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_rotate3d)

| 

Rotates an element clockwise by an angle around a fixed axis.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.rotateX](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_rotatex)

| 

Rotates an element clockwise by an angle around the X axis.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.rotateY](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_rotateY)

| 

Rotates an element clockwise by an angle around the Y axis.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.rotateZ](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_rotatez)

| 

Rotates an element clockwise by an angle around the Z axis.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.scale](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_scale)

| 

Scales.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.scale3d](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_scale3d)

| 

Scales.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.scaleX](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_scalex)

| 

Scales an element along the X axis.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.scaleY](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_scaley)

| 

Scales an element along the Y axis.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.scaleZ](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_scalez)

| 

Scales an element along the Z axis.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.skew](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_skew)

| 

Skews an element along the X and Y axes.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.skewX](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_skewx)

| 

Skews an element along the X axis.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.skewY](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_skewy)

| 

Skews an element along the Y axis.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.step](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_step)

| 

Indicates the completion of a group of animations. You can call as many animation methods as needed in a group of animations. All animations in a group start simultaneously, and the next group of animations will not start until the completion of current group.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.top](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_top)

| 

Sets the top value.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.translate](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_translate)

| 

Translates an element.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.translate3d](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_translate3d)

| 

Translates an element along the X, Y, and Z axes.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.translateX](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_translatex)

| 

Translates an element along the X axis.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.translateY](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_translatey)

| 

Translates an element along the Y axis.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.translateZ](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_translatez)

| 

Translates an element along the Z axis.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[Animation.width](/document/uYjL24iN/ucjMy4yNyIjL3IjM/animation/animation_width)

| 

Sets the width.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
#### Customized Input

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[getCustomizedInput](/document/uYjL24iN/uEDN1EjLxQTNx4SM0UTM)

| 

Obtains a globally unique customizedInput instance. By using customizedInput, you can get a customizable rich text input box that supports mentioning your contacts, inserting images or emojis, displaying the user's profile photo, and switching the status displayed.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[CustomizedInput.show](/document/uYjL24iN/uADN1EjLwQTNx4CM0UTM/customizedinput/show)

| 

Shows the input box.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[CustomizedInput.update](/document/uYjL24iN/uADN1EjLwQTNx4CM0UTM/customizedinput/update)

| 

Updates the content displayed in the input box.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[CustomizedInput.hide](/document/uYjL24iN/uADN1EjLwQTNx4CM0UTM/customizedinput/hide)

| 

Hides the input box.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[CustomizedInput.onPicSelect](/document/uYjL24iN/uADN1EjLwQTNx4CM0UTM/customizedinput/onpicselect)

| 

Callback function that listens for messages received from server.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[CustomizedInput.onModelSelect](/document/uYjL24iN/uADN1EjLwQTNx4CM0UTM/customizedinput/onmodelselect)

| 

Indicates the evgent triggered after pickerView is selected.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[CustomizedInput.onPublish](/document/uYjL24iN/uADN1EjLwQTNx4CM0UTM/customizedinput/onpublish)

| 

Indicates the event triggered after the send button is clicked.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[CustomizedInput.onHide](/document/uYjL24iN/uADN1EjLwQTNx4CM0UTM/customizedinput/onhide)

| 

Indicates the event triggered after the input box is hidden.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
#### Pad

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[togglePadFullScreen](/document/uYjL24iN/uUTOuUTOuUTO/pad/togglepadfullscreen)

| 

Toggles between full-screen mode and multi-column mode when these two modes are supported for gadgets on the current tablet.

| 

4.10.0

| 

4.10.0

| 

 **X**  
  
[getPadDisplayScaleMode](/document/uYjL24iN/uUTOuUTOuUTO/pad/getpaddisplayscalemode)

| 

Obtains the gadget screen display mode on the current tablet, and whether it can be switched.

| 

4.10.0

| 

4.10.0

| 

 **X**  
  
## Device

#### System information

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[getSystemInfo](/document/uYjL24iN/uQjNx4CN2EjL0YTM)

| 

Obtains system information

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[getSystemInfoSync](/document/uYjL24iN/uUjNx4SN2EjL1YTM)

| 

Obtains system information

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
#### NFC

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[getNFCAdapter](/document/uYjL24iN/ukzM4YjL5MDO24SOzgjN)

| 

Obtains NFC instances.

| 

3.38.0

| 

 **X**

| 

 **X**  
  
[NFCAdapter.getNfcA](/document/uYjL24iN/ugzM4YjL4MDO24COzgjN)

| 

Obtains an NFC-A instance, which supports read/write of NFC-A (ISO 14443-3A) cards.

| 

3.38.0

| 

 **X**

| 

 **X**  
  
[NFCAdapter.getMifareClassic](/document/uYjL24iN/uEDN4YjLxQDO24SM0gjN)

| 

Obtains a MifareClassic instance, which supports read and write of MIFARE Classic tags.

| 

3.38.0

| 

 **X**

| 

 **X**  
  
[NFCAdapter.startDiscovery](/document/uYjL24iN/uIDN4YjLyQDO24iM0gjN)

| 

Starts scanning NFC tags.

| 

3.38.0

| 

 **X**

| 

 **X**  
  
[NFCAdapter.stopDiscovery](/document/uYjL24iN/uMDN4YjLzQDO24yM0gjN)

| 

Disables NFC tag scanning.

| 

3.38.0

| 

 **X**

| 

 **X**  
  
[NFCAdapter.onDiscovered](/document/uYjL24iN/uUDN4YjL1QDO24SN0gjN)

| 

Listens on NFC tags.

| 

3.38.0

| 

 **X**

| 

 **X**  
  
[NFCAdapter.offDiscovered](/document/uYjL24iN/uQDN4YjL0QDO24CN0gjN)

| 

Cancels listening on NFC tags.

| 

3.38.0

| 

 **X**

| 

 **X**  
  
[NfcA.connect](/document/uYjL24iN/ucDN4YjL3QDO24yN0gjN)

| 

Connects to an NFC-A tag.

| 

3.38.0

| 

 **X**

| 

 **X**  
  
[NfcA.transceive](/document/uYjL24iN/uITN4YjLyUDO24iM1gjN)

| 

Sends data to an NFC-A tag.

| 

3.38.0

| 

 **X**

| 

 **X**  
  
[NfcA.close](/document/uYjL24iN/uYDN4YjL2QDO24iN0gjN)

| 

Disconnects from an NFC-A tag.

| 

3.38.0

| 

 **X**

| 

 **X**  
  
[NfcA.getAtqa](/document/uYjL24iN/ugDN4YjL4QDO24CO0gjN)

| 

Obtains ATQA information.

| 

3.38.0

| 

 **X**

| 

 **X**  
  
[NfcA.getMaxTransceiveLength](/document/uYjL24iN/ukDN4YjL5QDO24SO0gjN)

| 

Obtains the maximum length that can be transmitted.

| 

3.38.0

| 

 **X**

| 

 **X**  
  
[NfcA.getSak](/document/uYjL24iN/uATN4YjLwUDO24CM1gjN)

| 

Obtains SAK information.

| 

3.38.0

| 

 **X**

| 

 **X**  
  
[NfcA.setTimeout](/document/uYjL24iN/uETN4YjLxUDO24SM1gjN)

| 

Sets the timeout interval.

| 

3.38.0

| 

 **X**

| 

 **X**  
  
[MifareClassic.connect](/document/uYjL24iN/uQTN4YjL0UDO24CN1gjN)

| 

Connects to a MifareClassic tag.

| 

3.38.0

| 

 **X**

| 

 **X**  
  
[MifareClassic.transceive](/document/uYjL24iN/ucTN4YjL3UDO24yN1gjN)

| 

Sends data to a MifareClassic tag.

| 

3.38.0

| 

 **X**

| 

 **X**  
  
[MifareClassic.close](/document/uYjL24iN/uMTN4YjLzUDO24yM1gjN)

| 

Disconnects from a MifareClassic tag.

| 

3.38.0

| 

 **X**

| 

 **X**  
  
[MifareClassic.getMaxTransceiveLength](/document/uYjL24iN/uUTN4YjL1UDO24SN1gjN)

| 

Obtains the maximum length that can be transmitted.

| 

3.38.0

| 

 **X**

| 

 **X**  
  
[MifareClassic.setTimeout](/document/uYjL24iN/uYTN4YjL2UDO24iN1gjN)

| 

Sets the timeout interval.

| 

3.38.0

| 

 **X**

| 

 **X**  
  
#### Bluetooth

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[openBluetoothAdapter](/document/uYjL24iN/ugzNxYjL4cTM24CO3EjN)

| 

Initializes the Bluetooth module.

| 

3.25

| 

3.25

| 

 **X**  
  
[closeBluetoothAdapter](/document/uYjL24iN/uYDOxYjL2gTM24iN4EjN)

| 

Disables the Bluetooth module. This API will disable all connections established and release system resources. It's recommended to call this API together with tt.openBluetoothAdapter when using Bluetooth.

| 

3.25.0

| 

3.25.0

| 

 **X**  
  
[getBluetoothAdapterState](/document/uYjL24iN/uUDOxYjL1gTM24SN4EjN)

| 

Obtains the Bluetooth adapter status of the device.

| 

3.25

| 

3.25

| 

 **X**  
  
[startBluetoothDevicesDiscovery](/document/uYjL24iN/uUzNxYjL1cTM24SN3EjN)

| 

Starts searching for Bluetooth peripheral devices nearby.

| 

3.44

| 

3.44

| 

 **X**  
  
[stopBluetoothDevicesDiscovery](/document/uYjL24iN/uczNxYjL3cTM24yN3EjN)

| 

Stops searching for Bluetooth peripheral devices nearby. Please call this API to stop the search if the target device has been discovered.

| 

3.25

| 

3.25

| 

 **X**  
  
[getConnectedBluetoothDevices](/document/uYjL24iN/uMDOxYjLzgTM24yM4EjN)

| 

Obtains connected devices based on the UUID.

| 

3.25

| 

3.25

| 

 **X**  
  
[getBluetoothDevices](/document/uYjL24iN/uQDOxYjL0gTM24CN4EjN)

| 

Obtains all Bluetooth devices discovered when the Bluetooth module takes effect, including the devices connected to the current device.

| 

3.25

| 

3.25

| 

 **X**  
  
[onBluetoothDeviceFound](/document/uYjL24iN/ukzNxYjL5cTM24SO3EjN)

| 

Listens on the new device discovery event.

| 

3.25

| 

3.25

| 

 **X**  
  
[offBluetoothDeviceFound](/document/uYjL24iN/uEDOxYjLxgTM24SM4EjN)

| 

Cancels listening on new device discovery events.

| 

3.25.0

| 

3.25.0

| 

 **X**  
  
[onBluetoothAdapterStateChange](/document/uYjL24iN/uADOxYjLwgTM24CM4EjN)

| 

Listens on Bluetooth adapter status change events.

| 

3.25

| 

3.25

| 

 **X**  
  
[offBluetoothAdapterStateChange](/document/uYjL24iN/uIDOxYjLygTM24iM4EjN)

| 

Cancels listening on Bluetooth adapter status change events.

| 

3.25.0

| 

3.25.0

| 

 **X**  
  
#### Bluetooth low energy

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[setBLEMTU](/document/uYjL24iN/uMTMyYjLzEjM24yMxIjN)

| 

Sets the maximum transmission unit of a Bluetooth device.

| 

3.26

| 

 **X**

| 

 **X**  
  
[readBLECharacteristicValue](/document/uYjL24iN/uYTOxYjL2kTM24iN5EjN)

| 

Reads data.

| 

3.25

| 

3.25

| 

 **X**  
  
[writeBLECharacteristicValue](/document/uYjL24iN/ucTOxYjL3kTM24yN5EjN)

| 

Writes data.

| 

3.25

| 

3.25

| 

 **X**  
  
[getBLEDeviceCharacteristics](/document/uYjL24iN/ukDOxYjL5gTM24SO4EjN)

| 

Obtains read/write characteristics.

| 

3.25

| 

32.5

| 

 **X**  
  
[connectBLEDevice](/document/uYjL24iN/ucDOxYjL3gTM24yN4EjN)

| 

Connects to a peripheral device.

| 

3.25

| 

3.25

| 

 **X**  
  
[disconnectBLEDevice](/document/uYjL24iN/ugDOxYjL4gTM24CO4EjN)

| 

Disconnects a device.

| 

3.25

| 

3.25

| 

 **X**  
  
[getBLEDeviceServices](/document/uYjL24iN/uATOxYjLwkTM24CM5EjN)

| 

Obtains the services of a device.

| 

3.25

| 

3.25

| 

 **X**  
  
[onBLEConnectionStateChange](/document/uYjL24iN/uUTOxYjL1kTM24SN5EjN)

| 

Listens on Bluetooth connection status changes.

| 

3.25

| 

3.25

| 

 **X**  
  
[offBLEConnectionStateChange](/document/uYjL24iN/uMTOxYjLzkTM24yM5EjN)

| 

Cancels listening on the connection status change event of a BLE device.

| 

3.25.0

| 

3.25.0

| 

 **X**  
  
[notifyBLECharacteristicValueChange](/document/uYjL24iN/uETOxYjLxkTM24SM5EjN)

| 

Listens on characteristic value changes.

| 

3.25

| 

3.25

| 

 **X**  
  
[onBLECharacteristicValueChange](/document/uYjL24iN/uQTOxYjL0kTM24CN5EjN)

| 

Listens on characteristic value changes.

| 

3.25

| 

3.25

| 

 **X**  
  
[offBLECharacteristicValueChange](/document/uYjL24iN/uITOxYjLykTM24iM5EjN)

| 

Cancels listening on characteristic value changes of a BLE device.

| 

3.25.0

| 

3.25.0

| 

 **X**  
  
#### Beacon

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[startBeaconDiscovery](/document/uYjL24iN/uQTOuQTOuQTO/ibeacon/startbeacondiscovery)

| 

Starts searching for nearby iBeacon devices.

| 

4.6.0

| 

4.6.0

| 

 **X**  
  
[stopBeaconDiscovery](/document/uYjL24iN/uQTOuQTOuQTO/ibeacon/stopbeacondiscovery)

| 

Stops searching for nearby iBeacon devices.

| 

4.6.0

| 

4.6.0

| 

 **X**  
  
[getBeacons](/document/uYjL24iN/uQTOuQTOuQTO/ibeacon/getbeacons)

| 

Accesses all detected iBeacon devices.

| 

4.6.0

| 

4.6.0

| 

 **X**  
  
[onBeaconUpdate](/document/uYjL24iN/uQTOuQTOuQTO/ibeacon/onbeaconupdate)

| 

Listens on the iBeacon device update event, where only one listener can be registered.

| 

4.6.0

| 

4.6.0

| 

 **X**  
  
[offBeaconUpdate](/document/uYjL24iN/uQTOuQTOuQTO/ibeacon/offbeaconupdate)

| 

Cancels listening on the iBeacon device update event.

| 

4.6.0

| 

4.6.0

| 

 **X**  
  
[onBeaconServiceChange](/document/uYjL24iN/uQTOuQTOuQTO/ibeacon/onbeaconservicechange)

| 

Listens on Bluetooth adapter status change events.

| 

4.6.0

| 

4.6.0

| 

 **X**  
  
[offBeaconServiceChange](/document/uYjL24iN/uQTOuQTOuQTO/ibeacon/offbeaconservicechange)

| 

Cancels listening on the iBeacon service status change event.

| 

4.6.0

| 

4.6.0

| 

 **X**  
  
#### Scan QR Code

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[scanCode](/document/uYjL24iN/uYzNx4iN3EjL2cTM)

| 

Scans a QR code and returns the result.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
#### Wi-Fi

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[getConnectedWifi](/document/uYjL24iN/ugjNx4CO2EjL4YTM)

| 

Obtains the Wi-Fi network connected to a device.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[getWifiStatus](/document/uYjL24iN/uYTN4QjL2UDO04iN1gDN)

| 

Requests to obtain the Wi-Fi status.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[getWifiList](/document/uYjL24iN/uUDO4UjL1gDO14SN4gTN)

| 

Requests to obtain the list of Wi-Fi networks.

| 

 **✓**

| 

 **X**

| 

 **X**  
  
[onGetWifiList](/document/uYjL24iN/uYDO4UjL2gDO14iN4gTN)

| 

Listens on the event of obtaining the list of Wi-Fi networks.

| 

 **✓**

| 

 **X**

| 

 **X**  
  
[offGetWifiList](/document/uYjL24iN/ucDO4UjL3gDO14yN4gTN)

| 

Cancels listening on the event of obtaining the list of Wi-Fi networks.

| 

 **✓**

| 

 **X**

| 

 **X**  
  
#### Clipboard

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[setClipboardData](/document/uYjL24iN/ugzNx4CO3EjL4cTM)

| 

Sets clipboard content.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[getClipboardData](/document/uYjL24iN/uczNx4yN3EjL3cTM)

| 

Accesses clipboard data.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
#### Network status

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[getNetworkType](/document/uYjL24iN/uYjNx4iN2EjL2YTM)

| 

Obtains the network type of the device.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[onNetworkStatusChange](/document/uYjL24iN/ucjNx4yN2EjL3YTM)

| 

Listens on network status changes.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[getNetworkQualityType](/document/uYjL24iN/uUTNx4SN1EjL1UTM/getnetworkqualitytype)

| 

Obtains the network status of the device.

| 

4.9.0

| 

4.9.0

| 

5.1.0  
  
[onNetworkQualityChange](/document/uYjL24iN/uUTNx4SN1EjL1UTM/onnetworkqualitychange)

| 

Listens on network quality changes.

| 

4.9.0

| 

4.9.0

| 

5.1.0  
  
#### Screen brightness

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[setScreenBrightness](/document/uYjL24iN/uIjNx4iM2EjLyYTM/set-screen-brightness)

| 

Sets the screen brightness.

| 

3.42.0

| 

3.42.0

| 

 **X**  
  
[getScreenBrightness](/document/uYjL24iN/uIjNx4iM2EjLyYTM/get-screen-brightness)

| 

Obtains the screen brightness.

| 

3.42.0

| 

3.42.0

| 

 **X**  
  
[setKeepScreenOn](/document/uYjL24iN/ukzNx4SO3EjL5cTM)

| 

Sets whether to keep the screen on constantly.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
#### Screenshot listening

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[onUserCaptureScreen](/document/uYjL24iN/uMjNwEjLzYDMx4yM2ATM)

| 

Listens on the screen capture event initiated by users, which will be triggered when a user presses the screen capture button.

| 

2.4.0

| 

2.4.0

| 

 **X**  
  
[offUserCaptureScreen](/document/uYjL24iN/uQjNwEjL0YDMx4CN2ATM)

| 

Cancels listening on the screen capture event initiated by users.

| 

2.4.0

| 

2.4.0

| 

 **X**  
  
#### Accelerometer

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[startAccelerometer](/document/uYjL24iN/ukjNx4SO2EjL5YTM)

| 

Enables the app to listen on accelerometer data. Return data is obtained using the registered callback function of onAccelerometerChange.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[stopAccelerometer](/document/uYjL24iN/uAzNx4CM3EjLwcTM)

| 

Stops listening on accelerometer data.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[onAccelerometerChange](/document/uYjL24iN/uEzNx4SM3EjLxcTM)

| 

Listens on accelerometer data.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
#### Making calls

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[makePhoneCall](/document/uYjL24iN/uUzNx4SN3EjL1cTM)

| 

Makes calls.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
#### Vibration

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[vibrateShort](/document/uYjL24iN/uADOx4CM4EjLwgTM)

| 

Makes a call to vibrate for a short period of time.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[vibrateLong](/document/uYjL24iN/uEDOx4SM4EjLxgTM)

| 

Makes a call to vibrate for a long period of time.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
#### Compass

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[startCompass](/document/uYjL24iN/uIzNx4iM3EjLycTM)

| 

Starts listening on compass data.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[stopCompass](/document/uYjL24iN/uMzNx4yM3EjLzcTM)

| 

Stops listening on compass data.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[onCompassChange](/document/uYjL24iN/uQzNx4CN3EjL0cTM)

| 

Listens on the compass change event at a frequency of 5 times per second; the listening is automatically started once this API is called; to stop listening, call tt.stopCompass.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
## Files

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[saveFile](/document/uYjL24iN/ugDOz4CO4MjL4gzM)

| 

Saves a temporary file to a local permanent directory.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[saveFileAs](/document/uYjL24iN/uQjN3UjL0YzN14CN2cTN)

| 

Saves a file to a local directory.

| 

 **X**

| 

 **X**

| 

3.9.0  
  
[filePicker](/document/uYjL24iN/uETM04SMxQjLxEDN)

| 

Opens attachment selection list.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[docsPicker](/document/uYjL24iN/ukTN3UjL5UzN14SO1cTN)

| 

Opens Docs selection list.

| 

3.12.0

| 

3.12.0

| 

3.13.0  
  
[openDocument](/document/uYjL24iN/ukTN24SO1YjL5UjN)

| 

Opens a document on a new page.

| 

2.6.0

| 

2.6.0

| 

2.6.0  
  
[getFileSystemManager](/document/uYjL24iN/uETOuETOuETO/tt_get_file_system_manager)

| 

Obtains the globally unique file manager.

| 

4.11

| 

4.11

| 

 **X**  
  
[FileSystemManager.readFile](/document/uYjL24iN/uETOuETOuETO/file_system_manager/file_system_manager_read_file)

| 

Reads the content of a local file.

| 

4.11

| 

4.11

| 

 **X**  
  
[FileSystemManager.stat](/document/uYjL24iN/uETOuETOuETO/file_system_manager/file_system_manager_stat)

| 

Obtains the Stats object of a local file.

| 

4.11

| 

4.11

| 

 **X**  
  
[Stats.isDirectory](/document/uYjL24iN/uETOuETOuETO/stat/stats_is_directory)

| 

Determines if the current file is a directory.

| 

4.11.0

| 

4.11.0

| 

 **X**  
  
[Stats.isFile](/document/uYjL24iN/uETOuETOuETO/stat/stats_is_file)

| 

Determines if the current file is a regular file.

| 

4.11

| 

4.11

| 

 **X**  
  
## Media

#### Image

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[saveImageToPhotosAlbum](/document/uYjL24iN/uUTMx4SNxEjL1ETM)

| 

Saves images to the system album.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[chooseImage](/document/uYjL24iN/uMTMx4yMxEjLzETM)

| 

Selects an image from the system album or takes a photo with the camera.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[previewImage](/document/uYjL24iN/uMDOx4yM4EjLzgTM)

| 

Previews images.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[compressImage](/document/uYjL24iN/uMjN24yM2YjLzYjN)

| 

Compresses images to different quality levels.

| 

2.0.0

| 

2.0.0

| 

2.0.0  
  
[getImageInfo](/document/uYjL24iN/ugjNwEjL4YDMx4CO2ATM)

| 

Obtains image information.

| 

2.4.0

| 

2.4.0

| 

2.4.0  
  
#### Video

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[saveVideoToPhotosAlbum](/document/uYjL24iN/ucDOx4yN4EjL3gTM)

| 

Saves videos to the system album.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[chooseVideo](/document/uYjL24iN/uEjMx4SMyEjLxITM)

| 

Selects a video from the system album or records a video with the camera.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[chooseMedia](/document/uYjL24iN/uITMx4iMxEjLyETM/choosemedia)

| 

Takes a photo or video, or selects it from the system album.

| 

4.7.0

| 

4.7.0

| 

4.7.0  
  
[createVideoContext](/document/uYjL24iN/uITMx4iMxEjLyETM/createvideocontext)

| 

Creates a VideoContext instance, which can control a connected video component based on the ID.

| 

4.3.0

| 

4.3.0

| 

 **X**  
  
[VideoContext.play](/document/uYjL24iN/uITMx4iMxEjLyETM/videocontext/play)

| 

Plays a video.

| 

4.3.0

| 

4.3.0

| 

 **X**  
  
[VideoContext.pause](/document/uYjL24iN/uITMx4iMxEjLyETM/videocontext/pause)

| 

Pauses a video.

| 

4.3.0

| 

4.3.0

| 

 **X**  
  
[VideoContext.stop](/document/uYjL24iN/uITMx4iMxEjLyETM/videocontext/stop)

| 

Stops a video.

| 

4.3.0

| 

4.3.0

| 

 **X**  
  
[VideoContext.seek](/document/uYjL24iN/uITMx4iMxEjLyETM/videocontext/seek)

| 

Goes to a specific time point of a video.

| 

4.3.0

| 

4.3.0

| 

 **X**  
  
[VideoContext.requestFullScreen](/document/uYjL24iN/uITMx4iMxEjLyETM/videocontext/requestfullscreen)

| 

Enables the full-screen mode.

| 

4.3.0

| 

4.3.0

| 

 **X**  
  
[VideoContext.exitFullScreen](/document/uYjL24iN/uITMx4iMxEjLyETM/videocontext/exitfullscreen)

| 

Exits the full-screen mode.

| 

4.3.0

| 

4.3.0

| 

 **X**  
  
#### Audio

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[createInnerAudioContext](/document/uYjL24iN/uUDOx4SN4EjL1gTM)

| 

Creates an innerAudioContext instance to control audio playback.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[InnerAudioContext.play](/document/uYjL24iN/uETMx4SMxEjLxETM/inneraudiocontext/play)

| 

Plays an audio.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[InnerAudioContext.pause](/document/uYjL24iN/uETMx4SMxEjLxETM/inneraudiocontext/pause)

| 

Pauses an audio. When audio playback is resumed, the audio will play from the position where it is paused.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[InnerAudioContext.stop](/document/uYjL24iN/uETMx4SMxEjLxETM/inneraudiocontext/stop)

| 

Stops an audio. When audio playback is resumed, the audio will play from the start.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[InnerAudioContext.seek](/document/uYjL24iN/uETMx4SMxEjLxETM/inneraudiocontext/seek)

| 

Goes to a specific time point of a video.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[InnerAudioContext.destroy](/document/uYjL24iN/uETMx4SMxEjLxETM/inneraudiocontext/destroy)

| 

Destroys the current instance.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[InnerAudioContext.onCanplay](/document/uYjL24iN/uETMx4SMxEjLxETM/inneraudiocontext/oncanplay)

| 

Triggers a callback function when an audio file is ready to play.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[InnerAudioContext.offCanplay](/document/uYjL24iN/uETMx4SMxEjLxETM/inneraudiocontext/offcanplay)

| 

Cancels listening on a Canplay event.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[InnerAudioContext.onPlay](/document/uYjL24iN/uETMx4SMxEjLxETM/inneraudiocontext/onPlay)

| 

Listens on the audio playback event.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[InnerAudioContext.offPlay](/document/uYjL24iN/uETMx4SMxEjLxETM/inneraudiocontext/offplay)

| 

Cancels listening on an audio playback event.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[InnerAudioContext.onPause](/document/uYjL24iN/uETMx4SMxEjLxETM/inneraudiocontext/onPause)

| 

Listens on a pause event.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[InnerAudioContext.offPause](/document/uYjL24iN/uETMx4SMxEjLxETM/inneraudiocontext/offpause)

| 

Cancels listening on a pause event.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[InnerAudioContext.onStop](/document/uYjL24iN/uETMx4SMxEjLxETM/inneraudiocontext/onstop)

| 

Listens on a stop event.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[InnerAudioContext.offStop](/document/uYjL24iN/uETMx4SMxEjLxETM/inneraudiocontext/offstop)

| 

Cancels listening on a stop event.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[InnerAudioContext.onEnded](/document/uYjL24iN/uETMx4SMxEjLxETM/inneraudiocontext/onended)

| 

Listens on an event that an audio plays to the end.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[InnerAudioContext.offEnded](/document/uYjL24iN/uETMx4SMxEjLxETM/inneraudiocontext/offEnded)

| 

Cancels listening on an event that an audio plays to the end.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[InnerAudioContext.onTimeUpdate](/document/uYjL24iN/uETMx4SMxEjLxETM/inneraudiocontext/onTimeUpdate)

| 

Listens on a playback progress update event.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[InnerAudioContext.offTimeUpdate](/document/uYjL24iN/uETMx4SMxEjLxETM/inneraudiocontext/offtimeupdate)

| 

Cancels listening on a playback progress update event.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[InnerAudioContext.onError](/document/uYjL24iN/uETMx4SMxEjLxETM/inneraudiocontext/onerror)

| 

Listens on a playback error event.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[InnerAudioContext.offError](/document/uYjL24iN/uETMx4SMxEjLxETM/inneraudiocontext/offerror)

| 

Cancel listening on a playback error event.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[InnerAudioContext.onWaiting](/document/uYjL24iN/uETMx4SMxEjLxETM/inneraudiocontext/onwaiting)

| 

Listens on an audio loading event, which will be triggered when audio playback is paused for data loading.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[InnerAudioContext.offWaiting](/document/uYjL24iN/uETMx4SMxEjLxETM/inneraudiocontext/offwaiting)

| 

Cancels listening on an audio loading event.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[InnerAudioContext.onSeeking](/document/uYjL24iN/uETMx4SMxEjLxETM/inneraudiocontext/onseeking)

| 

Listens on an event that audio playback jumps to a specific position.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[InnerAudioContext.offSeeking](/document/uYjL24iN/uETMx4SMxEjLxETM/inneraudiocontext/offseeking)

| 

Cancel listening an event that audio playback jumps to a specific position.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[InnerAudioContext.onSeeked](/document/uYjL24iN/uETMx4SMxEjLxETM/inneraudiocontext/onSeeked)

| 

Listens on an event that audio playback has jumped to a specific position.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[InnerAudioContext.offSeeked](/document/uYjL24iN/uETMx4SMxEjLxETM/inneraudiocontext/offseeked)

| 

Cancel listening on an event that audio playback has jumped to a specific position.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
#### Recording

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[getRecorderManager](/document/uYjL24iN/uQDOx4CN4EjL0gTM)

| 

Obtains the globally unique `recorderManager` for recording and management.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[RecorderManager.start](/document/uYjL24iN/uATMx4CMxEjLwETM/recordermanager/start)

| 

Starts recording.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[RecorderManager.pause](/document/uYjL24iN/uATMx4CMxEjLwETM/recordermanager/pause)

| 

Pauses recording.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[RecorderManager.resume](/document/uYjL24iN/uATMx4CMxEjLwETM/recordermanager/resume)

| 

Resumes recording.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[RecorderManager.stop](/document/uYjL24iN/uATMx4CMxEjLwETM/recordermanager/stop)

| 

Stops recording.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[RecorderManager.onStart](/document/uYjL24iN/uATMx4CMxEjLwETM/recordermanager/onstart)

| 

Listens on the recording startup event.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[RecorderManager.onPause](/document/uYjL24iN/uATMx4CMxEjLwETM/recordermanager/onpause)

| 

Listens on the recording pause event.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[RecorderManager.onResume](/document/uYjL24iN/uATMx4CMxEjLwETM/recordermanager/onresume)

| 

Listens on the recording resumption event.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[RecorderManager.onStop](/document/uYjL24iN/uATMx4CMxEjLwETM/recordermanager/onstop)

| 

Listens on the recording completion event.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[RecorderManager.onFrameRecorded](/document/uYjL24iN/uATMx4CMxEjLwETM/recordermanager/onframerecorded)

| 

Listens on the event that files with the specified frame size have been recorded. If frameSize is set, this event will be called back.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[RecorderManager.onError](/document/uYjL24iN/uATMx4CMxEjLwETM/recordermanager/onerror)

| 

Listens on the recording error event.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
## Navigation

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[navigateTo](/document/uYjL24iN/uYTOz4iN5MjL2kzM)

| 

Redirects to the specified page. The original page is reserved after redirection.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[navigateBack](/document/uYjL24iN/uADM04CMwQjLwADN)

| 

Goes back to the previous page (or a specific page in the page stack). Obtains the current page stack by using getCurrentPages to determine which page to go back to.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[redirectTo](/document/uYjL24iN/ucTOz4yN5MjL3kzM)

| 

Closes the current page and redirects to the specified page.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[switchTab](/document/uYjL24iN/ukTOz4SO5MjL5kzM)

| 

Redirects to the specified Tabbar page and closes all non-Tabbar pages.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[reLaunch](/document/uYjL24iN/uEDM04SMwQjLxADN)

| 

Closes all current pages and redirects to the specified page.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[exitMiniProgram](/document/uYjL24iN/uATN4IjLwUDOy4CM1gjM)

| 

Exits the current gadget.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[openSchema](/document/uYjL24iN/ukzN4IjL5cDOy4SO3gjM)

| 

Redirects to an app other than the gadget (such as Docs and Web App).

| 

3.1.0

| 

3.1.0

| 

3.1.0  
  
## Network

#### WebSocket

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[connectSocket](/document/uYjL24iN/ugDMx4COwEjL4ATM)

| 

Creates a WebSocket connection instance and returns a socketTask object for actions.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[SocketTask.send](/document/uYjL24iN/ugDOugDOugDO/sockettask/send)

| 

Sends data through the WebSocket connection.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[SocketTask.close](/document/uYjL24iN/ugDOugDOugDO/sockettask/close)

| 

Closes the WebSocket connection.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[SocketTask.onOpen](/document/uYjL24iN/ugDOugDOugDO/sockettask/onopen)

| 

Listens on the WebSocket connection established event.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[SocketTask.onClose](/document/uYjL24iN/ugDOugDOugDO/sockettask/onclose)

| 

Listens on the WebSocket connection closed event.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[SocketTask.onMessage](/document/uYjL24iN/ugDOugDOugDO/sockettask/onmessage)

| 

Listens on an event that messages received by WebSocket from the server.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
#### HTTP

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[request](/document/uYjL24iN/uIDMx4iMwEjLyATM)

| 

Initiates an HTTP request.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[RequestTask.abort](/document/uYjL24iN/ugDNugDNugDN/requesttask/abort)

| 

Aborts the request task.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[downloadFile](/document/uYjL24iN/ucDMx4yNwEjL3ATM)

| 

Downloads network files to the local temporary directory.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[DownloadTask.onProgressUpdate](/document/uYjL24iN/ugDNugDNugDN/downloadfile/onprogressupdate)

| 

Listens on the download progress by using the onProgressUpdate method of the downloadTask object returned in addition to the debugging result by calling downloadFile.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[DownloadTask.abort](/document/uYjL24iN/ugDNugDNugDN/downloadfile/abort)

| 

Aborts request tasks by using the abort method of the downloadTask object returned by calling downloadFile.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[uploadFile](/document/uYjL24iN/uYDMx4iNwEjL2ATM)

| 

Uploads local files to the network.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[UploadTask.onProgressUpdate](/document/uYjL24iN/ugDNugDNugDN/uploadtask/onprogressupdate)

| 

Listens on the download progress using the onProgressUpdate method of the uploadTask object returned by calling uploadFile.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[UploadTask.abort](/document/uYjL24iN/ugDNugDNugDN/uploadtask/abort)

| 

Aborts request tasks using the abort method of the uploadTask object returned by calling uploadFile.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
## Location

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[openLocation](/document/uYjL24iN/uQTOz4CN5MjL0kzM)

| 

Views location using the built-in map on the client.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[chooseLocation](/document/uYjL24iN/uUDN1EjL1QTNx4SN0UTM)

| 

Opens the map to select a location.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
[getLocation](/document/uYjL24iN/uUTOz4SN5MjL1kzM)

| 

Obtains the current location of the device.

| 

 **✓**

| 

 **✓**

| 

 **X**  
  
## Data Caching

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[setStorage](/document/uYjL24iN/uETOx4SM5EjLxkTM)

| 

Sets local cache data in the form of "key-value pairs".

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[setStorageSync](/document/uYjL24iN/uITOx4iM5EjLykTM)

| 

Sets local cache data in the form of "key-value pairs".

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[getStorage](/document/uYjL24iN/ukDOx4SO4EjL5gTM)

| 

Obtains local cache data.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[getStorageSync](/document/uYjL24iN/uATOx4CM5EjLwkTM)

| 

Obtains local cache data.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[removeStorage](/document/uYjL24iN/uMTOx4yM5EjLzkTM)

| 

Deletes local cache data.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[removeStorageSync](/document/uYjL24iN/uQTOx4CN5EjL0kTM)

| 

Deletes local cache data.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[clearStorage](/document/uYjL24iN/uUTOx4SN5EjL1kTM)

| 

Clears all local cache data.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[clearStorageSync](/document/uYjL24iN/uYTOx4iN5EjL2kTM)

| 

Clears all local cache data.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[getStorageInfo](/document/uYjL24iN/ucTOx4yN5EjL3kTM)

| 

Obtains information about local cache data.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[getStorageInfoSync](/document/uYjL24iN/ugTOx4CO5EjL4kTM)

| 

Obtains information about local cache data.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
## TTML

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[createSelectorQuery](/document/uYjL24iN/uYjN24iN2YjL2YjN)

| 

Obtains an instance of the SelectorQuery object.

| 

2.2.0

| 

2.2.0

| 

2.2.0  
  
[SelectorQuery.in](/document/uYjL24iN/uUjN24SN2YjL1YjN/selectorquery/in)

| 

Changes the selection range of the selector to the descendants of a custom `component` (the selector only selects nodes in the page by default instead of the nodes in the custom component).

| 

2.2.0

| 

2.2.0

| 

2.2.0  
  
[SelectorQuery.select](/document/uYjL24iN/uUjN24SN2YjL1YjN/selectorquery/select)

| 

Selects the first node matching the selector on the current page, and returns a NodesRef instance that contains node information. The selector is similar to a CSS selector, and only ID selectors are available for mobile apps.

| 

2.2.0

| 

2.2.0

| 

2.2.0  
  
[SelectorQuery.selectAll](/document/uYjL24iN/uUjN24SN2YjL1YjN/selectorquery/selectall)

| 

Selects all nodes matching the selector on the current page, and returns a NodesRef instance that contains node information. Same as select, selectAll's selector is similar to a CSS selector.

| 

2.2.0

| 

2.2.0

| 

2.2.0  
  
[SelectorQuery.selectViewport](/document/uYjL24iN/uUjN24SN2YjL1YjN/selectorquery/selectviewport)

| 

Selects the viewport. This method is used to obtain viewport information such as the size and scroll position of the viewport.

| 

2.2.0

| 

2.2.0

| 

 **X**  
  
[SelectorQuery.exec](/document/uYjL24iN/uUjN24SN2YjL1YjN/selectorquery/exec)

| 

Executes all requests. The request results are returned in an array with the same order in the first argument of the callback.

| 

2.2.0

| 

2.2.0

| 

2.2.0  
  
[NodesRef.boundingClientRect](/document/uYjL24iN/uUjN24SN2YjL1YjN/nodesref/boundingclientrect)

| 

Adds a query request for the node's position.

| 

2.2.0

| 

2.2.0

| 

2.2.0  
  
[NodesRef.scrollOffset](/document/uYjL24iN/uUjN24SN2YjL1YjN/nodesref/scrolloffset)

| 

Adds a query request for the scroll position of the node.

| 

2.2.0

| 

2.2.0

| 

2.2.0  
  
[NodesRef.fields](/document/uYjL24iN/uUjN24SN2YjL1YjN/nodesref/fields)

| 

Obtains information of the node.

| 

2.2.0

| 

2.2.0

| 

2.2.0  
  
[createIntersectionObserver](/document/uYjL24iN/ucTNwEjL3UDMx4yN1ATM)

| 

Creates and returns an IntersectionObserver instance.

| 

2.3.0

| 

2.3.0

| 

2.3.0  
  
[IntersectionObserver.observe](/document/uYjL24iN/uUjN24SN2YjL1YjN/intersectionobserver/observe)

| 

Specifies the target node and starts listening on the changes of the intersection.

| 

2.3.0

| 

2.3.0

| 

2.3.0  
  
[IntersectionObserver.relativeTo](/document/uYjL24iN/uUjN24SN2YjL1YjN/intersectionobserver/relativeto)

| 

Uses the selector to specify a node as one of the reference areas.

| 

2.3.0

| 

2.3.0

| 

2.3.0  
  
[IntersectionObserver.relativeToViewport](/document/uYjL24iN/uUjN24SN2YjL1YjN/intersectionobserver/relativetoviewport)

| 

Specifies a viewport as one of the reference areas.

| 

2.3.0

| 

2.3.0

| 

2.3.0  
  
[IntersectionObserver.disconnect](/document/uYjL24iN/uUjN24SN2YjL1YjN/intersectionobserver/disconnect)

| 

Stops listening. Once the listening is stopped, the callback function will not be triggered.

| 

2.3.0

| 

2.3.0

| 

2.3.0  
  
## Update

API name| Description| Android| iOS| PC  
---|---|---|---|---  
  
[getUpdateManager](/document/uYjL24iN/uEzM04SMzQjLxMDN)

| 

Obtains the globally unique version update manager, and returns the updateManager object to manage gadget updates.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[UpdateManager.applyUpdate](/document/uYjL24iN/uAzM04CMzQjLwMDN/getUpdateManager/applyupdate)

| 

Forces the gadget to restart and use the new version. Call the API after the new version of the gadget is downloaded (onUpdateReady callback is received).

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[UpdateManager.onCheckForUpdate](/document/uYjL24iN/uAzM04CMzQjLwMDN/getUpdateManager/oncheckforupdate)

| 

Listens on events of requesting update check in the background. An automatic update check (rather than triggered by developers) is performed on the client when the gadget is cold started. A callback will be triggered when there is any update on the online environment.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[UpdateManager.onUpdateFailed](/document/uYjL24iN/uAzM04CMzQjLwMDN/getUpdateManager/onupdatefailed)

| 

Listens on the gadget update failure event.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[UpdateManager.onUpdateReady](/document/uYjL24iN/uAzM04CMzQjLwMDN/getUpdateManager/onupdateready)

| 

Listens on a gadget version update event.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[UpdateManager.triggerCheckUpdate](/document/uYjL24iN/uAzM04CMzQjLwMDN/getUpdateManager/triggercheckupdate)

| 

Actively triggers the update of the gadget.

| 

 **✓**

| 

 **✓**

| 

 **✓**  
  
[ Previous:JSAPI Overview](/document/client-docs/h5/)[Next:Example Code](/document/client-docs/example-code)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Open API

UI

Device

Files

Media

Navigation

Network

Location

Data Caching

TTML

Update

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=7a6292b7-82f8-4acf-840e-b641b2b3bb9d&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=f74bea29-251c-4464-bac8-3597b9338e8f&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FucjL34yN%2Fgadget-api-list&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=7a6292b7-82f8-4acf-840e-b641b2b3bb9d&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=f74bea29-251c-4464-bac8-3597b9338e8f&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuYjL24iN%2FucjL34yN%2Fgadget-api-list&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
