---
title: Obtain bulk department information
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/batch
section: server-api-organization
last_updated: Last updated on 2023-07-14
---



[API Explorer](/api-explorer?from=op_doc_tab&project=contact&version=v3&resource=department&apiName=batch)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Contacts](/document/server-docs/contact-v3/resources)[Department](/document/server-docs/contact-v3/department/field-overview)

Obtain bulk department information

# Obtain bulk department information

Last updated on 2023-07-14

The contents of this article

Request

Request header

Query parameters

Request example

Response

Response body

Response body example

Error code

# Obtain bulk department information

This API is to obtain the information of bulk departments in Contacts.

Try It

  * When using `tenant_access_token`, the application must obtain the access permission of the contacts of the requested department. To access root department information, the application must have an all-staff contact scope.
  * When using `user_access_token`, users must obtain the visibility scope of the requested department. To access root department information, the visibility scope must include all employees.



## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/contact/v3/departments/batch  
  
HTTP Method| 

GET  
  
Rate Limit| 

[1000 per minute、50 per second](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN)  
  
Supported app types| 

Custom apps

Store apps  
  
Billing type| 

Unlimited  
  
Required scopes | 

Get basic information in contacts  
  
Required field scopes| 

The response body of the API contains the following sensitive fields, and they will be returned only after corresponding scopes are added. If you do not need the fields, it is not recommended that you request the scopes.

Obtain department's organizational structure in contacts

Obtain user ID

Obtain department's basic information

View department HRBP info

Only custom apps

Access Contacts as an app

Scope of older version

Read contacts

Scope of older version

Read Contacts as an app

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

When calling an API, the app needs to authenticate its identity through an access token. The data obtained with different types of access tokens may vary. Refer to [Choose and obtain access tokens](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM).

 **Value format** : "Bearer `access_token`"

 **Supported options are** :

tenant_access_token

Call the API on behalf of the app. The range of readable and writable data is determined by the app's own [data access range](/document/home/introduction-to-scope-and-authorization/configure-app-data-permissions). Refer to [Get custom app's tenant_access_token](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/auth-v3/auth/tenant_access_token_internal) or [Get store app's tenant_access_token](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/auth-v3/auth/tenant_access_token). Example value: "Bearer t-g1044qeGEDXTB6NDJOGV4JQCYDGHRBARFTGT1234"

user_access_token

Call the API on behalf of the logged-in user. The range of readable and writable data is determined by the user's data access range. Refer to [Get user_access_token](/document/uAjLw4CM/ukTMukTMukTM/authentication-management/access-token/get-user-access-token). Example value: "Bearer u-cjz1eKCEx289x1TXEiQJqAh5171B4gDHPq00l0GE1234"  
  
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
  
department_ids

| 

string[]

| 

Yes

| 

IDs of the departments to be obtained

For the description of different IDs and how to obtain them, see [Department ID Description](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/field-overview#23857fe0)

To query multiple department IDs at once, you can pass the same parameter name multiple times, and pass different parameter values each time. For example, `https://{url}?department_ids={department_id1}&department_ids={department_id2}`

Of which:

  * `department_ids` is a parameter name that can be passed multiple times
  * `department_id1` and `department_id2` are parameter values



 **Example value** : ["D096"]  
  
department_id_type

| 

string

| 

No

| 

Type of department ID used in this call

 **Example value** : "open_department_id"

 **Optional values are** :

  * `open_department_id`：used to identify a department in a specific application. The open_department_id of the same department across different applications is the same.
  * `department_id`：a unique ID used to identify a department within a tenant.



 **Default value** : `open_department_id`  
  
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

larksuite.com/open-apis/contact/

v3/departments/batch?

department_id_type=open_departmen

t_id&user_id_type=open_id' \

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

{"code":0,

"msg":"success",

"data":{"items":[{"name":"DemoName",

"i18n_name":{"zh_cn":"示例部门",

"ja_jp":"デモ名",

"en_us":"Demo name"},

"parent_department_id":"D067",

"department_id":"D096",

"open_department_id":"od-4e6ac4d14bcd5071a37a39de902c7141",

"leader_user_id":"ou_7dab8a3d3cdcc9da365777c7ad535d62",

"chat_id":"oc_5ad11d72b830411d72b836c20",

"order":"100",

"unit_ids":["custom_unit_id"],

"member_count":100,

"status":{"is_deleted":False},

"create_group_chat":false,

"leaders":[{

"leaderType": 1,

"leaderID": "ou_7dab8a3d3cdcc9da365777c7ad535d62"

}],

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
400

| 

40001

| 

param is invalid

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

Internal error. Please provide the X-Request-Id to our agent. [Contact support](https://applink.larksuite.com/client/helpdesk/open?id=6626260912531570952&extra=%7B%22channel%22:14,%22created_at%22:1614493146,%22scenario_id%22:6885151765134622721,%22signature%22:%22ca94c408b966dc1de2083e5bbcd418294c146e98%22%7D)  
  
400

| 

40008

| 

dept Info is null error

| 

Department information cannot be empty.  
  
403

| 

40014

| 

no parent dept authority error

| 

The parent department must be within the range of contacts data that the app can access. [Learn more](/document/ukTMukTMukTM/uETNz4SM1MjLxUzM/v3/guides/scope_authority)  
  
400

| 

40011

| 

page size is more than 50 error

| 

The parameter page_size is more than 50, please descrease the page_size and retry.  
  
400

| 

40012

| 

page token is invalid error

| 

The parameter page_token is invalid, and please use the token of the previous response.  
  
401

| 

42008

| 

tenant id is invalid error

| 

Check whether the tenant is valid.  
  
400

| 

43007

| 

duplicated department unit custom id error

| 

Check the department unit custom id whether is duplicated.  
  
403

| 

40004

| 

no dept authority error

| 

The department must be within the range of contacts data that the app can access. [Learn more](/document/ukTMukTMukTM/uETNz4SM1MjLxUzM/v3/guides/scope_authority)  
  
[Previous:Obtain single department information](/document/server-docs/contact-v3/department/get)[Next:Obtain the list of sub-departments](/document/server-docs/contact-v3/department/children)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=batch&project=contact&resource=department&version=v3)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=89c6bbbb-6670-49bb-993b-20f8fdd97a66&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=7662e22a-80a9-465b-856d-3533d610063e&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fcontact-v3%2Fdepartment%2Fbatch&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=89c6bbbb-6670-49bb-993b-20f8fdd97a66&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=7662e22a-80a9-465b-856d-3533d610063e&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fcontact-v3%2Fdepartment%2Fbatch&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
