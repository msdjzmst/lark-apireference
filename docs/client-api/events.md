---
title: Events
url: https://open.larksuite.com/document/server-docs/historic-version/im-chat/group-chat/events
section: client-api
last_updated: Last updated on 2021-05-28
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

authen

App Information

Contact

Docs

Rooms

IM & Chat

Message

Group Chat

[Create Group](/document/server-docs/historic-version/im-chat/group-chat/create-group)

[Obtain Group Info](/document/server-docs/historic-version/im-chat/group-chat/obtain-group-info)

[Update Group Info](/document/server-docs/historic-version/im-chat/group-chat/update-group-info)

[Disband Chat](/document/server-docs/historic-version/im-chat/group-chat/disband-chat)

[Invite Users to Chat](/document/server-docs/historic-version/im-chat/group-chat/invite-users-to-a-group-chat)

[Delete Users From Chat](/document/server-docs/historic-version/im-chat/group-chat/delete-users-from-chat)

[Add Bot to Group](/document/server-docs/historic-version/im-chat/group-chat/add-bot-to-group)

[Exit Bot From Group](/document/server-docs/historic-version/im-chat/group-chat/exit-bot-from-group)

[Obtain Member List](/document/server-docs/historic-version/im-chat/group-chat/obtain-member-list)

[Obtain Group List to Which User Belongs](/document/server-docs/historic-version/im-chat/group-chat/obtain-group-list-to-which-user-belongs)

[Obtain Group List to Which Bot Belongs](/document/server-docs/historic-version/im-chat/group-chat/obtain-group-list-to-which-bot-belongs)

[Search All Groups to Which User Belongs](/document/server-docs/historic-version/im-chat/group-chat/search-all-groups-to-which-user-belongs)

[Events](/document/server-docs/historic-version/im-chat/group-chat/events)

[Server API](/document/server-docs/getting-started/getting-started)[Deprecated Version (Not Recommended)](/document/uAjLw4CM/ukTMukTMukTM/reference/authen-v1/oidc-access_token/create)[IM & Chat](/document/server-docs/historic-version/im-chat/message/send-message/send-message-card)[Group Chat](/document/server-docs/historic-version/im-chat/group-chat/create-group)

Events

# Events

Last updated on 2021-05-28

The contents of this article

User Joins or Leave Group

Group Closed

Group Configuration Changes

# Group Chat Events

To subscribe to bot related events (when a bot joins or leaves a group or when a person in chat mentions a bot), see [Bot and Chat Message Events](/document/ukTMukTMukTM/uMTNxYjLzUTM24yM1EjN).

## User Joins or Leave Group

This event is triggered when a user joins or leaves a group.

  * Note: This event is only triggered when the bot feature is enabled and when the bot is in the group in which the changes described above occur.



There are three event types:

  1. User joins group - add_user_to_chat
  2. User leaves group - remove_user_from_chat
  3. An add user to group operation is canceled - revoke_add_user_from_chat



 **Callback example:**
    
    
     {
    
      "ts": "1502199207.7171419", // the time the event is sent; this is usually close to the time the event is generated 
    
      "uuid": "bc447199585340d1f3728d26b1c0297a", // unique event ID
    
      "token": "41a9425ea7df4536a7623e38fa321bae", // authentication token 
    
      "type": "event_callback", // event callbacks always use event_callback
    
      "event": {
    
        "app_id": "cli_9c8609450f78d102",
    
        "chat_id": "oc_9e9619b938c9571c1c3165681cdaead5", // the group chat ID
    
        "operator": {
    
          // the person who added or removed the user from the chat. If the user left the chat of their own volition, the operator is the user
    
          "open_id":"ou_18eac85d35a26f989317ad4f02e8bbbb" // the user’s unique ID for this app; each user has a separate open_id for each app
    
          "user_id": "ca51d83b"  // user ID; only returned for custom apps 
    
        },
    
        "tenant_key": "736588c9260f175d",
    
        "type": "add_user_to_chat", // the event type, i.e. add_user_to_chat, remove_user_from_chat or revoke_add_user_from_chat
    
        "users": [{
    
            "name": "James",
    
            "open_id": "ou_706adeb944ab1473b9fb3e7da2a40b68",
    
            "user_id": "51g97a4g"
    
          },
    
          {
    
            "name": "Jason",
    
            "open_id": "ou_7885357f9922aaa34001b190109e0b48",
    
            "user_id": "6e125386"
    
          }
    
        ]
    
      }
    
    }

## Group Closed

This event is triggered when the group is closed.

  * Note: This event is only triggered when the bot feature is enabled and when the bot is in the group that is closed.



 **Callback example:**
    
    
     {
    
    	"ts": "1502199207.7171419", // the time the event is sent; this is usually close to the time the event is generated 
    
    	"uuid": "bc447199585340d1f3728d26b1c0297a", // unique event ID
    
    	"token": "41a9425ea7df4536a7623e38fa321bae", // authentication token 
    
    	"type": "event_callback", // event callbacks always use event_callback
    
    	"event": {
    
    		"app_id": "cli_9c8609450f78d102",
    
    		"chat_id": "oc_9f2df3c095c9395334bb6e70ced0fa83",
    
    		"operator": {
    
    			"open_id": "ou_18eac85d35a26f989317ad4f02e8bbbb",
    
    			"user_id": "ca51d83b"
    
    		},
    
    		"tenant_key": "736588c9260f175d",
    
    		"type": "chat_disband"
    
    	}
    
    }

## Group Configuration Changes

This event will be triggered in the following circumstances:

User Behavior| after_change/before_change Fields  
---|---  
Change of owner| owner_user_id (only for custom apps), owner_open_id  
Group owner changes the message notification settings| message_notification  
Group owner changes the “Only the group owner can add group members” setting| add_member_permission  
  
  * Note: This event is only triggered when the bot feature is enabled and when the bot is in the group in which the changes described above occur.



 **Callback example:**
    
    
     {
    
      "ts": "1502199207.7171419", // the time the event is sent; this is usually close to the time the event is generated 
    
      "uuid": "bc447199585340d1f3728d26b1c0297a", // unique event ID
    
      "token": "41a9425ea7df4536a7623e38fa321bae", // authentication token 
    
      "type": "event_callback", // event callbacks always use event_callback
    
      'event': {
    
        'tenant_key': '2d520d3b434f175e',
    
        'type': 'group_setting_update'
    
        'app_id': 'cli_9e28cb7ba56a100e',
    
        'chat_id': 'oc_066cad06159f0752fe02c9af8aebfc5a',
    
        'after_change': {
    
          // when the group owner changes, the following two fields will be passed. If the group owner hasn’t changed, these fields won’t exist.
    
          'owner_open_id': 'ou_b5f49f047428e47925599be05e3255f6',
    
          'owner_user_id': '35g25a59',
    
          // when the “Only the group owner can add group members” setting is changed, the following field will be passed
    
          'add_member_permission': 'everyone',
    
          // when the “message notifications” setting is changed, this field will be passed
    
    	  'message_notification': False
    
        },
    
        'before_change': {
    
          // this will have the same fields as after_change
    
        },
    
        'operator': { // the user who changed the setting
    
          'open_id': 'ou_55a50f4c6eba6adbfc8b94803fe78825',
    
          'user_id': 'g6964gd3'
    
        }
    
      }
    
    }

[Previous:Search All Groups to Which User Belongs](/document/server-docs/historic-version/im-chat/group-chat/search-all-groups-to-which-user-belongs)[Next:JSAPI Overview](/document/client-docs/h5/)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

User Joins or Leave Group

Group Closed

Group Configuration Changes

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=a5a45d59-1e59-4c68-8eea-fe720d5536ab&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=f42ec3a4-d300-4982-b9c2-2907c1d178e0&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fhistoric-version%2Fim-chat%2Fgroup-chat%2Fevents&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=a5a45d59-1e59-4c68-8eea-fe720d5536ab&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=f42ec3a4-d300-4982-b9c2-2907c1d178e0&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fhistoric-version%2Fim-chat%2Fgroup-chat%2Fevents&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
