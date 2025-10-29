---
title: Access guide
url: https://open.larksuite.com/document/server-docs/attendance-v1/attendance-development-guidelines
section: server-api-attendance
last_updated: Last updated on 2023-08-31
---



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Attendance](/document/uAjLw4CM/ukTMukTMukTM/reference/attendance-v1/overview)

Access guide

# Access guide

Last updated on 2023-08-31

The contents of this article

API capability

API integration development process

Event subscription development process

Terms

# Access guide

## API capability

The attendance API provides a wide range of open capabilities. Developers can use this API to obtain information such as users' attendance results, attendance records, attendance group details, and shift details within their authorization scopes, and can also create, modify, and delete attendance groups and shifts.

## API integration development process

 **1\. Go to[Lark Open Platform > Developer Console](https://open.larksuite.com/app/)**

 **2\. On the Open Platform page, click "Create app"**.

  * 2.1 Select "Custom app".
  * 2.2 Fill in the app name. We recommend "Attendance API".
  * 2.3 Fill in the app subheading. We recommend "Create developer account".
  * 2.4 Click "Confirm" to create the app.



 **3\. On the Open Platform page, click the app you just created**.

  * 3.1 View the App ID and App Secret.
  * 3.2 Upload a new app icon.
  * 3.2 Click "Security settings" and set an IP allowlist for calling the attendance API.



 **4\. On the Open Platform page, grant read and write permission scopes to the attendance app.**

  * 4.1 Click "Permissions & Scopes" and grant read and write permission scopes to the attendance app.



 **5\. On the Open Platform page, publish the custom app.**

  * 5.1 Click "Features" > "Bot" to enable the bot.
  * 5.2 Click "Version Management & Release" and release a version.
  * 5.3 If the company has set a post review, the developer account of the app will be activated only after the approval of the **company administrator**.



 **6\. Go back to the[Attendance Admin](https://www.larksuite.com/attendance/manage/statistics/day) and click "API Integration" in the upper-right corner.** If no such access is found, access preparations are complete and the following content can be ignored.

If you haven't completed API integration, you will receive an error (code: 1220004) if you call the attendance API.

  * 6.1 Example of successful API integration.



![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  * 6.2 Example of incomplete API integration.



![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

## Event subscription development process

 **1\. Go to[Lark Open Platform > Developer Console](https://open.larksuite.com/app/)**

**2. On the Open Platform page, click "Create app" (If you have already created the app, you can skip this step).

  * 2.1 Select "Custom app".
  * 2.2 Fill in the app name. We recommend "Attendance API".
  * 2.3 Fill in the app subheading. We recommend "Create developer account".
  * 2.4 Click "Confirm" to create the app.



 **3\. On the Open Platform page, grant read and write permission scopes to the attendance app** (If you have already done so, you can skip this step).

  * 3.1 Click "Permissions & Scopes" and grant read and write permission scopes to the attendance app.



 **4\. Subscribe to events on the Open Platform page.**

  * 4.1 Click "Event Subscriptions" and fill in the callback address in the "Request URL" field.
  * 4.2 To add events, select "Attendance" and select the sub-events to subscribe to



 **5\. On the Open Platform page, publish the custom app.**

  * 5.1 Click "Features" > "Bot" to enable a bot (If you have already done so, you can skip this step).
  * 5.2 Click "Version Management & Release" and release a version.
  * 5.3 If the company has set a post review, the developer account of the app will be activated only after the approval of the company administrator.



 **6\. Go back to the[Attendance Admin](https://www.larksuite.com/attendance/manage/statistics/day) and click "API Integration" in the upper-right corner. If no such access is found, access preparations are complete and the following content can be ignored**

## Terms

 **employee_id**

Employee ID, same as a user_id. For details, see [Terms](/document/ukTMukTMukTM/uYTM5UjL2ETO14iNxkTN/terminology).

[Previous:Overview](/document/uAjLw4CM/ukTMukTMukTM/reference/attendance-v1/overview)[Next:Query Attendance Shift by Name](/document/server-docs/attendance-v1/shift/query)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

API capability

API integration development process

Event subscription development process

Terms

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=151b25b7-9a59-4f91-8965-492f21cee05d&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=543d1eef-0b8d-4dc2-aea9-1d7033ea1171&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fattendance-v1%2Fattendance-development-guidelines&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=151b25b7-9a59-4f91-8965-492f21cee05d&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=543d1eef-0b8d-4dc2-aea9-1d7033ea1171&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fattendance-v1%2Fattendance-development-guidelines&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
