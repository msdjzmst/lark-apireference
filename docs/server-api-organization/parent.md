---
title: Obtain parent department information
url: https://open.larksuite.com/document/server-docs/contact-v3/department/parent
section: server-api-organization
last_updated: Last updated on 2023-05-12
---



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Contacts](/document/server-docs/contact-v3/resources)[Department](/document/server-docs/contact-v3/department/field-overview)

Obtain parent department information

# Obtain parent department information

Last updated on 2023-05-12

The contents of this article

Request

Request header

Query parameters

Response

Response body

Response body example

Error code

# Obtain parent department information

This API is used to recursively obtain the information of parent departments, and return the list of the information of parent departments within the permission scope from child departments to parent departments.[Try it](/api-explorer?from=op_doc&project=contact&version=v3&resource=department&apiName=parent)

When `tenant_access_token` is used, this API only returns the information of parent departments within the visible scope.For example, for Departments A>>B>>C>>D (A has the highest level), if the contact scope is Department B, querying parent departments of department D will return Department B and Department C.When user_access_token is used, this API only returns the information of parent departments visible to the user.

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/contact/v3/departments/parent  
  
HTTP Method| 

GET  
  
Supported app types| 

Custom apps

Store apps  
  
Required scopes 

Enable any scope from the list

| 

Read Contacts as an app

Obtain department's organizational structure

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


  
  
department_id

| 

string

| 

Yes

| 

Department ID

 **Example value** : "od-4e6ac4d14bcd5071a37a39de902c7141"  
  
page_token

| 

string

| 

No

| 

Page identifier. It is not filled in the first request, indicating traversal from the beginning; when there will be more groups, the new page_token will be returned at the same time, and the next traversal can use the page_token to get more groups

 **Example value** : "AQD9/Rn9eij9Pm39ED40/RD/cIFmu77WxpxPB/2oHfQLZ%2BG8JG6tK7%2BZnHiT7COhD2hMSICh/eBl7cpzU6JEC3J7COKNe4jrQ8ExwBCR"  
  
page_size

| 

int

| 

No

| 

Page size

 **Example value** : 10

 **Default value** : `20`

 **Data validation rules** :

  * Maximum value: `50`

  
  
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

"has_more": true,

"page_token": "AQD9/Rn9eij9Pm39ED40/RD/cIFmu77WxpxPB/2oHfQLZ%2BG8JG6tK7%2BZnHiT7COhD2hMSICh/eBl7cpzU6JEC3J7COKNe4jrQ8ExwBCR",

"items": [

{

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

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
409

| 

43001

| 

dept unit repeat error

| 

Department unit ID conflicts.  
  
409

| 

43002

| 

dept unit is still using error

| 

The unit ID of the department already exists.  
  
409

| 

43003

| 

multi dept unit error

| 

Multiple department unit IDs exist.  
  
400

| 

43004

| 

illegal unit error

| 

Invalid department unit ID  
  
400

| 

43005

| 

duplicate order error

| 

The department order must be unique. Check the order and try again.  
  
400

| 

40001

| 

param error

| 

Parameter error.  
  
400

| 

43007

| 

duplicated department custom id error

| 

Duplicate department's custom ID in the company.  
  
400

| 

43008

| 

custom dept id invalid error

| 

The custom department ID is invalid. It cannot start with "od-", cannot be "0", and cannot exceed 64 characters.  
  
400

| 

43009

| 

exceed update custom dept limit error

| 

Your custom department ID quota has been used up.  
  
400

| 

43010

| 

big dept forbid recursion error

| 

Unable to query a superdepartment.  
  
400

| 

43013

| 

dept too many children error

| 

Too many sub-departments.  
  
400

| 

43011

| 

delete has member dept error

| 

The department to be deleted cannot contain any user. Check whether there is any user in the department.  
  
400

| 

43012

| 

delete has sub dept department error

| 

The department to be deleted cannot contain any sub-department. Check whether there is any sub-department in the department.  
  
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
  
400

| 

40011

| 

page size is invalid

| 

The page size is between 1 and 50.  
  
400

| 

40012

| 

page token is invalid error

| 

Page token is invalid.  
  
401

| 

42008

| 

tenant id is invalid error

| 

Check whether the tenant is valid.  
  
400

| 

44102

| 

miss department_id error

| 

The request does not have department_id.  
  
[Previous:Obtain the list of sub-departments](/document/server-docs/contact-v3/department/children)[Next:Search for departments](/document/server-docs/contact-v3/department/search)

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

Error code

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=394a5854-2a4f-42e6-b890-04f50dd5ecd7&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=0fa773de-a2f1-4ac7-af79-433f20eac3cf&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcontact-v3%2Fdepartment%2Fparent&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=394a5854-2a4f-42e6-b890-04f50dd5ecd7&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=0fa773de-a2f1-4ac7-af79-433f20eac3cf&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcontact-v3%2Fdepartment%2Fparent&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
