---
title: Search for departments
url: https://open.larksuite.com/document/server-docs/contact-v3/department/search
section: server-api-organization
last_updated: Last updated on 2023-05-12
---



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Contacts](/document/server-docs/contact-v3/resources)[Department](/document/server-docs/contact-v3/department/field-overview)

Search for departments

# Search for departments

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

# Search for departments

This API is used to search for department data with keywords. Department visibility is set by administrators in Admin.[Try it](/api-explorer?from=op_doc&project=contact&version=v3&resource=department&apiName=search)

If a department exists but the user cannot find it, this may also be because the administrator has set the department visibility.

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/contact/v3/departments/search  
  
HTTP Method| 

POST  
  
Supported app types| 

Custom apps

Store apps  
  
Required scopes 

Enable any scope from the list

| 

Read Contacts as an app

Access Contacts as an app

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

user_access_token

 **Value format** : "Bearer `access_token`"

 **Example value** : "Bearer u-7f1bcd13fc57d46bac21793a18e560"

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

 **Example value** : "open_department_id"

 **Optional values are** :

  * `department_id`：Identify the department with the custom department_id

  * `open_department_id`：Identify the department with open_department_id


  
  
page_token

| 

string

| 

No

| 

Page identifier. It is not filled in the first request, indicating traversal from the beginning; when there will be more groups, the new page_token will be returned at the same time, and the next traversal can use the page_token to get more groups

 **Example value** : "AQD9/Rn9eij9Pm39ED40/RD/cIFmu77WxpxPB/2oHfQLZ+G8JG6tK7+ZnHiT7COhD2hMSICh/eBl7cpzU6JEC3J7COKNe4jrQ8ExwBCR"  
  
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

  
  
### Request body

Parameter

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
query

| 

string

| 

Yes

| 

Search keywords. The matching field is the department name (The department's internationalized name cannot be matched).

 **Example value** : "DemoName"  
  
### Request body example

1

2

3

{

"query": "DemoName"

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

"unit_ids": [

"custom_unit_id"

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
400

| 

48001

| 

invalid param

| 

Parameter error. Check the parameter.  
  
500

| 

48002

| 

Internal Server Error

| 

System error  
  
[Previous:Obtain parent department information](/document/server-docs/contact-v3/department/parent)[Next:Delete Department](/document/server-docs/contact-v3/department/delete)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=8415905d-e43d-4b83-9b58-f5096a1d665a&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=d23cf2df-1053-4fcc-b2a8-6c7cd8a491b4&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcontact-v3%2Fdepartment%2Fsearch&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=8415905d-e43d-4b83-9b58-f5096a1d665a&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=d23cf2df-1053-4fcc-b2a8-6c7cd8a491b4&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcontact-v3%2Fdepartment%2Fsearch&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
