---
title: Base Overview
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/bitable/notification
section: server-api-bitable
last_updated: Last updated on 2023-06-02
---



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

# Base Overview

Last updated on 2023-06-02

The contents of this article

1\. Form

2\. Content

3\. Authentication

4\. Limit

QPS Limit

error

5\. Field Type Support

6.Parameter

# Base Overview

 __

Base is a product of Lark docs. Base is a table, but also countless applications.

## 1\. Form

A Base can be understood as an application (app). Each Base is composed of multiple data tables (tables). As an application, it will exist in many forms, can exist as an independent application, or can be combined with Lark docs and Lark sheets as a block.

Lark drive| Lark doc| Lark sheet  
---|---|---  
Base app| Base doc block| Base sheet block  
URL starts with larksuite.com/base| URL starts with larksuite.com/docs or larksuite.com/docx| URL starts with larksuite.com/sheets  
Support| Support| Support  
  
> *The newly created block in Lark Sheets through the API cannot be seen on the page temporarily, and it will be supported in the future;

## 2\. Content

Currently, Base supports 7 APIs: Table, View, Field, Record, Advanced Permission Setting and Advanced Permission Member.

Records can be narrowly understood as table rows;

Fields can be narrowly understood as columns of a table;

Record*| Field| View| Table| App| Permission| Advanced Permission Setting| Advanced Permission Member  
---|---|---|---|---|---|---|---  
[List Records](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/list)   
[Record Filter Guide](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/filter)  
[Get Record](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/get)   
[Create Record](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/create)   
[Create Records ](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/batch_create)  
[Update Record](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/update)  
[Update Records](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/batch_update)  
[Delete Record](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/delete)   
[Delete Records](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/batch_delete)| [List Fields](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-field/list)  
[Create Field](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-field/create)  
[Update Field](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-field/update)  
[Delete Field](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-field/delete)| [List Views](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-view/list)  
[Create View](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-view/create)  
[Delete View](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-view/delete)| [List Tables](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table/list)  
[Create Table](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table/create)   
[Create Tables](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table/batch_create)  
[Delete Table](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table/delete)  
[Delete Tables](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table/batch_delete)| [Get App Info](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app/get)  
[Update App Info](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app/update)  
[Create App](/document/ukTMukTMukTM/uQTNzUjL0UzM14CN1MTN)  
[Copy App](/document/ukTMukTMukTM/uYTNzUjL2UzM14iN1MTN)  
[Delete App](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file/delete)  
| [Add Permissions](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/permission-member/create)   
[Delete Permissions](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/permission-member/delete)  
[Update Permissions](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/permission-member/update)  
[List Permissions](/document/ukTMukTMukTM/uATN3UjLwUzN14CM1cTN)  
[Transfer Ownership](/document/ukTMukTMukTM/uQzNzUjL0czM14CN3MTN)  
[Has Permission](/document/ukTMukTMukTM/uYzN3UjL2czN14iN3cTN)  
[Update sharing Settings](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/permission-public/patch)| [List Roles](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-role/list)  
[Create Role](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-role/create)  
[Delete Role](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-role/delete)  
[Update Role](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-role/update)  
| [List Members](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-role-member/list)  
[Create Member](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-role-member/create)  
[Delete Member](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-role-member/delete)  
  
> Note: List records support up to 500 records at a time;
> 
> The result of operating multiple records (limited to less than 500 records/time) is either full success or full failure, and there is no partial success.
> 
> It is best to edit the same base through API only once at the same time.

## 3\. Authentication

  * Before using 

tenant_access_token

, please make sure that your application is already the owner or collaborator of the Base, otherwise the call will fail.
  * Most APIs can be called through both 

user_access_token

and 

tenant_access_token

. However, there are still some APIs that only support one type of access token. Please read the document of the corresponding API carefully before calling.
  * Before using 

tenant_access_token

, please make sure the app you are using is in the collaborator list of the Base. At this stage, you can create a Base using 

tenant_access_token

and then use 

tenant_access_token

for further operations.



 **user_access_token**|  **tenant_access_token**  
---|---  
 **User authentication**  
The token is valid for 7200 seconds. When the token is refreshed, the old token will be invalid immediately|  **Application authentication**  
The token is valid for 2 hours, and remains unchanged when the API is called during this period. When the validity period of the token is less than 30 minutes, a new request leads to the creation of a new token, and the old token is still valid.  
[Obtain user ID access token](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/get-)| [Obtain app ID access token](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/g)  
Suitable for gadgets, web apps and other scenarios| Suitable for web apps, bots, pure background services and other scenarios  
  
## 4\. Limit

### QPS Limit

  * Each API has a frequency limit, please refer to [Frequency Control Policy](/document/ukTMukTMukTM/uUzN04SN3QjL1cDN).
  * For the batch operation of the API, the maximum number of records is 500 at a time, and the response status is either full success or full failure, and there is no partial result.



### error

When the request does not meet some conditions, an error will be reported. If an error is reported because some parameters do not meet the requirements, it means that all content submissions of the current request have failed, and the online data will not be affected. For details, please refer to [Server Error Code Description](/document/ukTMukTMukTM/ugjM14COyUjL4ITN)

## 5\. Field Type Support

API| Supported| Not Supported  
---|---|---  
[List records](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/list)| all| \--  
[Create record](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/create)   
[Update record](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/update)| Multiline, Number, Single option, Multiple options, Date, Checkbox, Person, Link, Attachment, One-way link, PhoneNumber, Location| Two-way link  
[List Fields](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-field/list)| all| \--  
[Create Field](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-field/create)   
[Update Field](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-field/update)| Multiline, Number, Single option, Multiple options, Date, Checkbox, Person, Link, Attachment, One-way link, Formula(cannot edit expression), Two-way link, Date created, Last modified date, Created by, Modified by, AutoSerial, PhoneNumber, Location| LOOKUP  
  
## 6.Parameter

 **Request URL** : http://open.larksuite.com/open-apis/bitable/v1/apps/:app_token/tables/:table_id/records/:record_id

  *  **app_token**

    * Create a new Base in Lark cloud document, in the url app_token is the framed part of the picture below![app_token.png](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/6916f8cfac4045ba6585b90e3afdfb0a_GxbfkJHZBa.png?lazyload=true&width=3004&height=766)
  * Base in doc，Call[Query All Blocks](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/document-docx/docx-v1/document-block/list) and retrieve it in the return result, where the value of bitable.token AW3Qbtr2cakCnesXzXVbbsrIcVT is app_token and table_id separated by _;



    
    
    {
    
    	"bitable": {
    
    		"token": "AW3Qbtr2cakCnesXzXVbbsrIcVT_tblkIYhz52o6G5nx"
    
    	},
    
    	"block_id": "Mgeadqo4CoeoOGxI7Lgb4GNicEd",
    
    	"block_type": 18,
    
    	"parent_id": "YUqpdO2eLo7xJdxy5RQbuQBdctf"
    
    }
    
    
    {
    
    	"blockInfo": {
    
    		"blockToken": "AW3Qbtr2cakCnesXzXVbbsrIcVT_tblkIYhz52o6G5nx",
    
    		"blockType": "BITABLE_BLOCK"
    
    	},
    
    	"columnCount": 0,
    
    	"frozenColCount": 0,
    
    	"frozenRowCount": 0,
    
    	"index": 0,
    
    	"rowCount": 0,
    
    	"sheetId": "***",
    
    	"title": "*** "
    
    }
    
    
    {
    
        "node":{
    
            "space_id":"6946843325487912356",
    
            "node_token":"wikcnKQ1k3p******8Vabcef",
    
            "obj_token":"AW3Qbtr2cakCnesXzXVbbsrIcVT",
    
            "obj_type":"bitable",
    
            "parent_node_token":"wikcnKQ1k3p******8Vabcef",
    
            "node_type":"origin",
    
            "origin_node_token":"wikcnKQ1k3p******8Vabcef",
    
            "origin_space_id":"6946843325487912356",
    
            "has_child":false,
    
            "title":"title",
    
            "obj_create_time":"1642402428",
    
            "obj_edit_time":"1642402428",
    
            "node_create_time":"1642402428",
    
            "creator":"ou_b13d41c02edc52ce66aaae****abcef",
    
            "owner":"ou_b13d41c02edc52ce66aaae****abcef"
    
        }
    
    }

  *  **table_id**

    * Create a new Base in Lark cloud document , in the url table_id is the framed part of the picture below![table_id.png](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/18741fe2a0d3cafafaf9949b263bb57d_JD4VlW56qA.png?lazyload=true&width=2976&height=746)
    * Obtain through [List all tables](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table/list)
  *  **view_id**

    * Obtain through [List Views](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-view/list)
    * Or Create a new Base, in the url view_id is the framed part of the picture below![view_id.png](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/140668632c97e0095832219001d17c54_DJMgVH9x2S.png?lazyload=true&width=2998&height=748)



> Temporarily unable to get the view_id of the Base in the Lark doc;

  *  **record_id**

  *  **field_id**

  *  **role_id**

  *  **member_id**




Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

1\. Form

2\. Content

3\. Authentication

4\. Limit

QPS Limit

error

5\. Field Type Support

6.Parameter

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=b8abea6d-0931-4ae8-ad76-aea27b65d20b&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=94437ef0-4bb9-4c41-851b-f46b9d59e676&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Fbitable%2Fnotification&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=b8abea6d-0931-4ae8-ad76-aea27b65d20b&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=94437ef0-4bb9-4c41-851b-f46b9d59e676&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Fbitable%2Fnotification&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
