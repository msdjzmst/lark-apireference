---
title: Modify Some Information Of Mail Group
url: https://open.larksuite.com/document/server-docs/mail-v1/mailgroup/patch
section: server-api-email
last_updated: Last updated on 2025-04-28
---



[API Explorer](/api-explorer?from=op_doc_tab&project=mail&version=v1&resource=mailgroup&apiName=patch)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Email](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-mail_contact/create)[Mail Group](/document/server-docs/mail-v1/mailgroup/create)[Mail Group Management](/document/server-docs/mail-v1/mailgroup/create)

Modify Some Information Of Mail Group

# Modify Some Information Of Mail Group

Last updated on 2025-04-28

The contents of this article

Request

Request header

Path parameters

Request body

Request example

Response

Response body

Response body example

Error code

# Modify some information of mail group

Updates some fields of a mailing list. The fields not specified are not updated.

Try It

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/mail/v1/mailgroups/:mailgroup_id  
  
HTTP Method| 

PATCH  
  
Rate Limit| 

[100 per second](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN)  
  
Supported app types| 

Only custom apps  
  
Billing type| 

Basic API  
  
Required scopes | 

Search, create, manage, and delete mailing lists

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
  
mailgroup_id

| 

string

| 

Mailing list ID or mailing list address

 **Example value** : "xxxxxxxxxxxxxxx or test_mail_group@xxx.xx"  
  
### Request body

Parameter

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
email

| 

string

| 

No

| 

Mailing list address

 **Example value** : "test_mail_group@xxx.xx"  
  
name

| 

string

| 

No

| 

Mailing list name

 **Example value** : "test mail group"  
  
description

| 

string

| 

No

| 

Mailing list description

 **Example value** : "mail group for testing"  
  
who_can_send_mail

| 

string

| 

No

| 

Who can send emails to this mailing list

 **Example value** : "ALL_INTERNAL_USERS"

 **Optional values are** :

  * `ANYONE`：Anyone
  * `ALL_INTERNAL_USERS`：Organization members only
  * `ALL_GROUP_MEMBERS`：Mailing list members only
  * `CUSTOM_MEMBERS`：Specified members

  
  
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

7

8

9

curl -i -X PATCH 'https://open.

larksuite.com/open-apis/mail/v1/

mailgroups/

xxxxxxxxxxxxxxx%20or%20test_mail_

group@xxx.xx' \

-H 'Authorization: Bearer 

t-7f1b******8e560' \

-H 'Content-Type: application/

json' \

-d '{

"description": "xxx",

"email": "xxx@xxx.com",

"name": "xxx",

"who_can_send_mail": "ANYONE"

}'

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

mailgroup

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

{

"code": 0,

"msg": "success",

"data": {

"mailgroup_id": "xxx",

"email": "xx@xx.xx",

"name":"xxx",

"description":"xxx",

"direct_members_count":"x",

"include_external_member": true,

"include_all_company_member":false,

"who_can_send_mail":"ANYONE"

}

}

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
404

| 

1234013

| 

mail group not found

| 

Check whether the mailing list exists.  
  
400

| 

1234008

| 

request parameter error

| 

Check whether the request parameters are correct.  
  
409

| 

1234033

| 

email address has been used by another member as login account

| 

email address has been used by another member as login account  
  
409

| 

1234006

| 

email address has been used

| 

The email address is already in use. Please use another email address.  
  
409

| 

1234023

| 

email address alias exceed the number limit

| 

email address alias exceed the number limit  
  
400

| 

1234030

| 

mailing group count is over max limit

| 

The maximum number of mailing groups has been reached. Please try deleting some before attempting again.  
  
[Previous:Delete Mail Group](/document/server-docs/mail-v1/mailgroup/delete)[Next:Modify All Information Of Mail Group](/document/server-docs/mail-v1/mailgroup/update)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=patch&project=mail&resource=mailgroup&version=v1)

Need help with a problem?

The contents of this article

Request

Request header

Path parameters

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=a61ab37b-3fdf-4728-950d-77edb87999a3&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=85208152-de06-475e-910e-f14d75919437&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fmail-v1%2Fmailgroup%2Fpatch&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=a61ab37b-3fdf-4728-950d-77edb87999a3&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=85208152-de06-475e-910e-f14d75919437&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fmail-v1%2Fmailgroup%2Fpatch&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
