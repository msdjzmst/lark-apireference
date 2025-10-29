---
title: List tasks
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/list
section: server-api-tasks
last_updated: Last updated on 2023-11-09
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&project=task&version=v2&resource=task&apiName=list)[Developer tutorials](/document/home/course)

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

List tasks

# List tasks

Last updated on 2023-11-09

The contents of this article

Request

Request header

Query parameters

Request example

Response

Response body

Response body example

Error code

# List Tasks

List all tasks of a specific type based on the calling identity. Paging is supported.

Currently, only tasks of "my_tasks" are supported. The returned task data is in the order in which the tasks are list by "custom" order in the "Owned" in Task Center.

Try It

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/task/v2/tasks  
  
HTTP Method| 

GET  
  
Rate Limit| 

[1000 per minute、50 per second](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN)  
  
Supported app types| 

Custom apps

Store apps  
  
Billing type| 

Basic API  
  
Required scopes 

Enable any scope from the list

| 

View task details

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

user_access_token

Call the API on behalf of the logged-in user. The range of readable and writable data is determined by the user's data access range. Refer to [Get user_access_token](/document/uAjLw4CM/ukTMukTMukTM/authentication-management/access-token/get-user-access-token).

 **Value format** : "Bearer `access_token`"

 **Example value** : "Bearer u-cjz1eKCEx289x1TXEiQJqAh5171B4gDHPq00l0GE1234"  
  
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
  
page_size

| 

int

| 

No

| 

Number of tasks per page

 **Example value** : 50

 **Default value** : `50`

 **Data validation rules** :

  * Value range: `1` ～ `100`

  
  
page_token

| 

string

| 

No

| 

Page identifier. It is not filled in the first request, indicating traversal from the beginning; when there will be more groups, the new page_token will be returned at the same time, and the next traversal can use the page_token to get more groups

 **Example value** : "aWQ9NzEwMjMzMjMxMDE="  
  
completed

| 

boolean

| 

No

| 

Whether or not to filter by task completion. Filling in true means only completed tasks are listed; filling in false means only uncompleted tasks are listed. Fill in means no filtering.

 **Example value** : true  
  
type

| 

string

| 

No

| 

The type of column task currently only supports "my_tasks", that is, "Owned" tasks.

 **Example value** : "my_tasks"

 **Default value** : `my_tasks`  
  
user_id_type

| 

string

| 

No

| 

User ID categories

 **Example value** : "open_id"

 **Default value** : `open_id`  
  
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

"items": [

{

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

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
400

| 

1470400

| 

Incorrect request parameters, such as page_size fill in negative numbers.

| 

The reason for the error is shown in the returned msg.  
  
500

| 

1470500

| 

Server error.

| 

Try retrying the call. If it continues to fail, please contact support for feedback.  
  
[Previous:Remove members from task](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/remove_members)[Next:List tasklists of task](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/tasklists)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=list&project=task&resource=task&version=v2)

Need help with a problem?

The contents of this article

Request

Request header

Query parameters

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=641e4a12-8480-48ad-82bc-642246b0cb64&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=3757f884-3fd8-4ef1-a833-bff15974fdf8&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Ftask-v2%2Ftask%2Flist&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=641e4a12-8480-48ad-82bc-642246b0cb64&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=3757f884-3fd8-4ef1-a833-bff15974fdf8&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Ftask-v2%2Ftask%2Flist&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
