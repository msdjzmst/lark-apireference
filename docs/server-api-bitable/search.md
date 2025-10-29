---
title: Search records
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/search
section: server-api-bitable
last_updated: Last updated on 2025-07-28
---



[API Explorer](/api-explorer?from=op_doc_tab&project=bitable&version=v1&resource=app.table.record&apiName=search)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Docs](/document/server-docs/docs/docs-overview)[Base](/document/server-docs/docs/bitable-v1/bitable-overview)[Record](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/bitable-record-data-structure-overview)

Search records

# Search records

Last updated on 2025-07-28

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

# Search records

This api is used to query existing records in the table. A maximum of 500 rows of records can be queried at a time, and paging is supported.

Try It

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/bitable/v1/apps/:app_token/tables/:table_id/records/search  
  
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

Obtain user ID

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

The unique identifier of the Bitable App. Different forms of Bitable have different ways of obtaining app_token:

  * If a Bitable URL begins with **larksuite.com/base** , the app_token of the Base is the string that follows **base**.

  * If Bitable's URL starts with **larksuite.com/base** , you need to call the Knowledge Base related [Get Wiki Workspace Node Information](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/wiki-v2/space/get_node) interface to get Bitable's app_token. When the value of obj_type is bitable, the value of the obj_token field is the app_token of Bitable.




 **Example value** : "NQRxbRkBMa6OnZsjtERcxhNWnNh"

 **Data validation rules** :

  * Length range: `0` characters ～ `100` characters

  
  
table_id

| 

string

| 

Bitable data table unique identifier. How to get:

  * You can get the table_id through the Bitable URL. The highlighted part of the image below is the table_id of the current data table.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  * table_id can also be obtained through the [list data table](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table/list) interface




 **Example value** : "tbl0xe5g8PP3U3cS"

 **Data validation rules** :

  * Length range: `0` characters ～ `50` characters

  
  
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

 **Example value** : "eVQrYzJBNDNONlk4VFZBZVlSdzlKdFJ4bVVHVExENDNKVHoxaVdiVnViQT0="  
  
page_size

| 

int

| 

No

| 

Page size. The maximum value is 500

 **Example value** : 10

 **Default value** : `20`  
  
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
  
view_id

| 

string

| 

No

| 

Base view unique device identifier [view_id description](/document/uAjLw4CM/ukTMukTMukTM/bitable/notification#8121eebe)

 **Example value** : "vewp7nmiS4"

 **Data validation rules** :

  * Length range: `0` characters ～ `50` characters

  
  
field_names

| 

string[]

| 

No

| 

field_names

 **Example value** : ["fieldName1"]

 **Data validation rules** :

  * Length range: `0` ～ `200`

  
  
sort

| 

sort[]

| 

No

| 

Data validation rules

 **Data validation rules** :

  * Length range: `0` ～ `100`

  
  
filter

| 

filter_info

| 

No

| 

Refer to the [Record Filter Parameter Filling Guide](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/record-filter-guide) to learn how to fill in the filter.  
  
automatic_fields

| 

boolean

| 

No

| 

Whether to automatically calculate and return the four types of fields: creation time (`created_time`), modification time (`last_modified_time`), creator (`created_by`), and modifier (`last_modified_by`). The default is false, indicating they will not be returned.

 **Example value** : false  
  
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

curl -i -X POST 'https://open.

larksuite.com/open-apis/bitable/

v1/apps/

NQRxbRkBMa6OnZsjtERcxhNWnNh/

tables/tbl0xe5g8PP3U3cS/records/

search?page_size=10&

page_token=eVQrYzJBNDNONlk4VFZBZV

lSdzlKdFJ4bVVHVExENDNKVHoxaVdiVnV

iQT0%3D&user_id_type=open_id' \

-H 'Authorization: Bearer 

t-7f1b******8e560' \

-H 'Content-Type: application/

json' \

-d '{

"automatic_fields": false,

"field_names": [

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

"code":0,

"data":{

"has_more":false,

"items":[

{

"created_by":{

"avatar_url":"https://internal-api-lark-file.larksuite.com/static-resource/v1/06d568cb-f464-4c2e-bd03-76512c545c5j~?image_size=72x72&amp;cut_type=default-face&amp;quality=&amp;format=jpeg&amp;sticker_format=.webp",

"email":"",

"en_name":"测试1",

"id":"ou_92945f86a98bba075174776959c90eda",

"name":"测试1"

},

"created_time":1691049973000,

"fields":{

"人员":[

{

"avatar_url":"https://internal-api-lark-file.larksuite.com/static-resource/v1/b2-7619-4b8a-b27b-c72d90b06a2j~?image_size=72x72&amp;cut_type=default-face&amp;quality=&amp;format=jpeg&amp;sticker_format=.webp",

"email":"zhangsan.leben@bytedance.com",

"en_name":"ZhangSan",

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
  
400

| 

1254011

| 

Page size must greater than 0.

| 

invalid page_size  
  
200

| 

1254016

| 

InvalidSort

| 

invalid sort  
  
200

| 

1254018

| 

InvalidFilter

| 

The filter parameter is incorrect. Please refer to [Record filter development guide](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/record-filter-guide) for information on how to fill in the filter parameter.  
  
200

| 

1254024

| 

InvalidFieldNames

| 

InvalidFieldNames  
  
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

1254045

| 

FieldNameNotFound

| 

Field name does not exist  
  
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

1254068

| 

URLFieldConvFail

| 

URLFieldConvFail  
  
200

| 

1254069

| 

AttachFieldConvFail

| 

AttachFieldConvFail  
  
200

| 

1254072

| 

Failed to convert phone field, please make sure it is correct.

| 

invalid phone format  
  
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

1254107

| 

FilterLengthExceedLimit

| 

FilterLengthExceedLimit, limited to 2,000 characters  
  
200

| 

1254108

| 

SortLengthExceedLimit

| 

SortLengthExceedLimit, limited to 1,000 characters  
  
200

| 

1254109

| 

FormulaTableSizeExceedLimit

| 

FormulaTableSizeExceedLimit  
  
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

1254302

| 

Permission denied.

| 

No access rights, usually caused by the table opening of advanced permissions, please add a group containing applications in the advanced permissions settings and give this group read and write permissions  
  
200

| 

1254303

| 

AttachPermNotAllow

| 

No attach permission  
  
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
  
[Previous:Update a record](/document/server-docs/docs/bitable-v1/app-table-record/update)[Next:Delete a record](/document/server-docs/docs/bitable-v1/app-table-record/delete)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=search&project=bitable&resource=app.table.record&version=v1)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=56ca4ebc-5737-456a-b0a6-b5f7b03ec75d&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=f131da28-b638-42b6-b856-33a839181430&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fbitable-v1%2Fapp-table-record%2Fsearch&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=56ca4ebc-5737-456a-b0a6-b5f7b03ec75d&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=f131da28-b638-42b6-b856-33a839181430&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fbitable-v1%2Fapp-table-record%2Fsearch&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
