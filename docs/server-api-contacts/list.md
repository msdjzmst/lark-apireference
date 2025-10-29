---
title: Fetch Workforce Type
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/employee_type_enum/list
section: server-api-contacts
last_updated: Last updated on 2022-03-09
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

[Contacts overview](/document/server-docs/contact-v3/resources)

[FAQ](/document/server-docs/contact-v3/faq)

Contact Scope

User

User group

Custom user fields

Workforce type

[Overview](/document/server-docs/contact-v3/employee_type_enum/overview)

[Create Workforce Type](/document/server-docs/contact-v3/employee_type_enum/create)

[Update Workforce Type](/document/server-docs/contact-v3/employee_type_enum/update)

[Fetch Workforce Type](/document/server-docs/contact-v3/employee_type_enum/list)

[Delete Workforce Type](/document/server-docs/contact-v3/employee_type_enum/delete)

Events

Department

role

role member

[Contact Scope Description](/document/server-docs/contact-v3/scope_authority)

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

[Server API](/document/server-docs/getting-started/getting-started)[Contacts](/document/server-docs/contact-v3/resources)[Workforce type](/document/server-docs/contact-v3/employee_type_enum/overview)

Fetch Workforce Type

# Fetch Workforce Type

Last updated on 2022-03-09

The contents of this article

Request

Request header

Query parameters

Response

Response body

Response body example

# Query the workforce type

This API is used to obtain an employee's workforce type.[Try it](/api-explorer?from=op_doc&project=contact&version=v3&resource=employee_type_enum&apiName=list)

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/contact/v3/employee_type_enums  
  
HTTP Method| 

GET  
  
Supported app types| 

Custom apps

Store apps  
  
Required scopes 

Enable any scope from the list

| 

Read Contacts as an app

Access Contacts as an app

Scope of older version  
  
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

[Learn more about obtaining and using access_token.](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)  
  
### Query parameters

Parameter

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
page_token

| 

string

| 

No

| 

Page identifier. It is not filled in the first request, indicating traversal from the beginning; when there will be more groups, the new page_token will be returned at the same time, and the next traversal can use the page_token to get more groups

 **Example value** : "3"  
  
page_size

| 

int

| 

No

| 

Page size

 **Example value** : 10

 **Data validation rules** :

  * Maximum value: `100`

  
  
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

"items": [

{

"enum_id": "exGeIjow7zIqWMy+ONkFxA

contact.v3.type.i18n_content.prop.value.string.example=$$$Expert",

"enum_value": "2",

"content": "Expert",

"enum_type": 2,

"enum_status": 1,

"i18n_content": [

{

"locale": "zh_cn",

"value": "Expert"

}

]

[Previous:Update Workforce Type](/document/server-docs/contact-v3/employee_type_enum/update)[Next:Delete Workforce Type](/document/server-docs/contact-v3/employee_type_enum/delete)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Request

Request header

Query parameters

Response

Response body

Response body example

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=b0861f62-d81a-4cf5-8664-701bcdf07399&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=23a31da0-fde4-4fc4-a52a-d36ef63e7a25&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fcontact-v3%2Femployee_type_enum%2Flist&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=b0861f62-d81a-4cf5-8664-701bcdf07399&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=23a31da0-fde4-4fc4-a52a-d36ef63e7a25&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fcontact-v3%2Femployee_type_enum%2Flist&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
