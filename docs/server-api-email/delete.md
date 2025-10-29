---
title: Delete Mail Group
url: https://open.larksuite.com/document/server-docs/mail-v1/mailgroup/delete
section: server-api-email
last_updated: Last updated on 2025-04-28
---



[API Explorer](/api-explorer?from=op_doc_tab&project=mail&version=v1&resource=mailgroup&apiName=delete)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Email](/document/uAjLw4CM/ukTMukTMukTM/reference/mail-v1/user_mailbox-mail_contact/create)[Mail Group](/document/server-docs/mail-v1/mailgroup/create)[Mail Group Management](/document/server-docs/mail-v1/mailgroup/create)

Delete Mail Group

# Delete Mail Group

Last updated on 2025-04-28

The contents of this article

Request

Request header

Path parameters

Request example

Response

Response body

Response body example

Error code

# Delete a mailing list

Deletes a mailing list.

Try It

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/mail/v1/mailgroups/:mailgroup_id  
  
HTTP Method| 

DELETE  
  
Rate Limit| 

[Special Rate Limit](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN)  
  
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

curl -i -X DELETE 'https://open.

larksuite.com/open-apis/mail/v1/

mailgroups/

xxxxxxxxxxxxxxx%20or%20test_mail_

group@xxx.xx' \

-H 'Authorization: Bearer 

t-7f1b******8e560'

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
  
404

| 

1234013

| 

mail group not found

| 

Check whether the mailing list exists.  
  
[Previous:Create Mail Group](/document/server-docs/mail-v1/mailgroup/create)[Next:Modify Some Information Of Mail Group](/document/server-docs/mail-v1/mailgroup/patch)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=delete&project=mail&resource=mailgroup&version=v1)

Need help with a problem?

The contents of this article

Request

Request header

Path parameters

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=6113f3ef-8054-4e14-9863-ca6c63bb70d8&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=9c0cdd9a-6e17-4e42-936f-17f9633877b0&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fmail-v1%2Fmailgroup%2Fdelete&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=6113f3ef-8054-4e14-9863-ca6c63bb70d8&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=9c0cdd9a-6e17-4e42-936f-17f9633877b0&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fmail-v1%2Fmailgroup%2Fdelete&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
