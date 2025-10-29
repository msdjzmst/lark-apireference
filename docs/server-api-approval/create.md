---
title: Create an approval definition
url: https://open.larksuite.com/document/server-docs/approval-v4/approval/create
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

Create an approval definition

# Create an approval definition

Last updated on 2023-01-31

The contents of this article

Request

Request header

Query parameters

Request body

Request body example

Response

Response body

Response body example

Field description

viewers field description

Icon enumeration

Error code

# Create an approval definition

This API is used to create a simple approval definition, whose basic information, form and process can be specified. This API is not recommended for custom apps. Contact the administrator to create definitions in the Approval Admin if necessary.[Try it](/api-explorer?from=op_doc&project=approval&version=v4&resource=approval&apiName=create)

Please be cautious when calling the API. Created approval definitions cannot be disabled or deleted.

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/approval/v4/approvals  
  
HTTP Method| 

POST  
  
Supported app types| 

Custom apps

Store apps  
  
Required scopes 

Enable any scope from the list

| 

View, create, update, and delete info of Approval app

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
  
department_id_type

| 

string

| 

No

| 

The type of department ID used in this call

 **Example value** : "open_department_id"

 **Optional values are** :

  * `department_id`：Identify departments with custom department_id

  * `open_department_id`：Identify departments by open_department_id


  
  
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
  
approval_name

| 

string

| 

Yes

| 

Internationalized text key of the approval title. It starts with @i18n@ and has a minimum length of 9 characters.

 **Example value** : "@i18n@approval_name"  
  
approval_code

| 

string

| 

No

| 

If this is left empty, it indicates creating a new approval.

 **Example value** : "7C468A54-8745-2245-9675-08B7C63E7A85"  
  
description

| 

string

| 

No

| 

Internationalized text key of the approval description. It starts with @i18n@ and has a minimum length of 9 characters.

 **Example value** : "@i18n@description"  
  
viewers

| 

approval_create_viewers[]

| 

Yes

| 

Visible scope of Approval Frontend.

  1. When viewer_type is USER, viewer_user_id need to be filled in

  2. When viewer_type is DEPARTMENT,viewer_department_id need to be filled in

  3. When viewer_type is TENANT or NONE, viewer_user_id and viewer_department_id do not need to be filled in


  
  
form

| 

approval_form

| 

Yes

| 

Approval definition form.  
  
node_list

| 

approval_node[]

| 

Yes

| 

Approval definition nodes, which are listed as the map array. The start node should be the first element of the list and the end node should be the last element.  
  
settings

| 

approval_setting

| 

No

| 

Other settings of the approval definition.  
  
config

| 

approval_config

| 

No

| 

Approval definition configuration items, used to configure whether an approval definition can be modified by users in the Approval Admin.  
  
icon

| 

int

| 

No

| 

Approval icon enumeration. See the field description below for details. It defaults to 0.

 **Example value** : 0

 **Default value** : `0`  
  
i18n_resources

| 

i18n_resource[]

| 

Yes

| 

Internationalized text.  
  
process_manager_ids

| 

string[]

| 

No

| 

Process manager ids, fill in according to user_id_type

 **Example value** : ["1c5ea995"]  
  
### Request body example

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

"approval_name": "@i18n@approval_name",

"approval_code": "813718CE-F38D-45CA-A5C1-ACF4F564B526",

"viewers":[

{

"viewer_type":"TENANT",

"viewer_user_id":""

}

],

"form": {

"form_content": "[{\"id\":\"111\",\"name\":\"@i18n@event_name\",\"required\":true,\"type\":\"input\"},{\"id\":\"222\",\"name\":\"@i18n@time_interval\",\"required\":true,\"type\":\"dateInterval\",\"value\":{\"format\":\"YYYY-MM-DD hh:mm\",\"intervalAllowModify\":false}},{\"id\":\"333\",\"name\":\"@i18n@event_type\",\"type\":\"radioV2\",\"value\":[{\"key\":\"1\",\"text\":\"@i18n@recurrence_event\"},{\"key\":\"2\",\"text\":\"@i18n@single_event\"}]},{\"id\":\"444\",\"name\":\"@i18n@attende_count\",\"required\":true,\"type\":\"number\"},{\"id\":\"555\",\"name\":\"@i18n@apply_reason\",\"required\":true,\"type\":\"textarea\"}]"

},

"node_list": [{

"id": "START",

"privilege_field":{ 

"writable": ["111","222"],

"readable": ["111","222"]

}

},{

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

{

"code": 0,

"msg": "success",

"data": {

"approval_code": "81D31358-93AF-92D6-7425-01A5D67C4E71",

"approval_id": "7090754740375519252"

}

}

## Field description

### viewers field description

viewers field specifies who can initiate the approval from the frontend of the Approval app.

The viewers field is a list composed of multiple viewers. Each viewer is structured as follows:
    
    
    {
    
        "type":"TENANT",
    
        "user_id":"",
    
        "open_id":""
    
    }

The enum values of type are:

  * TENANT - Visible to all
  * NONE - Invisible to all
  * USER - Visible to specified users
  * DEPARTMENT - Visible to specified departments



>   1. When the type is USER, either user_id or open_id is required to specify the users to whom the approval is visible.
>   2. When the type is DEPARTMENT, the open_id of departments is required to specify the departments to which the approval is visible.
> 


 **approver and ccer field description**

The approver and ccer fields specify the approvers and copy senders respectively at an approval node. This field is a list of users, and the user is structured as follows:
    
    
    {
    
        "type":"Personal",
    
        "user_id":"",
    
        "open_id":""
    
    }

The enum values of type are:

  * Supervisor - Manager (bottom up)
  * SupervisorTopDown - Manager (top down)
  * DepartmentManager - Department supervisor (bottom up)
  * DepartmentManagerTopDown - Department supervisor (top down)
  * Personal - Specified member
  * Free - Selected by the initiator



>   1. When the type is Supervisor, SupervisorTopDown, DepartmentManager , or DepartmentManagerTopDown, their level should be specified in the user_id. For example, for approval by third-level managers from bottom up, user_id is 3.
>   2. When the type is Personal, either user_id or open_id is required to specify users.
>   3. When the approver is Free (selected by the initiator), neither user_id nor open_id is required. ccer does not support Free.
> 


 **form_content field description**

Form item's id and name should be specified. The id must not be duplicated and the name is the internationalized text key of the form name, which starts with @i18n@ and has a minimum length of 9 characters.You can set default values for the Input, Text Area, Radio V2, Contact, and Department widgets when you create the approval definition in Lark Approval.

  1. Short answer (input), paragraph (textarea), number (number), image (image), attachment (attachmentV2)


    
    
    {
    
        "id":"",
    
        "name":"",
    
        "type":"input",
    
        "required":true
    
    }

  2. Amount (amount)


    
    
    {
    
        "id":"",
    
        "name":"",
    
        "type":"amount",
    
        "required":true,
    
        "value":"CNY",
    
        "option":{ "currencyRange": ["CNY","USD"]
    
        }
    
    }

> value is the enum value of the amount widget, including:
> 
>   * CNY - Chinese yuan
>   * USD - United States dollar
>   * EUR - Euro
>   * JPY - Japanese yen
>   * CAD - Canadian dollar
>   * CHF - Swiss franc
>   * SGD - Singapore dollar
>   * AUD - Australian dollarKRW - South Korean won
>   * INR - Indian rupee
>   * TWD - New Taiwan dollar
>   * HKD - Hong Kong dollar
>   * MOP - Macanese pataca
>   * THB - Thai baht
>   * IDR - Indonesian rupiah
>   * PHP - Philippine peso
>   * MYR - Malaysian ringgit
> 


  3. Description text


    
    
    {
    
        "id":"",
    
        "name":"",
    
        "type":"text",
    
        "required":true,
    
        "value":"@i18n@text"
    
    }

> value is the internationalized text key of the description, which starts with @i18n@, and has a minimum length of 9 characters.

  4. Checkboxes (radioV2), multiple choice (checkboxV2)



Case 1: Common checkboxes/multiple choice
    
    
    {
    
        "id":"",
    
        "name":"",
    
        "type":"radioV2",
    
        "required":true,
    
        "value":[{"key":"1","text":"@i18n@choice1"},{"key":"2","text":"@i18n@choice2"}]
    
    }

Case 2: Checkboxes/multiple choice associated with external data sources:[Associate external options](/document/ukTMukTMukTM/uADM4QjLwADO04CMwgDN).
    
    
    {
    
        "id":"",
    
        "name":"",
    
        "type":"radioV2",
    
        "required":true,
    
        "value":[],
    
        "externalData":{
    
            "externalUrl":"https://www.xxx_bytedance.net/",
    
            "token":"t",
    
            "key":"k",
    
            "linkageConfigs":[
    
                {
    
                    "linkageWidgetID":"widget1",
    
                    "key":"linkageWidget1",
    
                    "value":"example"
    
                }
    
            ],
    
            "externalDataLinkage":true
    
        }
    
    }

> value is the key and text of each option. The key must not be duplicated, and the text starts with @i18n@ and has a minimum length of 9 characters.

  5. Date (date)


    
    
    {
    
        "id":"",
    
        "name":"",
    
        "type":"date",
    
        "required":true,
    
        "value": "YYYY-MM-DD"
    
    }

> value is the date format:
> 
>   * YYYY-MM-DD: MM-DD-YYYY
>   * YYYY-MM-DD a: MM-DD-YYYY AM/PM
>   * YYYY-MM-DD hh:mm: MM-DD-YYYY hh:mm
> 


  6. Associate (connect)


    
    
    {
    
        "id":"",
    
        "name":"",
    
        "type":"connect",
    
        "required":true,
    
        "value":["code1","code2"]
    
    }

> value is the code of associated approval definition.

  7. Contact (contact)


    
    
    {
    
        "id":"",
    
        "name":"",
    
        "type":"contact",
    
        "required":true,
    
        "value":{
    
            "ignore": true,
    
            "multi": false
    
          }
    
    }

> value is the configuration items of contact widget:
> 
>   * ignore: Whether "can select oneself" is not allowed. It defaults to false, indicating that the user themselves can also be selected.
>   * multi: Whether "can select more than one person" is not allowed. It defaults to false, not available
> 


  8. Address (address)


    
    
    {
    
        "id":"",
    
        "name":"",
    
        "type":"address",
    
        "required":true,
    
        "value":{
    
            "enableDetailAddress": false,
    
            "requiredDetailAddress": false,
    
            "preLocating": false
    
          }
    
    }

> value is the configuration items of address widget:
> 
>   * enableDetailAddress: Whether address details are enabled. It defaults to false.
>   * requiredDetailAddress: Whether address details are required or not. It defaults to false.
>   * preLocating: Whether auto-positioning is enabled. It defaults to false.
> 


  9. Date interval (dateInterval)


    
    
    {
    
        "id":"",
    
        "name":"",
    
        "type":"dateInterval",
    
        "required":true,
    
        "value":{
    
            "format": "YYYY-MM-DD",
    
            "intervalAllowModify": false,
    
          }
    
    }

> value is the configuration items of date interval widget:
> 
>   * format: Date format, which is the same as that of the date widget.
>   * intervalAllowModify: Whether the duration can be modified. It defaults to false.
> 


  10. telephone


    
    
    {
    
        "id":"",
    
        "name":"",
    
        "type":"telephone",
    
        "required":true,
    
        "option":{
    
            "availableType": "FIXED_LINE_OR_MOBILE"
    
          }
    
    }

> option indicates the configuration items of the Contact No
> 
>   * widget. availableType indicates the available types of contact numbers. Valid values are MOBILE, FIXED_LINE, and FIXED_LINE_OR_MOBILE.
> 


  11. Details fieldList


    
    
    {
    
        "id": "",
    
        "name": "",
    
        "type": "fieldList",
    
        "required": true,
    
        "value":
    
        [
    
            {
    
                "id": "",
    
                "name": "",
    
                "type": "input",
    
                "required": true
    
            }
    
        ],
    
        "option":
    
        {
    
            "inputType": "LIST",
    
            "printType": "LIST"
    
        }
    
    }

> option indicates the configuration items of the Details widget.
> 
>   * inputType：inputType indicates the format of input text. Valid values are LIST and FORM.
>   * printType: printType indicates the print format of the Details widget. Valid values are LIST and FORM.
> 


### Icon enumeration

The following are icons 0-24 from left to right and top to bottom.

![image.png](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/3815d7910d3d0c2671eea08f38aa80a9_eoxzGr2c1b.png)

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

1390003

| 

instance code not found

| 

Check that the review instance code is correct  
  
400

| 

1390004

| 

user_id or open_id not found

| 

Check user_id open_id correct  
  
403

| 

1390009

| 

no operation permission

| 

Check that the operation permissions are correct  
  
400

| 

1390013

| 

unsupported approval for free process

| 

Free flow not supported  
  
400

| 

1390015

| 

approval is not active

| 

Review definition is disabled, check if review definition is enabled  
  
400

| 

1395001

| 

There have been some errors. Please try again later

| 

There was an error with the service, please try again later  
  
[Previous:Resource introduction](/document/server-docs/approval-v4/approval/overview-of-approval-resources)[Next:View approval definitions](/document/server-docs/approval-v4/approval/get)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Request

Request header

Query parameters

Request body

Request body example

Response

Response body

Response body example

Field description

viewers field description

Icon enumeration

Error code

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=a1ab5d23-4dd3-4869-8a3c-e9587d0215e3&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=56ab316b-db8f-45d8-b9dc-71c58084ff9d&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fapproval-v4%2Fapproval%2Fcreate&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=a1ab5d23-4dd3-4869-8a3c-e9587d0215e3&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=56ab316b-db8f-45d8-b9dc-71c58084ff9d&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fapproval-v4%2Fapproval%2Fcreate&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
