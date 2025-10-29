---
title: reset user enterprise email password
url: https://open.larksuite.com/document/server-docs/admin-v1/password/reset
section: server-api-admin
last_updated: Last updated on 2022-05-17
---



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Admin](/document/server-docs/admin-v1/password/reset)[password](/document/server-docs/admin-v1/password/reset)

reset user enterprise email password

# reset user enterprise email password

Last updated on 2022-05-17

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

# Password reset API

A user's business email password can only be reset if the user’s email address and business email address (alias) are the same.[Try it](/api-explorer?from=op_doc&project=admin&version=v1&resource=password&apiName=reset)

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/admin/v1/password/reset  
  
HTTP Method| 

POST  
  
Supported app types| 

Only custom apps  
  
Required scopes | 

Modify business email password

Only custom apps  
  
Required field scopes | 

The response body of the API contains the following sensitive fields, and they will be returned only after corresponding scopes are added. If you do not need the fields, it is not recommended that you request the scopes.

Obtain user ID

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
  
user_id_type

| 

string

| 

Yes

| 

User ID categories

 **Example value** : "open_id"

 **Optional values are** :

  * `open_id`：user's open id

  * `union_id`：user's union id

  * `user_id`：user's user id




 **Default value** : `open_id`

 **When the value is`user_id`, the following field scopes are required**:

Obtain user ID

Only custom apps  
  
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
  
password

| 

password

| 

Yes

| 

Password reset parameters: the password should contain at least 8 characters, including at least 2 character types (letters, numbers and symbols).  
  
user_id

| 

string

| 

Yes

| 

The user ID password can only be reset if the user’s login email address and business email address (including aliases) are the same. Data validation rule: Length range: 0 to 200 characters

 **Example value** : "abc123"

 **Data validation rules** :

  * Length range: `0` ～ `200` characters

  
  
### Request body example

1

2

3

4

5

6

{

"password": {

"ent_email_password": "abcd*efg"

},

"user_id": "abc123"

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

1050023

| 

reach reset password num limit

| 

Please try again the next day  
  
400

| 

1050022

| 

password format is not valid

| 

Please try again after changing the password format  
  
400

| 

1050024

| 

user cant reset password.may be user enterprise email not equal email

| 

The password can only be changed if the user's email address and business email address (alias) are the same.  
  
[Previous:Language Recognition](/document/server-docs/ai/translation-v1/text/detect)[Next:Obtain active users and function usage data in the department dimension](/document/server-docs/admin-v1/admin_dept_stat/list)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=72b80248-4f5b-4bea-ab35-3068083bcbb9&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=a89ac271-c3cb-46c6-b328-f494958b5641&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fadmin-v1%2Fpassword%2Freset&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=72b80248-4f5b-4bea-ab35-3068083bcbb9&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=a89ac271-c3cb-46c6-b328-f494958b5641&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fadmin-v1%2Fpassword%2Freset&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
