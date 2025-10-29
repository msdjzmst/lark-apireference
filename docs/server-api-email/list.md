---
title: Obtain Mailing Lists In Batch
url: https://open.larksuite.com/document/server-docs/mail-v1/mailgroup/list
section: server-api-email
last_updated: Last updated on 2025-04-28
---



[API Explorer](/api-explorer?from=op_doc_tab&project=mail&version=v1&resource=mailgroup&apiName=list)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Email](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-mail_contact/create)[Mail Group](/document/server-docs/mail-v1/mailgroup/create)[Mail Group Management](/document/server-docs/mail-v1/mailgroup/create)

Obtain Mailing Lists In Batch

# Obtain Mailing Lists In Batch

Last updated on 2025-04-28

The contents of this article

Request

Request header

Query parameters

Request example

Response

Response body

Response body example

Error code

# Obtain mailing lists in batch

Obtains mailing lists by pages.

Try It

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/mail/v1/mailgroups  
  
HTTP Method| 

GET  
  
Rate Limit| 

[Special Rate Limit](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN)  
  
Supported app types| 

Only custom apps  
  
Billing type| 

Basic API  
  
Required scopes 

Enable any scope from the list

| 

Search, create, manage, and delete mailing lists

Only custom apps

Search mailing lists

Only custom apps  
  
Required field scopes| 

The response body of the API contains the following sensitive fields, and they will be returned only after corresponding scopes are added. If you do not need the fields, it is not recommended that you request the scopes.

Obtain user ID  
  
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
  
manager_user_id

| 

string

| 

No

| 

User ID of the mailing list administrator, which is used to obtain the mailing lists for which the user has the management permission.

 **Example value** : "ou_xxxxxx"  
  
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
  
page_token

| 

string

| 

No

| 

Page identifier. It is not filled in the first request, indicating traversal from the beginning; when there will be more groups, the new page_token will be returned at the same time, and the next traversal can use the page_token to get more groups

 **Example value** : "xxx"  
  
page_size

| 

int

| 

No

| 

 **Example value** : 10

 **Default value** : `20`

 **Data validation rules** :

  * Maximum value: `200`

  
  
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

larksuite.com/open-apis/mail/v1/

mailgroups?

manager_user_id=ou_xxxxxx&

page_size=10&page_token=xxx&

user_id_type=open_id' \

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

"page_token": "xxx",

"items": [

{

"mailgroup_id": "xxxxxxxxxxxxxxx",

"email": "test_mail_group@xxx.xx",

"name": "test mail group",

"description": "mail group for testing",

"direct_members_count": "10",

"include_external_member": true,

"include_all_company_member": false,

"who_can_send_mail": "ALL_INTERNAL_USERS"

}

]

}

}

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
503

| 

1235003

| 

Service unavailable

| 

Please try again later.  
  
[Previous:Query The Specified Mail Group](/document/server-docs/mail-v1/mailgroup/get)[Next:Overview](/document/server-docs/mail-v1/mailgroup/overview)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=list&project=mail&resource=mailgroup&version=v1)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=6f7cdd5b-d727-44c8-b1ee-3f43e59b21a3&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=bfc153fd-582a-4ee9-9e8a-26e9c5d607f1&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fmail-v1%2Fmailgroup%2Flist&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=6f7cdd5b-d727-44c8-b1ee-3f43e59b21a3&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=bfc153fd-582a-4ee9-9e8a-26e9c5d607f1&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fmail-v1%2Fmailgroup%2Flist&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
