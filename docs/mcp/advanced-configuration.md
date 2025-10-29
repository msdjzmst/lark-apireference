---
title: Advanced configuration
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/advanced-configuration
section: mcp
last_updated: Last updated on 2025-07-11
---



  * [Home](/document/home/index)
  * [Developer Guides](/document/client-docs/intro)
  * [Server API](/document/server-docs/getting-started/getting-started)
  * [Client API](/document/client-docs/h5/)
  * [MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)



[API Explorer](/api-explorer?from=op_doc_tab&)[Developer tutorials](/document/home/course)

Search content

OpenAPI MCP Integration

[OpenAPI MCP overview](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)

Agent Development Demo

[(Recommended) Call Lark MCP Server in Remote Mode (Beta)](/document/mcp_open_tools/call-feishu-mcp-server-in-remote-mode)

[Install and use OpenAPI MCP locally](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_installation)

[Advanced configuration](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/advanced-configuration)

[FAQs](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/use_cases)

Development document search MCP Integration

[MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)[OpenAPI MCP Integration](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_introduction)

Advanced configuration

# Advanced configuration

Last updated on 2025-07-11

The contents of this article

Prerequisites

Command parameter

lark-mcp login

lark-mcp logout

lark-mcp mcp

Parameter usage examples

Preset tool sets

# Advanced configuration

The MCP tool supports a wide range of command parameters, allowing flexible configuration for suitable MCP startup commands. Detailed usage instructions for each parameter are provided below in **Parameter usage examples**.

## Prerequisites

The lark-mcp tool must be installed. Installation steps are as follows:

  1. Run the following command in your local terminal to install lark-mcp.
    
        npm install @larksuiteoapi/lark-mcp -g

 __

If the terminal returns the message`It is likely you do not have the permissions to access this file as the current user`, you need to run the command as an administrator:`sudo npm install @larksuiteoapi/lark-mcp@beta -g`.

  2. Run `lark-mcp -V` to check the MCP version.

If the version is lower than 0.4.0, it is recommended to uninstall and reinstall lark-mcp:

    1. Uninstall lark-mcp: `npm uninstall @larksuiteoapi/lark-mcp -g`
    2. Reinstall lark-mcp: `npm install @larksuiteoapi/lark-mcp -g`
    3. Run `lark-mcp -V` again to verify the version information.
  3. (Optional) Globally install OpenAPI MCP.

There are two installation methods for the MCP tool: global installation and NPX installation. You can use either method to use the tool. Choose the installation method that suits your actual needs.

    * Global installation: installs to a global path (/usr/local/lib), commands are persistent, and system-level commands are available. Suitable for scenarios where command line tools are used frequently.
    * NPX installation: described in the [Install and use OpenAPI MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_installation) document. This method allows quick installation and use, but the command is not persistent as it is installed in the system's temporary cache, deleted after execution. Suitable for quick trials or one-time usage.

After installing lark-mcp locally, you can use the MCP tool persistently (supported command parameters are referred to in the **Command Parameters** section below). Taking [Trae](https://www.trae.com.cn/) as an example, the global installation steps are explained as follows:

    1. Complete the preparatory work.

For details, see [Install and use OpenAPI MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_installation#1cd67c23).

    2. Open the Cursor tool.

    3. Open the terminal within the tool.

    4. Execute the following command to log in to OpenAPI MCP as a user:
        
                lark-mcp login -a <your_app_id> -s <your_app_secret>

Here, `<your_app_id>` is the App ID of your Lark application, and `<your_app_secret>` is the App Secret of your Lark application. You can log in to the [Lark Developer Console](https://open.larksuite.com/app), and on the **Credentials & Basic Info** page of your created custom app details, obtain the **App ID** and **App Secret**.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

    5. The terminal will display a URL for user authorization. You need to visit this URL within 60 seconds and complete the authorization.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

The authorization page looks like the image below. Ensure the user identity is as expected, and click **Authorize** so that the MCP tool can obtain the user access token (`user_access_token`).

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

After successful authorization, the terminal will echo `success`.

    6. In the tool settings, select **Tools & Integrations > MCP Tools > Add Custom MCP**.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

    7. Replace the default content with the following JSON and save:
        
                {
        
          "mcpServers": {
        
            "lark-mcp": {
        
              "command": "lark-mcp",
        
              "args": [
        
                "mcp",
        
                "-a",
        
                "<your_app_id>",
        
                "-s",
        
                "<your_app_secret>",
        
                "-d",
        
                "https://open.larksuite.com/",
        
                "--oauth"
        
              ]
        
            }
        
          }
        
        }

Here, `<your_app_id>` is the App ID of your Lark application, and `<your_app_secret>` is the App Secret of your Lark application. You can log in to the [Lark Developer Console](https://open.larksuite.com/app), and on the **Credentials & Basic Info** page of your created custom app details, obtain the **App ID** and **App Secret**.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

    8. After configuration, you need to disable and then re-enable lark-mcp.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

A properly running lark-mcp appears as shown below:

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)




## Command parameter

### lark-mcp login

`lark-mcp login` is used to log in as a user and obtain the user identity credential (user_access_token). The supported command parameters are described in the table below.

Parameter| Abbreviation| Description| Example  
---|---|---|---  
  
`--app-id`

| 

`-a`

| 

App ID of the Lark application.

| 

`-a cli_xxxx`  
  
`--app-secret`

| 

`-s`

| 

App Secret of the Lark application.

| 

`-s xxxx`  
  
`--domain`

| 

`-d`

| 

The API domain for Lark Open Platform, default is the Lark domain.

| 

`-d https://open.larksuite.com`  
  
`--host`

| 

None

| 

Listening host, defaults to localhost.

| 

`--host 0.0.0.0`  
  
`--port`

| 

`-p`

| 

Listening port, defaults to 3000.

| 

`-p 3000`  
  
`--scope`

| 

None

| 

Used to specify the API permissions for the user identity credential (user_access_token).

  * Manually specified permissions must fall within the API permission scope that the application has applied for. For how to apply for application permissions, refer to [Apply for API Permissions](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN).
  * To enable automatic refreshing of user_access_token, the manually specified permissions must include the `offline_access` permission. For details, see [Refresh user_access_token](/document/uAjLw4CM/ukTMukTMukTM/authentication-management/access-token/refresh-user-access-token).
  * If the `--scope` parameter is not specified, the user is granted all API permissions the application has applied for by default.

| 

`--scope offline_access doc:document`  
  
### lark-mcp logout

`lark-mcp logout` is used to log out a user and clear the user identity credential (user_access_token). The supported command parameters are described in the table below.

Parameter| Abbreviation| Description| Example  
---|---|---|---  
  
`--app-id`

| 

`-a`

| 

App ID of the Lark application.

  * If this parameter is not specified, user_access_tokens of all applications will be cleared.
  * If specified, only the user_access_token of the specified application will be cleared.

| 

`-a cli_xxxx`  
  
### lark-mcp mcp

The supported command parameters of `lark-mcp mcp` are described in the table below.

Parameter| Abbreviation| Description| Example  
---|---|---|---  
  
`--app-id`

| 

`-a`

| 

App ID of the Lark application.

| 

`-a cli_xxxx`  
  
`--app-secret`

| 

`-s`

| 

App Secret of the Lark application.

| 

`-s xxxx`  
  
`--domain`

| 

`-d`

| 

API domain of the Lark Open Platform, default is the Lark domain.

| 

`-d https://open.larksuite.com`  
  
`--tools`

| 

`-t`

| 

List of MCP tools that need to be enabled. Refer to [tools](https://github.com/larksuite/lark-openapi-mcp/tree/main/docs) and pass the corresponding **MCP tool names**.

  * Support passing in preset toolsets. For example, if you pass in the preset toolset for messages and groups (preset.im.default), the specified range of message and group APIs will be enabled. For details on usage, see the below **Preset tool sets** section.
  * Supports passing in multiple items (including individual API tools and preset toolset names), separated by commas.
  * Fully covered, after running this parameter, only the API tools included in `-t` are available.

| 

`-t im.v1.message.create,im.v1.chat.create`  
  
`--tool-name-case`

| 

`-c`

| 

Format of the MCP tool registration name. Optional values are:

  * snake (default)
  * camel
  * dot
  * kebab

| 

`-c camel`  
  
`--language`

| 

`-l`

| 

Tool language. Optional values are:

  * zh: Chinese
  * en (default): English

| 

`-l zh`  
  
`--token-mode`

| 

None

| 

Specifies the Token type used when calling the API after the tool is started. The optional values are:

  * auto (default value): Automatically selected by the large model inference.
  * tenant_access_token: Uses the application access token, and will filter out API tools that do not support tenant_access_token.
  * user_access_token: Uses the user access token, and will filter out API tools that do not support user_access_token.

| 

`--token-mode auto`  
  
`--user-access-token`

| 

`-u`

| 

User access token (user_access_token) for calling the API as a user.

| 

`-u u-xxxx`  
  
`--mode`

| 

`-m`

| 

Transmission mode. Optional values are:

  * stdio (default)
  * sse
  * streamable

| 

`-m sse`  
  
`--oauth`

| 

None

| 

Configurable parameter for SSE/Streamable transmission mode, enabling automatic user identity login and authentication.

| 

`lark-mcp mcp -m sse -a <your_app_id> -s <your_app_secret> --oauth`  
  
`--host`

| 

None

| 

Listening host, default is localhost.

| 

`--host 0.0.0.0`  
  
`--port`

| 

`-p`

| 

Listening port, default is 3000.

| 

`-p 3000`  
  
`--version`

| 

`-V`

| 

Display version number.

| 

`-V`  
  
`--help`

| 

`-h`

| 

Display help information.

| 

`-h`  
  
## Parameter usage examples

Parameters need to be configured in the MCP configuration file of the AI tool. For example, the MCP configuration file for the Cursor tool is mcp.json. The usage examples are shown in the table below.

Usage| Example  
---|---  
  
Basic usage (using application identity)

| 

Configure the App ID and App Secret of the application using `-a` and `-s`.
    
    
    {
    
      "mcpServers": {
    
        "lark-mcp": {
    
         "command": "npx",
    
          "args": [
    
            "-y",
    
            "@larksuiteoapi/lark-mcp",
    
            "mcp",
    
            "-a",
    
            "<your_app_id>",
    
            "-s",
    
            "<your_app_secret>"
    
          ]
    
        }
    
      }
    
    }  
  
Specifies the Token type used when calling the API after the tool is started.

| 

Specify the Token type through `--token-mode`. The permissible values are:

  * auto (default value): Automatically selected by the large model inference.
  * tenant_access_token: Uses the application access token, and will filter out API tools that do not support tenant_access_token.
  * user_access_token: Uses the user access token, and will filter out API tools that do not support user_access_token.


    
    
    {
    
      "mcpServers": {
    
        "lark-mcp": {
    
         "command": "npx",
    
          "args": [
    
            "-y",
    
            "@larksuiteoapi/lark-mcp",
    
            "mcp",
    
            "-a",
    
            "<your_app_id>",
    
            "-s",
    
            "<your_app_secret>",
    
            "--token-mode",
    
            "tenant_access_token"
    
          ]
    
        }
    
      }
    
    }  
  
Using user access token (user_access_token)

| 

If you need to call the API as a specific user, you can specify the user access token (user_access_token) using `-u`.

Refer to [FAQ](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/use_cases) for how to quickly obtain the user access token (user_access_token) corresponding to the application.
    
    
    {
    
      "mcpServers": {
    
        "lark-mcp": {
    
         "command": "npx",
    
          "args": [
    
            "-y",
    
            "@larksuiteoapi/lark-mcp",
    
            "mcp",
    
            "-a",
    
            "<your_app_id>",
    
            "-s",
    
            "<your_app_secret>",
    
            "-u",
    
            "<your_user_access_token>"
    
          ]
    
        }
    
      }
    
    }  
  
Setting MCP tool language to Chinese

| 

Specify the tool language using `-l`.

Setting the language to Chinese (zh) may consume more tokens. If you encounter token limit issues when integrating with the large model, consider using the default English (en).
    
    
    {
    
      "mcpServers": {
    
        "lark-mcp": {
    
         "command": "npx",
    
          "args": [
    
            "-y",
    
            "@larksuiteoapi/lark-mcp",
    
            "mcp",
    
            "-a",
    
            "<your_app_id>",
    
            "-s",
    
            "<your_app_secret>",
    
            "-l",
    
            "zh"
    
          ]
    
        }
    
      }
    
    }  
  
Setting MCP tool name format to camel case

| 

Set the tool name format using `-c`.

By setting the tool name format, the registered call name format of the tool in MCP can be changed. For example, the performance of `im.v1.message.create` in different formats:

  * Snake case (default): `im_v1_message_create`
  * Camel case: `imV1MessageCreate`
  * Kebab case: `im-v1-message-create`
  * Dot case: `im.v1.message.create`


    
    
    {
    
      "mcpServers": {
    
        "lark-mcp": {
    
         "command": "npx",
    
          "args": [
    
            "-y",
    
            "@larksuiteoapi/lark-mcp",
    
            "mcp",
    
            "-a",
    
            "<your_app_id>",
    
            "-s",
    
            "<your_app_secret>",
    
            "-c",
    
            "camel"
    
          ]
    
        }
    
      }
    
    }   
  
Specifying a custom domain

| 

If you are using the international version of Lark or a custom domain, you can specify it using the `-d` parameter. Replace `<URL>` with the specific domain:

  * The domain for the international version of Lark is: https://open.larksuite.com
  * Example of a custom domain: https://open.your-ka-domain.com


    
    
    {
    
      "mcpServers": {
    
        "lark-mcp": {
    
         "command": "npx",
    
          "args": [
    
            "-y",
    
            "@larksuiteoapi/lark-mcp",
    
            "mcp",
    
            "-a",
    
            "<your_app_id>",
    
            "-s",
    
            "<your_app_secret>",
    
            "-d",
    
            "<URL>"
    
          ]
    
        }
    
      }
    
    }  
  
Setting the transmission mode

| 

MCP tools support two transmission modes:

  1.  **stdio mode (default/recommended)** : `-m` value is `stdio`. This mode is suitable for integration with AI tools and communicates through standard input and output streams.
    
        {
    
      "mcpServers": {
    
        "lark-mcp": {
    
         "command": "npx",
    
          "args": [
    
            "-y",
    
            "@larksuiteoapi/lark-mcp",
    
            "mcp",
    
            "-a",
    
            "<your_app_id>",
    
            "-s",
    
            "<your_app_secret>",
    
            "-m",
    
            "stdio"
    
          ]
    
        }
    
      }
    
    }

  2.  **SSE mode** : `-m` value is sse, providing an HTTP interface based on Server-Sent Events, suitable for web applications or scenarios requiring network interfaces.

After starting, the SSE endpoint can be accessed at `http://<host>:<port>/sse`.

    1. Add the sse URL to the MCP configuration file and save the file.

As shown in the example URL below: `http://localhost:3000/sse`

![](//sf16-sg.larksuitecdn.com/obj/open-platform-opendoc-sg/eefd1a8670c1f866be4935b5bee31679_7Ye30vyv3B.png?height=822&lazyload=true&maxWidth=300&width=1316)

    2. Execute the following command in the terminal command line.
        
                lark-mcp mcp -a cli_xxxxxxx -s dfl4xxxx -m sse


  
  
Enable specific API tools

| 

By default, the MCP service enables common APIs. To enable other tools or only specific APIs, you can specify them using the `-t` parameter.

  * Refer to [tools](https://github.com/larksuite/lark-openapi-mcp/tree/main/docs) and pass the corresponding **MCP tool names**.
  * Supports passing in multiple items (including individual API tools and preset toolset names), separated by commas.
  * Support passing in preset toolsets. For example, if you pass in the preset toolset for messages and groups (preset.im.default), the specified range of message and group APIs will be enabled. For details on usage, see the below **Preset tool sets** section.



This method is a full override, and only the API tools included in `-t` will be enabled.
    
    
    {
    
      "mcpServers": {
    
        "lark-mcp": {
    
         "command": "npx",
    
          "args": [
    
            "-y",
    
            "@larksuiteoapi/lark-mcp",
    
            "mcp",
    
            "-a",
    
            "<your_app_id>",
    
            "-s",
    
            "<your_app_secret>",
    
            "-t",
    
            "im.v1.message.create,im.v1.message.list,im.v1.chat.create"
    
          ]
    
        }
    
      }
    
    }   
  
Using environment variables instead of command-line parameters

| 
    
    
    # Set environment variables
    
    export APP_ID=<your_app_id>
    
    export APP_SECRET=<your_app_secret>
    
    # Start the service (no need to specify -a and -s parameters)
    
    lark-mcp mcp   
  
## Preset tool sets

Toolset Name| Included APIs  
---|---  
  
preset.default

| 

The default toolset enabled by OpenAPI MCP, includes:

  * im.v1.chat.create: [Create Chat Group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/create)
  * im.v1.chat.list: [Get User or Bot Chat Groups](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/list)
  * im.v1.chatMembers.get: [Get Chat Members](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-members/get)
  * im.v1.message.create: [Send Message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/create)
  * im.v1.message.list: [Get Chat History](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/list)
  * bitable.v1.app.create: [Create Bitable](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app/create)
  * bitable.v1.appTable.create: [Create Table](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table/create)
  * bitable.v1.appTable.list: [List Tables](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table/list)
  * bitable.v1.appTableField.list: [List Fields](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-field/list)
  * bitable.v1.appTableRecord.search: [Search Records](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/search)
  * bitable.v1.appTableRecord.create: [Create Record](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/create)
  * bitable.v1.appTableRecord.update: [Update Record](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/update)
  * docx.v1.document.rawContent: [Get Document Raw Content](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/document-docx/docx-v1/document/raw_content)
  * docx.builtin.import: Import documents, including three steps: uploading material/files, creating import tasks, and querying the results of import tasks. For details, see [File Import Overview](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/import_task/import-user-guide#461aa643)
  * docx.builtin.search: [Search Cloud Documents](/document/ukTMukTMukTM/ugDM4UjL4ADO14COwgTN)
  * drive.v1.permissionMember.create: [Add Collaboration Permission](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/permission-member/create)
  * wiki.v2.space.getNode: [Get Knowledge Space Node](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/wiki-v2/space/get_node)
  * wiki.v1.node.search: [Search Wiki](/document/ukTMukTMukTM/uEzN0YjLxcDN24SM3QjN/search_wiki)
  * contact.v3.user.batchGetId: [Get User ID by Phone or Email](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/batch_get_id)

  
  
preset.light

| 

Concise set of API tools, including:

  * im.v1.chat.search: [Search the list of groups visible to the user or bot](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/search)
  * im.v1.message.create: [Send a message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/create)
  * im.v1.message.list: [Get conversation history messages](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/list)
  * bitable.v1.appTableRecord.search: [Search records](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/search)
  * bitable.v1.appTableRecord.batchCreate: [Create multiple records](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/batch_create)
  * docx.v1.document.rawContent: [Get the plain text content of the document](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/document-docx/docx-v1/document/raw_content)
  * docx.builtin.import: Import documents, including three steps: uploading material/files, creating import tasks, and querying the results of import tasks. For details, see [File Import Overview](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/import_task/import-user-guide#461aa643)
  * docx.builtin.search: [Search cloud documents](/document/ukTMukTMukTM/ugDM4UjL4ADO14COwgTN)
  * wiki.v2.space.getNode: [Get knowledge space node information](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/wiki-v2/space/get_node)
  * contact.v3.user.batchGetId: [Obtain user ID via mobile phone number or email](/document/uAjLw4CM/ukTMukTMukTM/reference/contact-v3/user/batch_get_id)

  
  
preset.im.default

| 

Message and Chat Group API toolset, includes:

  * im.v1.chat.create: [Create Chat Group](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/create)
  * im.v1.chat.list: [Get User or Bot Chat Groups](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat/list)
  * im.v1.chatMembers.get: [Get Chat Members](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-members/get)
  * im.v1.chatMembers.create: [Add Members to Chat](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/chat-members/create)
  * im.v1.message.create: [Send Message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/create)
  * im.v1.message.list: [Get Chat History](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/list)

  
  
preset.base.default

| 

Bitable API toolset, includes:

  * bitable.v1.app.create: [Create Bitable](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app/create)
  * bitable.v1.appTable.create: [Create Table](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table/create)
  * bitable.v1.appTable.list: [List Tables](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table/list)
  * bitable.v1.appTableField.list: [List Fields](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-field/list)
  * bitable.v1.appTableRecord.search: [Search Records](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/search)
  * bitable.v1.appTableRecord.create: [Create Record](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/create)
  * bitable.v1.appTableRecord.update: [Update Record](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/update)

  
  
preset.base.batch

| 

Bitable Batch Processing API toolset, includes:

  * bitable.v1.app.create: [Create Bitable](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app/create)
  * bitable.v1.appTable.create: [Create Table](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table/create)
  * bitable.v1.appTable.list: [List Tables](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table/list)
  * bitable.v1.appTableField.list: [List Fields](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-field/list)
  * bitable.v1.appTableRecord.search: [Search Records](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/search)
  * bitable.v1.appTableRecord.batchCreate: [Batch Create Records](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/batch_create)
  * bitable.v1.appTableRecord.batchUpdate：[Update records](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/batch_update)

  
  
preset.doc.default

| 

Cloud Document API toolset, includes:

  * docx.v1.document.rawContent: [Get Document Raw Content](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/document-docx/docx-v1/document/raw_content)
  * docx.builtin.import: Import documents, including three steps: uploading material/files, creating import tasks, and querying the results of import tasks. For details, see [File Import Overview](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/import_task/import-user-guide#461aa643)
  * docx.builtin.search: [Search Cloud Documents](/document/ukTMukTMukTM/ugDM4UjL4ADO14COwgTN)
  * drive.v1.permissionMember.create: [Add Collaboration Permission](/document/uAjLw4CM/ukTMukTMukTM/reference/drive-v1/permission-member/create)
  * wiki.v2.space.getNode: [Get Knowledge Space Node](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/wiki-v2/space/get_node)
  * wiki.v1.node.search: [Search Wiki](/document/ukTMukTMukTM/uEzN0YjLxcDN24SM3QjN/search_wiki)

  
  
preset.task.default

| 

Task API toolset, includes:

  * task.v2.task.create: [Create Task](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/create)
  * task.v2.task.patch: [Update Task](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/patch)
  * task.v2.task.addMembers: [Add Task Members](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/add_members)
  * task.v2.task.addReminders: [Add Task Reminders](/document/uAjLw4CM/ukTMukTMukTM/task-v2/task/add_reminders)

  
  
preset.calendar.default

| 

Calendar API toolset, includes:

  * calendar.v4.calendarEvent.create: [Create Calendar Event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event/create)
  * calendar.v4.calendarEvent.patch: [Update Calendar Event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event/patch)
  * calendar.v4.calendarEvent.get: [Get Calendar Event](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar-event/get)
  * calendar.v4.freebusy.list: [List Free/Busy](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/freebusy/list)
  * calendar.v4.calendar.primary: [Get Primary Calendar](/document/uAjLw4CM/ukTMukTMukTM/reference/calendar-v4/calendar/primary)

  
  
[Previous:Install and use OpenAPI MCP locally](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_installation)[Next:FAQs](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/use_cases)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Prerequisites

Command parameter

lark-mcp login

lark-mcp logout

lark-mcp mcp

Parameter usage examples

Preset tool sets

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=f6fac37c-75ed-4948-a167-6d95e32ea40d&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=3d22c9dd-4c5d-414d-863a-ac0a2496583d&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Fmcp_integration%2Fadvanced-configuration&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=f6fac37c-75ed-4948-a167-6d95e32ea40d&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=3d22c9dd-4c5d-414d-863a-ac0a2496583d&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Fmcp_integration%2Fadvanced-configuration&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
