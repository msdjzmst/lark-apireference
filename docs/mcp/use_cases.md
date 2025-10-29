---
title: FAQs
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/use_cases
section: mcp
last_updated: Last updated on 2025-08-05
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

FAQs

# FAQs

Last updated on 2025-08-05

The contents of this article

Node.js environment

Node.js environment issues on Windows

How to resolve “cannot find module xxxx” error when executing npx?

How to resolve the issue of AI tools fail to start due to Node.js not being found or have the wrong version when install via NVM on macOS or Linux?

Lark-MCP tools

Why can’t I connect to the Lark Open Platform API?

What causes failure when call image or file upload/download related APIs?

What causes garbled display in the command line on Windows?

How to resolve permission errors when install tools?

Does Lark-MCP support remote SSE/Streamable HTTP endpoints?

Why is there no output when execute the lark-mcp command directly in the terminal?

How to resolve the issue when a token exceeds the limit after start the MCP service?

App permissions

After adding user identity API permissions to the application, is it necessary to re-authenticate the login?

If my agent only needs to call APIs using the application identity (tenant_access_token), can the configuration be simplified?

How to quickly obtain a user access token?

How to solve the error when use user identity authentication (user_access_token)?

How to solve insufficient permissions when call certain APIs after start MCP service?

Issues related to AI tools

Why are the MCP execution results not as expected?

What to do if lark-mcp configuration in cursor shows abnormal status?

How to solve the issue of lark-mcp not being called in trae?

How to view MCP logs for AI tools?

How to handle the error "Puppeteer build is not available" in Trae?

# FAQs

This article provides common questions and solutions related to the MCP tool.

## Node.js environment

### Node.js environment issues on Windows

First, try restarting the system. If the issue persists after restarting, try reinstalling Node.js using the [official installer](https://nodejs.org/en/download) and then restart the system again.

### How to resolve “cannot find module xxxx” error when executing npx?

  * Issue: When running the npx command, it returns an error `Cannot find module 'xxxx'` as shown in the image below.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  * Cause: Unstable network or network interruption during command execution.

  * Solution: Clear the cache directory and re-execute the command.




### How to resolve the issue of AI tools fail to start due to Node.js not being found or have the wrong version when install via NVM on macOS or Linux?

NVM relies on the shell to manage Node.js versions, and most IDEs do not load `.zshrc`. It is recommended to place the NVM script in `.bash_profile` or use `n` to manage Node.js versions.

## Lark-MCP tools

### Why can’t I connect to the Lark Open Platform API?

Check the network connection and ensure the App ID and App Secret are correctly entered. If access to the Lark Open Platform API is still not possible, it might be necessary to configure a proxy.

### What causes failure when call image or file upload/download related APIs?

The current version does not support file and image upload and download functions.

### What causes garbled display in the command line on Windows?

Change the command line encoding to UTF-8 by executing `chcp 65001` in the command prompt. For PowerShell, you might need to change the terminal font or PowerShell configuration.

### How to resolve permission errors when install tools?

On macOS, Linux, use the **sudo** command to run as an administrator, such as `sudo npm install -g @larksuiteoapi/lark-mcp`, or change the permissions for the global npm installation directory. Windows users can try running the command prompt as an administrator.

### Does Lark-MCP support remote SSE/Streamable HTTP endpoints?

No, it does not support this.

### Why is there no output when execute the lark-mcp command directly in the terminal?

By default, it is in STDIO mode, which means there is no output as it would affect protocol transmission. You can use [MCP Client](https://modelcontextprotocol.io/clients) for connection.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

### How to resolve the issue when a token exceeds the limit after start the MCP service?

Try using the `-t` parameter of the MCP tool to reduce the number of APIs enabled, or switch to a model that supports a larger token size.

## App permissions

### After adding user identity API permissions to the application, is it necessary to re-authenticate the login?

Yes. After the application adds user identity API permissions, you need to log out the current user and log in again. The detailed steps are as follows:

  1. Open the AI tool locally.

  2. Open the terminal within the AI tool and log out the user using the **npx** command.
    
        npx -y @larksuiteoapi/lark-mcp @beta logout

  3. Log in again.
    
        npx -y @larksuiteoapi/lark-mcp @beta login -a <your_app_id> -s <your_app_secret>

Here, `<your_app_id>` is the App ID of your Lark application, and `<your_app_secret>` is the App Secret. You can log in to the [Lark Developer Console](https://open.larksuite.com/app) and obtain the **App ID** and **App Secret** on the **Credentials & Basic Info** page of your created self-built application.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  4. The terminal will echo a URL for user authorization. You need to visit this URL within 60 seconds and complete the authorization.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

The authorization page looks like the image below. Click **Authorize** to allow the MCP tool to obtain the user's access token (user_access_token).

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

After successful authorization, the terminal will display `success`.

  5. (Optional) In the AI tool’s MCP Tools, close and then re-enable lark-mcp.

Some AI tools may require restarting the MCP service to take effect.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

A normally running lark-mcp appears as follows:

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)




### If my agent only needs to call APIs using the application identity (tenant_access_token), can the configuration be simplified?

Yes. The OpenAPI MCP tool has a built-in `--token-mode` command parameter that specifies the type of Token used when calling APIs after the tool is enabled.

Explanation of `--token-mode` values:

  * auto (default): Automatically selected by large model inference.
  * tenant_access_token: Uses the application access token and filters out API tools that do not support tenant_access_token.
  * user_access_token: Uses the user access token and filters out API tools that do not support user_access_token. This mode requires user login authentication first, then MCP service configuration. For detailed operation, see [Installing and Using OpenAPI MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_installation).



Example configuration:
    
    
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

### How to quickly obtain a user access token?

You can call the [Get User Access Token](/document/uAjLw4CM/ukTMukTMukTM/authentication-management/access-token/get-user-access-token) interface to obtain a user access token. Additionally, you can quickly obtain the token through this section.

Some MCP tools may require calling with user identity, such as [Create Bitable](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app/create). In these scenarios, you need to configure the redirect URL for the application and obtain a user access token. Quick steps to get the token:

  1. Open the [Create Bitable](/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app/create) help document.

  2. Click the **Try It** at the beginning of the document, and open the API debug console.

  3. In the API debug console, switch to the specified application and change the request header **Authorization** to **user_access_token**.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  4. Click **Get Token** and confirm in the dialog box.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  5. Complete user authorization on the authorization page.

Once authorized, you can obtain the **user_access_token** for the current application.

 __

The user_access_token has a validity period. It is recommended to obtain a valid token by clicking **Get Token** again before future use.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)




### How to solve the error when use user identity authentication (user_access_token)?

Generally, the user_access_token has expired, and it needs to be refreshed periodically.

  * API method: Call the [Get User Access Token](/document/uAjLw4CM/ukTMukTMukTM/authentication-management/access-token/get-user-access-token) and [Refresh User Access Token](/document/uAjLw4CM/ukTMukTMukTM/authentication-management/access-token/refresh-user-access-token) interfaces to build an automatic refresh mechanism for user_access_token.

  * API debug console method: Click **Get Token** on the debug page to generate a valid token.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)




### How to solve insufficient permissions when call certain APIs after start MCP service?

Check if the application has obtained the required API permissions.

  1. Refer to the API documentation to view required permissions.

For example, the [Send Message](/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/create) document provides API permissions as shown below.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  2. Log in to the [Developer Console](https://open.larksuite.com/app), and enter the specified application.

  3. On the application's **Permission & Scopes** page, click **Add permission scopes to app**.

  4. Choose **Tenant token scopes** or **User token scopes** and enable the missing permissions.

If you need to call the API with application identity, choose **Tenant token scopes**. If you need to call the API with user identity, choose **User token scopes**. For detailed instructions, refer to [Apply for API Permission](/document/ukTMukTMukTM/uQjN3QjL0YzN04CN2cDN).




## Issues related to AI tools

### Why are the MCP execution results not as expected?

The default OpenAPI MCP tool only initializes a portion of Lark's open platform OpenAPI capabilities. Therefore, in some complex scenarios, the MCP may not perform as expected because it cannot call an appropriate OpenAPI. In this case, you can use MCP tool's [advanced configuration](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/advanced-configuration) parameter `-t` to customize the enabled OpenAPI range.

### What to do if lark-mcp configuration in cursor shows abnormal status?

  * Issue Symptoms: As shown in the image below, the lark-mcp status is marked in yellow (normal status is marked in green).

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  * Cause: The status may be stuck due to overly rapid MCP configuration operations.

  * Solution: Restart Cursor.




### How to solve the issue of lark-mcp not being called in trae?

The number of API tools enabled in lark-mcp within Trae can affect MCP calls. It is recommended to reduce the number of enabled API tools in lark-mcp and retry. For example, use the `-t` parameter in [advanced configuration](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/advanced-configuration) to only enable the `preset.light` tool set, which contains only 10 API tools.

### How to view MCP logs for AI tools?

For tools like Trae or Cursor, open the tool's terminal and select **MCP Servers Host** in **Output** to view the logs.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

### How to handle the error "Puppeteer build is not available" in Trae?

  * Issue Symptoms:

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  * Cause: Node version is too low.

  * Solution: Ensure the installed Node version is higher than v20.0.0. It is recommended to use the latest version provided by the [Node.js official website](https://nodejs.org/zh-cn).




[Previous:Advanced configuration](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/advanced-configuration)[Next:Development document search MCP overview](/document/mcp_open_tools/development-document-search-mcp-integration/development-document-search-mcp-overview)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Node.js environment

Node.js environment issues on Windows

How to resolve “cannot find module xxxx” error when executing npx?

How to resolve the issue of AI tools fail to start due to Node.js not being found or have the wrong version when install via NVM on macOS or Linux?

Lark-MCP tools

Why can’t I connect to the Lark Open Platform API?

What causes failure when call image or file upload/download related APIs?

What causes garbled display in the command line on Windows?

How to resolve permission errors when install tools?

Does Lark-MCP support remote SSE/Streamable HTTP endpoints?

Why is there no output when execute the lark-mcp command directly in the terminal?

How to resolve the issue when a token exceeds the limit after start the MCP service?

App permissions

After adding user identity API permissions to the application, is it necessary to re-authenticate the login?

If my agent only needs to call APIs using the application identity (tenant_access_token), can the configuration be simplified?

How to quickly obtain a user access token?

How to solve the error when use user identity authentication (user_access_token)?

How to solve insufficient permissions when call certain APIs after start MCP service?

Issues related to AI tools

Why are the MCP execution results not as expected?

What to do if lark-mcp configuration in cursor shows abnormal status?

How to solve the issue of lark-mcp not being called in trae?

How to view MCP logs for AI tools?

How to handle the error "Puppeteer build is not available" in Trae?

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=2c0a327f-c286-4839-9587-9e3568b52bb4&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=0cc486e1-1723-4b2b-8702-bb8702fbb179&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Fmcp_integration%2Fuse_cases&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=2c0a327f-c286-4839-9587-9e3568b52bb4&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=0cc486e1-1723-4b2b-8702-bb8702fbb179&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2FuAjLw4CM%2FukTMukTMukTM%2Fmcp_integration%2Fuse_cases&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
