---
title: Overview
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/reference/attendance-v1/overview
section: server-api-attendance
last_updated: Last updated on 2025-01-26
---



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Attendance](/document/uAjLw4CM/ukTMukTMukTM/reference/attendance-v1/overview)

Overview

# Overview

Last updated on 2025-01-26

The contents of this article

Attendance group owner

Attendance group member

Attendance group type

Attendance shift

Attendance method

Other attendance settings

# Overview

## Attendance group owner

The attendance group owner can modify the schedule of the attendance group and view the attendance data of the attendance group.

If the attendance group owner is assigned the role of attendance administrator by the company administrator, the owner also has the permission scope of the attendance administrator to edit and delete attendance rules.

## Attendance group member

You can set members who need to attend attendance or who don't need to attend attendance by two dimensions: department and employee.

  * If a member of the attendance group is added according to the department dimension, when a new employee joins the department, they will automatically join the attendance group.
  * If a member of the attendance group is added according to the employee dimension, the employee will not change the attendance group when their superior department is added to another attendance group.



## Attendance group type

There are 3 types of attendance: fixed shift, scheduled shift, and flexible shift.

  * Fixed shift: The working time for each member in the attendance group is same. It is suitable for attendance groups with fixed working time or without multiple shifts.
  * Scheduled shift: The working time for members in the attendance group are not exactly the same, and can be customized. It is suitable for attendance groups with multiple shifts, such as morning shift and evening shifts.
  * Flexible shift: There is no specific shift, and the attendance group members can clock in/out freely during the attendance period, and the working hours are counted according to the attendance period.



## Attendance shift

  * Under the fixed shift, you need to arrange shifts from Monday to Sunday and for special days.
  * Under the scheduled shift, you need to specify the shift for each member in the attendance group every day.
  * Under the flexible shift, you need to set the earliest and the latest time of the day for attendance, and the days of the week when attendance is required.



## Attendance method

There are 2 available attendance methods: GPS attendance and Wi-Fi attendance.

  * GPS attendance: It requires latitude and longitude information and attendance location name.
  * Wi-Fi attendance: It requires Wi-Fi name and Wi-Fi MAC address.



## Other attendance settings

  * Rule settings: Set whether to allow offsite attendance, whether to allow correction and the correction count allowed in one month, and whether to allow attendance on PC.
  * Security settings: Set whether to enable face recognition attendance, and under what circumstances to enable face recognition.
  * Statistic settings: Set whether the attendance group member can view the statistical data of certain dimensions.
  * Overtime settings: Configure rules for calculating overtime hours.



[Previous:Get minutes meta](/document/server-docs/minutes-v1/minute/get)[Next:Access guide](/document/server-docs/attendance-v1/attendance-development-guidelines)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Attendance group owner

Attendance group member

Attendance group type

Attendance shift

Attendance method

Other attendance settings

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=652f1ac4-d3d2-4dda-b803-df1f03d3f1f9&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=e0e62517-7fc1-4a6d-86f7-ddc2d53d6b12&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fattendance-v1%2Foverview&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=652f1ac4-d3d2-4dda-b803-df1f03d3f1f9&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=e0e62517-7fc1-4a6d-86f7-ddc2d53d6b12&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Freference%2Fattendance-v1%2Foverview&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
