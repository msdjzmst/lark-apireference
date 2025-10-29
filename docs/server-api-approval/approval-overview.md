---
title: Overview
url: https://open.larksuite.com/document/server-docs/approval-v4/approval-overview
section: server-api-approval
last_updated: Last updated on 2024-01-30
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

[Overview](/document/server-docs/approval-v4/approval-overview)

[FAQs](/document/server-docs/approval-v4/approval-related-faqs)

Access guide

Approval definition

Approval instances

Approval tasks

Native approval document

Native approval comments

Third-party approval definition

Third-party approval instances

Third-party approval tasks

Approval Bot messages

Approval search

Approval Events

Approval（history version）

[Approval Error Code](/document/server-docs/approval-v4/approval-error-code)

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

[Server API](/document/server-docs/getting-started/getting-started)[Approval](/document/server-docs/approval-v4/approval-overview)

Overview

# Overview

Last updated on 2024-01-30

The contents of this article

Services

How to integrate

Development tutorial

Resources

Resource：Approval

Resource：Instance

Resource：Task

Resource：Comment

Resource：External Approval

Resource：External Instance

Resource：Exteranl Task

# Overview

## Services

Lark Approval By providing a one-stop, efficient approval solution, it helps enterprises solve various approval problems and easily unlocks an efficient and pleasant approver experience. Lark Approval can quickly establish internal approval processes for enterprises, such as leave, business trips, etc. The approval open interface can query and create approval instances, which can be used for the original platform of enterprises to get through with approval. We provide a series of safe and reliable APIs to facilitate your operation of approval information. Through the approval API, you can realize various functions, such as:

  * Lark native approval integration
  * Third-party approval integration
  * Lark Store app integration



### How to integrate

Number

| 

Steps

| 

Introduction  
  
---|---|---  
  
1

| 

Create an app

| 

  * For creating a custom app, see [Custom app development process](/document/home/introduction-to-custom-app-development/self-built-application-development-process).
  * For creating a store app, see[evelop and publish store apps](/document/uMzNwEjLzcDMx4yM3ATM/uYzNwEjL2cDMx4iN3ATM).

  
  
2

| 

evelop and publish store apps

| 

Before calling APIs, you need to obtain the access token and enable corresponding permission scopes. For details, refer to [How to call server-side APIs](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM).  
  
3

| 

Listen events and obtain changes in Contacts.

| 

You need to apply for relevant permission scope before listening on events. For details, see，[Event subscription overview](/document/ukTMukTMukTM/ugDNyUjL4QjM14CO0ITN).  
  
### Development tutorial

Tutorial name

| 

Outline  
  
---|---  
  
[Quickly develop three-party approvals](/document/home/quickly-develop-three-party-approvals/introduction)![](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/bfa904a141993b5b8cdb5f2242c2eaa8_MG6K8mOOmj.jpeg?height=600&lazyload=true&width=1128)

| 

  1. [Introduction](/document/home/quickly-develop-three-party-approvals/introduction)
  2. [Prep work](/document/home/quickly-develop-three-party-approvals/prep-work)
  3. [Creating applications and requesting permissions](/document/home/quickly-develop-three-party-approvals/creating-applications-and-requesting-permissions)
  4. [Get access token](/document/home/quickly-develop-three-party-approvals/get-access-token)
  5. [Create and Update three-party Approval Definitions](/document/home/quickly-develop-three-party-approvals/create-and-update-three-party-approval-definitions)
  6. [Three-party approval instance synchronization](/document/home/quickly-develop-three-party-approvals/three-party-approval-instance-synchronization)
  7. [Send and update approval bot messages](/document/home/quickly-develop-three-party-approvals/send-and-update-approval-bot-messages)
  8. [Three-party Expedited Approval](/document/home/quickly-develop-three-party-approvals/three-party-expedited-approval)
  9. [Three-Party Approval Example Verification](/document/home/quickly-develop-three-party-approvals/three-party-approval-example-verification)

  
  
## Resources

The following table describes different resources.：

Resource

| 

Resource definition  
  
---|---  
  
[Approval](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/approval/overview-of-approval-resources)

| 

A single approval flow is composed of forms and approval processes. After you create an approval, employees can fill in widget values when initiating an approval to form an [instance](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/instance/overview-approval-instance)。  
  
[Instance](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/instance/overview-approval-instance)

| 

The object generated when an employee initiates an approval. It includes more than one [task](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/task/introduction)  
  
[Task](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/task/introduction)

| 

An approval task can't exist alone without an approval node. Each approval node may include one or more approval tasks. The approvers of the current approval node are specified in each task. If the current node includes no more than one approver, there are multiple approval tasks, each of which corresponds to a specific approver.  
  
[Comment](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/instance-comment/overview)

| 

Comments or comment responses made by employees in approval instances.  
  
[File](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/file/overview)

| 

When there is a picture or attachment control in the review form, the developer needs to upload the file to the review system through the review upload file interface before creating the review instance.  
  
[External approval](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/external_approval/overview)

| 

Approval definition is the description of an approval, including the approval title, icon, description, group, and other basic information.The three parties will create and synchronize [three-party approval instances](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/external_instance/overview)  
  
[External instance](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/external_instance/overview)

| 

The approval flow generated when an employee initiates an approval. Includes information such as multiple approval tasks, approval cc, etc  
  
[External task](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/external_task/overview)

| 

Each approval operation of the approver corresponds to an approval task  
  
Below are details for fields, methods and events of each resource.

### Resource：Approval

View [ Resource fields and examples.](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/approval/overview-of-approval-resources)

#### Methods

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Required scopes | | 

**[Access token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)**  
  
---|---|---|---|---  
  
[ create approval definition](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/approval/create)

`POST` /open-apis/approval/v4/approval

| 

View, create, update, and delete info of Approval app

| 

tenant_access_token  
  
[Obtain Single Approval Form](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/approval/get)

`GET` /open-apis/approval/v4/approvals/:approval_code

| 

Access Approval

| 

tenant_access_token  
  
[subscribe approval event](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/approval/subscribe)

`POST` /open-apis/approval/v4/:approval_code/subscribe

| 

View, create, update, and delete info of Approval app

| 

tenant_access_token  
  
[Cancel a Subscription to an Approvals Event](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/approval/unsubscribe)

`POST` /open-apis/approval/v4/:approval_code/unsubscribe

| 

View, create, update, and delete info of Approval app

| 

tenant_access_token  
  
### Resource：Instance

View [Resource fields and examples](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/instance/overview-approval-instance)

#### Methods

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Required scopes| | 

 **[Access token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)**  
  
---|---|---|---|---  
  
[ Create Approval Instance](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/instance/create)

`POST` /open-apis/approval/v4/instances

| 

View, create, update, and delete info of Approval app

| 

tenant_access_token  
  
[Batch Obtain Approval Instance ID](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/instance/list)

`GET` /open-apis/approval/v4/instances

| 

Access Approval

| 

tenant_access_token  
  
[Obtain Single Approval Instance Details](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/instance/get)

`GET` /open-apis/approval/v4/instances/:instance_id

| 

Access Approval

| 

tenant_access_token  
  
[CC Instance](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/instance/cc)

`POST` /open-apis/approval/v4/instances/cc

| 

Access Approval

| 

tenant_access_token  
  
[Approval Instance Cancel](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/instance/cancel)

`POST` /open-apis/approval/v4/instances/cancel

| 

Access Approval

| 

tenant_access_token  
  
[Approval Preview](/document/ukTMukTMukTM/ukTM5UjL5ETO14SOxkTN/approval-preview)

`POST` /open-apis/approval/v4/instances/preview

| 

Access Approval

| 

tenant_access_token  
  
#### Event list

| 

 **[event](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM)**

|  Required scopes| | 

 **Trigger time**  
  
---|---|---|---|---  
  
[ Approval Update](/document/ukTMukTMukTM/uIDO24iM4YjLygjN/event/custom-approval-event)

| 

Access Approval

| 

When the "approval" definition is updated  
  
[Instance Update](/document/ukTMukTMukTM/ugDNyUjL4QjM14CO0ITN)

| 

Access Approval

| 

When the “approval” instance status change  
  
[Task Update](/document/ukTMukTMukTM/ugDNyUjL4QjM14CO0ITN)

| 

Access Approval

| 

When the “approval” task status change  
  
[Approval for leave](/document/ukTMukTMukTM/uIDO24iM4YjLygjN/event/leave)

| 

Access Approval

| 

If the form of the "Approval" app contains the leave widgets, this event will be triggered after the form is approved  
  
[Approval for overtime](/document/ukTMukTMukTM/uIDO24iM4YjLygjN/event/overtime)

| 

Access Approval

| 

If the form of the "Approval" app contains the overtime widgets, this event will be triggered after the form is approved  
  
[Approval for shift swap](/document/ukTMukTMukTM/uIDO24iM4YjLygjN/event/shift-change)

| 

Access Approval

| 

This event is triggered after the shift swap application is approved  
  
[Correction Approval](/document/ukTMukTMukTM/uIDO24iM4YjLygjN/event/attendance-record-correction)

| 

Access Approval

| 

This event is triggered after the correction application is approved. You can submit an correction application in the "Attendance" app  
  
[Approval for business trip](/document/ukTMukTMukTM/uIDO24iM4YjLygjN/event/business-trip)

| 

Access Approval

| 

If the form of the "Approval" app contains the business trip widgets, this event will be triggered after the form is approved  
  
[Offsite approval ](/document/ukTMukTMukTM/uIDO24iM4YjLygjN/event/out-of-office)

| 

Access Approval

| 

If the form of the "Approval" app contains the offsite widgets, this event will be triggered after the form is approved  
  
### Resource：Task

View [Resource fields and examples](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/task/introduction)

#### Methods

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Required scopes| | 

 **[Access token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)**  
  
---|---|---|---|---  
  
[ Approval Task Approve](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/task/approve)

`POST` /open-apis/approval/v4/tasks/approve

| 

Access Approval

| 

tenant_access_token  
  
[Approval Task Reject](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/task/reject)

`POST` /open-apis/approval/v4/tasks/reject

| 

Access Approval

| 

tenant_access_token  
  
[ Approval Task Transfer](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/task/transfer)

`POST` /open-apis/approval/v4/tasks/transfer

| 

Access Approval

| 

tenant_access_token  
  
[Approval Task Return](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/instance/specified_rollback)

`POST` /open-apis/approval/v4/tasks/specified_rollback

| 

Access Approval

| 

tenant_access_token  
  
[ Approval Task AddSign](/document/ukTMukTMukTM/ukTM5UjL5ETO14SOxkTN/approval-task-addsign)

`POST` /open-apis/approval/v4/tasks/add_sign

| 

Access Approval

| 

tenant_access_token  
  
### Resource：Comment

View [Resource fields and examples](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/instance-comment/overview)

#### Methods

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Required scopes| | 

 **[Access token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)**  
  
---|---|---|---|---  
  
[ Create Comment](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/instance-comment/create)

`POST` /open-apis/approval/v4/instances/:instance_id/comments

| 

View, create, update, and delete info of Approval app

| 

tenant_access_token  
  
[Obtain comment](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/instance-comment/list)

`GET` /open-apis/approval/v4/instances/:instance_id/comments

| 

View, create, update, and delete info of Approval app

Access Approval

| 

tenant_access_token  
  
[Delete Comment](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/instance-comment/delete)

`DELETE` /open-apis/approval/v4/instances/:instance_id/comments/:comment_id

| 

View, create, update, and delete info of Approval app

| 

tenant_access_token  
  
[Clear Comment](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/instance-comment/remove)

`POST` /open-apis/approval/v4/instances/:instance_id/comments/remove

| 

View, create, update, and delete info of Approval app

| 

tenant_access_token  
  
### Resource：External Approval

View [Resource fields and examples](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/external_approval/overview)

#### Methods

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Required scopes| | 

 **[Access token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)**  
  
---|---|---|---|---  
  
[ External Approval Create](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/external_approval/create)

`POST` /open-apis/approval/v4/external_approvals

| 

View, create, update, and delete info of Approval app

| 

tenant_access_token  
  
### Resource：External Instance

View [Resource fields and examples](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/external_instance/overview)

#### Methods

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Required scopes| | 

 **[Access token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)**  
  
---|---|---|---|---  
  
[ External Approval Instance Create](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/external_instance/create)

`POST` /open-apis/approval/v4/external_instances

| 

View, create, update, and delete info of Approval app

| 

tenant_access_token  
  
[External Approval Instance Check](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/external_instance/check)

`POST` /open-apis/approval/v4/external_instances/check

| 

Access Approval

| 

tenant_access_token  
  
### Resource：Exteranl Task

View [Resource fields and examples](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/external_task/overview)

#### Methods

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Required scopes| | 

 **[Access token](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)**  
  
---|---|---|---|---  
  
[ Get Third-party Approval Task Status](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/external_task/list)

`GET` /open-apis/approval/v4/external_tasks

| 

Access Approval

| 

tenant_access_token  
  
[Previous:Notify Approval Status Update](/document/server-docs/attendance-v1/Attendance//task/notify-approval-status-update)[Next:FAQs](/document/server-docs/approval-v4/approval-related-faqs)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Services

How to integrate

Development tutorial

Resources

Resource：Approval

Resource：Instance

Resource：Task

Resource：Comment

Resource：External Approval

Resource：External Instance

Resource：Exteranl Task

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=b02d0323-321f-4038-9546-b2e3b2de8ca9&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=fe5313a8-82e8-487f-a0da-7db6189e2548&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fapproval-v4%2Fapproval-overview&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=b02d0323-321f-4038-9546-b2e3b2de8ca9&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=fe5313a8-82e8-487f-a0da-7db6189e2548&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fapproval-v4%2Fapproval-overview&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
