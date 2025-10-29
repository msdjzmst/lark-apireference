---
title: Create a department
url: https://open.larksuite.com/document/server-docs/contact-v3/department/create
section: server-api-organization
last_updated: Last updated on 2024-04-23
---



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Contacts](/document/server-docs/contact-v3/resources)[Department](/document/server-docs/contact-v3/department/field-overview)

Create a department

# Create a department

Last updated on 2024-04-23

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

# Create a department

This API is used to create a department in contacts.[Try it](/api-explorer?from=op_doc&project=contact&version=v3&resource=department&apiName=create)

You can create departments only under departments within the app's contact scopes. If you need to create a sub-department under the root department, you must set the app's contact scope to "All members". Store apps have no scope to call this API.

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/contact/v3/departments  
  
HTTP Method| 

POST  
  
Supported app types| 

Only custom apps  
  
Required scopes | 

Update Contacts

Only custom apps  
  
Required field scopes | 

The response body of the API contains the following sensitive fields, and they will be returned only after corresponding scopes are added. If you do not need the fields, it is not recommended that you request the scopes.

Obtain department's organizational structure

Read Contacts as an app

Obtain department's basic information

Obtain user ID

Only custom apps

Access Contacts as an app

Scope of older version

Read contacts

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
  
user_id_type

| 

string

| 

No

| 

User ID categories

 **Example value** : "open_id"

 **Optional values are** :

 **Default value** : `open_id`

 **When the value is`user_id`, the following field scopes are required**:

Obtain user ID

Only custom apps  
  
department_id_type

| 

string

| 

No

| 

Type of department ID used in this call

Description of different IDs refers to [Department ID Description](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/field-overview#23857fe0)

 **Example value** : "open_department_id"

 **Optional values are** :

  * `department_id`：Identify the department with the custom department_id

  * `open_department_id`：Identify the department with open_department_id


  
  
client_token

| 

string

| 

No

| 

It is used to determine whether it is the same request idempotent to avoid repeated creation. String type, self-generated.

 **Example value** : "473469C7-AA6F-4DC5-B3DB-A3DC0DE3C83E"  
  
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
  
name

| 

string

| 

Yes

| 

Department name

 **Example value** : "DemoName"

 **Data validation rules** :

  * Minimum length: `1` characters

  
  
i18n_name

| 

department_i18n_name

| 

No

| 

Internationalized department name  
  
parent_department_id

| 

string

| 

Yes

| 

Parent department ID

  * This value is "0" for a root department.



 **Example value** : "D067"  
  
department_id

| 

string

| 

No

| 

Department's custom department ID

Note: In addition to meeting the regular rules, it cannot start with `od-` at the same time

 **Example value** : "D096"

 **Data validation rules** :

  * Maximum length: `64` characters

  * Regular expression: `^[a-zA-Z0-9][a-zA-Z0-9_\-@.]{0,63}$`


  
  
leader_user_id

| 

string

| 

No

| 

Department manager's user ID

 **Example value** : "ou_7dab8a3d3cdcc9da365777c7ad535d62"  
  
order

| 

string

| 

No

| 

Department order, i.e. the order in which the department is displayed among the departments at the same level.

 **Example value** : "100"  
  
unit_ids

| 

string[]

| 

No

| 

List of the department unit's custom IDs. Only one custom ID is supported currently.

 **Example value** : custom_unit_id  
  
create_group_chat

| 

boolean

| 

No

| 

Whether to create a department group. It defaults to false.

When creating a department group, the default group name is the department name, and the default group owner is the person in charge of the department

 **Example value** : false  
  
leaders

| 

departmentLeader[]

| 

No

| 

Head of department  
  
group_chat_employee_types

| 

int[]

| 

No

| 

Department group employee type restriction. [] When the list is empty, it means that there is no employee type. The type field can contain the following values, and supports multiple type values; if there are multiple values, separate them with ',' in English:

  1. Regular employees
  2. Intern
  3. Outsourcing
  4. Labor
  5. Consultant
  6. For other custom type fields, you can get the name of the tenant's custom employee type through the interface below, see [Get Personnel Type](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/employee_type_enum/list) .



 **Example value** : [1,2,3]  
  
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

"name": "DemoName",

"i18n_name": {

"zh_cn": "Demo名称",

"ja_jp": "デモ名",

"en_us": "Demo Name"

},

"parent_department_id": "D067",

"department_id": "D096",

"leader_user_id": "ou_7dab8a3d3cdcc9da365777c7ad535d62",

"order": "100",

"unit_ids": [

"custom_unit_id"

],

"create_group_chat": false,

"leaders": [

{

"leaderID": "ou_357368f98775f04bea02afc6b1d33478",

"leaderType": 1

}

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

"department": {

"name": "DemoName",

"i18n_name": {

"zh_cn": "Demo名称",

"ja_jp": "デモ名",

"en_us": "Demo Name"

},

"parent_department_id": "D067",

"department_id": "D096",

"open_department_id": "od-4e6ac4d14bcd5071a37a39de902c7141",

"leader_user_id": "ou_7dab8a3d3cdcc9da365777c7ad535d62",

"chat_id": "oc_5ad11d72b830411d72b836c20",

"order": "100",

"unit_ids": [

"custom_unit_id"

],

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
400

| 

43005

| 

duplicate order error

| 

The department order must be unique. Check the order and try again.  
  
400

| 

40018

| 

duplicate name error

| 

Under the same parent department, The department name must be unique. Check the name and try again.  
  
400

| 

43008

| 

custom dept id invalid error

| 

The custom department ID is invalid. It cannot start with "od-", cannot be "0", and cannot exceed 64 characters.  
  
400

| 

43013

| 

dept too many children error

| 

Too many sub-departments.  
  
400

| 

40003

| 

internal error

| 

Internal error. Please provide the X-Request-Id to our agent. [Contact support](https://applink.larksuite.com/client/helpdesk/open?id=6626260912531570952&extra=%7B%22channel%22:14,%22created_at%22:1614493146,%22scenario_id%22:6885151765134622721,%22signature%22:%22ca94c408b966dc1de2083e5bbcd418294c146e98%22%7D)  
  
403

| 

40004

| 

no dept authority error

| 

The department must be within the range of contacts data that the app can access. [Learn more](/document/ukTMukTMukTM/uETNz4SM1MjLxUzM/v3/guides/scope_authority)  
  
400

| 

40008

| 

dept Info is null error

| 

Department information cannot be empty.  
  
400

| 

40010

| 

chat id is invalid error

| 

Incorrect format of the department group ID  
  
403

| 

40014

| 

no parent dept authority error

| 

No access to the parent department(visible scope of organization).  
  
401

| 

43000

| 

dept has already exist error

| 

The department already exists.  
  
401

| 

40016

| 

dept name can not be nul error

| 

Department name cannot be empty.  
  
400

| 

42006

| 

user has resigned error

| 

The user has been terminated.  
  
400

| 

41012

| 

user id invalid error

| 

Invalid user ID.  
  
400

| 

40021

| 

no a same request error

| 

The two actions do not belong to the same request. Check whether the request value was changed.  
  
400

| 

43004

| 

illegal unit error

| 

Invalid department unit ID  
  
400

| 

43007

| 

duplicated department custom id error

| 

Duplicate department's custom ID in the company.  
  
403

| 

40004

| 

no dept authority error

| 

The department must be within the range of contacts data that the app can access. [Learn more](/document/ukTMukTMukTM/uETNz4SM1MjLxUzM/v3/guides/scope_authority)  
  
400

| 

44101

| 

miss parent department id error

| 

The request does not have parent department ID.  
  
400

| 

43017

| 

relate dept over limit

| 

Affiliates exceed limits  
  
400

| 

43018

| 

duplicate i18n name

| 

Duplicate i18n names  
  
400

| 

43019

| 

exceed dept max level

| 

More than department level  
  
400

| 

43021

| 

department chat not exist

| 

Department group does not exist  
  
400

| 

43022

| 

department name duplicate

| 

Department name duplicate  
  
400

| 

43023

| 

dept structure no permissione

| 

Organizational structure has no authority  
  
400

| 

43024

| 

dept structure tenant lock fail

| 

Department structure change Failed to acquire tenant lock  
  
400

| 

43025

| 

top department leader unjoined

| 

Users cannot become the person in charge of the enterprise without joining  
  
400

| 

43026

| 

employee type is not valid

| 

Please use the exact employee type  
  
[Previous:Overview](/document/server-docs/contact-v3/department/field-overview)[Next:Modify department information in part](/document/server-docs/contact-v3/department/patch)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=9e16187b-eb9e-4d3a-b1d8-1ed4c36ffd22&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=9708dd43-0b26-4e43-9bc7-ff3c437990ba&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcontact-v3%2Fdepartment%2Fcreate&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=9e16187b-eb9e-4d3a-b1d8-1ed4c36ffd22&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=9708dd43-0b26-4e43-9bc7-ff3c437990ba&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcontact-v3%2Fdepartment%2Fcreate&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
