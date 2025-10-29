---
title: Obtain company assign information
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/tenant-v2/tenant-product_assign_info/query
section: server-api-contacts
last_updated: Last updated on 2023-08-24
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&project=tenant&version=v2&resource=tenant.product_assign_info&apiName=query)[Developer tutorials](/document/home/course)

Search content

API Call Guide

Events and callbacks

Authenticate and Authorize

Contacts

Organization

Messaging

Group Chat

Lark Card

Feed

Docs

Calendar

Video Conferencing

Minutes

Attendance

Approval

Bot

Tasks v2

Email

App Information

Company Information

Tenant Product Assign Info

[Obtain company assign information](/document/uAjLw4CM/ukTMukTMukTM/tenant-v2/tenant-product_assign_info/query)

Tenant

Personal Settings

AI

Admin

Moments

OKR

Security and Compliance

Workplace

Feishu Master Data Management

Deprecated Version (Not Recommended)

[Server API](/document/server-docs/getting-started/getting-started)[Company Information](/document/uAjLw4CM/ukTMukTMukTM/tenant-v2/tenant-product_assign_info/query)[Tenant Product Assign Info](/document/uAjLw4CM/ukTMukTMukTM/tenant-v2/tenant-product_assign_info/query)

Obtain company assign information

# Obtain company assign information

Last updated on 2023-08-24

The contents of this article

Request

Request header

Request example

Response

Response body

Response body example

Error code

# Obtain company seat information

Obtain the seat list to be allocated under the tenant, including seat name, subscription ID, quantity and validity period.

Try It

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/tenant/v2/tenant/assign_info_list/query  
  
HTTP Method| 

GET  
  
Rate Limit| 

[100 per minute](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN)  
  
Supported app types| 

Custom apps

Store apps  
  
Billing type| 

Basic API  
  
Required scopes | 

Get seats information in tenant  
  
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

10

11

package main

import (

"context"

"fmt"

"github.com/larksuite/

oapi-sdk-go/v3"

"github.com/larksuite/

oapi-sdk-go/v3/core"

)

// SDK 使用文档：https://open.

feishu.cn/document/uAjLw4CM/

ukTMukTMukTM/server-side-sdk/

golang-sdk-guide/preparations

// 复制该 Demo 后, 需要将 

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

"assign_info_list": [

{

"subscription_id": "7079609167680782300",

"license_plan_key": "suite_enterprise_e5",

"product_name": "旗舰版 E5",

"i18n_name": {

"zh_cn": "zh_cn_name",

"ja_jp": "ja_jp_name",

"en_us": "en_name"

},

"total_seats": "500",

"assigned_seats": "20",

"start_time": "1674981000",

"end_time": "1674991000"

}

]

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
400

| 

1180001

| 

param is invalid

| 

please check the request parameters  
  
[Previous:App has been reviewed](/document/server-docs/application-v6/event/audit)[Next:Get Tenant Information](/document/server-docs/tenant-v2/tenant/query)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=query&project=tenant&resource=tenant.product_assign_info&version=v2)

Need help with a problem?

The contents of this article

Request

Request header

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=c3f3af80-be6b-4ab5-ba9b-dc49990f4205&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=e79a56be-59a0-4217-9b70-d25fe14b1acb&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Ftenant-v2%2Ftenant-product_assign_info%2Fquery&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=c3f3af80-be6b-4ab5-ba9b-dc49990f4205&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=e79a56be-59a0-4217-9b70-d25fe14b1acb&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Ftenant-v2%2Ftenant-product_assign_info%2Fquery&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
