---
title: Update DepartmentID
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/update_department_id
section: server-api-organization
last_updated: Last updated on 2023-11-09
---



[API Explorer](/api-explorer?from=op_doc_tab&project=contact&version=v3&resource=department&apiName=update_department_id)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Contacts](/document/server-docs/contact-v3/resources)[Department](/document/server-docs/contact-v3/department/field-overview)

Update DepartmentID

# Update DepartmentID

Last updated on 2023-11-09

The contents of this article

Request

Request header

Path parameters

Query parameters

Request body

Request example

Response

Response body

Response body example

Error code

# Update DepartmentID

This API allows the user to update the department ID(department_id). The new department ID(department_id) needs to be unoccupied within the enterprise.

Try It

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/contact/v3/departments/:department_id/update_department_id  
  
HTTP Method| 

PATCH  
  
Rate Limit| 

[1000 per minute、50 per second](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN)  
  
Supported app types| 

Only custom apps  
  
Required scopes | 

Update department ID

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

The department ID that needs to be updated, the ID type is the same as in the department_id_type

 **Example value** : "od-d6b83d25c129775723a36f52495c4f81"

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
  
department_id_type

| 

string

| 

No

| 

The type of department ID used in this request

 **Example value** : "open_department_id"

 **Optional values are** :

  * `department_id`：Identify departments with custom department_id
  * `open_department_id`：Identify departments by open_department_id

  
  
### Request body

Parameter

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
new_department_id

| 

string

| 

Yes

| 

New department custom ID(department_id)

 **Example value** : "NewDevDepartID"

 **Data validation rules** :

  * Maximum length: `128` characters
  * Regular expression: `^0|[^od][A-Za-z0-9]*`

  
  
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

3

4

5

6

curl -i -X PATCH 'https://open.

larksuite.com/open-apis/contact/

v3/departments/

od-d6b83d25c129775723a36f52495c4f

81/update_department_id?

department_id_type=open_departmen

t_id' \

-H 'Authorization: Bearer 

t-7f1b******8e560' \

-H 'Content-Type: application/

json' \

-d '{

"new_department_id": 

"NewDevDepartID"

}'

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

{

"code": 0,

"msg": "success",

"data": {}

}

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
400

| 

40001

| 

param error

| 

Parameter error, please modify the interface documentation and try again.  
  
400

| 

43009

| 

exceed update custom dept limit error

| 

Maximum update limit exceeded.  
  
403

| 

40007

| 

can not update dept custom id error

| 

Unable to update department ID. Please confirm whether you have permission to operate the corresponding department.  
  
401

| 

42008

| 

tenant id is invalid error

| 

Tenant ID is invalid, please check and try again  
  
[Explain](/app/ai/playground?query=Based%20on%20the%20doc%20at%20https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fcontact-v3%2Fdepartment%2Fupdate_department_id%2C%20explain%20what%20%22%22%20means&from=doc_text_select)

[Previous:Update department information in whole](/document/server-docs/contact-v3/department/update)[Next:change department group to common group](/document/server-docs/contact-v3/department/unbind_department_chat)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=update_department_id&project=contact&resource=department&version=v3)

Need help with a problem?

The contents of this article

Request

Request header

Path parameters

Query parameters

Request body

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=c4b75f8e-337a-4da9-ba2d-ce0842ec05f1&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=eda97b9d-ac01-4684-8408-f36cbe38d297&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fcontact-v3%2Fdepartment%2Fupdate_department_id&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=c4b75f8e-337a-4da9-ba2d-ce0842ec05f1&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=eda97b9d-ac01-4684-8408-f36cbe38d297&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fcontact-v3%2Fdepartment%2Fupdate_department_id&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
