---
title: change department group to common group
url: https://open.larksuite.com/document/server-docs/contact-v3/department/unbind_department_chat
section: server-api-organization
last_updated: Last updated on 2023-05-12
---



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Contacts](/document/server-docs/contact-v3/resources)[Department](/document/server-docs/contact-v3/department/field-overview)

change department group to common group

# change department group to common group

Last updated on 2023-05-12

The contents of this article

Request

Request header

Query parameters

Request body

Request body example

Response

Response body

Response body example

Error code

# Change department group to common group

Use this api to change department group to common group.[Try it](/api-explorer?from=op_doc&project=contact&version=v3&resource=department&apiName=unbind_department_chat)

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/contact/v3/departments/unbind_department_chat  
  
HTTP Method| 

POST  
  
Supported app types| 

Only custom apps  
  
Required scopes | 

Update Contacts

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

[Learn more about obtaining and using access_token.](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)  
  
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

  * `department_id`：Identify the department with a custom department_id

  * `open_department_id`：Identify the department with open_department_id


  
  
### Request body

Parameter

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
department_id

| 

string

| 

Yes

| 

ID of the parent department

 **Example value** : "od-4e6ac4d14bcd5071a37a39de902c7141"  
  
### Request body example

1

2

3

{

"department_id": "od-4e6ac4d14bcd5071a37a39de902c7141"

}

## Response

### Response body

Parameter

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

{

"code": 0,

"msg": "success",

"data": {

}

}

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
400

| 

40002

| 

process root dept error

| 

Root departments cannot deleted.  
  
400

| 

40003

| 

internal error

| 

Internal error. Please provide the X-Request-Id to our agent. [Contact support](https://applink.larksuite.com/client/helpdesk/open?id  
  
403

| 

40004

| 

no dept authority error

| 

The department must be within the range of contacts data that the app can access. [Learn more](/document/ukTMukTMukTM/uETNz4SM1MjLxUzM/v3/guides/scope_authority)  
  
403

| 

40020

| 

department do not has a chat error

| 

The department do no has a department group.  
  
[Previous:Update DepartmentID](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/update_department_id)[Next:Obtain single department information](/document/server-docs/contact-v3/department/get)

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

Error code

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=9f8ddb0c-3832-43f6-8215-adb71c4b7e30&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=436dd056-f7c4-46f5-b150-a624ccee4072&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcontact-v3%2Fdepartment%2Funbind_department_chat&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=9f8ddb0c-3832-43f6-8215-adb71c4b7e30&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=436dd056-f7c4-46f5-b150-a624ccee4072&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcontact-v3%2Fdepartment%2Funbind_department_chat&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
