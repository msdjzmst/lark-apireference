---
title: Obtain single department information
url: https://open.larksuite.com/document/server-docs/contact-v3/department/get
section: server-api-organization
last_updated: Last updated on 2022-12-15
---



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Contacts](/document/server-docs/contact-v3/resources)[Department](/document/server-docs/contact-v3/department/field-overview)

Obtain single department information

# Obtain single department information

Last updated on 2022-12-15

The contents of this article

Request

Request header

Path parameters

Query parameters

Response

Response body

Response body example

Error code

# Obtain single department information

This API is used to obtain the information of a single department in contacts.[Try it](/api-explorer?from=op_doc&project=contact&version=v3&resource=department&apiName=get)

  * When using `tenant_access_token`, the app must have the contacts scope of the department to be queried. To obtain root department information, the app must have the all-staff contact scope.
  * When using `user_access_token`, you must have the visibility of the department to be queried. To obtain root department information, you must have the visibility of all employees.



## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/contact/v3/departments/:department_id  
  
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

Read contacts

Scope of older version  
  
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

or 

user_access_token

 **Value format** : "Bearer `access_token`"

 **Example value** : "Bearer u-7f1bcd13fc57d46bac21793a18e560"

[How to choose and get access token](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-choose-which-type-of-token-to-use)  
  
### Path parameters

Parameter

| 

Type

| 

Description  
  
---|---|---  
  
department_id

| 

string

| 

ID of the department to be obtained

For the description of different IDs and how to obtain them, see [Department ID Description](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/field-overview#23857fe0)

 **Example value** : "od-4e6ac4d14bcd5071a37a39de902c7141"

 **Data validation rules** :

  * Maximum length: `64` characters

  * Regular expression: `^[a-zA-Z0-9][a-zA-Z0-9_\-@.]{0,63}$`


  
  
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

 **Example value** : "open_department_id"

 **Optional values are** :

  * `department_id`：Identify the department with the custom department_id

  * `open_department_id`：Identify the department with open_department_id




 **Default value** : `open_department_id`  
  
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

"zh_cn": "Demo name",

"ja_jp": "Name",

"en_us": "Demo Name"

},

"parent_department_id": "D067",

"department_id": "D096",

"open_department_id": "Od-4e6ac4d14bcd5071a37a39de902c7141",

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

40001

| 

param error

| 

Parameter error.  
  
400

| 

43010

| 

big dept forbid recursion error

| 

Unable to query a superdepartment.  
  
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
  
400

| 

40008

| 

dept Info is null error

| 

Department information cannot be empty.  
  
401

| 

42008

| 

tenant id is invalid error

| 

Check whether the tenant is valid.  
  
400

| 

40015

| 

department not exist

| 

Department does not exist. Check whether the parameters are correct.  
  
[Previous:change department group to common group](/document/server-docs/contact-v3/department/unbind_department_chat)[Next:Obtain bulk department information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/batch)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=61dfeb56-e292-4672-9b2a-2f8bf9af927e&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=bab2aee7-0be1-4d18-89d9-ee8abc95d0d6&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcontact-v3%2Fdepartment%2Fget&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=61dfeb56-e292-4672-9b2a-2f8bf9af927e&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=bab2aee7-0be1-4d18-89d9-ee8abc95d0d6&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcontact-v3%2Fdepartment%2Fget&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
