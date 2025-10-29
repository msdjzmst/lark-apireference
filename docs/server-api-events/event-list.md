---
title: Event List
url: https://open.larksuite.com/document/server-docs/event-subscription/event-list
section: server-api-events
last_updated: Last updated on 2022-03-04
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

Event subscriptions

[Event Overview](/document/server-docs/event-subscription/overview-of-event-subscription)

[Event List](/document/server-docs/event-subscription/event-list)

Subscription Process

[Get event's outbound IP](/document/server-docs/event-subscription/outbound_ip/list)

[Event Callback Optimization Guide](/document/uAjLw4CM/ukTMukTMukTM/event-subscription-guide/event-callback-optimization-guide)

Callback Subscription

[FAQ](/document/uAjLw4CM/ukTMukTMukTM/event-subscription-guide/event-subscriptions/faq)

Authenticate and Authorize

Contacts

Organization

Messaging

Group Chat

Lark Card

Feed

Docs

Calendar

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

[Server API](/document/server-docs/getting-started/getting-started)[Events and callbacks](/document/server-docs/event-subscription/overview-of-event-subscription)[Event subscriptions](/document/server-docs/event-subscription/overview-of-event-subscription)

Event List

# Event List

Last updated on 2022-03-04

# Event list

Event subscriptions can keep you informed of changes in the Lark system. For how to subscribe to an event, please read: [Overview of event subscription](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM?lang=en-US)

Search event name/desc

Business domain: All

Supported app type: All

Event name| Description| Custom app| Store app  
---|---|---|---  
  
![](//lf-package-sg.larksuitecdn.com/obj/lark-static-sgsaas/lark/open/doc/frontend/images/31dafaca1b39955beda5239fff26f1eb.svg)

No data  
  
Contacts

| | |   
---|---|---|---  
[Contact Scope Updated](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/scope/events/updated)V2.0

contact.scope.updated_v3

| 

This event is triggered when the range of contacts data that an app can access is changed. Apps subscribing to this event will receive the event.

| |   
[Employment](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/events/created)V2.0

contact.user.created_v3

| 

After the application subscribes to this event, if a new employee joins the company (for example, adding a member through the management background, calling the create user API), the event will be triggered.

| |   
[Termination](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/events/deleted)V2.0

contact.user.deleted_v3

| 

After the application subscribes to this event, if an employee leaves the company (for example, by leaving a member in the management background or calling the delete user API), the event will be triggered.

| |   
[Employee change](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/events/updated)V2.0

contact.user.updated_v3

| 

After the application subscribes to this event, the event will be triggered when the employee information (including: ID, user name, English name, alias, email, enterprise email, job title, mobile phone number, gender, avatar, status, department, direct supervisor, city, country, seat, start time, employee ID, type, order, custom fields, job level, job family, dotted superior) is modified. You can view the user information before modification in the old_object field of the event; you can view the modified user information in the object field of the event.

| |   
[Member field change event](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/custom_attr_event/events/updated)V2.0

contact.custom_attr_event.updated_v3

| 

This event is triggered when a member field is changed (change actions include "turn on/off" switches, "add/delete" member fields). The old_object of the event body shows the original value of the field, and object shows the updated value of the field.

| |   
[Add New Workforce Types](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/employee_type_enum/events/created)V2.0

contact.employee_type_enum.created_v3

| 

After the application subscribes to this event, if a new enum is added in the workforce type, the event will be triggered.

| |   
[Enable Workforce Types](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/employee_type_enum/events/actived)V2.0

contact.employee_type_enum.actived_v3

| 

After the application subscribes to this event, if the inactive workforce type is updated to the activated state, the event will be triggered.

| |   
[Deactivate Workforce Types](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/employee_type_enum/events/deactivated)V2.0

contact.employee_type_enum.deactivated_v3

| 

After the application subscribes to this event, if the activated workforce type is updated to the inactive state, the event will be triggered.

| |   
[Delete Workforce Types](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/employee_type_enum/events/deleted)V2.0

contact.employee_type_enum.deleted_v3

| 

After the application subscribes to this event, if a certain workforce type is deleted, the event will be triggered.

| |   
[Change Names of Workforce Types](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/employee_type_enum/events/updated)V2.0

contact.employee_type_enum.updated_v3

| 

After the application subscribes to this event, if the enum content of the workforce type is updated (including the default content content parameter and the internationalized content i18n_content), the event will be triggered.

| |   
[Department Created](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/events/created)V2.0

contact.department.created_v3

| 

This event is sent to the subscribing app when a department is created in contacts.

| |   
[Department Deleted](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/events/deleted)V2.0

contact.department.deleted_v3

| 

You can obtain the information of the deleted department by subscribing to this event.

| |   
[Department Updated](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/events/updated)V2.0

contact.department.updated_v3

| 

This event is triggered in case of department updates. The old_object only displays the original values of updated fields. The scope to access contacts as an app only applies to older versions and is not recommended.

| |   
  
Messenger

| | |   
---|---|---|---  
[Receive message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/events/receive)V2.0

im.message.receive_v1

| 

This event is triggered when the bot receives a message sent by a user.

| |   
[Message read](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/events/message_read)V2.0

im.message.message_read_v1

| 

This event is triggered when a user reads a private chat message sent by the bot.

| |   
[Recall message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/events/recalled)V2.0

im.message.recalled_v1

| 

Message is recalled trigger this event.

| |   
[Add a reaction for a message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message-reaction/events/created)V2.0

im.message.reaction.created_v1

| 

This event is triggered when a reaction for a message is added.

| |   
[Delete a reaction for a message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message-reaction/events/deleted)V2.0

im.message.reaction.deleted_v1

| 

This event is triggered when a reaction for a message is deleted.

| |   
[Group disbanded](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/events/disbanded)V2.0

im.chat.disbanded_v1

| 

This event is triggered when a group is disbanded.

| |   
[Group configuration changed](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/events/updated)V2.0

im.chat.updated_v1

| 

This event is triggered when the group configurations are modified, including:

  * The owner is transferred.
  * The basic information of the group is modified, such as the profile photo, name, description and international name of the group.
  * The permission scopes of the group are modified, such as the permission scopes to add group members, edit the group, @mention all members, share the group, etc.



| |   
[Users join a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-member-user/events/added)V2.0

im.chat.member.user.added_v1

| 

This event is triggered when a new user joins a group (including topic group).

| |   
[Users leave a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-member-user/events/deleted)V2.0

im.chat.member.user.deleted_v1

| 

The event is pushed when users leaves a group voluntarily or are removed from a group chat.

| |   
[Invitation revoked](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-member-user/events/withdrawn)V2.0

im.chat.member.user.withdrawn_v1

| 

This event is triggered when the addition of a user to a group is revoked.

| |   
[Bots added to a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-member-bot/events/added)V2.0

im.chat.member.bot.added_v1

| 

This event is triggered when bots are added to a group chat by users.

| |   
[Bots removed from a group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-member-bot/events/deleted)V2.0

im.chat.member.bot.deleted_v1

| 

This event is triggered when a bot is removed from a group chat.

| |   
[User and bot chat first created](/document/ukTMukTMukTM/uYDNxYjL2QTM24iN0EjN/bot-events)V1.0

p2p_chat_create

| 

The first chat message is a key opportunity for the user to understand how the bot works. You can use this to send instructions or a configuration link to guide the user in getting started.

| |   
  
Calendar

| | |   
---|---|---|---  
[Calendar is changed](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar/events/changed)V2.0

calendar.calendar.changed_v4

| 

After the user subscribes to the calendar change event, if there is a calendar change in the user's calendar list, this event will be triggered.

| |   
[Create an ACL](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-acl/events/created)V2.0

calendar.calendar.acl.created_v4

| 

This event will be triggered when access control is created on the subscribed calendar.

| |   
[Remove an ACL](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-acl/events/deleted)V2.0

calendar.calendar.acl.deleted_v4

| 

This event will be triggered when access control is removed from the subscribed calendar.

| |   
[Schedule is changed](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event/events/changed)V2.0

calendar.calendar.event.changed_v4

| 

After the user subscribes to the event change event, this event will be triggered when the event under the subscribed calendar changes.

| |   
  
Docs

| | |   
---|---|---|---  
[File Title Update](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/event/file-title-update)V2.0

drive.file.title_updated_v1

| 

This event will be triggered when the file title changes.

| |   
[File Read](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/event/file-read)V2.0

drive.file.read_v1

| 

This event will be triggered when the file is opened.

| |   
[File Edited](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/event/file-edited)V2.0

drive.file.edit_v1

| 

This event will be triggered when the file is edited.

| |   
[File Collaborator Add](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/event/file-collaborator-add)V2.0

drive.file.permission_member_added_v1

| 

This event will be triggered when a file collaborator adds a user/chat.

| |   
[File Collaborator Remove](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/event/file-collaborator-remove)V2.0

drive.file.permission_member_removed_v1

| 

This event will be triggered when the file collaborator removes the user/chat.

| |   
[Delete file to trash can](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/event/delete-file-to-trash-can)V2.0

drive.file.trashed_v1

| 

This event will be triggered when the file is deleted to the trash.

| |   
[File Deleted Completely](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/event/file-deleted-completely)V2.0

drive.file.deleted_v1

| 

This event will be triggered when the file is deleted completely.

| |   
[Base app record changed](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file/events/bitable_record_changed)V2.0

drive.file.bitable_record_changed_v1

| 

Base record change event. This event is triggered when a subscribed multi-dimensional table record changes. To understand the configuration process and usage scenarios for event subscriptions, refer to [Event Overview](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM).

| |   
[Base app field changed](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file/events/bitable_field_changed)V2.0

drive.file.bitable_field_changed_v1

| 

This event is triggered when a subscribed Base app field changes. To understand the configuration process and usage scenarios for event subscriptions, refer to [Event Overview](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM).

| |   
  
Rooms

| | |   
---|---|---|---  
[Meeting Room Status Changed](/document/uAjLw4CM/ukTMukTMukTM/reference/meeting_room-v1/meeting_room/events/status_changed)V2.0

meeting_room.meeting_room.status_changed_v1

| 

This event will be triggered when a meeting room is created, updated, deleted, or booked.

| |   
[Meeting room created](/document/uAjLw4CM/ukTMukTMukTM/reference/meeting_room-v1/meeting_room/events/created)V2.0

meeting_room.meeting_room.created_v1

| 

It will be triggered when the meeting room is created.

| |   
[Meeting Room Updated](/document/uAjLw4CM/ukTMukTMukTM/reference/meeting_room-v1/meeting_room/events/updated)V2.0

meeting_room.meeting_room.updated_v1

| 

It will be triggered when the meeting room is updated.

| |   
[Meeting Room Deleted](/document/uAjLw4CM/ukTMukTMukTM/reference/meeting_room-v1/meeting_room/events/deleted)V2.0

meeting_room.meeting_room.deleted_v1

| 

It will be triggered when the meeting room is deleted.

| |   
  
Video Conferencing

| | |   
---|---|---|---  
[Third-party meeting room event changes](/document/uAjLw4CM/ukTMukTMukTM/reference/meeting_room-v1/event/third-room-event-changes)V1.0

third_party_meeting_room_event_created

| 

This event is triggered when the schedule of the added third-party meeting room changes (create/update/delete).

| |   
[Start of corporate meeting](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/meeting/events/all_meeting_started)V2.0

vc.meeting.all_meeting_started_v1

| 

Occurs at the start of a meeting and includes all meeting start events within the enterprise.

| |   
[End of corporate meeting](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/meeting/events/all_meeting_ended)V2.0

vc.meeting.all_meeting_ended_v1

| 

Occurs at the end of the meeting and includes all end-of-meeting events within the enterprise.

| |   
[Meeting started](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/meeting/events/meeting_started)V2.0

vc.meeting.meeting_started_v1

| 

This event is triggered when a meeting is started. Only meeting scheduling related events are provided.

| |   
[Meeting ended](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/meeting/events/meeting_ended)V2.0

vc.meeting.meeting_ended_v1

| 

This event is triggered when a meeting is ended. Only meeting scheduling related events are provided.

| |   
[Join meeting](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/meeting/events/join_meeting)V2.0

vc.meeting.join_meeting_v1

| 

This event is triggered when someone joins a meeting.[This event occurs for meetings booked by Open API only]

| |   
[Leave meeting](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/meeting/events/leave_meeting)V2.0

vc.meeting.leave_meeting_v1

| 

This event is triggered when someone leaves a meeting.[This event occurs for meetings booked by Open API only]

| |   
[Start recording](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/meeting/events/recording_started)V2.0

vc.meeting.recording_started_v1

| 

Occurs at the start of recording [This event occurs for meetings booked by Open API only]

| |   
[Stop recording](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/meeting/events/recording_ended)V2.0

vc.meeting.recording_ended_v1

| 

Occurs at the end of recording [This event occurs for meetings booked by Open API only]

| |   
[Finished recording](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/meeting/events/recording_ready)V2.0

vc.meeting.recording_ready_v1

| 

Occurs when the recording file is uploaded [Such an event will occur for meetings booked by Open API only]

| |   
[Share started](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/meeting/events/share_started)V2.0

vc.meeting.share_started_v1

| 

This event is triggered when the screen sharing is started.[This event occurs for meetings booked by Open API only]

| |   
[Meeting record](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/meeting/events/share_ended)V2.0

vc.meeting.share_ended_v1

| 

This event is triggered when the screen sharing is ended.[This event occurs for meetings booked by Open API only]

| |   
[Create room level](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/room_level/events/created)V2.0

vc.room_level.created_v1

| 

This event is triggered when a room level is created.

| |   
[Delete room level](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/room_level/events/deleted)V2.0

vc.room_level.deleted_v1

| 

This event is triggered when a room level is deleted.

| |   
[Update room level](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/room_level/events/updated)V2.0

vc.room_level.updated_v1

| 

This event is triggered when a room level is updated.

| |   
[Create meeting room](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/room/events/created)V2.0

vc.room.created_v1

| 

This event is triggered when a meeting room is created.

| |   
[Update meeting room](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/room/events/updated)V2.0

vc.room.updated_v1

| 

This event is triggered when a meeting room is updated.

| |   
[Delete meeting room](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/room/events/deleted)V2.0

vc.room.deleted_v1

| 

This event is triggered when a meeting room is deleted.

| |   
[Update room reserve limitation](/document/uAjLw4CM/ukTMukTMukTM/reference/vc-v1/reserve_config/events/updated)V2.0

vc.reserve_config.updated_v1

| 

This event is triggered when room reserve limitation is updated.

| |   
  
App Information

| | |   
---|---|---|---  
[Bot Menu Event](/document/uAjLw4CM/ukTMukTMukTM/application-v6/bot/events/menu)V2.0

application.bot.menu_v6

| 

This event is triggered when the user clicks bot menu

| |   
[App Created](/document/uAjLw4CM/ukTMukTMukTM/application-v6/application/events/created)V2.0

application.application.created_v6

| -| |   
[App First Enabled](/document/uAjLw4CM/ukTMukTMukTM/application-v6/event/app-first-enabled)V1.0

app_open

| 

This event is triggered when an organization administrator enables an app for the first time.

| |   
[App Enabled or Disabled](/document/uAjLw4CM/ukTMukTMukTM/application-v6/event/app-enabled-or-disabled)V1.0

app_status_change

| 

When an organization administrator enables or disables an app, or the app is disabled by Feishu, the Open Platform pushes the app_status_change event to the request URL.

| |   
[Public App Purchase](/document/uAjLw4CM/ukTMukTMukTM/application-v6/event/public-app-purchase)V1.0

order_paid

| 

This event is pushed to the ISV when a user successfully purchases a public app.

| |   
[app_ticket Events](/document/uAjLw4CM/ukTMukTMukTM/application-v6/event/app_ticket-events)V1.0

app_ticket

| 

For public apps, the Open Platform pushes the app_ticket to the request URL once an hour. The app uses app_ticket to obtain the app_access_token.

| |   
[App Uninstalled](/document/uAjLw4CM/ukTMukTMukTM/application-v6/event/app-uninstalled)V1.0

app_uninstalled

| 

This event will be pushed after the enterprise is dissolved. Store application developers can perform corresponding account cancellation, data cleaning and other processing after receiving this event.

| |   
[App availability scope extended](/document/uAjLw4CM/ukTMukTMukTM/application-v6/event/app-availability-scope-extended)V2.0

application.application.visibility.added_v6

| 

This event is pushed to the ISV when app's availability scope is extended. The event is only triggered when a non-administrator user installs the app and obtains the access to it.

| |   
[Apply To Publish an Application](/document/uAjLw4CM/ukTMukTMukTM/application-v6/application-app_version/events/publish_apply)V2.0

application.application.app_version.publish_apply_v6

| -| |   
[Withdraw Application Release Application](/document/uAjLw4CM/ukTMukTMukTM/application-v6/application-app_version/events/publish_revoke)V2.0

application.application.app_version.publish_revoke_v6

| -| |   
[App has been reviewed](/document/uAjLw4CM/ukTMukTMukTM/application-v6/application-app_version/events/audit)V2.0

application.application.app_version.audit_v6

| -| |   
  
Email

| | |   
---|---|---|---  
[message received](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-event/events/message_received)V2.0

mail.user_mailbox.event.message_received_v1

| 

## Prerequisites

You need to configure event subscription in the application to receive event data when events are triggered. For details about event subscription, see [Event Overview](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM).

| |   
  
Approval

| | |   
---|---|---|---  
[Approval definition updates](/document/ukTMukTMukTM/uIDO24iM4YjLygjN/event/custom-approval-event)V2.0

approval.approval.updated_v4

| 

This event is triggered when the "approval" definition is updated.

| |   
[Approval for going out](/document/ukTMukTMukTM/uIDO24iM4YjLygjN/event/out-of-office)V1.0

out_approval

| 

If the Approval app form contains the Out-of-Office widget, then this event will be triggered when the form is approved.

| |   
[Business trip](/document/ukTMukTMukTM/uIDO24iM4YjLygjN/event/business-trip)V1.0

trip_approval

| 

If an Approval app form contains the Business Trip widget, then this event will be triggered when the form is approved.

| |   
[Correction](/document/ukTMukTMukTM/uIDO24iM4YjLygjN/event/attendance-record-correction)V1.0

remedy_approval

| 

This event is triggered when a request to change an attendance record is approved. Record correction approval requests can be sent from the Attendance app.

| |   
[Shift swap](/document/ukTMukTMukTM/uIDO24iM4YjLygjN/event/shift-change)V1.0

shift_approval

| 

This event is triggered when a shift change request is approved. Shift change approval requests can be sent from the Attendance app.

| |   
[Overtime](/document/ukTMukTMukTM/uIDO24iM4YjLygjN/event/overtime)V1.0

work_approval

| 

If the Approval app form contains the Overtime widget, then this event will be triggered when the form is approved.

| |   
[Leave](/document/ukTMukTMukTM/uIDO24iM4YjLygjN/event/leave)V1.0

leave_approvalV2

| 

If the Approval app form contains the Leave widget, then this event will be triggered when the form is approved.

| |   
  
Attendance

| | |   
---|---|---|---  
[User task status change event](/document/uAjLw4CM/ukTMukTMukTM/Attendance/event/user-task-status-change-event)V2.0

attendance.user_task.updated_v1

| 

The notifications of the user's task status change will be sent when the user task is updated.

| |   
  
Moments

| | |   
---|---|---|---  
[Moment posted](/document/uAjLw4CM/ukTMukTMukTM/moments-v1/post/events/created)V2.0

moments.post.created_v1

| 

Event triggered when a moment is posted.

| |   
[Moment deleted](/document/uAjLw4CM/ukTMukTMukTM/moments-v1/post/events/deleted)V2.0

moments.post.deleted_v1

| 

Event triggered when a moment is deleted.

| |   
[Comment posted](/document/uAjLw4CM/ukTMukTMukTM/moments-v1/comment/events/created)V2.0

moments.comment.created_v1

| 

Event triggered when a comment is posted.

| |   
[Comment deleted](/document/uAjLw4CM/ukTMukTMukTM/moments-v1/comment/events/deleted)V2.0

moments.comment.deleted_v1

| 

Event triggered when a comment is deleted.

| |   
[Emoji reaction added](/document/uAjLw4CM/ukTMukTMukTM/moments-v1/reaction/events/created)V2.0

moments.reaction.created_v1

| 

Event triggered when an emoji reaction is added.

| |   
[Emoji reaction canceled](/document/uAjLw4CM/ukTMukTMukTM/moments-v1/reaction/events/deleted)V2.0

moments.reaction.deleted_v1

| 

Event triggered when an emoji reaction is canceled.

| |   
[Post statistics changed](/document/uAjLw4CM/ukTMukTMukTM/moments-v1/post_statistics/events/updated)V2.0

moments.post_statistics.updated_v1

| 

Event triggered when the statistics of a post are changed.

| |   
  
Organization

| | |   
---|---|---|---  
[Employment](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/events/created)V2.0

directory.employee.created_v1

| 

To receive the event notification when an employee is created.

## Prerequisites

You need to configure event subscriptions in the application so that you can receive event data when the event is triggered. For more information about event subscriptions, see [Event Overview](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM).

## Precautions

Some fields of this event require permissions. You can refer to the corresponding parameter descriptions to obtain the permissions required for the parameters. Only when the application has the corresponding field permissions enabled can it successfully receive the complete event body data. For the specific operations to apply for permission, see [Apply for API Permissions](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN).

| |   
[Employee modified](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/events/updated)V2.0

directory.employee.updated_v1

| 

To receive the event notification when the employee's profile is updated.

## Prerequisites

You need to configure event subscriptions in the application so that you can receive event data when the event is triggered. For more information about event subscriptions, see [Event Overview](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM).

## Precautions

Some fields of this event require permissions. You can refer to the corresponding parameter descriptions to obtain the permissions required for the parameters. Only when the application has the corresponding field permissions enabled can it successfully receive the complete event body data. For the specific operations to apply for permission, see [Apply for API Permissions](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN).

| |   
[Employee resigned](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/events/resigned)V2.0

directory.employee.resigned_v1

| 

To receive the event notification when an employee resigned.

## Prerequisites

You need to configure event subscriptions in the application so that you can receive event data when the event is triggered. For more information about event subscriptions, see [Event Overview](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM).

## Precautions

Some fields of this event require permissions. You can refer to the corresponding parameter descriptions to obtain the permissions required for the parameters. Only when the application has the corresponding field permissions enabled can it successfully receive the complete event body data. For the specific operations to apply for permission, see [Apply for API Permissions](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN).

| |   
[Employee resurrected](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/events/resurrect)V2.0

directory.employee.resurrect_v1

| 

To receive the event notification when an employee cancelled the resignation.

## Prerequisites

You need to configure event subscriptions in the application so that you can receive event data when the event is triggered. For more information about event subscriptions, see [Event Overview](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM).

## Precautions

Some fields of this event require permissions. You can refer to the corresponding parameter descriptions to obtain the permissions required for the parameters. Only when the application has the corresponding field permissions enabled can it successfully receive the complete event body data. For the specific operations to apply for permission, see [Apply for API Permissions](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN).

| |   
[Employee to be resigned](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/events/to_be_resigned)V2.0

directory.employee.to_be_resigned_v1

| 

To receive the event notification when an employee is set to resign.

## Prerequisites

You need to configure event subscriptions in the application so that you can receive event data when the event is triggered. For more information about event subscriptions, see [Event Overview](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM).

## Precautions

Some fields of this event require permissions. You can refer to the corresponding parameter descriptions to obtain the permissions required for the parameters. Only when the application has the corresponding field permissions enabled can it successfully receive the complete event body data. For the specific operations to apply for permission, see [Apply for API Permissions](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN).

| |   
[To be resigned to regular](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/employee/events/regular)V2.0

directory.employee.regular_v1

| 

To receive the event notification when an employee cancelled resign request.

## Prerequisites

You need to configure event subscriptions in the application so that you can receive event data when the event is triggered. For more information about event subscriptions, see [Event Overview](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM).

## Precautions

Some fields of this event require permissions. You can refer to the corresponding parameter descriptions to obtain the permissions required for the parameters. Only when the application has the corresponding field permissions enabled can it successfully receive the complete event body data. For the specific operations to apply for permission, see [Apply for API Permissions](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN).

| |   
[Department Created](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/events/created)V2.0

directory.department.created_v1

| 

To receive the event notification when a new department is created.

## Prerequisites

You need to configure event subscriptions in the application so that you can receive event data when the event is triggered. For more information about event subscriptions, see [Event Overview](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM).

## Precautions

Some fields of this event require permissions. You can refer to the corresponding parameter descriptions to obtain the permissions required for the parameters. Only when the application has the corresponding field permissions enabled can it successfully receive the complete event body data. For the specific operations to apply for permission, see [Apply for API Permissions](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN).

| |   
[Department Modified](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/events/updated)V2.0

directory.department.updated_v1

| 

To receive the event notification when the department metadata is changed.

## Prerequisites

You need to configure event subscriptions in the application so that you can receive event data when the event is triggered. For more information about event subscriptions, see [Event Overview](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM).

## Precautions

Some fields of this event require permissions. You can refer to the corresponding parameter descriptions to obtain the permissions required for the parameters. Only when the application has the corresponding field permissions enabled can it successfully receive the complete event body data. For the specific operations to apply for permission, see [Apply for API Permissions](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN).

| |   
[Department Deleted](/document/uAjLw4CM/ukTMukTMukTM/directory-v1/department/events/deleted)V2.0

directory.department.deleted_v1

| 

To receive the event notification when a department is deleted.

## Prerequisites

You need to configure event subscriptions in the application so that you can receive event data when the event is triggered. For more information about event subscriptions, see [Event Overview](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM).

## Precautions

Some fields of this event require permissions. You can refer to the corresponding parameter descriptions to obtain the permissions required for the parameters. Only when the application has the corresponding field permissions enabled can it successfully receive the complete event body data. For the specific operations to apply for permission, see [Apply for API Permissions](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN).

| |   
  
Legacy scope

| | |   
---|---|---|---  
[user status changed](/document/ukTMukTMukTM/uETNz4SM1MjLxUzM//event/user-status-changed)V1.0

user_status_change

| 

This event is sent when a user joins an organization (user_add), leaves an organization (user_leave) or their personal information is changed (user_update).

| |   
[employee change](/document/ukTMukTMukTM/uETNz4SM1MjLxUzM//event/employee-change)V1.0

user_add

| 

This event is sent when a user joins an organization (user_add), leaves an organization (user_leave) or their personal information is changed (user_update).

| |   
[department update](/document/ukTMukTMukTM/uETNz4SM1MjLxUzM//event/department-update)V1.0

dept_add

| 

This event is sent when a department is created (dept_add), deleted (dept_delete), or edited (dept_update).

| |   
[scope change](/document/ukTMukTMukTM/uETNz4SM1MjLxUzM//event/scope-change)V1.0

contact_scope_change

| 

When the app has the permission to Access Contacts as an app, the administrator can set the scope of the Contacts permission.

| |   
  
[Previous:Event Overview](/document/server-docs/event-subscription/overview-of-event-subscription)[Next:Step 1: Configure the event subscription request address](/document/ukTMukTMukTM/uYDNxYjL2QTM24iN0EjN/event-subscription-configure-/choose-a-subscription-mode/send-notifications-to-developers-server)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=5ab77134-ceef-42ff-afb5-41a4f9ad023d&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=b982d05f-3f2d-47cd-8a57-6790f2f60d8c&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fevent-subscription%2Fevent-list&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=5ab77134-ceef-42ff-afb5-41a4f9ad023d&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=b982d05f-3f2d-47cd-8a57-6790f2f60d8c&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fevent-subscription%2Fevent-list&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
