---
title: Obtain single user's information
url: https://open.larksuite.com/document/server-docs/contact-v3/user/get
section: server-api-contacts
last_updated: Last updated on 2025-06-27
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&project=contact&version=v3&resource=user&apiName=get)[Developer tutorials](/document/home/course)

Search content

API Call Guide

Events and callbacks

Authenticate and Authorize

Contacts

[Contacts overview](/document/server-docs/contact-v3/resources)

[FAQ](/document/server-docs/contact-v3/faq)

Contact Scope

User

[Overview](/document/server-docs/contact-v3/user/field-overview)

[Country/Region Code Reference Table](/document/server-docs/contact-v3/user/country-code-description)

[Create a user](/document/server-docs/contact-v3/user/create)

[Modify user information in part](/document/server-docs/contact-v3/user/patch)

[Update UserID](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/update_user_id)

[Obtain single user's information](/document/server-docs/contact-v3/user/get)

[Obtain multiple users' information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/batch)

[Obtain the list of users directly under a department](/document/server-docs/contact-v3/user/find_by_department)

[Obtain user ID via email or mobile number](/document/server-docs/contact-v3/user/batch_get_id)

[Search Users](/document/server-docs/historic-version//user/search-users)

[Delete User](/document/server-docs/contact-v3/user/delete)

[Restore deleted users](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/resurrect)

Events

[Fully Update User Information](/document/server-docs/contact-v3/user/update)

User group

Custom user fields

Workforce type

Department

role

role member

[Contact Scope Description](/document/server-docs/contact-v3/scope_authority)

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

Personal Settings

AI

Admin

Moments

OKR

Security and Compliance

Workplace

Feishu Master Data Management

Deprecated Version (Not Recommended)

[Server API](/document/server-docs/getting-started/getting-started)[Contacts](/document/server-docs/contact-v3/resources)[User](/document/server-docs/contact-v3/user/field-overview)

Obtain single user's information

# Obtain single user's information

Last updated on 2025-06-27

The contents of this article

Request

Request header

Path parameters

Query parameters

Request example

Response

Response body

Response body example

Error code

# Obtain single user's information

This API is used to obtain the information of a single user in Contacts.

Try It

When using `tenant_access_token`, the field department_path of the response will not be returned.

## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/contact/v3/users/:user_id  
  
HTTP Method| 

GET  
  
Rate Limit| 

[1000 per minute、50 per second](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN)  
  
Supported app types| 

Custom apps

Store apps  
  
Billing type| 

Unlimited  
  
Required scopes 

Enable any scope from the list

| 

Get basic information in contacts

Access Contacts as an app

Scope of older version

Read contacts

Scope of older version

Read Contacts as an app

Scope of older version  
  
Required field scopes| 

The response body of the API contains the following sensitive fields, and they will be returned only after corresponding scopes are added. If you do not need the fields, it is not recommended that you request the scopes.

Get user's seat information

Obtain user's basic information

Obtain user's organization information

Obtain member's department path

View member's dotted-line leader ID

Obtain user's employment information

Obtain user ID

View member's Employee Number

Obtain user's gender

View member's geo location

Only custom apps

View user's job level

Only custom apps

Obtain user's mobile number

Only custom apps

Obtain user's email information

Only custom apps

View user's job family

Only custom apps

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
  
user_id

| 

string

| 

User ID, which must match the user_id_type in the query parameter.

 **Example value** : "7be5fg9a"  
  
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

  * `open_id`：Identifies a user to an app. The same user has different Open IDs in different apps. [How to get Open ID](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-openid)
  * `union_id`：Identifies a user to a tenant that acts as a developer. A user has the same Union ID in apps developed by the same developer, and has different Union IDs in apps developed by different developers. A developer can use Union ID to link the same user's identities in multiple apps.[How to get Union ID](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-union-id)
  * `user_id`：Identifies a user to a tenant. The same user has different User IDs in different tenants. In one single tenant, a user has the same User ID in all apps （including store apps）. User ID is usually used to communicate user data between different apps. [How to get User ID](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-user-id)



 **Default value** : `open_id`

 **When the value is`user_id`, the following field scopes are required**:

Obtain user ID  
  
department_id_type

| 

string

| 

No

| 

Type of department ID used in this call

 **Example value** : "open_department_id"

 **Optional values are** :

  * `department_id`：a unique ID used to identify a department within a tenant
  * `open_department_id`：used to identify a department in a specific application. The open_department_id of the same department across different applications is the same.



 **Default value** : `open_department_id`  
  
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

"github.com/larksuite/

oapi-sdk-go/v3/service/contact/

v3"

)

// SDK 使用文档：https://open.

feishu.cn/document/uAjLw4CM/

 **Go Request Example**
    
    
     import (
    
    	"context"
    
    	"github.com/larksuite/oapi-sdk-go/v3"
    
    	"github.com/larksuite/oapi-sdk-go/v3/service/contact/v3"
    
    )
    
    func main() {
    
    	client := lark.NewClient("appID", "appSecret")
    
    	req := larkcontact.NewGetUserReqBuilder().
    
    		UserId(`ou_7dab8a3d3cdcc9da365777c7ad535d62`).
    
    		UserIdType(`open_id`).
    
    		DepartmentIdType(`open_department_id`).
    
    		Build()
    
    	resp, err := client.Contact.User.Get(context.Background(), req)
    
    }

 **Java Request Example**
    
    
     import com.lark.oapi.Client;
    
    import com.lark.oapi.service.contact.v3.model.*;
    
    import com.lark.oapi.core.request.RequestOptions;
    
    public class Main {
    
        public static void main(String arg[]) throws Exception {
    
            Client client = Client.newBuilder("appId", "appSecret").build();
    
            GetUserReq req = GetUserReq.newBuilder()
    
                    .userId("ou_7dab8a3d3cdcc9da365777c7ad535d62")
    
                    .userIdType("open_id")
    
                    .departmentIdType("open_department_id")
    
                    .build();
    
            GetUserResp resp = client.contact().user().get(req, RequestOptions.newBuilder().build());
    
        }
    
    }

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

{"code":0,

"msg":"success",

"data":{"user":{"union_id":"on_94a1ee5551019f18cd73d9f111898cf2",

"user_id":"3e3cf96b",

"open_id":"ou_7dab8a3d3cdcc9da365777c7ad535d62",

"name":"John",

"en_name":"San Zhang",

"nickname":"Alex Zhang",

"email":"Alex@gmail.com",

"mobile":"13011111111(Other examples, Mobile numbers in mainland China：13011111111 or +8613011111111；

Overseas mobile numbers: +41446681800)",

"mobile_visible":false,

"gender":1,

"avatar":{"avatar_72":"https://foo.icon.com/xxxx",

"avatar_240":"https://foo.icon.com/xxxx",

"avatar_640":"https://foo.icon.com/xxxx",

"avatar_origin":"https://foo.icon.com/xxxx"},

"status":{"is_frozen":false,

"is_resigned":false,

"is_activated":true,

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
400

| 

41050

| 

no user authority

| 

The user must be within the range of contacts data that the app can access. [Learn more](/document/ukTMukTMukTM/uETNz4SM1MjLxUzM/v3/guides/scope_authority).  
  
400

| 

40001

| 

invalid parameter

| 

Parameter error.  
  
400

| 

41012

| 

user id invalid error

| 

Invalid user ID.  
  
400

| 

40003

| 

internal error

| 

Internal error. Please provide the X-Request-Id to our agent. [Contact support](https://applink.larksuite.com/client/helpdesk/open?id  
  
[Previous:Update UserID](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/update_user_id)[Next:Obtain multiple users' information](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/batch)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=get&project=contact&resource=user&version=v3)

Need help with a problem?

The contents of this article

Request

Request header

Path parameters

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=de092805-185a-4e7e-b68e-f7569092eea9&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=7b298742-4a1c-447a-a07e-68aae443f04f&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcontact-v3%2Fuser%2Fget&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=de092805-185a-4e7e-b68e-f7569092eea9&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=7b298742-4a1c-447a-a07e-68aae443f04f&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcontact-v3%2Fuser%2Fget&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
