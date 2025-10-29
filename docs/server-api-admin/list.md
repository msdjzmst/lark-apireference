---
title: Obtain active users and function usage data in the department dimension
url: https://open.larksuite.com/document/server-docs/admin-v1/admin_dept_stat/list
section: server-api-admin
last_updated: Last updated on 2024-06-17
---



[API Explorer](/api-explorer?from=op_doc_tab&project=admin&version=v1&resource=admin_dept_stat&apiName=list)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Admin](/document/server-docs/admin-v1/password/reset)[Data report management](/document/server-docs/admin-v1/admin_dept_stat/list)

Obtain active users and function usage data in the department dimension

# Obtain active users and function usage data in the department dimension

Last updated on 2024-06-17

The contents of this article

Request

Request header

Query parameters

Request example

Response

Response body

Response body example

Error code

# Obtain active users and function usage data in the department dimension

The API is used to obtain active users and function usage data in the department dimension, including the usage data about IM (Instant Messaging), Calendar, Docs, Audio/Video and Email Conferencing.

Try It

  * Only custom app has the permission scope to call this API.

  * The data of the day will be generated at 9:30 AM the next day (UTC+0).




## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/admin/v1/admin_dept_stats  
  
HTTP Method| 

GET  
  
Rate Limit| 

[Special Rate Limit](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN)  
  
Supported app types| 

Only custom apps  
  
Billing type| 

Basic API  
  
Required scopes | 

Obtain active users and function usage data in the department dimension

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

Call the API on behalf of the app. The range of readable and writable data is determined by the app's own [data access range](/document/home/introduction-to-scope-and-authorization/configure-app-data-permissions). Refer to [Get custom app's tenant_access_token](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/auth-v3/auth/tenant_access_token_internal) or [Get store app's tenant_access_token](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/auth-v3/auth/tenant_access_token).

 **Value format** : "Bearer `access_token`"

 **Example value** : "Bearer t-g1044qeGEDXTB6NDJOGV4JQCYDGHRBARFTGT1234"  
  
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

Yes

| 

Department ID type

 **Example value** : "open_department_id"

 **Optional values are** :

  * `department_id`：Department ID
  * `open_department_id`：Department Open ID

  
  
start_date

| 

string

| 

Yes

| 

Start date (inclusive) in the format of YYYY-mm-dd

 **Example value** : "2020-02-15"  
  
end_date

| 

string

| 

Yes

| 

End date (inclusive) in YYYY-mm-dd. The difference between start date and end date shall not exceed 91 days (inclusive)

 **Example value** : "2020-02-15"  
  
department_id

| 

string

| 

Yes

| 

Department ID, depending on department_id_type and supporting only the root department and its top four sub-departments

 **Example value** : "od-382e2793cfc9471f892e8a672987654c"  
  
contains_child_dept

| 

boolean

| 

Yes

| 

Whether sub-departments are included. If the value is false, only the active users and function usage data directly under the department are searched. If the value is true, the active users and function usage data of the department and its sub-departments (the level of sub-department does not exceed the top four levels under the root department) are searched

 **Example value** : false  
  
page_size

| 

int

| 

No

| 

Page size

 **Example value** : 10

 **Data validation rules** :

  * Value range: `1` ～ `20`

  
  
page_token

| 

string

| 

No

| 

Page identifier. It is not filled in the first request, indicating traversal from the beginning; when there will be more groups, the new page_token will be returned at the same time, and the next traversal can use the page_token to get more groups

 **Example value** : "2"  
  
target_geo

| 

string

| 

No

| 

Geo data that needs to be accessed across domains. Each Geo only contains this Geo data. Local data will be checked by default if not passed. You need to activate FG (cn, us, sg, jp) before calling. Only one Geo data can be checked at a time.

 **Example value** : "cn"  
  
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

curl -i -X GET 'https://open.

larksuite.com/open-apis/admin/v1/

admin_dept_stats?

contains_child_dept=false&

department_id=od-382e2793cfc9471f

892e8a672987654c&

department_id_type=open_departmen

t_id&end_date=2020-02-15&

page_size=10&page_token=2&

start_date=2020-02-15&

target_geo=cn' \

-H 'Authorization: Bearer 

t-7f1b******8e560'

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

"page_token": "3",

"items": [

{

"date": "2020-02-15",

"department_id": "od-382e2793cfc9471f892e8a672987654c",

"department_name": "subtestkkk",

"department_path": "testkkk/subtestkkk",

"total_user_num": 2,

"active_user_num": 0,

"active_user_rate": "1.00",

"suite_dau": 0,

"suite_active_rate": "0.00",

"new_user_num": 0,

"new_active_num": 0,

"resign_user_num": 0,

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
500

| 

1051001

| 

request contain invalid param

| 

Request contain invalid param  
  
400

| 

1051002

| 

request to exceed authority

| 

Request to exceed authority  
  
[Previous:reset user enterprise email password](/document/server-docs/admin-v1/password/reset)[Next:Obtain active users and function usage data in the user dimension](/document/server-docs/admin-v1/admin_user_stat/list)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=list&project=admin&resource=admin_dept_stat&version=v1)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=e46b705b-5efd-42e4-a824-b34436244db1&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=c69e9bd9-c496-4cdf-b75b-108865abd562&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fadmin-v1%2Fadmin_dept_stat%2Flist&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=e46b705b-5efd-42e4-a824-b34436244db1&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=c69e9bd9-c496-4cdf-b75b-108865abd562&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fadmin-v1%2Fadmin_dept_stat%2Flist&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
