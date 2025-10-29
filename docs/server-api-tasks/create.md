---
title: Create Task
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/create
section: server-api-tasks
last_updated: Last updated on 2023-11-09
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&project=task&version=v2&resource=task&apiName=create)[Developer tutorials](/document/home/course)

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

[Overview](/document/uAjLw4CM/ukTMukTMukTM/task-v2/overview)

[FAQ](/document/uAjLw4CM/ukTMukTMukTM/task-v2/faq)

Task

[Task Feature Overview](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/overview)

[Create Task](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/create)

[Get Task Details](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/get)

[Patch Task](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/patch)

[Delete Task](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/delete)

[Add members to task](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/add_members)

[Remove members from task](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/remove_members)

[List tasks](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/list)

[List tasklists of task](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/tasklists)

[Add task to tasklist](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/add_tasklist)

[Remove task from tasklist](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/remove_tasklist)

[Add reminders to task](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/add_reminders)

[Remove task reminders](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/remove_reminders)

[Add Dependency](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/add_dependencies)

[Remove Dependency](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/remove_dependencies)

Subtask

Tasklist

Tasklist Activity Subscription

Comment

attachment

Section

Custom Field

Custom Field Option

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

[Server API](/document/server-docs/getting-started/getting-started)[Tasks v2](/document/uAjLw4CM/ukTMukTMukTM/task-v2/overview)[Task](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/overview)

Create Task

# Create Task

Last updated on 2023-11-09

The contents of this article

Request

Request header

Query parameters

Request body

Request example

Response

Response body

Response body example

Error code

# Create Task

This API can create a task. When creating a task, it supports filling in the basic information of the task (such as title, description, person in charge, etc.). In addition, it can also set the start time of the task, deadline reminders and other conditions. In addition, you can pass in the tasklists field to add new tasks to multiple lists.

When creating a task, "assignees" and "followers" can be added by specifying `members` fields. For the format of member, please refer to the " How to represent members of tasks and tasklists?" section in [Feature Overview](/document/uAjLw4CM/ukTMukTMukTM/task-v2/tasklist/overview) .

When setting task start or due time, you need to follow the specification and constraints of task time. Please refer to the "How to use start and due time?" section in [Feature Overview](/document/uAjLw4CM/ukTMukTMukTM/task-v2/tasklist/overview) .

This api supports "idempotent invocation" by specifying `client_token` field. Please refer to the "Idempotent Invocation" section in [Feature Overview](/document/uAjLw4CM/ukTMukTMukTM/task-v2/tasklist/overview) .

To create a subtask of a task, you need to use the [Create Subtask](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task-subtask/create) API.

Creating tasks allows setting custom field values at the same time. However, according to the authorization model of custom fields, only values of fields associated with tasklists can only be added to tasks. Please refer to [Custom Field Feature Overview](/document/uAjLw4CM/ukTMukTMukTM/task-v2/custom_field/custom-field-overview) for details.

Try It

If want to add new created task to several tasklists, the calling identity must have edit permission on all these tasklists. Please refer to the "How are tasklist authorized?" section in [Tasklist Features Overview](/document/uAjLw4CM/ukTMukTMukTM/task-v2/tasklist/overview) .

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/task/v2/tasks  
  
HTTP Method| 

POST  
  
Rate Limit| 

[10 per second](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN)  
  
Supported app types| 

Custom apps

Store apps  
  
Billing type| 

Basic API  
  
Required scopes | 

View, create, update, and delete task  
  
### Request header

Parameter| Type| Required| Description  
---|---|---|---  
  
Authorization

| 

string

| 

Yes

| 

When calling an API, the app needs to authenticate its identity through an access token. The data obtained with different types of access tokens may vary. Refer to [Choose and obtain access tokens](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM).

 **Value format** : "Bearer `access_token`"

 **Supported options are** :

tenant_access_token

Call the API on behalf of the app. The range of readable and writable data is determined by the app's own [data access range](/document/home/introduction-to-scope-and-authorization/configure-app-data-permissions). Refer to [Get custom app's tenant_access_token](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/auth-v3/auth/tenant_access_token_internal) or [Get store app's tenant_access_token](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/auth-v3/auth/tenant_access_token). Example value: "Bearer t-g1044qeGEDXTB6NDJOGV4JQCYDGHRBARFTGT1234"

user_access_token

Call the API on behalf of the logged-in user. The range of readable and writable data is determined by the user's data access range. Refer to [Get user_access_token](/document/uAjLw4CM/ukTMukTMukTM/authentication-management/access-token/get-user-access-token). Example value: "Bearer u-cjz1eKCEx289x1TXEiQJqAh5171B4gDHPq00l0GE1234"  
  
Content-Type

| 

string

| 

Yes

| 

 **Fixed value** : "application/json; charset=utf-8"  
  
### Query parameters

Parameter

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
user_id_type

| 

string

| 

No

| 

User ID categories

 **Example value** : "open_id"

 **Default value** : `open_id`  
  
### Request body

Parameter

Show sublists

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
summary

| 

string

| 

Yes

| 

Task summary. Empty is not allowed; supports up to 3000 utf8 characters.

 **Example value** : "One review for full-year sales"  
  
description

| 

string

| 

No

| 

Task description. Supports up to 3000 utf8 characters.

 **Example value** : "You need to read the review summary document in advance."  
  
due

| 

due

| 

No

| 

Task due time

 **Example value** : 1675742789470  
  
origin

| 

origin

| 

No

| 

The third-party platform source information associated with the task is used to display the source information in the App Task UI. Origin can only be set when task is created and not changable. Please refer to the "How to use origin?" section in [Feature Overview](/document/uAjLw4CM/ukTMukTMukTM/task-v2/tasklist/overview) .  
  
extra

| 

string

| 

No

| 

Any data that the caller can pass in attached to the task. It will be returned as it is when getting the task details. If it is binary data, it can be encoded with Base64.

 **Example value** : "dGVzdA=="

 **Data validation rules** :

  * Maximum length: `65536` characters

  
  
completed_at

| 

string

| 

No

| 

The completion time timestamp (ms) of the task. Fill in or set to 0 to create an unfinished task; fill in a specific timestamp to create a completed task.

 **Example value** : "1675742789470"

 **Default value** : `0`

 **Data validation rules** :

  * Maximum length: `20` characters

  
  
members

| 

member[]

| 

No

| 

A list of task members, including assignees and followers. If not filled in, the task has no members. Support up to 50 members per request after de-duplication.

Please refer to the " How to represent members of tasks and tasklists?" section in [Feature Overview](/document/uAjLw4CM/ukTMukTMukTM/task-v2/tasklist/overview) .  
  
repeat_rule

| 

string

| 

No

| 

Task repeat rule. If set, the task is "recurring task". Please refer to the "How to Use Recurring Tasks? " section in [Task Feature Overview](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/overview) .

 **Example value** : "FREQ=WEEKLY;INTERVAL=1;BYDAY=MO,TU,WE,TH,FR"

 **Data validation rules** :

  * Maximum length: `1000` characters

  
  
custom_complete

| 

custom_complete

| 

No

| 

Task custom complete configuration. Please refer to the "How to use custom completion?" section in [Task Feature Overview](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/overview) .  
  
tasklists

| 

task_in_tasklist_info[]

| 

No

| 

Information on the list of tasks  
  
client_token

| 

string

| 

No

| 

Idempotent token. If provided triggers the dempotent behavior. Please refer to the "Idempotent Invocation" section in [Feature Overview](/document/uAjLw4CM/ukTMukTMukTM/task-v2/tasklist/overview) .

 **Example value** : "daa2237f-8310-4707-a83b-52c8a81e0fb7"

 **Data validation rules** :

  * Length range: `10` characters ～ `100` characters

  
  
start

| 

start

| 

No

| 

Task start time (ms). Please refer to the "How to use start and due time?" section in [Feature Overview](/document/uAjLw4CM/ukTMukTMukTM/task-v2/tasklist/overview) .  
  
reminders

| 

reminder[]

| 

No

| 

Task reminders. To set reminders, you must also set the deadline for the task. A task can only set a maximum of 1 reminder.  
  
mode

| 

int

| 

No

| 

Task completion mode, 1: countersign tasks; 2: or-sign tasks

 **Example value** : 2

 **Default value** : `2`

 **Data validation rules** :

  * Value range: `1` ～ `2`

  
  
is_milestone

| 

boolean

| 

No

| 

Is it a milestone task

 **Example value** : false

 **Default value** : `false`  
  
custom_fields

| 

input_custom_field_value[]

| 

No

| 

Custom field values. One or multiple custom field values can be set at the same time as the task is created. The custom field to set the value must be associated with the tasklist to which the task is added (which is specified by `tasklist`), otherwise it cannot be set.

The value needs to be set to the corresponding field according to the field type.

  * When `type` is "number", the `number_value` field should be used to represent the value of number custom field;
  * When "type" is "member", the `member_value` field should be used to represent the value of member custom field;
  * When `type` is "datetime", `datetime_value` field should be used to represent the value of the datetime custom field.
  * When `type` is "single_select", the `single_select_value` field should be used to represent the value of single_select custom field.
  * When `type` is "multi_select", the `multi_select_value` field should be used to represent the value of multi_select custom field.

  
  
### Request example

Below is a standard code example. To customize the request parameters based on your specific use case, go to the , input the parameters, and you can copy the corresponding API code. 

cURL

Go SDK

Python SDK

Java SDK

Node SDK

Php - Guzzle

C# - Restsharp

More

1

2

3

4

5

6

7

8

9

10

11

package main

import (

"context"

"fmt"

"github.com/larksuite/

oapi-sdk-go/v3"

"github.com/larksuite/

oapi-sdk-go/v3/core"

"github.com/larksuite/

oapi-sdk-go/v3/service/task/v2"

)

// SDK 使用文档：https://open.

feishu.cn/document/uAjLw4CM/

ukTMukTMukTM/server-side-sdk/

## Response

### Response body

Parameter

Show sublists

| 

Type

| 

Description  
  
---|---|---  
  
code

| 

int

| 

Error codes, fail if not zero  
  
msg

| 

string

| 

Error descriptions  
  
data

| 

-

| 

-  
  
### Response body example

1

2

3

4

5

6

7

8

9

10

11

12

13

14

15

16

17

18

19

20

{

"code": 0,

"msg": "success",

"data": {

"task": {

"guid": "83912691-2e43-47fc-94a4-d512e03984fa",

"summary": "进行销售年中总结",

"description": "进行销售年中总结",

"due": {

"timestamp": "1675454764000",

"is_all_day": true

},

"reminders": [

{

"id": "10",

"relative_fire_minute": 30

}

],

"creator": {

"id": "ou_2cefb2f014f8d0c6c2d2eb7bafb0e54f",

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
400

| 

1470400

| 

The request parameters are wrong, such as not providing required fields, the title is too long, trying to set a reminder but not providing a deadline, etc.

| 

Refer to the returned error message for the specific error reason.  
  
404

| 

1470404

| 

The join list/group is set when the task is created, but the list/group does not exist.

| 

Refer to the returned error message for the specific error reason.  
  
500

| 

1470500

| 

Failed to create task.

| 

Internal server error. If there is a persistent error after retrying the call, you can contact support.  
  
403

| 

1470403

| 

Permission error. When the task was created, it was set to add a list, but there was no editable permission for the list.

| 

Check whether the calling identity has edit permission to the list to be added by the task. See [How is the list authenticated?] (/ssl: ttdoc/uAjLw4CM/ukTMukTMukTM/task-v2/faq)  
  
500

| 

1470422

| 

Concurrent api calls using the same client_token

| 

Do not invoke api concurrently with the same client_token.  
  
[Previous:Task Feature Overview](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/overview)[Next:Get Task Details](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/get)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=create&project=task&resource=task&version=v2)

Need help with a problem?

The contents of this article

Request

Request header

Query parameters

Request body

Request example

Response

Response body

Response body example

Error code

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=8c373c61-ebdd-41d9-99e8-af483ed64aa1&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=10805d64-163d-4d54-b858-6057c323d980&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Ftask-v2%2Ftask%2Fcreate&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=8c373c61-ebdd-41d9-99e8-af483ed64aa1&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=10805d64-163d-4d54-b858-6057c323d980&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Ftask-v2%2Ftask%2Fcreate&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
