---
title: View approval definitions
url: https://open.larksuite.com/document/server-docs/approval-v4/approval/get
section: server-api-approval
last_updated: Last updated on 2023-01-31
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

[Resource introduction](/document/server-docs/approval-v4/approval/overview-of-approval-resources)

[Create an approval definition](/document/server-docs/approval-v4/approval/create)

[View approval definitions](/document/server-docs/approval-v4/approval/get)

[Approval definition form control parameters](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/approval/approval-definition-form-control-parameters)

[Associate external options](/document/server-docs/approval-v4/approval/associate-external-options)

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

[Server API](/document/server-docs/getting-started/getting-started)[Approval](/document/server-docs/approval-v4/approval-overview)[Approval definition](/document/server-docs/approval-v4/approval/overview-of-approval-resources)

View approval definitions

# View approval definitions

Last updated on 2023-01-31

The contents of this article

Request

Request header

Path parameters

Query parameters

Response

Response body

Response body example

Error code

# View approval definitions

This API is used to get the details of an approval definition based on an Approval Code and create approval instance requests.[Try it](/api-explorer?from=op_doc&project=approval&version=v4&resource=approval&apiName=get)

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/approval/v4/approvals/:approval_code  
  
HTTP Method| 

GET  
  
Supported app types| 

Custom apps

Store apps  
  
Required scopes 

Enable any scope from the list

| 

View, create, update, and delete info of Approval app

Access Approval

View, create, update, and delete info in Approval definition  
  
Required field scopes | 

The response body of the API contains the following sensitive fields, and they will be returned only after corresponding scopes are added. If you do not need the fields, it is not recommended that you request the scopes.

Obtain user ID

Only custom apps  
  
### Request header

Parameter| Type| Required| Description  
---|---|---|---  
  
Authorization

| 

string

| 

Yes

| 

tenant_access_token

 **Value format** : "Bearer `access_token`"

 **Example value** : "Bearer t-7f1bcd13fc57d46bac21793a18e560"

[How to choose and get access token](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-choose-which-type-of-token-to-use)  
  
### Path parameters

Parameter

| 

Type

| 

Description  
  
---|---|---  
  
approval_code

| 

string

| 

Approval definition code

 **Example value** : "7C468A54-8745-2245-9675-08B7C63E7A85"  
  
### Query parameters

Parameter

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
locale

| 

string

| 

No

| 

Language optional

 **Example value** : "zh-CN"

 **Optional values are** :

  * `zh-CN`：Chinese

  * `en-US`：English

  * `ja-JP`：Japanese


  
  
with_admin_id

| 

boolean

| 

No

| 

Optional Whether to return a list of admin IDs with data permissions for the approval process

 **Example value** : false  
  
user_id_type

| 

string

| 

No

| 

User ID categories

 **Example value** : "open_id"

 **Optional values are** :

  * `open_id`：Identifies a user to an app. The same user has different Open IDs in different apps. [How to get Open ID](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-openid)

  * `union_id`：Identifies a user to a tenant that acts as a developer. A user has the same Union ID in apps developed by the same developer, and has different Union IDs in apps developed by different developers. A developer can use Union ID to link the same user's identities in multiple apps.[How to get Union ID](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-union-id)

  * `user_id`：Identifies a user to a tenant. The same user has different User IDs in different tenants. In one single tenant, a user has the same User ID in all apps （including store apps）. User ID is usually used to communicate user data between different apps. [How to get User ID](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-user-id)




 **Default value** : `open_id`

 **When the value is`user_id`, the following field scopes are required**:

Obtain user ID

Only custom apps  
  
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
  
 **Form field description**

Parameter| Type| Required| Description  
---|---|---|---  
form| String| Yes| JSON array, **widget information**  
∟id| String| Yes| Widget ID  
∟widget_default_value| String| Yes| Default Value of Widget  
∟custom_id| String| No| Custom widget ID  
∟default_value_type| String| Yes| Default Value Type of Widget  
∟name| String| Yes| Widget name  
∟type| String| Yes| Widget type  
∟enable_default_value| bool| Yes| Default Value Enabled or Not  
∟widget_default_value| String| Yes| Default Value of Widget  
∟default_value_type| String| Yes| Default Value Type of Widget  
∟display_condition| String| No| Control explicit and invisible conditions  
∟conditional| String| No|   
∟conditions| list| No|   
∟conditional| String| No| Multiple conditions are met at the same time  
∟expressions| list| No| Judgment rules  
∟source_widget| string| No| Condition value  
  
 **Widget information** :

Parameter| Type  
---|---  
Single-line text| input  
Multi-line text| textarea  
Number| number  
Amount| amount  
Date| date  
Date range| dateInterval  
Formula| formula  
Attachment| attachment/attachmentV2  
Image| image/imageV2  
Contact| contact  
Associate approval| connect  
Address| address  
Telephone| telephone  
Leave widgets| leaveGroup  
Overtime widgets| workGroup  
Shift swap widgets| shiftGroup  
Correction widgets| remedyGroup  
Business trip widgets| tripGroup  
Outing widgets| outGroup  
      
    
    {
    
        "id": "widget1",
    
        "custom_id": "user_name",
    
        "name": "Item application",
    
        "type": "input",
    
        "printable": true,
    
        "required":true
    
    }

Parameter| Type  
---|---  
Single option| radio/radioV2  
Multiple options| checkbox/checkboxV2  
      
    
    {
    
        "id": "widget1",
    
        "name": "Item application",
    
        "type": "radio",
    
        "printable": true,
    
        "required":true,
    
        "option": [
    
            {
    
                "text": "1",
    
                "value": "jxpsebqp-0"
    
            }
    
        ]
    
    }

Parameter| Type  
---|---  
Details| fieldList  
      
    
    {
    
     "id": "widget1",
    
     "name": "Item application",
    
     "type": "fieldList",
    
     "printable": true,
    
     "required": true,
    
     "option":{
    
     	"input_type": "LIST",
    
     	"print_type": "LIST"
    
     },
    
     "children":[
    
     	{
    
     	"id": "widget2",
    
     	"name": "Item name",
    
     	"type": "input"
    
     }
    
     ]
    
    }

Parameter| Type  
---|---  
telephone| telephone  
      
    
    {
    
        "id":"widget1",
    
        "name":"Item application",
    
        "type":"telephone",
    
        "printable": true,
    
        "required":true,
    
        "option":{
    
            "available_type": "FIXED_LINE_OR_MOBILE"
    
          }
    
    }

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

"approval_name": "Payment",

"status": "ACTIVE",

"form": "[{\"id\": \"widget1\", \"custom_id\": \"user_name\",\"name\": \"Item application\",\"type\": \"textarea\",\"printable\": true,\"required\": true}\"]",

"node_list": [

{

"name": "Approval",

"need_approver": true,

"node_id": "46e6d96cfa756980907209209ec03b64",

"custom_node_id": "46e6d96cfa756980907209209ec03b64",

"node_type": "AND",

"approver_chosen_multi": true,

"approver_chosen_range": [

{

"approver_range_type": 2,

"approver_range_ids": [

"ou_e03053f0541cecc3269d7a9dc34a0b21"

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
400

| 

1390001

| 

param is invalid

| 

Parameter error  
  
400

| 

1390002

| 

approval code not found

| 

Check that the review definition code is correct  
  
400

| 

1395001

| 

There have been some errors. Please try again later

| 

There was an error with the service, please try again later  
  
400

| 

1390016

| 

approval is deleted

| 

Check if the review definition exists  
  
[Previous:Create an approval definition](/document/server-docs/approval-v4/approval/create)[Next:Approval definition form control parameters](/document/uAjLw4CM/ukTMukTMukTM/reference/approval-v4/approval/approval-definition-form-control-parameters)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Request

Request header

Path parameters

Query parameters

Response

Response body

Response body example

Error code

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=e5dd78e9-2376-42ce-9066-3046f217846e&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=5a26a82f-eff6-4ca1-98c2-6192a506f007&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fapproval-v4%2Fapproval%2Fget&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=e5dd78e9-2376-42ce-9066-3046f217846e&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=5a26a82f-eff6-4ca1-98c2-6192a506f007&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fapproval-v4%2Fapproval%2Fget&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
