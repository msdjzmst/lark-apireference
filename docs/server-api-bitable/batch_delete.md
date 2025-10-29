---
title: Delete records
url: https://open.larksuite.com/document/server-docs/docs/bitable-v1/app-table-record/batch_delete
section: server-api-bitable
last_updated: Last updated on 2025-07-28
---



[API Explorer](/api-explorer?from=op_doc_tab&project=bitable&version=v1&resource=app.table.record&apiName=batch_delete)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Docs](/document/server-docs/docs/docs-overview)[Base](/document/server-docs/docs/bitable-v1/bitable-overview)[Record](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/bitable-record-data-structure-overview)

Delete records

# Delete records

Last updated on 2025-07-28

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

# Delete records

Delete records,up to 500 lines at a time.

Try It

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/bitable/v1/apps/:app_token/tables/:table_id/records/batch_delete  
  
HTTP Method| 

POST  
  
Rate Limit| 

[10 per second](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN)  
  
Supported app types| 

Custom apps

Store apps  
  
Billing type| 

Basic API  
  
Required scopes | 

View, comment, edit and manage Base  
  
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
  
 __

The instructions for AccessToken calling Docs API are detailed here[Docs API Overview](/document/ukTMukTMukTM/uczNzUjL3czM14yN3MTN)

### Path parameters

Parameter

| 

Type

| 

Description  
  
---|---|---  
  
app_token

| 

string

| 

base app_token

 **Example value** : "appbcbWCzen6D8dezhoCH2RpMAh"  
  
table_id

| 

string

| 

table_id

 **Example value** : "tblsRc9GRRXKqhvW"  
  
### Request body

Parameter

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
records

| 

string[]

| 

Yes

| 

records

 **Example value** : ["recwNXzPQv"]  
  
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

larksuite.com/open-apis/bitable/

v1/apps/

appbcbWCzen6D8dezhoCH2RpMAh/

tables/tblsRc9GRRXKqhvW/records/

batch_delete' \

-H 'Authorization: Bearer 

t-7f1b******8e560' \

-H 'Content-Type: application/

json' \

-d '{

"records": [

"recwNXzPQv"

]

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

{

"code": 0,

"msg": "success",

"data": {

"records": [

{

"deleted": true,

"record_id": "recWqFb7xo"

}

]

}

}

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
200

| 

1254000

| 

WrongRequestJson

| 

Request error  
  
200

| 

1254001

| 

WrongRequestBody

| 

Request body error  
  
200

| 

1254002

| 

Fail

| 

Internal error, have any questions can be consulting service  
  
200

| 

1254003

| 

WrongBaseToken

| 

AppToken error  
  
200

| 

1254004

| 

WrongTableId

| 

Table id wrong  
  
200

| 

1254005

| 

WrongViewId

| 

View id wrong  
  
200

| 

1254006

| 

WrongRecordId

| 

Record id wrong  
  
200

| 

1254007

| 

EmptyValue

| 

Empty value  
  
200

| 

1254008

| 

EmptyView

| 

Empty view  
  
200

| 

1254009

| 

WrongFieldId

| 

Wrong fieldId  
  
200

| 

1254010

| 

ReqConvError

| 

Request error  
  
200

| 

1254030

| 

TooLargeResponse

| 

TooLargeResponse  
  
400

| 

1254036

| 

Base is copying, please try again later.

| 

Base copy replicating, try again later  
  
200

| 

1254040

| 

BaseTokenNotFound

| 

AppToken not found  
  
200

| 

1254041

| 

TableIdNotFound

| 

Table not found  
  
200

| 

1254042

| 

ViewIdNotFound

| 

View not found  
  
200

| 

1254043

| 

RecordIdNotFound

| 

RecordIdNotFound  
  
200

| 

1254044

| 

FieldIdNotFound

| 

FieldIdNotFound  
  
200

| 

1254060

| 

TextFieldConvFail

| 

TextFieldConvFail  
  
200

| 

1254061

| 

NumberFieldConvFail

| 

NumberFieldConvFail  
  
200

| 

1254062

| 

SingleSelectFieldConvFail

| 

SingleSelectFieldConvFail  
  
200

| 

1254063

| 

MultiSelectFieldConvFail

| 

MultiSelectFieldConvFail  
  
200

| 

1254064

| 

DatetimeFieldConvFail

| 

DatetimeFieldConvFail  
  
200

| 

1254065

| 

CheckboxFieldConvFail

| 

CheckboxFieldConvFail  
  
200

| 

1254066

| 

UserFieldConvFail

| 

The value corresponding to the personnel field type is incorrect. The possible reasons are:

  * The ID type specified by the user_id_type parameter does not match the type of the provided ID.
  * An unrecognized type or structure was provided. Currently, only `id` is supported, and it must be passed as an array.
  * An `open_id` was passed across applications. If you are passing an ID across applications, it is recommended to use `user_id`. The `open_id` obtained from different applications cannot be used interchangeably.

  
  
200

| 

1254067

| 

LinkFieldConvFail

| 

LinkFieldConvFail  
  
200

| 

1254072

| 

InvalidPhoneNumber

| 

Failed to convert phone field, please make sure it is correct.  
  
200

| 

1254100

| 

TableExceedLimit

| 

TableExceedLimit, limited to 300  
  
200

| 

1254101

| 

ViewExceedLimit

| 

ViewExceedLimit, limited to 200  
  
200

| 

1254102

| 

FileExceedLimit

| 

FileExceedLimit  
  
200

| 

1254103

| 

RecordExceedLimit

| 

RecordExceedLimit, limited to 20,000  
  
200

| 

1254104

| 

RecordAddOnceExceedLimit

| 

RecordAddOnceExceedLimit, limited to 500  
  
200

| 

1254130

| 

TooLargeCell

| 

TooLargeCell  
  
200

| 

1254290

| 

TooManyRequest

| 

Request too fast, try again later  
  
200

| 

1254291

| 

Write conflict

| 

The same data table does not support concurrent calls to the write interface, please check whether there is a concurrent call to the write interface. The writing interface includes: adding, modifying, and deleting records; adding, modifying, and deleting fields; modifying forms; modifying views, etc.  
  
200

| 

1254301

| 

OperationTypeError

| 

Base does not have advanced permissions enabled or does not support enabling advanced permissions  
  
200

| 

1255001

| 

InternalError

| 

Internal error, have any questions can be consulting service  
  
200

| 

1255002

| 

RpcError

| 

Internal error, have any questions can be consulting service  
  
200

| 

1255003

| 

MarshalError

| 

Serialization failed, have any questions can be consulting service  
  
200

| 

1255004

| 

UmMarshalError

| 

Deserialization failed, have any questions can be consulting service  
  
200

| 

1255005

| 

ConvError

| 

Internal error, have any questions can be consulting service  
  
504

| 

1255040

| 

Request timed out, please try again later

| 

Try again  
  
400

| 

1254607

| 

Data not ready, please try again later

| 

There are usually two situations when this error occurs: 1. The last submitted modification has not been processed; 2. The data is too large and the server calculation times out;This error code can be appropriately retried.  
  
403

| 

1254302

| 

Permission denied.

| 

No access rights, usually caused by the table opening of advanced permissions, please add a group containing applications in the advanced permissions settings and give this group read and write permissions  
  
403

| 

1254304

| 

Permission denied.

| 

Advanced permissions for specific rows or columns are only available for Business and Enterprise editions  
  
403

| 

1254608

| 

ReqRecommited

| 

Same API requests are submitted repeatedly.  
  
[Previous:Batch get records](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/batch_get)[Next:Field edit development guide](/document/server-docs/docs/bitable-v1/app-table-field/guide)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=batch_delete&project=bitable&resource=app.table.record&version=v1)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=81da5e4c-fc4f-48fc-88eb-013ee65b760c&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=150f7f19-bbef-4301-9c66-b145fd72ac5d&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fdocs%2Fbitable-v1%2Fapp-table-record%2Fbatch_delete&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=81da5e4c-fc4f-48fc-88eb-013ee65b760c&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=150f7f19-bbef-4301-9c66-b145fd72ac5d&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fdocs%2Fbitable-v1%2Fapp-table-record%2Fbatch_delete&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
