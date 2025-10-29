---
title: Add reminders to task
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/add_reminders
section: server-api-tasks
last_updated: Last updated on 2023-11-09
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&project=task&version=v2&resource=task&apiName=add_reminders)[Developer tutorials](/document/home/course)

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

Add reminders to task

# Add reminders to task

Last updated on 2023-11-09

The contents of this article

Request

Request header

Path parameters

Query parameters

Request body

Request example

Response

Response body

Response body example

Error code

# Add Task Reminder

Add a reminder for a task. A reminder is a moment calculated based on the task due time. In order to set a reminder, the task must first have a due. You can set the due when [Create Task](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/create), or by [Update Task](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/patch) set a deadline.

At present, a task can only set 1 reminder. But the form of the interface can be expanded to support multiple reminders for a task in the future.

If the current task already has a reminder, to update the settings of the reminder, you need to call the [Remove Task Reminder](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/remove_reminders) api to remove the original reminder. Then call this interface to add reminders.

Try It

Requires edit permission for the task. Please refer to the "How are Tasks Authorized?" section in [Task Features Overview](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/overview).

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/task/v2/tasks/:task_guid/add_reminders  
  
HTTP Method| 

POST  
  
Rate Limit| 

[100 per minute](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN)  
  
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
  
### Path parameters

Parameter

| 

Type

| 

Description  
  
---|---|---  
  
task_guid

| 

string

| 

GUID of task to add reminder

 **Example value** : "d300a75f-c56a-4be9-80d1-e47653028ceb"

 **Data validation rules** :

  * Maximum length: `100` characters

  
  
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
  
reminders

| 

reminder[]

| 

Yes

| 

Task reminder list. Currently only 1 reminder is supported per task.

 **Data validation rules** :

  * Length range: `1` ～ `1`

  
  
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

"msg": "Success",

"data": {

"task": {

"guid": "83912691-2E43-47fc-94a4-d512e03984fa",

"summary": "Conduct a mid-year sales summary",

"description": "Conduct a mid-year sales summary",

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
  
404

| 

1470404

| 

Task data does not exist or has been deleted.

| 

Confirm that the task data you want to access exists or has been deleted.  
  
400

| 

1470400

| 

Request parameter error, such as setting relative_fire_minute to a negative number.

| 

The reason for the error is shown in the returned msg prompt.  
  
500

| 

1470500

| 

Server error.

| 

Try retrying the call. If it continues to fail, please contact support for feedback.  
  
400

| 

1470613

| 

Task has a reminder.

| 

You need to call the [Remove Task Reminder](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/remove_reminders) to remove the original reminder. Then call this api to add reminders.  
  
403

| 

1470403

| 

Missing task edit permission.

| 

Check whether the calling identity has task edit permission. Please refer to the "How are Tasks Authorized?" section in [Task Features Overview](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/overview).  
  
[Previous:Remove task from tasklist](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/remove_tasklist)[Next:Remove task reminders](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/remove_reminders)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=add_reminders&project=task&resource=task&version=v2)

Need help with a problem?

The contents of this article

Request

Request header

Path parameters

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=5b6d91f4-2dfa-4462-80de-d17b7637cf23&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=8fdd45ea-2a36-41e4-bb91-c413de4510f2&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Ftask-v2%2Ftask%2Fadd_reminders&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=5b6d91f4-2dfa-4462-80de-d17b7637cf23&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=8fdd45ea-2a36-41e4-bb91-c413de4510f2&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Ftask-v2%2Ftask%2Fadd_reminders&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
