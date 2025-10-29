---
title: Get Attendance Result
url: https://open.larksuite.com/document/server-docs/attendance-v1/user_task/query-2
section: server-api-attendance
last_updated: Last updated on 2022-03-16
---



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

[Server API](/document/server-docs/getting-started/getting-started)[Attendance](/document/uAjLw4CM/ukTMukTMukTM/reference/attendance-v1/overview)[Attendance Records](/document/server-docs/attendance-v1/user_task/query)

Get Attendance Result

# Get Attendance Result

Last updated on 2022-03-16

The contents of this article

Request

Request header

Query parameters

Request body

Request body example

Response

Response body

Response body example

Error code

# Obtain attendance results

Obtains the actual attendance results of employees in the Company, including the clock-in/out result.[Try it](/api-explorer?from=op_doc&project=attendance&version=v1&resource=user_task&apiName=query)

  * If the shift set by the Company for an employee is clock-in at 9:00 a.m. and clock-out at 6:00 p.m., even if the employee submits attendance for several times during this period, the API will only return one record.
  * If you want to obtain detailed data of attendance, such as information of attendance location, you can use the API of "Obtain Attendance Flow Record" or "Batch Query of Attendance Flow Record".



## Request

Facts|   
---|---  
HTTP URL| 

https://open.larksuite.com/open-apis/attendance/v1/user_tasks/query  
  
HTTP Method| 

POST  
  
Supported app types| 

Only custom apps  
  
Required scopes | 

Export attendance data

Only custom apps  
  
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

 **Value format** : "Bearer `access_token`"

 **Example value** : "Bearer t-7f1bcd13fc57d46bac21793a18e560"

[Learn more about obtaining and using access_token.](/document/ukTMukTMukTM/uMTNz4yM1MjLzUzM)  
  
Content-Type

| 

string

| 

Yes

| 

 **Fixed value** : "application/json; charset=utf-8"  
  
### Query parameters

Parameter| Type| Required| Description  
---|---|---|---  
  
employee_type

| 

string

| 

Yes

| 

Employee ID type

 **Example value** : "employee_id"

 **Optional values are** :

  * `employee_id`: Employee's employee ID, that is the user ID in Lark Admin > Organization > Member and Department > Member Details
  * `employee_no`: Employee ID, that is the employee ID in Lark Admin > Organization > Member and Department > Member Details

  
  
ignore_invalid_users

| 

boolean

| 

No

| 

Whether to ignore invalid and unauthorized users. If true, the information of valid users is returned, with notification of information about invalid and unauthorized users. If false, and there are invalid or unauthorized users in user_ids, an error is returned

 **Example value** : true  
  
include_terminated_user

| 

boolean

| 

No

| 

Since new employees can reuse the employee_no/employee_id of resigned employees, if true, the data of all employees in service and resigned employees corresponding to employee_no/employee_id is returned. If false, only the data of the employees who are in service or the last resigned employee corresponding to employee_no/employee_id is returned

 **Example value** : true  
  
### Request body

Parameter| Type| Required| Description  
---|---|---|---  
  
user_ids

| 

string[]

| 

Yes

| 

employee_no or employee_id list

 **Example value** : abd754f7  
  
check_date_from

| 

int

| 

Yes

| 

The start workday of the query

 **Example value** : 20190817  
  
check_date_to

| 

int

| 

Yes

| 

The end workday of the query

 **Example value** : 20190820  
  
### Request body example
    
    
    {
    
        "user_ids": [
    
            "abd754f7"
    
        ],
    
        "check_date_from": 20190817,
    
        "check_date_to": 20190820
    
    }

## Response

### Response body

Parameter| Type| Description  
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
  
∟ user_task_results

| 

user_task[]

| 

Attendance tasks list  
  
∟ result_id

| 

string

| 

Attendance record ID  
  
∟ user_id

| 

string

| 

User ID  
  
∟ employee_name

| 

string

| 

User name  
  
∟ day

| 

int

| 

Date  
  
∟ group_id

| 

string

| 

Attendance group ID  
  
∟ shift_id

| 

string

| 

Shift ID  
  
∟ records

| 

task_result[]

| 

User attendance records  
  
∟ check_in_record_id

| 

string

| 

Clock-in record ID  
  
∟ check_in_record

| 

user_flow

| 

Clock-in record  
  
∟ user_id

| 

string

| 

User ID  
  
∟ creator_id

| 

string

| 

Record creator ID  
  
∟ location_name

| 

string

| 

Attendance location name information  
  
∟ check_time

| 

string

| 

Attendance time, with the timestamp accurate to seconds  
  
∟ comment

| 

string

| 

Attendance note  
  
∟ record_id

| 

string

| 

Attendance record ID  
  
∟ longitude

| 

float

| 

Attendance longitude  
  
∟ latitude

| 

float

| 

Attendance latitude  
  
∟ ssid

| 

string

| 

SSID of attendance Wi-Fi  
  
∟ bssid

| 

string

| 

MAC address of attendance Wi-Fi  
  
∟ is_field

| 

boolean

| 

Whether it is offsite attendance  
  
∟ is_wifi

| 

boolean

| 

Whether Wi-Fi is used for attendance  
  
∟ type

| 

int

| 

Record generation method

 **Optional values are** :

  * `0`: User attendance
  * `1`: Administrator modification
  * `2`: User correction
  * `3`: Automatically generated by the system
  * `4`: Clock-out is not required
  * `5`: Attendance machine
  * `6`: Express attendance
  * `7`: Imports to attendance open platform

  
  
∟ photo_urls

| 

string[]

| 

Attendance image list  
  
∟ device_id

| 

string

| 

Attendance device ID  
  
∟ check_out_record_id

| 

string

| 

Clock-out record ID  
  
∟ check_out_record

| 

user_flow

| 

Clock-out record  
  
∟ user_id

| 

string

| 

User ID  
  
∟ creator_id

| 

string

| 

Record creator ID  
  
∟ location_name

| 

string

| 

Attendance location name information  
  
∟ check_time

| 

string

| 

Attendance time, with the timestamp accurate to seconds  
  
∟ comment

| 

string

| 

Attendance note  
  
∟ record_id

| 

string

| 

Attendance record ID  
  
∟ longitude

| 

float

| 

Attendance longitude  
  
∟ latitude

| 

float

| 

Attendance latitude  
  
∟ ssid

| 

string

| 

SSID of attendance Wi-Fi  
  
∟ bssid

| 

string

| 

MAC address of attendance Wi-Fi  
  
∟ is_field

| 

boolean

| 

Whether it is offsite attendance  
  
∟ is_wifi

| 

boolean

| 

Whether Wi-Fi is used for attendance  
  
∟ type

| 

int

| 

Record generation method

 **Optional values are** :

  * `0`: User attendance
  * `1`: Administrator modification
  * `2`: User correction
  * `3`: Automatically generated by the system
  * `4`: Clock-out is not required
  * `5`: Attendance machine
  * `6`: Express attendance
  * `7`: Imports to attendance open platform

  
  
∟ photo_urls

| 

string[]

| 

Attendance image list  
  
∟ device_id

| 

string

| 

Attendance device ID  
  
∟ check_in_result

| 

string

| 

Clock-in results

 **Optional values are** :

  * `NoNeedCheck`: No attendance is required
  * `SystemCheck`: System attendance
  * `Normal`: Available
  * `Early`: Early out
  * `Late`: Late in
  * `Lack`: No record

  
  
∟ check_out_result

| 

string

| 

Clock-out results

 **Optional values are** :

  * `NoNeedCheck`: No attendance is required
  * `SystemCheck`: System attendance
  * `Normal`: Available
  * `Early`: Early out
  * `Late`: Late in
  * `Lack`: No record

  
  
∟ check_in_result_supplement

| 

string

| 

Supplement of clock-in results

 **Optional values are** :

  * `None`: None
  * `ManagerModification`: Administrator modification
  * `CardReplacement`: Correction approved
  * `ShiftChange`: Shift swap
  * `Travel`: Business trip
  * `Leave`: Leave
  * `GoOut`: Offsite
  * `CardReplacementApplication`: Applying correction
  * `FieldPunch`: Offsite attendance

  
  
∟ check_out_result_supplement

| 

string

| 

Supplement of clock-out results

 **Optional values are** :

  * `None`: None
  * `ManagerModification`: Administrator modification
  * `CardReplacement`: Correction approved
  * `ShiftChange`: Shift swap
  * `Travel`: Business trip
  * `Leave`: Leave
  * `GoOut`: Offsite
  * `CardReplacementApplication`: Applying correction
  * `FieldPunch`: Offsite attendance

  
  
∟ check_in_shift_time

| 

string

| 

Clock-in time  
  
∟ check_out_shift_time

| 

string

| 

Clock-out time  
  
∟ invalid_user_ids

| 

string[]

| 

Invalid user ID list  
  
∟ unauthorized_user_ids

| 

string[]

| 

List of unauthorized user ID  
  
### Response body example
    
    
    {
    
        "code": 0,
    
        "msg": "success",
    
        "data": {
    
            "user_task_results": [
    
                {
    
                    "result_id": "6709359313699356941",
    
                    "user_id": "abd754f7",
    
                    "employee_name": "John",
    
                    "day": 20190819,
    
                    "group_id": "6737202939523236110",
    
                    "shift_id": "6753520403404030215",
    
                    "records": [
    
                        {
    
                            "check_in_record_id": "6709359313699356941",
    
                            "check_in_record": {
    
                                "user_id": "abd754f7",
    
                                "creator_id": "abd754f7",
    
                                "location_name": "Xixi Ba Fang City",
    
                                "check_time": "1611476284",
    
                                "comment": "Clock-in",
    
                                "record_id": "6709359313699356941",
    
                                "longitude": 30.28991,
    
                                "latitude": 120.04513,
    
                                "ssid": "b0:b8:67:5c:1d:72",
    
                                "bssid": "b0:b8:67:5c:1d:72",
    
                                "is_field": true,
    
                                "is_wifi": true,
    
                                "type": 0,
    
                                "photo_urls": [
    
                                    "https://time.clockin.biz/manage/download/6840389754748502021"
    
                                ],
    
                                "device_id": "99e0609ee053448596502691a81428654d7ded64c7bd85acd982d26b3636c37d"
    
                            },
    
                            "check_out_record_id": "6709359313699356942",
    
                            "check_out_record": {
    
                                "user_id": "abd754f7",
    
                                "creator_id": "abd754f7",
    
                                "location_name": "Xixi Ba Fang City",
    
                                "check_time": "1611476284",
    
                                "comment": "Clock-in",
    
                                "record_id": "6709359313699356941",
    
                                "longitude": 30.28991,
    
                                "latitude": 120.04513,
    
                                "ssid": "b0:b8:67:5c:1d:72",
    
                                "bssid": "b0:b8:67:5c:1d:72",
    
                                "is_field": true,
    
                                "is_wifi": true,
    
                                "type": 0,
    
                                "photo_urls": [
    
                                    "https://time.clockin.biz/manage/download/6840389754748502021"
    
                                ],
    
                                "device_id": "99e0609ee053448596502691a81428654d7ded64c7bd85acd982d26b3636c37d"
    
                            },
    
                            "check_in_result": "SystemCheck",
    
                            "check_out_result": "SystemCheck",
    
                            "check_in_result_supplement": "None",
    
                            "check_out_result_supplement": "None",
    
                            "check_in_shift_time": "1609722000",
    
                            "check_out_shift_time": "1609754400"
    
                        }
    
                    ]
    
                }
    
            ],
    
            "invalid_user_ids": [
    
                "abd754f7"
    
            ],
    
            "unauthorized_user_ids": [
    
                "abd754f7"
    
            ]
    
        }
    
    }

### Error code

HTTP status code| Error code| Description| Troubleshooting suggestions  
---|---|---|---  
  
400

| 

1220001

| 

Parameter error

| 

Please check if the parameters meet the requirements.  
  
400

| 

1220002

| 

Tenant doesn't exist.

| 

Please check if the tenant_access_token is correct.  
  
400

| 

1220004

| 

User does not exist or has no scope

| 

Check if the user ID is correct  
  
400

| 

1220005

| 

No scope

| 

Please go to [Attendance Admin](https://oa.larksuite.com/attendance/manage/member/list) to check permission scope on data  
  
500

| 

1225000

| 

System error

| 

See error information for details.  
  
500

| 

1226500

| 

Attendance service system error

| 

See error information for details.  
  
500

| 

1227500

| 

Organization service system error

| 

See error information for details.  
  
[Previous:Get Attendance Records](/document/server-docs/attendance-v1/user_task/get)[Next:Import Attendance Records](/document/server-docs/attendance-v1/user_task/batch_create)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Request

Request header

Query parameters

Request body

Request body example

Response

Response body

Response body example

Error code

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=93c3af02-89c2-408a-83ee-de6b8830f10d&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=4d6b703d-8e57-4e09-ad84-83fd79e7b208&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fattendance-v1%2Fuser_task%2Fquery-2&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=93c3af02-89c2-408a-83ee-de6b8830f10d&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=4d6b703d-8e57-4e09-ad84-83fd79e7b208&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fserver-docs%2Fattendance-v1%2Fuser_task%2Fquery-2&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
