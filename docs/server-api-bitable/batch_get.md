---
title: Batch get records
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/batch_get
section: server-api-bitable
last_updated: Last updated on 2025-07-28
---



[API Explorer](/api-explorer?from=op_doc_tab&project=bitable&version=v1&resource=app.table.record&apiName=batch_get)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Docs](/document/server-docs/docs/docs-overview)[Base](/document/server-docs/docs/bitable-v1/bitable-overview)[Record](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/bitable-record-data-structure-overview)

Batch get records

# Batch get records

Last updated on 2025-07-28

The contents of this article

Precautions

Request

Request header

Path parameters

Request body

Request example

Response

Response body

Response body example

Error code

# Batch get records

Batch get records by record ids

Try It

Only supports querying up to 100 records

## Precautions

If advanced permissions are enabled for Base, you need to ensure that the calling identity has manage permissions for Base. Otherwise, it may result in a successful call but return empty data. For detailed steps, refer to [How to Grant Document Permissions for Apps or Users](/document/ukTMukTMukTM/uczNzUjL3czM14yN3MTN#16c6475a).

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/bitable/v1/apps/:app_token/tables/:table_id/records/batch_get  
  
HTTP Method| 

POST  
  
Rate Limit| 

[20 per second](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN)  
  
Supported app types| 

Custom apps

Store apps  
  
Billing type| 

Basic API  
  
Required scopes 

Enable any scope from the list

| 

View, comment, edit and manage Base

View, comment, and export Base  
  
Required field scopes| 

The response body of the API contains the following sensitive fields, and they will be returned only after corresponding scopes are added. If you do not need the fields, it is not recommended that you request the scopes.

Obtain user's basic information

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

Form token

 **Example value** : "NQRxbRkBMa6OnZsjtERcxhNWnNh"

 **Data validation rules** :

  * Length range: `0` characters ～ `100` characters

  
  
table_id

| 

string

| 

Form ID

 **Example value** : "tbl0xe5g8PP3U3cS"

 **Data validation rules** :

  * Length range: `0` characters ～ `50` characters

  
  
### Request body

Parameter

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
record_ids

| 

string[]

| 

Yes

| 

record id list. See [Query records](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/search)

 **Example value** : ["recxq2GJwE"]

 **Data validation rules** :

  * Length range: `1` ～ `100`

  
  
user_id_type

| 

string

| 

No

| 

 **Example value** : "open_id"

 **Optional values are** :  
  
with_shared_url

| 

boolean

| 

No

| 

Controls whether to return the recorded share link, true means return the share link

 **Example value** : True  
  
automatic_fields

| 

boolean

| 

No

| 

Controls whether to return automatically calculated fields, true means return

 **Example value** : True  
  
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

curl -i -X POST 'https://open.

larksuite.com/open-apis/bitable/

v1/apps/

NQRxbRkBMa6OnZsjtERcxhNWnNh/

tables/tbl0xe5g8PP3U3cS/records/

batch_get' \

-H 'Authorization: Bearer 

t-7f1b******8e560' \

-H 'Content-Type: application/

json' \

-d '{

"automatic_fields": true,

"record_ids": [

"recyOaMB2F",

"rec111111",

"recyOaMB2F"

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

"forbidden_record_ids": [

"recyOaMB2F"

],

"absent_record_ids": [

"rec111111"

],

"records": [

{

"created_by": {

"avatar_url": "https://internal-api-lark-file.larksuite.com/static-resource/v1/06d568cb-f464-4c2e-bd03-76512c545c5j~?image_size=72x72&amp;cut_type=default-face&amp;quality=&amp;format=jpeg&amp;sticker_format=.webp",

"email": "",

"en_name": "测试1",

"id": "ou_92945f86a98bba075174776959c90eda",

"name": "测试1"

},

"created_time": 1691049973000,

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
400

| 

1254000

| 

WrongRequestJson

| 

Request error  
  
400

| 

1254001

| 

WrongRequestBody

| 

Request body error  
  
500

| 

1254002

| 

Fail

| 

Internal error, have any questions can be consulting service  
  
400

| 

1254003

| 

WrongBaseToken

| 

AppToken error  
  
400

| 

1254004

| 

WrongTableId

| 

Table id wrong  
  
400

| 

1254005

| 

WrongViewId

| 

View id wrong  
  
400

| 

1254006

| 

WrongRecordId

| 

Record id wrong  
  
400

| 

1254007

| 

EmptyValue

| 

Empty value  
  
400

| 

1254008

| 

EmptyView

| 

Empty view  
  
400

| 

1254009

| 

WrongFieldId

| 

Wrong fieldId  
  
400

| 

1254010

| 

ReqConvError

| 

Request error  
  
400

| 

1254011

| 

Page size must greater than 0.

| 

invalid page_size  
  
400

| 

1254016

| 

InvalidSort

| 

invalid sort  
  
400

| 

1254018

| 

InvalidFilter

| 

invalid filter  
  
400

| 

1254024

| 

InvalidFieldNames

| 

InvalidFieldNames  
  
400

| 

1254030

| 

InvalidPageToken

| 

Invalid PageToken  
  
400

| 

1254036

| 

Bitable is copying, please try again later.

| 

Base copy replicating, try again later  
  
404

| 

1254040

| 

BaseTokenNotFound

| 

AppToken not found  
  
404

| 

1254041

| 

TableIdNotFound

| 

Table not found  
  
404

| 

1254042

| 

ViewIdNotFound

| 

View not found  
  
404

| 

1254043

| 

RecordIdNotFound

| 

RecordIdNotFound  
  
404

| 

1254044

| 

FieldIdNotFound

| 

FieldIdNotFound  
  
404

| 

1254045

| 

FieldNameNotFound

| 

Field name does not exist  
  
500

| 

1254060

| 

TextFieldConvFail

| 

TextFieldConvFail  
  
500

| 

1254061

| 

NumberFieldConvFail

| 

NumberFieldConvFail  
  
500

| 

1254062

| 

SingleSelectFieldConvFail

| 

SingleSelectFieldConvFail  
  
500

| 

1254063

| 

MultiSelectFieldConvFail

| 

MultiSelectFieldConvFail  
  
500

| 

1254064

| 

DatetimeFieldConvFail

| 

DatetimeFieldConvFail  
  
500

| 

1254065

| 

CheckboxFieldConvFail

| 

CheckboxFieldConvFail  
  
500

| 

1254066

| 

UserFieldConvFail

| 

The value corresponding to the personnel field type is incorrect. The possible reasons are:

  * The ID type specified by the user_id_type parameter does not match the type of the provided ID.
  * An unrecognized type or structure was provided. Currently, only `id` is supported, and it must be passed as an array.
  * An `open_id` was passed across applications. If you are passing an ID across applications, it is recommended to use `user_id`. The `open_id` obtained from different applications cannot be used interchangeably.

  
  
500

| 

1254067

| 

LinkFieldConvFail

| 

LinkFieldConvFail  
  
500

| 

1254068

| 

URLFieldConvFail

| 

URLFieldConvFail  
  
500

| 

1254069

| 

AttachFieldConvFail

| 

AttachFieldConvFail  
  
400

| 

1254072

| 

Failed to convert phone field, please make sure it is correct.

| 

invalid phone format  
  
400

| 

1254100

| 

TableExceedLimit

| 

TableExceedLimit, limited to 300  
  
400

| 

1254101

| 

ViewExceedLimit

| 

ViewExceedLimit, limited to 200  
  
400

| 

1254102

| 

FileExceedLimit

| 

FileExceedLimit  
  
400

| 

1254103

| 

RecordExceedLimit

| 

RecordExceedLimit, limited to 20,000  
  
400

| 

1254104

| 

RecordAddOnceExceedLimit

| 

RecordAddOnceExceedLimit, limited to 500  
  
400

| 

1254107

| 

FilterLengthExceedLimit

| 

FilterLengthExceedLimit, limited to 2,000 characters  
  
400

| 

1254108

| 

SortLengthExceedLimit

| 

SortLengthExceedLimit, limited to 1,000 characters  
  
400

| 

1254109

| 

FormulaTableSizeExceedLimit

| 

FormulaTableSizeExceedLimit  
  
400

| 

1254130

| 

TooLargeCell

| 

TooLargeCell  
  
400

| 

1254290

| 

TooManyRequest

| 

Request too fast, try again later  
  
400

| 

1254291

| 

LockNotObtainedError

| 

The same data table does not support concurrent calls to the write interface, please check whether there is a concurrent call to the write interface. The writing interface includes: adding, modifying, and deleting records; adding, modifying, and deleting fields; modifying forms; modifying views, etc.  
  
400

| 

1254301

| 

OperationTypeError

| 

Base does not have advanced permissions enabled or does not support enabling advanced permissions  
  
400

| 

1254302

| 

RolePermNotAllow

| 

No access rights, usually caused by the table opening of advanced permissions, please add a group containing applications in the advanced permissions settings and give this group read and write permissions  
  
400

| 

1254303

| 

AttachPermNotAllow

| 

No attach permission  
  
500

| 

1255001

| 

InternalError

| 

Internal error, have any questions can be consulting service  
  
500

| 

1255002

| 

Something went wrong. Please contact technical support at https://applink.larksuite.com/client/helpdesk/open?id=6626260912531570952

| 

Internal error, have any questions can be consulting service  
  
500

| 

1255003

| 

MarshalError

| 

Serialization failed, have any questions can be consulting service  
  
500

| 

1255004

| 

UmMarshalError

| 

Deserialization failed, have any questions can be consulting service  
  
500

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
  
500

| 

1254607

| 

Data not ready, please try again later

| 

There are usually two situations when this error occurs: 1. The last submitted modification has not been processed; 2. The data is too large and the server calculation times out;This error code can be appropriately retried.  
  
[Previous:Update records](/document/server-docs/docs/bitable-v1/app-table-record/batch_update)[Next:Delete records](/document/server-docs/docs/bitable-v1/app-table-record/batch_delete)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=batch_get&project=bitable&resource=app.table.record&version=v1)

Need help with a problem?

The contents of this article

Precautions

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=cd6f4a81-36a6-43f5-9deb-ff3f073877b7&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=ff8a74bb-f158-476b-a11e-a36629d4c7a0&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fbitable-v1%2Fapp-table-record%2Fbatch_get&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=cd6f4a81-36a6-43f5-9deb-ff3f073877b7&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=ff8a74bb-f158-476b-a11e-a36629d4c7a0&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fbitable-v1%2Fapp-table-record%2Fbatch_get&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
