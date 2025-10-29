---
title: Calendar overview
url: https://open.larksuite.com/document/server-docs/calendar-v4/calendar-overview
section: server-api-calendar
last_updated: Last updated on 2025-01-14
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

Search content

API Call Guide

Events and callbacks

Authenticate and Authorize

Contacts

Organization

Messaging

Group Chat

Lark Card

Feed

Docs

Calendar

[Calendar overview](/document/server-docs/calendar-v4/calendar-overview)

[Calendar FAQ](/document/server-docs/calendar-v4/calendar-faq)

Calendar management

Calendar access control

Event management

Meeting Chat

Meeting Minute

Timeoff

Meeting room event

Event attendee (Including meeting room)

Sync to local calendar

Synchronize Exchange calendar information

Video Conferencing

Minutes

Attendance

Approval

Bot

Tasks v2

Email

App Information

Company Information

Personal Settings

AI

Admin

Moments

OKR

Security and Compliance

Workplace

Feishu Master Data Management

Deprecated Version (Not Recommended)

[Server API](/document/server-docs/getting-started/getting-started)[Calendar](/document/server-docs/calendar-v4/calendar-overview)

Calendar overview

# Calendar overview

Last updated on 2025-01-14

The contents of this article

Customer case

Access process

Development tutorial

Usage restrictions

Resources introduction

Method list

Calendar

ACL

Event

Event Attendee

Event Chat Member

Free Busy

Timeoff

Setting

Exchange Binding

# Calendar overview

Based on the Lark calendar function, the calendar API opens up the ability to query calendars, schedules, free and busy entities and other entities. Developers can call the calendar API to operate corresponding data as "applications" or "users". Through the calendar API, you can implement a variety of functions, such as:

  * Create an event or meeting room reservation

  * Invite Lark users or third-party users to participate in the schedule

  * Query user freebusy

  * Synchronize user leave status

  * Bind or unbind an exchange account




## Customer case

The open platform includes calendar business integration solutions:

  * Lalamove: [Lark smart meeting makes managing meetings easy](https://open.larksuite.com/solutions/detail/meetings)



## Access process

The basic access process of the Calendar API is shown in the figure below. For detailed API access process, see [Process Overview](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM).

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

## Development tutorial

Experience the scenario-based sample tutorial and learn how to use the Calendar API to implement calendar schedule management.

  * [Quickly build calendar events](/document/home/quickly-build-a-feishu-calendar-schedule/introduction)

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  * [Auto-fetch calendar events](/document/home/calendar-event-sync/prepare)

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)




## Usage restrictions

  * The maximum number of calendars that a single user or a single application can subscribe to is 1000.
  * The maximum number of participants that can be added to each event is 3,000.



## Resources introduction

The calendar business domain is opened with resources as the center. A calendar is an entity used to aggregate events. After subscribing to the calendar, users can create events and invite participants in the calendar. The resource relationship diagram is as follows:

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

The resources and resource definitions included in the calendar business domain are as follows: 

Resources| Definition  
---|---  
  
[Calendar](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar/introduction)

| 

A calendar is a container that contains a series of related events and is an aggregated entity of the same class of events.  
  
[Access control list (ACL)](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-acl/introduction)

| 

The member list of the calendar. Different members can be granted different calendar operation permissions.  
  
[Event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event/introduction)

| 

A event contains a certain date or time range and is the basic entity for meeting reservations. It is divided into ordinary events and recurring events.

Additionally, the following types of events exist:

  * Exception event: After a event in a recurring event is modified and is different from other recurring events, the event is called an exception event.
  * Leave event: A special event that will be displayed on the calendar when the user asks for leave.

  
  
[Event attendee](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event-attendee/introduction)

| 

Object involved in the event, including users, meeting rooms, groups, and third-party emails.

 **Note** : The way to add a meeting room to the event is also by adding participants.  
  
[Event attendee chat member](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event-attendee-chat_member/list)

| 

Group members participating in the event.  
  
[Freebusy](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/freebusy/list)

| 

The calendar's busy and free information for a certain time period.  
  
[Timeoff](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/timeoff_event/introduction)

| 

Create leave events for a certain date or time period for users.  
  
[Setting](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/setting/generate_caldav_conf)

| 

Generate a CalDAV account password for the specified device, which is used to synchronize the client calendar information to the local device calendar.  
  
[Exchange binding and unbinding](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/exchange_binding/introduction)

| 

Complete the binding or unbinding of the exchange account to the client account.  
  
The calendar resources in Lark client are as follows:

  * Area ① in the figure shows user calendars, including user-managed calendars and subscribed calendars.
  * The ② area in the figure displays the schedule busy and busy information within the current calendar time period. After selecting a schedule, you can view detailed information such as schedule content, participants, and conference rooms.



![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

## Method list

A list of APIs and events for all resources within the calendar business domain is provided below.

 __

The **Public** mentioned in the table in this article refers to the store app, and **Custom** refers to the enterprise's custom app. For application type description, see [Application Types](/document/home/app-types-introduction/overview).

### Calendar

#### API list

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Scopes (Satisfy any)| | 

 **[Token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)** (Choose one)

| Public| Custom  
---|---|---|---|---|---|---  
  
[Get primary calendar](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar/primary)

`POST` /open-apis/calendar/v4/calendars/primary

> Get the user's primary calendar entity information

| 

Obtain calendar, event, and availability information

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Create calendar](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar/create)

`POST` /open-apis/calendar/v4/calendars

> Create a calendar entity as the current identity

| 

Update calendar and event information

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Delate Calendar](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar/delete)

`DELETE` /open-apis/calendar/v4/calendars/:calendar_id

> Delete the specified calendar entity as the current identity

| 

Update calendar and event information

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Get Calendar](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar/get)

`GET` /open-apis/calendar/v4/calendars/:calendar_id

> Get the specified calendar entity as the current identity

| 

Obtain calendar, event, and availability information

Update calendar and event information

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Get Calendar List](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar/list)

`GET` /open-apis/calendar/v4/calendars

> Get the list of calendars on the current identity

| 

Obtain calendar, event, and availability information

Update calendar and event information

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Update Calendar](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar/patch)

`PATCH` /open-apis/calendar/v4/calendars/:calendar_id

> Update the specified calendar entity information as the current identity

| 

Update calendar and event information

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Search Calendar](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar/search)

`POST` /open-apis/calendar/v4/calendars/search

> Search calendar information as an app

| 

Obtain calendar, event, and availability information

Update calendar and event information

| 

tenant_access_token

| 

 **✓**

| 

 **✓**  
  
[ Subscribe Calendar](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar/subscribe)

`POST` /open-apis/calendar/v4/calendars/:calendar_id/subscribe

> Subscribe to the specified calendar with the current identity

| 

Update calendar and event information

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Unsubscribe Calendar](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar/unsubscribe)

`POST` /open-apis/calendar/v4/calendars/:calendar_id/unsubscribe

> Unsubscribe the specified calendar with the current identity

| 

Update calendar and event information

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Subscribe Calendar Changes](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar/subscription)

`POST` /open-apis/calendar/v4/calendars/subscription

> Establish an event subscription relationship with the current identity's calendar resource

| 

Obtain calendar, event, and availability information

Update calendar and event information

| 

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Unsubscribe Calendar Changes](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar/unsubscription)

`POST` /open-apis/calendar/v4/calendars/unsubscription

> Cancel the event subscription relationship with the current identity's calendar resource

| 

Obtain calendar, event, and availability information

Update calendar and event information

| 

user_access_token

| 

 **✓**

| 

 **✓**  
  
#### Event List

| 

 **[Event (Event)](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM)**

|  Trigger timing| Scopes (Satisfy any)| Event type| Public| Custom  
---|---|---|---|---|---|---  
  
[Calendar is changed](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar/events/changed)

| 

When there is a calendar change in the subscriber's calendar list

| 

Obtain calendar, event, and availability information

Update calendar and event information

| 

calendar.calendar.changed_v4

| 

 **✓**

| 

 **✓**  
  
### ACL

#### API list

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Scopes (Satisfy any)| | 

 **[Token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)** (Choose one)

| Public| Custom  
---|---|---|---|---|---|---  
  
[Create ACL](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-acl/create)

`POST` /open-apis/calendar/v4/calendars/:calendar_id/acls

> Add access control permissions with the current identity, that is, add calendar members

| 

Update calendar and event information

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Delete ACL](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-acl/delete)

`DELETE` /open-apis/calendar/v4/calendars/:calendar_id/acls/:acl_id

> Delete the control permission of the calendar with the current identity, that is, delete the calendar member

| 

Update calendar and event information

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Acquire ACL](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-acl/list)

`GET` /open-apis/calendar/v4/calendars/:calendar_id/acls

> Get the list of control permissions of the calendar, that is, the list of calendar members

| 

Obtain calendar, event, and availability information

Update calendar and event information

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Subscribe ACL Event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-acl/subscription)

`POST` /open-apis/calendar/v4/calendars/:calendar_id/acls/subscription

> Calendar member change event on the specified calendar

| 

Obtain calendar, event, and availability information

Update calendar and event information

| 

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Unsubscribe ACL Event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-acl/unsubscription)

`POST` /open-apis/calendar/v4/calendars/:calendar_id/acls/unsubscription

> Cancel the monitoring of calendar member change events on the specified calendar

| 

Obtain calendar, event, and availability information

Update calendar and event information

| 

user_access_token

| 

 **✓**

| 

 **✓**  
  
#### Event List

| 

 **[Event (Event)](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM)**

|  Trigger timing| Scopes (Satisfy any)| Event type| Public| Custom  
---|---|---|---|---|---|---  
  
[ACL is created](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-acl/events/created)

| 

When an ACL is created on the subscribed calendar

| 

Obtain calendar, event, and availability information

Update calendar and event information

| 

calendar.calendar.acl.created_v4

| 

 **✓**

| 

 **✓**  
  
[ ACL is deleted](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-acl/events/deleted)

| 

When an ACL is removed on a subscribed calendar

| 

Obtain calendar, event, and availability information

Update calendar and event information

| 

calendar.calendar.acl.deleted_v4

| 

 **✓**

| 

 **✓**  
  
### Event

#### API list

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Scopes (Satisfy any)| | 

 **[Token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)（Choose one）**

| Public| Custom  
---|---|---|---|---|---|---  
  
[Create event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event/create)

`POST` /open-apis/calendar/v4/calendars/:calendar_id/events

> Create an event on the calendar

| 

Update calendar and event information

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Delete Event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event/delete)

`DELETE` /open-apis/calendar/v4/calendars/:calendar_id/events/:event_id

> Delete an event from the calendar

| 

Update calendar and event information

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Get Event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event/get)

`GET` /open-apis/calendar/v4/calendars/:calendar_id/events/:event_id

> Get an event information on the calendar

| 

Obtain calendar, event, and availability information

Update calendar and event information

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Get Event List](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event/list)

`GET` /open-apis/calendar/v4/calendars/:calendar_id/events

> Get the list of events on the calendar

| 

Obtain calendar, event, and availability information

Update calendar and event information

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Update Event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event/patch)

`PATCH` /open-apis/calendar/v4/calendars/:calendar_id/events/:event_id

> Update an event on the calendar

| 

Update calendar and event information

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Search Event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event/search)

`POST` /open-apis/calendar/v4/calendars/:calendar_id/events/search

> Search related events on a calendar as the current user

| 

Obtain calendar, event, and availability information

Update calendar and event information

| 

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Subscribe Event Changes](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event/subscription)

`POST` /open-apis/calendar/v4/calendars/:calendar_id/events/subscription

> Subscribe to the schedule change event on the specified calendar as a user

| 

Obtain calendar, event, and availability information

Update calendar and event information

| 

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Unsubscribe Event Changes](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event/unsubscription)

`POST` /open-apis/calendar/v4/calendars/:calendar_id/events/unsubscription

> Unsubscribe the schedule change event on the specified calendar as a user

| 

Obtain calendar, event, and availability information

Update calendar and event information

| 

user_access_token

| 

 **✓**

| 

 **✓**  
  
#### Event List

| 

 **[Event (Event)](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM)**

|  Trigger timing| Scopes (Satisfy any)| Event type| Public| Custom  
---|---|---|---|---|---|---  
  
[Schedule is changed](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event/events/changed)

| 

When there is a schedule change on the subscribed user's calendar

| 

Obtain calendar, event, and availability information

Update calendar and event information

| 

calendar.calendar.event.changed_v4

| 

 **✓**

| 

 **✓**  
  
### Event Attendee

#### API list

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Scopes (Satisfy any)| | 

 **[Token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)** (Choose one)

| Public| Custom  
---|---|---|---|---|---|---  
  
[Create Schedule Participants](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event-attendee/create)

`POST` /open-apis/calendar/v4/calendars/:calendar_id/events/:event_id/attendees

> Add participants to events in batches

| 

Update calendar and event information

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Get a List of Schedule Participants](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event-attendee/list)

`GET` /open-apis/calendar/v4/calendars/:calendar_id/events/:event_id/attendees

> Get a list of participants for an event

| 

Obtain calendar, event, and availability information

Update calendar and event information

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Delete event invitees](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event-attendee/batch_delete)

`POST` /open-apis/calendar/v4/calendars/:calendar_id/events/:event_id/attendees/batch_delete

> Delete participants from an event in batchs

| 

Update calendar and event information

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
### Event Chat Member

#### API list

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Scopes (Satisfy any)| | 

 **[Token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)** (Choose one)

| Public| Custom  
---|---|---|---|---|---|---  
  
[Get the List of Members of the Schedule Participation Group](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event-attendee-chat_member/list)

`GET` /open-apis/calendar/v4/calendars/:calendar_id/events/:event_id/attendees/:attendee_id/chat_members

> Get the list of members of the chat participants of the schedule

| 

Obtain calendar, event, and availability information

Update calendar and event information

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
### Free Busy

#### API list

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Scopes (Satisfy any)| | 

 **[Token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)** (Choose one)

| Public| Custom  
---|---|---|---|---|---|---  
  
[Query Busy](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/freebusy/list)

`POST` /open-apis/calendar/v4/freebusy/list

> Query the freebusy information of the user's primary calendar or meeting room

| 

Obtain calendar, event, and availability information

Update calendar and event information

| 

tenant_access_token

| 

 **✓**

| 

 **✓**  
  
### Timeoff

#### API list

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Scopes (Satisfy any)| | 

 **[Token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)** (Choose one)

| Public| Custom  
---|---|---|---|---|---|---  
  
[Create Timeoff Event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/timeoff_event/create)

`POST` /open-apis/calendar/v4/timeoff_events

> Create a vacation event for a specified user

| 

Create or delete time off event

| 

tenant_access_token

| 

 **✓**

| 

 **✓**  
  
[ Delete Timeoff Event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/timeoff_event/delete)

`DELETE` /open-apis/calendar/v4/timeoff_events/:timeoff_event_id

> Delete a specified vacation event

| 

Create or delete time off event

| 

tenant_access_token

| 

 **✓**

| 

 **✓**  
  
### Setting

#### API list

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Scopes (Satisfy any)| | 

 **[Token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)** (Choose one)

| Public| Custom  
---|---|---|---|---|---|---  
  
[Generate CalDAV Configuration](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/setting/generate_caldav_conf)

`POST` /open-apis/calendar/v4/settings/generate_caldav_conf

> Generate a CalDAV account password for the current user

| 

Update calendar and event information

Generate CalDAV configuration

Only custom apps

| 

user_access_token

| 

 **✓**

| 

 **✓**  
  
### Exchange Binding

#### API list

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Scopes (Satisfy any)| | 

 **[Token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)** (Choose one)

| Public| Custom  
---|---|---|---|---|---|---  
  
[Exchange Binding](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/exchange_binding/create)

`POST` /open-apis/calendar/v4/exchange_bindings

> Binding the Exchange account to the Lark account

| 

Obtain calendar, event, and availability information

Update calendar and event information

| 

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Exchange Binding Status](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/exchange_binding/get)

`GET` /open-apis/calendar/v4/exchange_bindings/:exchange_binding_id

> Get the binding status of an Exchange account

| 

Obtain calendar, event, and availability information

| 

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Exchange Unbinding](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/exchange_binding/delete)

`DELETE` /open-apis/calendar/v4/exchange_bindings/:exchange_binding_id

> Delete the binding relationship between the Exchange account and Lark account

| 

Update calendar and event information

| 

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Previous:Subscribe to Events](/document/server-docs/docs/events)[Next:Calendar FAQ](/document/server-docs/calendar-v4/calendar-faq)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Customer case

Access process

Development tutorial

Usage restrictions

Resources introduction

Method list

Calendar

ACL

Event

Event Attendee

Event Chat Member

Free Busy

Timeoff

Setting

Exchange Binding

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=896d445c-6ae5-463a-9347-1a27497db6d3&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=ae2357d0-2460-4503-a1a7-3388f69c23bb&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcalendar-v4%2Fcalendar-overview&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=896d445c-6ae5-463a-9347-1a27497db6d3&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=ae2357d0-2460-4503-a1a7-3388f69c23bb&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcalendar-v4%2Fcalendar-overview&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
