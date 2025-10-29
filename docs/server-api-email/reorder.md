---
title: Reorder Auto Filters
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-rule/reorder
section: server-api-email
last_updated: Last updated on 2025-04-28
---



[API Explorer](/api-explorer?from=op_doc_tab&project=mail&version=v1&resource=user_mailbox.rule&apiName=reorder)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Email](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-mail_contact/create)[Auto Filter](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-rule/create)

Reorder Auto Filters

# Reorder Auto Filters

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

# Reorder Auto Filters

Reorder Auto Filters

Try It

When using the tenant_access_token, it is necessary to apply for data permissions for accessing auto filter resources.

When using this interface, you need to pass all auto filter IDs.

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/mail/v1/user_mailboxes/:user_mailbox_id/rules/reorder  
  
HTTP Method| 

POST  
  
Rate Limit| 

[1 per second](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN)  
  
Supported app types| 

Only custom apps  
  
Billing type| 

Basic API  
  
Required scopes | 

View, create, update, and delete auto filters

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
  
### Path parameters

Parameter

| 

Type

| 

Description  
  
---|---|---  
  
user_mailbox_id

| 

string

| 

 **Example value** : "user@xxx.xx or me"  
  
### Request body

Parameter

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
rule_ids

| 

string[]

| 

Yes

| 

Auto filter ID list. The method for obtaining ID is shown in [List Auto Filters](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-rule/list)

 **Example value** : ["11111111"]

 **Data validation rules** :

  * Minimum length: `1`

  
  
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

curl -i -X POST 'https://open.

larksuite.com/open-apis/mail/v1/

user_mailboxes/user@xxx.

xx%20or%20me/rules/reorder' \

-H 'Authorization: Bearer 

t-7f1b******8e560' \

-H 'Content-Type: application/

json' \

-d '{

"rule_ids": [

"11111111"

]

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

1230001

| 

Parameter Error

| 

Please retry after modifying the parameters.  
  
500

| 

1230003

| 

Internal Error

| 

Please try again later.  
  
403

| 

1230002

| 

No Permission

| 

Call this API after becoming a member of the public email or applying for relevant data permissions.  
  
[Previous:List Auto FIlters](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-rule/list)[Next:Create Mail Group](/document/server-docs/mail-v1/mailgroup/create)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=reorder&project=mail&resource=user_mailbox.rule&version=v1)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=1bed2694-8d2c-4653-813d-b9c9d526bc0f&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=251728db-d353-4842-9da3-60efa7bc67cc&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fmail-v1%2Fuser_mailbox-rule%2Freorder&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=1bed2694-8d2c-4653-813d-b9c9d526bc0f&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=251728db-d353-4842-9da3-60efa7bc67cc&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fmail-v1%2Fuser_mailbox-rule%2Freorder&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
