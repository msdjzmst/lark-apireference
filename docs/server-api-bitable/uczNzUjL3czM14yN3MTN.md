---
title: Docs Overview and Best Practice
url: https://open.larksuite.com/document/ukTMukTMukTM/uczNzUjL3czM14yN3MTN
section: server-api-bitable
last_updated: Last updated on 2021-11-17
---



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Docs](/document/server-docs/docs/docs-overview)

Docs Overview and Best Practice

# Docs Overview and Best Practice

Last updated on 2021-11-17

The contents of this article

Docs API Introduction

Permission Introduction

App Scope

Access Token

Request return value

# Docs API Overview

 __

Through this doc, you can learn about cloud doc API capabilities.

## Docs API Introduction

Cloud doc is a series of authoring tools such as doc, table and space. By calling cloud doc API , you can complete a series of automated and batch operations. Cloud doc API consists of the following modules:

File Management 

: by files, folders, permissions, comments and other modules, you can complete the corresponding operation

  * Files: Upload, download, copy files in cloud space
  * Folders: Create and manage folders in the cloud space
  * Permissions: Manage file permissions in cloud space
  * Comments: Get, add, edit comments in the doc



Docs 

: used to create, obtain and edit online doc   


Sheets 

: used to obtain and edit online forms   


Bitable 

: used to obtain and edit Bitable 

## Permission Introduction

### App Scope

Before using the permissions of cloud doc, please first ensure that your application has applied for the corresponding permissions. Application permissions can be managed after the developer enters the application details page in the background. For details, please refer to: [Get app and tenant access token](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/g)

![image.png](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/00a0658829b49d81c89f9b25475cd52e_1Cx269hN3t.png)

### Access Token

 __

Maker sure the token has permission to access the document. Otherwise there will return an error.

Most interfaces of cloud doc support calling through 

user_access_token 

and 

tenant_access_token 

two identities. However, but still some interfaces that only support one identity. Please read the instructions of the corresponding interface doc carefully before calling. 

Take four scenarios to illustrate the use of access token: (take [Batch update document](/document/ukTMukTMukTM/uYDM2YjL2AjN24iNwYjN) as an example)

User scenario & AccessToken| Realization method  
---|---  
Editing own document with user_access_token| 1) Get own user_access_token  
2）Get the filetoken（see [Introduction](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/files/guide/introduction)）  
3）Call [Batch update document](/document/ukTMukTMukTM/uYDM2YjL2AjN24iNwYjN)  
Editing other people's document with user_access_token| 1) Get other people‘s user_access_token  
2）Get the filetoken（see [Introduction](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/files/guide/introduction)）  
3）Call [Batch update document](/document/ukTMukTMukTM/uYDM2YjL2AjN24iNwYjN)  
Editing own document with tenant_access_token| 1) Get the app's tenant_access_token  
2）Get the filetoken（see [Introduction](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/files/guide/introduction)）  
3）Call [Batch update document](/document/ukTMukTMukTM/uYDM2YjL2AjN24iNwYjN)  
Editing other people's document with tenant_access_token| 1) Get the app's tenant_access_token  
2) other people authorize the doc to the app   
3）Get the filetoken（see [Introduction](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/files/guide/introduction)）  
4）Call [Batch update document](/document/ukTMukTMukTM/uYDM2YjL2AjN24iNwYjN)  
  
## Request return value

The return value structure is as follows, if the error, please query the server error code description.
    
    
    {
    
        "code": 200,
    
        "msg": "sample err msg",
    
        "data": {}
    
    }

[Previous:Docs Overview](/document/server-docs/docs/docs-overview)[Next:Overview](/document/server-docs/docs/drive-v1/introduction)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Docs API Introduction

Permission Introduction

App Scope

Access Token

Request return value

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=532aa462-217d-4605-89c0-90c28d21d394&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=8cca7cc5-c882-4c04-8eb6-61ccf305b72c&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FukTMukTMukTM%2FuczNzUjL3czM14yN3MTN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=532aa462-217d-4605-89c0-90c28d21d394&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=8cca7cc5-c882-4c04-8eb6-61ccf305b72c&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FukTMukTMukTM%2FuczNzUjL3czM14yN3MTN&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
