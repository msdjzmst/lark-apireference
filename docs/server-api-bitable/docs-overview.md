---
title: Docs Overview
url: https://open.larksuite.com/document/server-docs/docs/docs-overview
section: server-api-bitable
last_updated: Last updated on 2022-03-11
---



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Docs](/document/server-docs/docs/docs-overview)

Docs Overview

# Docs Overview

Last updated on 2022-03-11

The contents of this article

Services

How to integrate

Resources

# Docs Overview

## Services

Docs is the general name for the system of online Lark docs, sheets, Bitable, Wiki, and Drive. You can call the relevant Docs APIs to perform the following operations:

  * Upload and download files

  * Create and edit different types of online documents

  * Manage all your files, folders, and Wiki




### How to integrate

| Step| Description  
---|---|---  
  
1

| 

Create an app

|   
  
2

| 

Call APIs to operate Contacts.

| 

Before calling APIs, you need to obtain the access token and enable corresponding permission scopes. For details, refer to [How to call server-side APIs](/document/ukTMukTMukTM/uITNz4iM1MjLyUzM).

You can also quickly debug these APIs using Postman: [![Run in Postman](https://run.pstmn.io/button.svg?lazyload=true&width=123&height=30)](https://god.gw.postman.com/run-collection/17195890-6fd42609-12b3-409b-8cbb-73656cf9d805?action=collection/fork&collection-url=entityId=17195890-6fd42609-12b3-409b-8cbb-73656cf9d805&entityType=collection&workspaceId=55edcb9c-bbfe-45f5-a74a-efb882fe5384#?env%5Bfeishu-demo%5D=W3sia2V5IjoiYmFzZVVybCIsInZhbHVlIjoib3Blbi5mZWlzaHUuY24iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6InN0b3JlX2FwcF9pZCIsInZhbHVlIjoiY2xpX2EwYTUwODBjODRiODUwMTMiLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6InN0b3JlX2FwcF9zZWNyZXQiLCJ2YWx1ZSI6InpFb0xLNHBjZE45VXBsNUpDOGNjcGZORlI3Q1FpbmNhIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJhcHBfdGlja2V0IiwidmFsdWUiOiI3YTU1NjFlODdiMjkzYjFjOTEyZWM1NTQ2MDVjNDFlOWZhMjZkYzJmIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJhcHBfYWNjZXNzX3Rva2VuIiwidmFsdWUiOiJhLWNlOTJjZTNhMmRjNmM2ZjQzYTVjNzM2YmRlMzAxM2FkYzdlZGM2MzQiLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6InRlbmFudF9rZXkiLCJ2YWx1ZSI6IjczNjU4OGM5MjYwZjE3NWQiLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6InRlbmFudF9hY2Nlc3NfdG9rZW4iLCJ2YWx1ZSI6InQtMmQ0OWY4ZjMyOTY2YTEzYmMzN2ZiMWJkZWFmZTBkNDdhMjAwZDZkZiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiU1RBVEUiLCJ2YWx1ZSI6IjExIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJSRURJUkVDVF9VUkkiLCJ2YWx1ZSI6Imh0dHBzJTNBJTJGJTJGd3d3LmJhaWR1LmNvbSUyRiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoidXNlcl9hY2Nlc3NfdG9rZW4iLCJ2YWx1ZSI6InUtMDJvYmhid01DSEl5c2ZhNzFWVGNUZCIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiYXBwX2lkIiwidmFsdWUiOiJjbGlfYTA3ZmM0ZDVhMmY5NTAwYyIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiYXBwX3NlY3JldCIsInZhbHVlIjoiVlpBcFd0ZXc2UUdHQm1SbmxJNTF2aEZtbUU0bkJScmwiLCJlbmFibGVkIjp0cnVlfV0=). For usage methods, see [Postman template manual](/document/tools-and-resources/postman-collection-data-manual).  
  
3

| 

Listen events and obtain changes in Contacts.

| 

You need to apply for relevant permission scope before listening on events. For details, see [Event subscription overview](/document/ukTMukTMukTM/uUTNz4SN1MjL1UzM).  
  
## Resources

Docs business domains are centered on resources. The following figure illustrates the relationship among resources:

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

The following table describes different resources. 

Resource| Resource Definition  
---|---  
  
[Folders](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/files/guide/introduction)

| 

A container used to manage files and other folders.  
  
[Files](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/files/guide/introduction)

| 

A general term for various types of files, referring to all files in My Space.  
  
[Documents](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/docs-doc-overview)

| 

Online Lark docs.  
  
[Sheets](/document/ukTMukTMukTM/uATMzUjLwEzM14CMxMTN/guide/sheets-faq)

| 

Lark sheets.  
  
[Comments](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/file-comment/list)

| 

Comments on online Lark docs.  
  
[Previous:Instant reminder](/document/uAjLw4CM/ukTMukTMukTM/group/im-v2/feed_card/patch)[Next:Docs Overview and Best Practice](/document/server-docs/docs/docs-faq)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Services

How to integrate

Resources

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=75341aa4-756d-4c2c-af74-972eae3cddbd&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=91077579-7eef-4820-8b5c-ef54b84fccb9&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fdocs%2Fdocs-overview&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=75341aa4-756d-4c2c-af74-972eae3cddbd&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=91077579-7eef-4820-8b5c-ef54b84fccb9&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fdocs%2Fdocs-overview&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
