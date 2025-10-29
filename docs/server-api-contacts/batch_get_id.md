---
title: Obtain user ID via email or mobile number
url: https://open.larksuite.com/document/server-docs/contact-v3/user/batch_get_id
section: server-api-contacts
last_updated: Last updated on 2024-03-15
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&project=contact&version=v3&resource=user&apiName=batch_get_id)[Developer tutorials](/document/home/course)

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

Obtain user ID via email or mobile number

# Obtain user ID via email or mobile number

Last updated on 2024-03-15

The contents of this article

Request

Request header

Query parameters

Request body

Request example

Response

Response body

Response body example

# Obtain user ID via email or mobile number

This API is used to obtain user ID information via mobile number or email. The supported ID types are open_id, user_id, and union_id, which can be specified by using the query parameters.

Try It

Cases where the user ID is not returned:

  * The queried phone number or email does not exist.
  * The **Obtain user ID** permission is not enabled, resulting in the inability to return the user_id.
  * There is no permission to view user information. You can specify user permission scope in **Permissions & Scopes > Data Permissions > Range of contacts data to access** on the developer backstage application details page.
  * Querying with a corporate email will not return the user ID; the user's email address should be used instead.
  * The Token provided in the Authorization header is incorrect. For example, the Token corresponds to a different application than the one needed.
  * The queried user has left the company.



## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/contact/v3/users/batch_get_id  
  
HTTP Method| 

POST  
  
Rate Limit| 

[1000 per minute、50 per second](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN)  
  
Supported app types| 

Custom apps

Store apps  
  
Billing type| 

Unlimited  
  
Required scopes | 

Obtain user ID via email or mobile number  
  
Required field scopes| 

The response body of the API contains the following sensitive fields, and they will be returned only after corresponding scopes are added. If you do not need the fields, it is not recommended that you request the scopes.

Obtain user ID

Obtain user's employment information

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
  
user_id_type

| 

string

| 

No

| 

User ID categories

 **Example value** : "user_id"

 **Optional values are** :

  * `open_id`：Identifies a user to an app. The same user has different Open IDs in different apps. [How to get Open ID](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-openid)
  * `union_id`：Identifies a user to a tenant that acts as a developer. A user has the same Union ID in apps developed by the same developer, and has different Union IDs in apps developed by different developers. A developer can use Union ID to link the same user's identities in multiple apps.[How to get Union ID](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-union-id)
  * `user_id`：Identifies a user to a tenant. The same user has different User IDs in different tenants. In one single tenant, a user has the same User ID in all apps （including store apps）. User ID is usually used to communicate user data between different apps. [How to get User ID](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-user-id)



 **Default value** : `open_id`

 **When the value is`user_id`, the following field scopes are required**:

Obtain user ID  
  
### Request body

Parameter

| 

Type

| 

Required

| 

Description  
  
---|---|---|---  
  
emails

| 

string[]

| 

No

| 

Emails of the users to be queried( Enterprise email is not supported ). A maximum of 50 emails are supported.

Note that emails and mobiles are independent of each other, and each user mailbox returns the corresponding user ID.

The number of user IDs returned by this interface is the sum of the number of emails and the number of mobiles.

 **Example value** : ["abc@z.com"]

 **Data validation rules** :

  * Maximum length: `50`

  
  
mobiles

| 

string[]

| 

No

| 

The mobile phone number of the user to be queried, up to 50 entries.

Notice

  1. Emails and mobiles are independent of each other, and each user's mobile phone number returns the corresponding user ID.
  2. Mobile phone numbers outside of mainland China need to add a country/region code beginning with "+".



 **Example value** : ["13812345678"]

 **Data validation rules** :

  * Maximum length: `50`

  
  
include_resigned

| 

boolean

| 

No

| 

Check whether the query results include resigned employees. If the value is true, the ID of the resigned user can be queried.

 **Example value** : true

 **Default value** : `false`  
  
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
    
    	req := larkcontact.NewBatchGetIdUserReqBuilder().
    
    		UserIdType(`open_id`).
    
    		Body(larkcontact.NewBatchGetIdUserReqBodyBuilder().
    
    			Emails([]string{`zhangsan@z.com`, `lisi@a.com`}).
    
    			Mobiles([]string{`13812345678`, `13812345679`}).
    
    			Build()).
    
    		Build()
    
    	resp, err := client.Contact.User.BatchGetId(context.Background(), req)
    
    }

 **Java Request Example**
    
    
     import com.lark.oapi.Client;
    
    import com.lark.oapi.core.request.RequestOptions;
    
    import com.lark.oapi.service.contact.v3.model.BatchGetIdUserReq;
    
    import com.lark.oapi.service.contact.v3.model.BatchGetIdUserReqBody;
    
    import com.lark.oapi.service.contact.v3.model.BatchGetIdUserResp;
    
    public class Main {
    
        public static void main(String arg[]) throws Exception {
    
            Client client = Client.newBuilder("appId", "appSecret").build();
    
            BatchGetIdUserReq req = BatchGetIdUserReq.newBuilder()
    
                    .userIdType("open_id")
    
                    .batchGetIdUserReqBody(BatchGetIdUserReqBody.newBuilder()
    
                            .emails(new String[]{"zhangsan@z.com", "lisi@a.com"})
    
                            .mobiles(new String[]{"13812345678", "13812345679"})
    
                            .build())
    
                    .build();
    
            BatchGetIdUserResp resp = client.contact().user().batchGetId(req, RequestOptions.newBuilder().build());
    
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

{

"code": 0,

"msg": "success",

"data": {

"user_list": [{

"user_id": "ou_979112345678741d29069abcdef089d4",

"email": "zhanxxxxx@a.com",

"status": {

"is_frozen": false,

"is_resigned": false,

"is_activated": true,

"is_exited": false,

"is_unjoin": false

}

}, {

"user_id": "ou_919112245678741d29069abcdef096af",

"email": "lisixxxx@a.com",

"status": {

"is_frozen": false,

"is_resigned": false,

[Previous:Obtain the list of users directly under a department](/document/server-docs/contact-v3/user/find_by_department)[Next:Search Users](/document/server-docs/historic-version//user/search-users)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=batch_get_id&project=contact&resource=user&version=v3)

Need help with a problem?

The contents of this article

Request

Request header

Query parameters

Request body

Request example

Response

Response body

Response body example

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=23b9fe37-832e-4f38-bd20-8eaf60405a1a&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=0820ebb7-52a5-40bd-8e7f-5d7181b9a391&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcontact-v3%2Fuser%2Fbatch_get_id&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=23b9fe37-832e-4f38-bd20-8eaf60405a1a&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=0820ebb7-52a5-40bd-8e7f-5d7181b9a391&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcontact-v3%2Fuser%2Fbatch_get_id&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
