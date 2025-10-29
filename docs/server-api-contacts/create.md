---
title: Create a user
url: https://open.larksuite.com/document/server-docs/contact-v3/user/create
section: server-api-contacts
last_updated: Last updated on 2023-12-26
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&project=contact&version=v3&resource=user&apiName=create)[Developer tutorials](/document/home/course)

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

Create a user

# Create a user

Last updated on 2023-12-26

The contents of this article

Request

Request header

Query parameters

Request body

Request example

Response

Response body

Response body example

Error code

# Create a user

This API is used to create a user in Contacts when a new employee is employed. After a user is created, only data within the data scope will be returned. For the relationship between data scopes and fields, refer to [App scopes](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN).

Try It

  * A user can be added only when the app has the scope to access contacts of all departments of the user. To add a user under the root department, the app must have the scope to access all users.
  * Store apps have no scope to call this API.
  * After a user is created, an invitation text message or email will be sent to the user. The user must agree to join the team before they can access the team.-The mobile phone number is not returned in the returned data. If necessary, please re-query the user information to obtain the mobile phone number.



  * When in [mixed license mode](/document/uAjLw4CM/ukTMukTMukTM/tenant-v2/tenant-product_assign_info/query), the Seat field is required.



## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/contact/v3/users  
  
HTTP Method| 

POST  
  
Rate Limit| 

[1000 per minute、50 per second](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN)  
  
Supported app types| 

Only custom apps  
  
Billing type| 

Unlimited  
  
Required scopes | 

Update Contacts

Only custom apps  
  
Required field scopes| 

The response body of the API contains the following sensitive fields, and they will be returned only after corresponding scopes are added. If you do not need the fields, it is not recommended that you request the scopes.

Obtain user's basic information

Obtain user's organization information

View member's dotted-line leader ID

Obtain user's employment information

Obtain user ID

View member's Employee Number

Obtain user's gender

View user's job level

Only custom apps

Obtain user's mobile number

Only custom apps

View member's geo location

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

Type of department ID used in this call.

For the information of different IDs and how to obtain them, refer to [Department IDs](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/field-overview#23857fe0).

 **Example value** : "open_department_id"

 **Optional values are** :

  * `department_id`：Identify the department with the custom department_id
  * `open_department_id`：Identify the department with open_department_id



 **Default value** : `open_department_id`  
  
client_token

| 

string

| 

No

| 

Used to determine whether it is the same request.

 **Example value** : "xxxx-xxxxx-xxx"  
  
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
  
user_id

| 

string

| 

No

| 

Unique identifier of the user in the tenant, namely the user's user_id. For information of different IDs, refer to [User-related IDs](/document/home/user-identity-introduction/introduction).

 **Example value** : "3e3cf96b"  
  
name

| 

string

| 

Yes

| 

User name

 **Example value** : "John"

 **Data validation rules** :

  * Minimum length: `1` characters

  
  
en_name

| 

string

| 

No

| 

English name

 **Example value** : "San Zhang"  
  
nickname

| 

string

| 

No

| 

Alias

 **Example value** : "Alex Zhang"  
  
email

| 

string

| 

No

| 

Email Address.Note that

  1. non +86 mobile number members must also add an email address
  2. Email cannot be repeated



 **Example value** : "Alex@gmail.com"  
  
mobile

| 

string

| 

Yes

| 

  1. The mobile number cannot be repeated within the organization.
  2. Uncertified enterprises only support adding mobile numbers in mainland China. Enterprises certified by Lark are allowed to add overseas mobile numbers.
  3. The area code must contain the plus sign +.
  4. This mobile field is not required in the overseas version of Lark



 **Example value** : "13011111111(Other examples, Mobile numbers in mainland China：13011111111 or +8613011111111；Overseas mobile numbers: +41446681800)"  
  
mobile_visible

| 

boolean

| 

No

| 

Visibility of mobile number. true: visible (default), false: invisible. If it is set to false, the employee's mobile number will be invisible to other company members.

 **Example value** : false  
  
gender

| 

int

| 

No

| 

Gender

 **Example value** : 1

 **Optional values are** :

  * `0`：Unknown
  * `1`：Male
  * `2`：Female

  
  
avatar_key

| 

string

| 

No

| 

File key of the profile photo. You can upload an image by calling the "Upload Image" API in "Messenger > Message > Images" to obtain the file key.

The document refer to [upload images](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/image/create)

 **Example value** : "2500c7a9-5fff-4d9a-a2de-3d59614ae28g"  
  
department_ids

| 

string[]

| 

Yes

| 

List of IDs of the user's departments. A user can belong to multiple departments.

The ID value matches the department_id_type in the query parameter.

For information about different IDs, see [Department IDs](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/department/field-overview#23857fe0).

 **Example value** : ["od-4e6ac4d14bcd5071a37a39de902c7141"]  
  
leader_user_id

| 

string

| 

No

| 

User ID of the user's direct manager. The ID value matches the user_id_type in the query parameter.

For information about different IDs, see [User-related IDs](/document/home/user-identity-introduction/introduction).

 **Example value** : "ou_7dab8a3d3cdcc9da365777c7ad535d62"  
  
city

| 

string

| 

No

| 

work city

 **Example value** : "Hangzhou"  
  
country

| 

string

| 

No

| 

Country or region code. Refer to the [list of country/region codes](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/country-code-description) for details.

 **Example value** : "CN"  
  
work_station

| 

string

| 

No

| 

Seat ID

 **Example value** : "North building-H34"  
  
join_time

| 

int

| 

No

| 

Entry time, in timestamp format, in seconds since January 1, 1970

 **Example value** : 2147483647  
  
employee_no

| 

string

| 

No

| 

Employee ID

 **Example value** : "1"  
  
employee_type

| 

int

| 

Yes

| 

Employee type. Optional values are:

  * `1`: Regular
  * `2`: Intern
  * `3`: Outsourcing
  * `4`: Contractor
  * `5`: Consultant  
The int value of the custom employee type can also be read, and the name of the custom employee type for the tenant can be obtained through the API:  
[Obtain workforce type](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/employee_type_enum/list)



 **Example value** : 1  
  
orders

| 

user_order[]

| 

No

| 

User sorting information .

Indicating the order of personnel in the organizational structure. Personnel may exist in multiple departments and have different orders.  
  
custom_attrs

| 

user_custom_attr[]

| 

No

| 

Custom field. Make sure your company administrator has enabled "Allow to invoke by Open Platform's Contacts API" in Admin > Organization > Member Profile > Custom Fields > Global Settings; otherwise, this field will not take effect or be returned.

more detail see [FQAs](/document/ugTN1YjL4UTN24CO1UjN/uQzN1YjL0cTN24CN3UjN#77061525)  
  
enterprise_email

| 

string

| 

No

| 

Business email. Make sure that Lark Business Mail has been enabled in Admin.

When create user, the detail of enterprise email see [FQAs](/document/ugTN1YjL4UTN24CO1UjN/uQzN1YjL0cTN24CN3UjN#77061525)

 **Example value** : "demo@mail.com"  
  
job_title

| 

string

| 

No

| 

Job title

 **Example value** : "xxxxx"  
  
geo

| 

string

| 

No

| 

geo

 **Example value** : "cn"  
  
job_level_id

| 

string

| 

No

| 

Job level

 **Example value** : "mga5oa8ayjlp9rb"  
  
job_family_id

| 

string

| 

No

| 

Job family

 **Example value** : "mga5oa8ayjlp9rb"  
  
subscription_ids

| 

string[]

| 

No

| 

The list of seat IDs assigned to users needs to be enabled with the "Assign User Seats" permission. The available seat ID of the tenant can be obtained through the interface below, see [Get Enterprise Seat Information] (/ssl: ttdoc/uAjLw4CM/ukTMukTMukTM/tenant-v2/tenant-product_assign_info/query). This field is required in mixed license mode.

 **Example value** : ["23213213213123123"]  
  
dotted_line_leader_user_ids

| 

string[]

| 

No

| 

dotted_line_leader_user_ids

 **Example value** : ["ou_7dab8a3d3cdcc9da365777c7ad535d62"]  
  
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
    
    	req := larkcontact.NewCreateUserReqBuilder().
    
    		UserIdType(`open_id`).
    
    		User(larkcontact.NewUserBuilder().
    
    			Name(`zhangsan`).
    
    			Mobile(`13011111111`).
    
    			DepartmentIds([]string{`od-4e6ac4d14bcd5071a37a39de902c7141`}).
    
    			EmployeeType(1).
    
    			Build()).
    
    		Build()
    
    	resp, err := client.Contact.User.Create(context.Background(), req)
    
    }

 **Java Request Example**
    
    
     import com.lark.oapi.Client;
    
    import com.lark.oapi.core.request.RequestOptions;
    
    import com.lark.oapi.service.contact.v3.model.CreateUserReq;
    
    import com.lark.oapi.service.contact.v3.model.CreateUserResp;
    
    import com.lark.oapi.service.contact.v3.model.User;
    
    public class Main {
    
        public static void main(String arg[]) throws Exception {
    
            Client client = Client.newBuilder("appId", "appSecret").build();
    
            CreateUserReq req = CreateUserReq.newBuilder()
    
                    .userIdType("open_id")
    
                    .user(User.newBuilder()
    
                            .name("zhangsan")
    
                            .mobile("13011111111")
    
                            .departmentIds(new String[]{"od-4e6ac4d14bcd5071a37a39de902c7141"})
    
                            .employeeType(1)
    
                            .build())
    
                    .build();
    
            CreateUserResp resp = client.contact().user().create(req, RequestOptions.newBuilder().build());
    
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

"avatar_key":"2500c7a9-5fff-4d9a-a2de-3d59614ae28g",

"avatar":{"avatar_72":"https://foo.icon.com/xxxx",

"avatar_240":"https://foo.icon.com/xxxx",

"avatar_640":"https://foo.icon.com/xxxx",

"avatar_origin":"https://foo.icon.com/xxxx"},

"status":{"is_frozen":false,

"is_resigned":false,

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
400

| 

41001

| 

mobile has already exist error

| 

Mobile number already exists.  
  
400

| 

41002

| 

email has already exist error

| 

Email already exists.  
  
409

| 

41003

| 

user account conflict error

| 

User's contact information involves two Lark accounts. Unable to add. The user can change the mobile number or email, or delete the account linked to the mobile number or email first, and create a new user or update the user. For how to delete an account, visit [Help Center]

For more information about this error, please refer to the description in [General Error Codes](\(/document/ukTMukTMukTM/ugjM14COyUjL4ITN#74588198\))  
  
400

| 

41004

| 

mobile is invalid error

| 

Invalid mobile number. Check whether the mobile number format is correct.  
  
400

| 

41005

| 

email is invalid error

| 

Invalid email address.  
  
400

| 

41006

| 

no user name error

| 

No user name set.  
  
400

| 

41007

| 

exceed uncertain tenant seat limit error

| 

The number of users of an unverified tenant cannot exceed the limit.  
  
400

| 

41008

| 

exceed bill seat limit error

| 

The number of users in the tenant exceeds the limit.  
  
400

| 

41009

| 

no email or mobile error

| 

Email and mobile number cannot be both empty.  
  
400

| 

41010

| 

no mobile error

| 

Mobile number cannot be empty.  
  
400

| 

41011

| 

userID already exist error

| 

user_id is the unique ID of a user in a company and cannot be duplicated.  
  
400

| 

41012

| 

user id invalid error

| 

Invalid user ID.  
  
400

| 

41013

| 

exceed userID update limit error

| 

The number of user ID updates exceeds the limit.  
  
400

| 

41014

| 

user name sensitive error

| 

Name contains sensitive information. For any questions, contact support.  
  
400

| 

41015

| 

idp type invalid error error

| 

Invalid login type.  
  
400

| 

41016

| 

department has too many users error

| 

There are too many users in a department and the number of users exceeds the maximum limit  
  
400

| 

41017

| 

department is required error

| 

Department information cannot be empty.  
  
400

| 

41018

| 

position info is invalid error

| 

Invalid position information.  
  
400

| 

41019

| 

position department is invalid error

| 

Invalid position department.  
  
400

| 

41020

| 

position code has already exist error

| 

Invalid position code.  
  
400

| 

41021

| 

position multiple main count error

| 

Only one key position can be set for a user.  
  
400

| 

41022

| 

user tenant not match error

| 

Check if another company's credential is used to access the resources of this company.  
  
400

| 

41025

| 

order department invalid error

| 

The department ID in the requested user sorting information must be one of the user's department IDs.  
  
504

| 

41027

| 

create account failed error

| 

Failed to create user.  
  
405

| 

41028

| 

user multi department need upgrade visibility error

| 

Update the supplemental rules for "Visible scope of organization" in Admin.  
  
400

| 

41029

| 

create or update user multi department error

| 

The company does not allow a user to join multiple departments. For any questions, contact support.  
  
400

| 

41030

| 

set leader to oneself error

| 

Check the user's direct manager parameter.  
  
504

| 

41031

| 

position feature not enable error

| 

Unable to set user's position information in the company. For any questions, contact support.  
  
504

| 

41032

| 

user multi department feature not enable error

| 

The company does not allow a user to join multiple departments. For any questions, contact support.  
  
400

| 

41033

| 

user in too many departments error

| 

A user cannot belong to more than 50 departments. Please check.  
  
400

| 

41034

| 

email prefix already exist error

| 

Email prefix already exists.  
  
400

| 

41035

| 

email prefix is invalid error

| 

Invalid email prefix. Check the spelling.  
  
400

| 

41036

| 

avatar key is invalid error

| 

Invalid profile photo key.  
  
400

| 

41037

| 

avatar key is sensitive error

| 

Profile photo key contains sensitive information.  
  
400

| 

41038

| 

gender is invalid error

| 

Invalid gender. Please check.  
  
400

| 

41040

| 

user name is null error

| 

User name cannot be empty.  
  
400

| 

41041

| 

department id is not assigned error

| 

User's department cannot be empty.  
  
400

| 

41042

| 

join time is invalid error

| 

User's join time cannot be empty.  
  
400

| 

41043

| 

employee id is invalid error

| 

Invalid user ID. The length must be between 1 and 64 bytes.  
  
400

| 

41044

| 

Custom attribute is not set error

| 

Please set the custom field. The field ID must be specified. The field ID can be obtained through the API "Obtain company's custom fields".  
  
400

| 

41045

| 

Custom attribute id is not exist error

| 

Custom field ID does not exist. Check the source of the custom field ID. The custom field ID can be obtained through the API "Obtain company's custom fields".  
  
400

| 

41046

| 

Custom attribute value is not set error

| 

Please set the custom field. The value field must be specified.  
  
400

| 

41047

| 

Custom attribute href text is null error

| 

Please set the custom field of the HREF type. The text field is required.  
  
400

| 

41048

| 

Custom attribute href url is null error

| 

Please set the custom field of the HREF type. The url field is required.  
  
400

| 

41051

| 

user id info not provide error

| 

User ID not specified.  
  
400

| 

41052

| 

user resign acceptor is invalid error

| 

Invalid user resignation approver.  
  
409

| 

41053

| 

user has already exist error

| 

User already exists.  
  
400

| 

40003

| 

internal error

| 

Internal error. Please provide the X-Request-Id to our agent. [Contact support](https://applink.larksuite.com/client/helpdesk/open?id  
  
403

| 

40004

| 

no dept authority error

| 

The department must be within the range of contacts data that the app can access. [Learn more](/document/ukTMukTMukTM/uETNz4SM1MjLxUzM/v3/guides/scope_authority)  
  
400

| 

40021

| 

no a same request error

| 

The two actions do not belong to the same request. Check whether the request value was changed.  
  
400

| 

41054

| 

need send email but not set mail

| 

Check whether an email is set.  
  
400

| 

41055

| 

need send sms but not set mobile

| 

Check whether a mobile number is set.  
  
400

| 

41059

| 

invalid employee type error

| 

User's employee type is incorrect. Fill in a number between 1 and 5. 1: Regular, 2: Intern, 3: Outsourcing, 4: Contractor, 5: Consultant.  
  
400

| 

41060

| 

inactive employee type error

| 

Employee type not used by the company. Consult the administrator.  
  
400

| 

41063

| 

job_title length exceed 100 character

| 

Job title exceeds 100 characters. Check the field length.  
  
400

| 

41068

| 

Number of email aliases exceeds the upper limit

| 

The number of business email accounts has reached the limit. Contact the company administrator.  
  
400

| 

41069

| 

Business email is in the recycle bin

| 

Business email is being recycled and cannot be used.  
  
400

| 

41070

| 

name length exceed 64 character

| 

Name exceeds 64 characters.  
  
400

| 

41071

| 

en_name length exceed 64 character

| 

English name exceeds 64 characters.  
  
400

| 

41072

| 

nickname length exceed 64 character

| 

Alias exceeds 64 characters.  
  
400

| 

44001

| 

business email domain not available error

| 

No business email domain for the company. Contact the company administrator.  
  
400

| 

44004

| 

this user has been joined too many tenants recently

| 

The user has been added to too many teams.  
  
400

| 

44006

| 

name length exceed 64 character

| 

Name exceeds 64 characters.  
  
400

| 

44007

| 

en_name length exceed 64 character

| 

English name exceeds 64 characters.  
  
400

| 

44008

| 

nickname length exceed 64 character

| 

Alias exceeds 64 characters.  
  
400

| 

44009

| 

this tenant has been create too many users recently

| 

Too many members have been added to the team.  
  
400

| 

44012

| 

Adding user has been intercepted. Contact Lark Customer Service

| 

Failed to add the user. For details, contact the Lark agent.  
  
400

| 

44013

| 

User enterprise Email password is not valid

| 

The user's enterprise email password entered is invalid, please modify it and try again.  
  
400

| 

44016

| 

can not set enterprise email password

| 

Failed to set the enterprise email password, please confirm whether you have the corresponding permission.  
  
400

| 

44018

| 

lark not support +86 mobile

| 

Lark does not support the use of + 86 mobile phone number, please modify the contact information and try again.  
  
400

| 

44019

| 

Lark does not support the use of + 86 mobile phone number, please modify the contact information and try again.

| 

Uncertified enterprises only support adding +86 mobile numbers. Please complete Lark verification before adding non +86 phone numbers.  
  
400

| 

44020

| 

mobile and email need together exist

| 

Note that non +86 mobile number members must also add an email address  
  
400

| 

44021

| 

Leader is resigned

| 

The person in charge has resigned  
  
400

| 

44022

| 

leaderID is Invalid

| 

Person in charge is an invalid parameter  
  
400

| 

44023

| 

exceed feature contact seat limit

| 

Exceeds the address book limit of the plan  
  
400

| 

44024

| 

User enterprise email has already been registered as a member's account

| 

User's email has been registered  
  
400

| 

44038

| 

req set user geo not find in geo list

| 

req set user geo not find in geo list  
  
400

| 

44039

| 

not set geo name auth

| 

not set geo name auth  
  
400

| 

44040

| 

tenant not open mg not set geo name

| 

The tenant cannot set the geo field if the MG has not been activated  
  
400

| 

44044

| 

invalid job level id

| 

invalid job level id  
  
400

| 

44045

| 

invalid job family id

| 

invalid job family id  
  
400

| 

44046

| 

User license subscription id must not empty in multi-license tenant

| 

Specify seat id when creating user  
  
400

| 

44047

| 

License subscription id exceeds limit

| 

The seat id has exceeded the upper limit  
  
400

| 

44048

| 

User license subscription id invalid

| 

Please confirm to pass in the correct seat id  
  
403

| 

44050

| 

Not setting subscription ids auth

| 

Please open the "Assign User Seats" permission.  
  
400

| 

44051

| 

employee_no already existed

| 

Employee job number duplicate, please modify and try again.  
  
400

| 

41410

| 

The main department must be the first department among the user's departments (department_order is the max)

| 

The main department must be the first department among the user's departments (department_order is the max)  
  
[Previous:Country/Region Code Reference Table](/document/server-docs/contact-v3/user/country-code-description)[Next:Modify user information in part](/document/server-docs/contact-v3/user/patch)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=create&project=contact&resource=user&version=v3)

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

Error code

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=ef276ff0-e9a9-4c05-8e21-71b2217ce1aa&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=e7828018-9006-482f-b2fd-c1e39ce4dd08&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcontact-v3%2Fuser%2Fcreate&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=ef276ff0-e9a9-4c05-8e21-71b2217ce1aa&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=e7828018-9006-482f-b2fd-c1e39ce4dd08&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fcontact-v3%2Fuser%2Fcreate&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
