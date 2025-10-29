---
title: Subscribe to Events
url: https://open.larksuite.com/document/server-docs/docs/events
section: server-api-bitable
last_updated: Last updated on 2022-03-11
---



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Docs](/document/server-docs/docs/docs-overview)

Subscribe to Events

# Subscribe to Events

Last updated on 2022-03-11

# Event subscriptions

To understand the scenarios and configuration process of event subscriptions, see [Event subscription overview](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM).

Use this API to subscribe to Docs or Sheets events based on a file token or file type.

  * Note: Currently, you can only subscribe to events of your own files.
  * Required permissions: View, comment, edit, and manage Sheets or View, comment, edit, and manage all Docs files or View, comment, edit, and manage documents.
  * Special note: After calling this API to subscribe, you must go to the Developer Console to add specific events, such as [file read](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/event/file-read) or [file title changed](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/event/file-title-update).



 **Request method** : POST   
**Request address** : https://open.larksuite.com/open-apis/drive/v1/files/: **file_token** /subscribe   
**Request header** :  


key| value  
---|---  
Authorization| Bearer user_access_token  
Content-Type| application/x-www-form-urlencoded  
  
 **Request parameter description** :   


Parameter| Type| Required| Description| Source  
---|---|---|---|---  
Authorization| string| Yes| user_access_token, obtained through the [Obtain user identity](/document/uAjLw4CM/ukTMukTMukTM/reference/authen-v1/authen/access_token) or [code2session](/document/uYjL24iN/ukjM04SOyQjL5IDN) API;  
tenant_access_token, obtained through the [Obtain app identity access token](/document/ukTMukTMukTM/ukDNz4SO0MjL5QzM/g) API.  
Note that the content must include "Bearer".| Request header  
file_token| string| Yes| File token| URL PATH  
file_type| string| Yes| File type, "doc" or "sheet"| Query  
  
 **Return body** :
    
    
    {
    
    	"code": 0,
    
    	"msg": "Success",
    
    	"data": {}
    
    }

[Previous:Data Formats Supported by Sheets](/document/server-docs/docs/appendix/data-formats-supported-by-sheets)[Next:Calendar overview](/document/server-docs/calendar-v4/calendar-overview)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=9fbd8cfc-a532-4800-99a1-dd3911c66314&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=96d5a86a-6af6-4611-8cd7-6e833db36cdc&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fdocs%2Fevents&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=9fbd8cfc-a532-4800-99a1-dd3911c66314&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=96d5a86a-6af6-4611-8cd7-6e833db36cdc&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fdocs%2Fevents&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
