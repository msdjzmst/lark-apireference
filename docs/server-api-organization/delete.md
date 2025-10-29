---
title: Delete Department
url: https://open.larksuite.com/document/server-docs/contact-v3/department/delete
section: server-api-organization
last_updated: Last updated on 2023-05-12
---



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Contacts](/document/server-docs/contact-v3/resources)[Department](/document/server-docs/contact-v3/department/field-overview)

Delete Department

# Delete Department

Last updated on 2023-05-12

The contents of this article

Request

Request header

Path parameters

Query parameters

Response

Response body

Response body example

Error code

# Delete a department

This API is used to delete a department from contacts. [FAQs](/document/ugTN1YjL4UTN24CO1UjN/uQzN1YjL0cTN24CN3UjN).[Try it](/api-explorer?from=op_doc&project=contact&version=v3&resource=department&apiName=delete)

The app must have the contact scopes of both the department to be deleted and its parent department. Store apps have no scope to call this API.

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/contact/v3/departments/:department_id  
  
HTTP Method| 

DELETE  
  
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

Department ID, which must be consistent with department_id_type in the query parameter.

 **Example value** : "od-4e6ac4d14bcd5071a37a39de902c7141"

 **Data validation rules** :

  * Maximum length: `64` characters

  * Regular expression: `^0|[^od][A-Za-z0-9]*`


  
  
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

Type of department ID used in this call

 **Example value** : "open_department_id"

 **Optional values are** :

  * `department_id`：Identify the department with the custom department_id

  * `open_department_id`：Open departmentID




 **Default value** : `open_department_id`  
  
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
  
403

| 

40014

| 

no parent dept authority error

| 

No access to the parent department(visible scope of organization).  
  
401

| 

42008

| 

tenant id is invalid error

| 

Check whether the tenant is valid.  
  
[Previous:Search for departments](/document/server-docs/contact-v3/department/search)[Next:Department Created](/document/server-docs/contact-v3/department/events/created)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=761ac221-8f05-48e0-b9cb-54915eb8a980&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=87d559bd-da8f-480b-b08f-c8b537a77744&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcontact-v3%2Fdepartment%2Fdelete&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=761ac221-8f05-48e0-b9cb-54915eb8a980&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=87d559bd-da8f-480b-b08f-c8b537a77744&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcontact-v3%2Fdepartment%2Fdelete&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
