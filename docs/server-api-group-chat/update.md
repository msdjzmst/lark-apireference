---
title: Update group information
url: https://open.larksuite.com/document/server-docs/group/chat/update
section: server-api-group-chat
last_updated: Last updated on 2024-06-05
---



[API Explorer](/api-explorer?from=op_doc_tab&project=im&version=v1&resource=chat&apiName=update)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Group Chat](/document/server-docs/group/overview)[Group management](/document/server-docs/group/chat/intro)

Update group information

# Update group information

Last updated on 2024-06-05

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

# Update group information

Updates the group profile photo, name, description, and configuration, or assigns new group owner.

Try It

Notes:

  * The [bot ability](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability) needs to be enabled for the app.
  * For group owners/group administrators or bots who have created a group and have the Update the information of groups created by app permission, all information can be updated.
  * For group members or bots that do not meet the above permission conditions:
    * If not enabled Only group owner and group admin can edit group .infoConfiguration, only group avatar, group name, group description, and group international name information can be updated.
    * If enabled Only group owner and group admin can edit group infoConfiguration, no group information can be modified.
  * If update the Permission to add users/bots to a group and Group sharing permission at the same time, these two settings need to meet the following conditions:
    * If not enabled Only group owner and group admin can invite users or robots into the group, you need to set Group sharing permission for allowed
    * If enabled Only group owner and group admin can invite users or robots into the group, you need to set Group sharing permission for not allowed



## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/im/v1/chats/:chat_id  
  
HTTP Method| 

PUT  
  
Rate Limit| 

[1000 per minute、50 per second](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN)  
  
Supported app types| 

Custom apps

Store apps  
  
Billing type| 

Basic API  
  
Required scopes 

Enable any scope from the list

| 

Obtain and update group information

Update group information  
  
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
  
chat_id

| 

string

| 

Group ID. For details, refer to [Group ID description](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-id-description).

 **Note** : Only support group IDs whose group mode is `group`.

 **Example value** : "oc_a0553eda9014c201e6969b478895c230"  
  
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
  
avatar

| 

string

| 

No

| 

The image key that corresponds to the group profile photo. It can be obtained using the [Upload image](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/image/create) API. (Note: The image_type of the uploaded image needs to be specified as avatar)

 **Example value** : "default-avatar_44ae0ca3-e140-494b-956f-78091e348435"  
  
name

| 

string

| 

No

| 

Group name

 **Example value** : "Group chat"  
  
description

| 

string

| 

No

| 

Group description

 **Example value** : "Test group description"  
  
i18n_names

| 

i18n_names

| 

No

| 

Internationalized group name  
  
add_member_permission

| 

string

| 

No

| 

Permission to add users/bots to a group

Notes：

  * If the value is set to `only_owner`, then share_card_permission can only be set to `not_allowed`.
  * If the value is set to `all_members`, then share_card_permission can only be set to `allowed`.



 **Optional values are** :

  * `only_owner`: Only the group owner and admins
  * `all_members`: All members



 **Example value** : "all_members"  
  
share_card_permission

| 

string

| 

No

| 

Group sharing permission

 **Optional values are** :

  * `allowed`: Allowed
  * `not_allowed`: Not allowed



 **Example value** : "allowed"  
  
at_all_permission

| 

string

| 

No

| 

@mention all permission

 **Optional values are** :

  * `only_owner`: Only the group owner and admins
  * `all_members`: All members



 **Example value** : "all_members"  
  
edit_permission

| 

string

| 

No

| 

Group edit permission

 **Optional values are** :

  * `only_owner`: Only the group owner and admins
  * `all_members`: All members



 **Example value** : "all_members"  
  
owner_id

| 

string

| 

No

| 

New group owner ID, no need to fill in if the group owner is not transferred. Open ID is recommended here. For details, refer to [How to get Open ID?](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-openid)

 **Example value** : "4d7a3c6g"  
  
join_message_visibility

| 

string

| 

No

| 

Visibility of the messages on joining a group

 **Optional values are** :

  * `only_owner`: Visible to only the group owner and administrators
  * `all_members`: Visible to all members
  * `not_anyone`: Invisible to anyone



 **Example value** : "only_owner"  
  
leave_message_visibility

| 

string

| 

No

| 

Visibility of the messages on leaving a group

 **Optional values are** :

  * `only_owner`: Visible to only the group owner and administrators
  * `all_members`: Visible to all members
  * `not_anyone`: Invisible to anyone



 **Example value** : "only_owner"  
  
membership_approval

| 

string

| 

No

| 

Group joining approval

 **Optional values are** :

  * `no_approval_required`: Approval is not required.
  * `approval_required`: Approval is required.



 **Example value** : "no_approval_required"  
  
restricted_mode_setting

| 

restricted_mode_setting

| 

No

| 

Restricted mode setting  
  
chat_type

| 

string

| 

No

| 

Group type

 **Optional values are** :

  * `private`: A private group
  * `public`: A public group



 **Example value** : "private"  
  
group_message_type

| 

string

| 

No

| 

Group message type

 **Example value** : "chat"

 **Optional values are** :

  * `chat`：chat
  * `thread`：thread

  
  
urgent_setting

| 

string

| 

No

| 

Who can buzz others

 **Example value** : "all_members"

 **Optional values are** :

  * `only_owner`：Only group owner and admin
  * `all_members`：Everyone in this group

  
  
video_conference_setting

| 

string

| 

No

| 

Who can start video calls

 **Example value** : "all_members"

 **Optional values are** :

  * `only_owner`：Only group owner and admin
  * `all_members`：Everyone in this group

  
  
hide_member_count_setting

| 

string

| 

No

| 

Hide member count setting

 **Example value** : "all_members"

 **Optional values are** :

  * `all_members`：visible to all group members
  * `only_owner`：visible only to the group owner and group administrators

  
  
 __

If you do not fill in the corresponding fields, keep the original group information.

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

curl -i -X PUT 'https://open.

larksuite.com/open-apis/im/v1/

chats/

oc_a0553eda9014c201e6969b478895c2

30?user_id_type=open_id' \

-H 'Authorization: Bearer 

t-7f1b******8e560' \

-H 'Content-Type: application/

json' \

-d '{

"add_member_permission": 

"all_members",

"at_all_permission": 

"all_members",

"avatar": 

"default-avatar_44ae0ca3-e140-4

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

232001

| 

Your request contains an invalid request parameter.

| 

Parameter error. Check the input parameters according to the appropriate document.  
  
400

| 

232002

| 

No Permission: Only chat owner or admin can edit chat information in the current situation.

| 

Only the group owner or administrators are allowed to edit the group information.  
  
400

| 

232004

| 

Such an app does NOT exist.

| 

The app_id as the operator doesn't exist. Please contact [technical support](https://applink.larksuite.com/TLJsX982).  
  
400

| 

232006

| 

Your request specifies a chat_id which is invalid.

| 

Invalid chat_id, please check if the chat_id is correct.  
  
400

| 

232008

| 

Your request specifies a chat whose type is NOT supported currently.

| 

The group does not support setting to the specified chat_mode, chat_type or group_message_type.  
  
400

| 

232009

| 

Your request specifies a chat which has already been dissolved.

| 

The group has been deleted.  
  
400

| 

232010

| 

Operator and chat can NOT be in different tenants.

| 

The operator and the group being operated should be under the same tenant.  
  
400

| 

232011

| 

Operator can NOT be out of the chat.

| 

The operator must be a member of the chat.  
  
400

| 

232012

| 

New group owner can NOT be out of the chat.

| 

The new group owner is not in the group.  
  
400

| 

232016

| 

Non-chat-owner or Non-chat-admin can only edit certain parts.

| 

The group members other than the group owner and administrators can only modify certain group information (such as avatar, name, description, i18n_names).  
  
400

| 

232019

| 

The request has been rate limited.

| 

Rate-limiting is triggered. Pay attention to the request rate. For details, please see [Frequency Control Policy](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN).  
  
400

| 

232023

| 

Chat information review failed while updating the chat.

| 

The review of group-related information failed. Please check whether there is any sensitive content in the group name or group description.  
  
400

| 

232025

| 

Bot ability is not activated.

| 

The [bot ability](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-enable-bot-ability) needs to be enabled for the app.  
  
400

| 

232026

| 

This name is already used in an existing public chat. Names of public chats are supposed to be different.

| 

The name of the public group already exists.  
  
400

| 

232030

| 

Your request specifies a user_id which is invalid.

| 

Please check if user_id is correct.  
  
400

| 

232031

| 

The chat and the new designated chat owner must be in the same tenant.

| 

The new group owner cannot be assigned across tenants.  
  
400

| 

232033

| 

The operator or invited bots does NOT have the authority to manage external chats without the scope.

| 

No permission to operate external groups.  
  
400

| 

232034

| 

The app is unavailable or inactivated by the tenant.

| 

The app is unavailable or inactivated by the tenant.  
  
400

| 

232035

| 

Your request specifies an owner_id which is invalid.

| 

Checks if owner_id is correct.  
  
400

| 

232037

| 

The operator or invited bots does NOT have the authority to manage chat labels without the scope.

| 

The operator or the invited bot does not have permission to manage the group label. Please check the permission configuration.  
  
400

| 

232041

| 

The avatar key is illegal.

| 

The key of the group profile photo is invalid. Check it and enter again.  
  
400

| 

232047

| 

The length of the tab name reaches the limit.

| 

Chat tab name is too long.  
  
400

| 

232057

| 

The operator tenant doesn't have the permission to use restricted mode.

| 

The tenant to which the operator belongs cannot use the restricted mode. Please contact the tenant administrator.  
  
400

| 

232069

| 

current chat type unsupported to set public.

| 

External groups whose group type is public are not supported.  
  
400

| 

232091

| 

Due to the security control requirements of this tenant, this tenant does not allow public group.

| 

Due to the security control requirements of this tenant, this tenant does not allow public group. Please contact the tenant administrator  
  
400

| 

232093

| 

This meeting has restricted access. Unable to turn off group membership approval.

| 

In the middle of a meeting, it is not supported to turn off group verification.  
  
400

| 

232078

| 

The operator tenant doesn't have the permission to use hide_member_count_setting.

| 

The operator tenant doesn't have the permission to use hide_member_count_setting.  
  
[Previous:Delete a group](/document/server-docs/group/chat/delete)[Next:Updates group speech scopes](/document/server-docs/group/chat/update-2)

Need help with a problem?

Please log in first before exploring any API.

More

Sample code below has been updated with parameters entered in the API Explorer.

More

1

[Go to API Explorer](/api-explorer?from=op_doc&apiName=update&project=im&resource=chat&version=v1)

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

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=1ad639d6-d6e5-48a3-821c-fa9b7e997fc6&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=84307566-b668-41d4-8726-098426d7c152&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgroup%2Fchat%2Fupdate&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=1ad639d6-d6e5-48a3-821c-fa9b7e997fc6&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=84307566-b668-41d4-8726-098426d7c152&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fgroup%2Fchat%2Fupdate&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
