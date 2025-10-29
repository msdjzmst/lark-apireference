---
title: Base overview
url: https://open.larksuite.com/document/server-docs/docs/bitable-v1/bitable-overview
section: server-api-bitable
last_updated: Last updated on 2025-07-28
---



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Docs](/document/server-docs/docs/docs-overview)[Base](/document/server-docs/docs/bitable-v1/bitable-overview)

Base overview

# Base overview

Last updated on 2025-07-28

The contents of this article

Typical cases

Development tutorials

Authentication instructions

Usage limitations

Resource introduction

Base App

Table

View

Record

Field

Dashboard

Advanced Permissions

Workflows

Method list

# Base overview

Lark Base is a powerful data management platform, which can help you build applications and re-organize the online data collaboration. With Lark Base, you can transform complex data into actionable insights, build up customized applications and keep everything on tracked. Lark Base APIs enable you to easily integrate Lark Base with other systems and platforms, ensuring real-time updates for all your data.

## Typical cases

The open platform provides customer practice cases that integrate Base capabilities:

## Development tutorials

Explore the following Base-related tutorials to learn how to use the Base API to facilitate efficient enterprise collaboration.

## Authentication instructions

Before using the `tenant_access_token` to access Base resources, ensure your application is either an owner or collaborator of the Base; otherwise, the call will fail. You can add the app as a collaborator by adding it to the document application, or create a Base with the app's identity and use the `tenant_access_token` to call the API.

## Usage limitations

The Base API has the following restrictions:

  * For batch operations, a maximum of 1,000 records can be processed at a time, with the response status being entirely successful or failed.
  * To ensure stability, it is recommended to perform only **one** API write operation at a time on a single Base.Resource quantity limits within a single Base are listed below:



 **Resource**|  **Maximum Limit**  
---|---  
Records| Varies by tenant; no extra restrictions from the platform. Refer to the Base UI for details. ![image.png](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/c05d45fab4f5c8862624821d9370d2dc_1iQ0TinUhV.png?height=582&lazyload=true&width=1128)  
Fields| 300, with up to 100 formula fields  
Views| 200  
Tables| 100  
Custom Roles| 30  
Advanced Permission Collaborators| 200  
  
## Resource introduction

Currently, Base provides interfaces for eight resource types: Base App, Tables, Views, Records, Fields, Dashboards, Custom Roles, and Advanced Permission Collaborators. This section introduces the meaning of these resources.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

### Base App

A Base can be considered an application (not to be confused with developer-created apps), identified by a unique `app_token`. A Base can exist as a standalone app or be integrated as a block within documents and spreadsheets.

#### Forms of Base

 **Base form**|  **Resource definition**|  **Meaning**  
---|---|---  
Base in folder| Base app| Base stored in a folder in the cloud space (cloud drive). The URL starts with **larksuite.com/base**.  
Base under wiki| Base app and wiki node| Base placed in a wiki. The URL starts with **larksuite.com/wiki**.  
Base embedded in doc| Base docx block| Base embedded in a "Doc". The URL starts with **larksuite.com/docx**.  
Base embedded in sheet| Base sheet block| Base embedded in a sheet. The URL starts with **larksuite.com/sheets**.  
  
#### Obtaining Base `app_token`

The method for obtaining the `app_token` varies depending on the form of the Base.

#####  **Base in a Folder**

The `app_token` for this form of Base is highlighted in the URL.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

#####  **Base in Knowledge Base**

Call the [Get Node Information](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/wiki-v2/space/get_node) API to obtain the `app_token`. For example, when the `obj_type` is `bitable`, the `obj_token` value is the `app_token`.
    
    
    {
    
        "node":{
    
            "space_id":"6946843325487912356",
    
            "node_token":"wikcnKQ1k3p******8Vabcef",
    
            "obj_token":"AW3Qbtr2cakCnesXzXVbbsrIcVT",
    
            "obj_type":"bitable"
    
        }
    
    }

#####  **Base Embedded in Document**

To obtain the app_token for a Base embedded in a document, call the Get Document Blocks API.
    
    
    {
    
      "bitable": {
    
        "token": "AW3Qbtr2cakCnesXzXVbbsrIcVT_tblkIYhz52o6G5nx"
    
      }
    
    }

#####  **Base Embedded in Spreadsheet**

For Bases embedded in spreadsheets, call the Get Spreadsheet Metadata API.
    
    
    {
    
      "blockInfo": {
    
        "blockToken": "AW3Qbtr2cakCnesXzXVbbsrIcVT_tblkIYhz52o6G5nx",
    
        "blockType": "BITABLE_BLOCK"
    
      }
    
    }

### Table

The data container in a Base. Each Base has at least one data table, but it can have multiple data tables. Each data table has a unique identifier called `table_id`. The `table_id` is unique within a single Base app but not necessarily unique globally.You can obtain the `table_id` from the Base URL; the highlighted part in the image below shows the unique identifier for the current data table. You can also use the [List Tables](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table/list) API to get the `table_id`.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

### View

Refers to the summary and presentation format of the data. There are various types of views, including Table View, Kanban View, Gallery View, Gantt View, and Form View. Each data table has at least one view and may have multiple views. Each view has a unique identifier called `view_id`, which is unique within a single Base but not necessarily unique globally.You can obtain the `view_id` from the Base URL; the highlighted part in the image below shows the unique identifier for the current view. You can also use the [List Views](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-view/list) API to get the `view_id`. It is currently not possible to retrieve the `view_id` for embedded Bases.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

####  **Form View**

Form View is a type of view in a Base, similar to a questionnaire, which can be used to collect information and data. Each form has a unique identifier called `form_id`, which corresponds to the current view's `view_id`. The method for obtaining `form_id` is the same as for `view_id`.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

### Record

Each row of data in a data table is a record. Every record has a unique identifier called `record_id`, which is unique within a single Base but not necessarily unique globally. The `record_id` can be obtained using the [Search Records](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/search) API.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

### Field

Fields in a Base are equivalent to columns. Bases offer a variety of field types. Each field has a unique identifier called `field_id`, which is unique within a single Base but not necessarily unique globally. The `field_id` can be obtained using the [List Fields](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-field/list) API. For more details on fields, refer to the [Field Editing Guide](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-field/guide).

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

### Dashboard

Dashboards are similar to data boards and can be used to analyze data in a Base from different dimensions.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

The unique identifier for a dashboard is called `block_id`, which starts with `blk`. You can get the `block_id` from the Base URL; the highlighted part in the image below shows the unique identifier for the current dashboard. You can also use the [List Dashboards](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-dashboard/list) API to get it.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

### Advanced Permissions

Advanced permissions allow users to set which users can view or edit specific rows in a data table or to specify which columns can be edited by a user. The advanced permission interfaces are divided into **Custom Roles** and **Collaborators**. The **owner** of the Base or users with **management permissions** can set advanced permissions and manage collaborators via the interface. For more details, see the [Advanced Permission Overview](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-role/advanced-permission-guide).

####  **Custom Role**

A role added in advanced permissions with set permissions is a custom role. Each custom role has a unique identifier called `role_id`. The `role_id` can be obtained using the [List Custom Roles](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-role/list) API.

####  **member**

A member of a custom role in the advanced permissions settings is a collaborator. Each collaborator has a unique identifier called `member_id`, which can be obtained using the [List Collaborators](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-role-member/list) API.

### Workflows

Automated workflows are rules set by the user for automatic operation in the Base. After setting "trigger conditions" and "execute actions," the Base will automatically execute the next step based on data changes. You can obtain the ID of automated workflows, i.e., `workflow_id`, through the [List automated workflows](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-workflow/list) interface.

### Method list

#### Base

> "Store" represents [Store apps](/document/home/app-types-introduction/overview); "Custom" represents [Custom apps](/document/home/app-types-introduction/overview)

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Permission requirements (satisfy any one)| | 

 **[Access Credentials](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)** **(choose one)**

|  Store| Custom  
---|---|---|---|---|---|---  
  
[Get App Info](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app/get)

`GET` /open-apis/bitable/v1/apps/:app_token

| 

View, comment, and export Base

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Update App Info](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app/update)

`GET` /open-apis/bitable/v1/apps/:app_token

| 

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
#### Table

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Permission requirements (satisfy any one)| | 

 **[Access Credentials](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)** **(choose one)**

|  Store| Custom  
---|---|---|---|---|---|---  
  
[List Tables](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table/list)

`GET` /open-apis/bitable/v1/apps/:app_token/tables

| 

View, comment, and export Base

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Create Table](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table/create)

`POST` /open-apis/bitable/v1/apps/:app_token/tables

| 

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Create Tables](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table/batch_create)

`POST` /open-apis/bitable/v1/apps/:app_token/tables/batch_create

| 

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Delete Table](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table/delete)

`DELETE` /open-apis/bitable/v1/apps/:app_token/tables/:table_id

| 

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Delete Tables](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table/batch_delete)

`POST` /open-apis/bitable/v1/apps/:app_token/tables/batch_delete

| 

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
#### View

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Permission requirements (satisfy any one)| | 

 **[Access Credentials](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)** **(choose one)**

|  Store| Custom  
---|---|---|---|---|---|---  
  
[List Views](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-view/list)

`GET` /open-apis/bitable/v1/apps/:app_token/tables/:table_id/views

| 

View, comment, and export Base

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Create View](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-view/create)

`POST` /open-apis/bitable/v1/apps/:app_token/tables/:table_id/views

| 

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Delete View](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-view/delete)

`DELETE` /open-apis/bitable/v1/apps/:app_token/tables/:table_id/views/:view_id

| 

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
#### Record

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Permission requirements (satisfy any one)| | 

 **[Access Credentials](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)** **(choose one)**

|  Store| Custom  
---|---|---|---|---|---|---  
  
[List records](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/list)

`GET` /open-apis/bitable/v1/apps/:app_token/tables/:table_id/records

| 

View, comment, and export Base

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Get Record](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/get)

`GET` /open-apis/bitable/v1/apps/:app_token/tables/:table_id/records/:record_id

| 

View, comment, and export Base

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Create record](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/create)

`POST` /open-apis/bitable/v1/apps/:app_token/tables/:table_id/records

| 

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Create Records](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/batch_create)

`POST` /open-apis/bitable/v1/apps/:app_token/tables/:table_id/records/batch_create

| 

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Update Record](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/update)

`PUT` /open-apis/bitable/v1/apps/:app_token/tables/:table_id/records/:record_id

| 

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Update Records](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/batch_update)

`POST` /open-apis/bitable/v1/apps/:app_token/tables/:table_id/records/batch_update

| 

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Delete Record](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/delete)

`DELETE` /open-apis/bitable/v1/apps/:app_token/tables/:table_id/records/:record_id

| 

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Delete Records](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/batch_delete)

`POST` /open-apis/bitable/v1/apps/:app_token/tables/:table_id/records/batch_delete

| 

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
#### Field

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Permission requirements (satisfy any one)| | 

 **[Access Credentials](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)** **(choose one)**

|  Store| Custom  
---|---|---|---|---|---|---  
  
[List Fields](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-field/list)

`GET` /open-apis/bitable/v1/apps/:app_token/tables/:table_id/fields

| 

View, comment, and export Base

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Create Field](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-field/create)

`POST` /open-apis/bitable/v1/apps/:app_token/tables/:table_id/fields

| 

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Update Field](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-field/update)

`PUT` /open-apis/bitable/v1/apps/:app_token/tables/:table_id/fields/:field_id

| 

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Delete Field](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-field/delete)

`DELETE` /open-apis/bitable/v1/apps/:app_token/tables/:table_id/fields/:field_id

| 

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
#### Role

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Permission requirements (meet either) | | 

**[Access Credentials](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM) (choose one)**

| Store| Custom  
---|---|---|---|---|---|---  
  
[List Roles](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-role/list)`GET` /open-apis/bitable/v1/apps/:app_token/roles

| 

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Add Role](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-role/create)

`POST` /open-apis/bitable/v1/apps/:app_token/roles/:role_id

| 

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Update Role](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-role/update)

`PUT` /open-apis/bitable/v1/apps/:app_token/roles/:role_id

| 

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Delete Role](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-role/delete)

`DELETE` /open-apis/bitable/v1/apps/:app_token/roles/:role_id

| 

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
#### Member

| 

 **[Method (API)](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM)**

|  Permission requirements (meet either) | | 

**[Access Credentials](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM) (choose one)**

| Store| Custom  
---|---|---|---|---|---|---  
  
[List Members](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-role-member/list)

`GET` /open-apis/bitable/v1/apps/:app_token/roles/:role_id/members

| 

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Add Member](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-role-member/create)

`POST` /open-apis/bitable/v1/apps/:app_token/roles/:role_id/members

| 

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Delete Member](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-role-member/delete)

`DELETE` /open-apis/bitable/v1/apps/:app_token/roles/:role_id/members/:member_id

| 

View, comment, edit and manage Base

| 

tenant_access_token

user_access_token

| 

 **✓**

| 

 **✓**  
  
[ Previous:sheets-faq](/document/server-docs/docs/sheets-v3/guide/sheets-faq)[Next:Base FAQs](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/faq)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Typical cases

Development tutorials

Authentication instructions

Usage limitations

Resource introduction

Base App

Table

View

Record

Field

Dashboard

Advanced Permissions

Workflows

Method list

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=0c33cf1e-8e7f-4997-9a50-4a4b1e5351f2&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=b11b80bf-2b8e-427c-a05d-e793750901cf&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fdocs%2Fbitable-v1%2Fbitable-overview&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=0c33cf1e-8e7f-4997-9a50-4a4b1e5351f2&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=b11b80bf-2b8e-427c-a05d-e793750901cf&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fdocs%2Fbitable-v1%2Fbitable-overview&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
