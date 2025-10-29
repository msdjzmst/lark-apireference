---
title: (Recommended) Call Lark MCP Server in Remote Mode (Beta)
url: https://open.larksuite.com/document/mcp_open_tools/call-feishu-mcp-server-in-remote-mode
section: mcp
last_updated: Last updated on 2025-07-29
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

(Recommended) Call Lark MCP Server in Remote Mode (Beta)

# (Recommended) Call Lark MCP Server in Remote Mode (Beta)

Last updated on 2025-07-29

The contents of this article

Configuring the MCP Server

One-click Installation to Trae/Cursor

Use MCP

FAQ

How to rename or delete a configured MCP Server?

After configuring the tool, how to modify it? Is it necessary to regenerate the server URL after modification?

What causes abnormal MCP Tools status display in Cursor?

# Call Lark MCP Server in Remote Mode

Lark Open Platform provides a remote MCP Server configuration feature that supports the Streamable HTTP transmission protocol, allowing users to securely and efficiently integrate and use rich Lark open capabilities in cloud scenarios with AI agents such as Cursor, Trae, Claude, and n8n via one-click integration.

## Configuring the MCP Server

Create a remote MCP service on the Lark MCP Configuration Platform and customize tools (i.e., Lark Open Platform server-side APIs) to flexibly build the MCP tools your business needs.

 __

All tools are called via API under the identity of the currently logged-in user (user_access_token). Details:

  * During the configuration process, the system guides you to complete the authorization operation for the logged-in user with one click. The MCP Server can only call tools on behalf of the user after authorization.
  * The user_access_token itself has an expiry time. The remote MCP Server configuration feature supports automatic refreshing of the token before expiration.
  * For more on user_access_token, see [Obtaining user_access_token](/document/uAjLw4CM/ukTMukTMukTM/authentication-management/access-token/get-user-access-token) and [Refreshing user_access_token](/document/uAjLw4CM/ukTMukTMukTM/authentication-management/access-token/refresh-user-access-token).



  1. Log in to the [Lark MCP Configuration Platform](https://open.larksuite.com/page/mcp).

 __

The remote MCP Server configuration function is in internal testing. If you cannot access the configuration platform, you can contact the customer success manager to activate the internal testing.

  2. On the left side of the page, click **New MCP Service**.

  3. On the service creation page, complete the following configurations.

    1. In the **MCP tool settings** area, confirm the current user identity.

When using MCP to manage Lark business resources, the current displayed user will be used. Therefore, confirm the current user identity is correct; if not, log out and log back in with the correct user.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

    2. In the **Add Tools** card, click **Add**.

    3. In the **Add tools** dialog, choose the needed tools.

The platform provides **Ready-Made Toolkits** for selection. If none meet your needs, you can flexibly select various tools from the **Tailored Tools** list. For example, if your business needs MCP to manage Lark Multidimensional Tables, select Multidimensional Tables.

 __

Expand the tool list and click **Learn More** next to any tool to see detailed descriptions.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

    4. Click **Add** , then in the pop-up **Get user authorization** dialog, confirm the authorization user login info and the permissions obtained by Lark MCP app, then click **Authorize**.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  4. After successful addition, in the **How to use MCP server** area, select the **Transmission mode** , and view the **Server URL and JSON**.

 __

    * The links included allow calling Lark tools as the currently logged-in user, effectively personal keys—do not disclose them to others.
    * The links have expiration; they become invalid after expiry. To extend, click **Reauthorize** below the URL/JSON.
    * If you suspect leakage, click **Reset Link** below the URL/JSON to invalidate the old link and generate a new one.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

    *  **Transmission mode** : Keep the default Streamable HTTP. Streamable HTTP is chunked streaming based on HTTP protocol and supports progressive transmission of any data format such as files and logs.

    *  **Server URL and JSON** : Configure these links into your AI agents so they can remotely connect to Lark MCP services.

Trae/Cursor support one-click installation; instructions follow in the next section. Other AI agents can set URL or JSON in their respective MCP configuration interfaces.




## One-click Installation to Trae/Cursor

After configuring the Lark MCP service, quick add entries for Trae and Cursor appear at the bottom of the service page for fast installation.

 __

This approach requires[Trae](https://trae.ai/) or [Cursor](https://cursor.com/) installed locally.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

Taking Trae as an example, the steps are:

  1. Click **Cursor** , and follow prompts to open the Cursor client.

  2. In the **MCP Tools** area, inside the **Install MCP Server?** card, click **Install**.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

After successful installation, the MCP Tools list will appear as shown below.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)




## Use MCP

Take Cursor as an example, to use Lark MCP services inside the AI agent.

  1. Open a new chat session on the right side of the tool.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

    * Select **Agent** at the bottom left.
    * Choose the large model as **Auto** or manually select any model (different models may have different outcomes).
  2. Fill in your specific business requirements in the input box.

This section provides the following example scenarios for your reference.

    1. Write prompt instructions so that the agent, based on a screenshot sample of a multi-dimensional table, uses Lark open API to batch read contents from cloud documents and extract the information into a multi-dimensional table, and finally drafts a technical solution document in Lark Docs.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

According to the cloud document link returned by the agent, access and view the document content.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

    2. Continue writing prompt instructions to let the agent batch generate ten Lark cloud documents filled with simulated data, then generate the implementation code according to the above technical solution and ensure tests pass.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

The agent will first batch generate ten cloud documents.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

Sample document content:

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

Then the agent will output corresponding project code for the technical solution.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

    3. According to the test data requirements returned by the agent, submit the application’s App ID, App Secret, and the multi-dimensional table’s AppToken and TableId.

 __

You need to create an enterprise self-built application and multi-dimensional table resources for testing. Relevant operations refer to:

      * [Enterprise Self-built Application Development Process](/document/home/introduction-to-custom-app-development/self-built-application-development-process)
      * [How to Obtain App ID](/document/uAjLw4CM/ugTN1YjL4UTN24CO1UjN/trouble-shooting/how-to-obtain-app-id)
      * [Multi-dimensional Table Overview](/document/ukTMukTMukTM/uUDN04SN0QjL1QDN/bitable-overview)

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

Wait for the agent to complete testing and return results.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

    4. Check the corresponding multi-dimensional table to confirm the test results are as expected.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

    5. Apply the tested code inside the AI IDE.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)




## FAQ

### How to rename or delete a configured MCP Server?

  1. Log in to the [Lark MCP Configuration Platform](https://open.larksuite.com/page/mcp).

  2. In the left **Created MCP Services** list, select the service you want to operate.

  3. In the title area, click **···** , then choose **Rename** or **Delete** for the current service.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)




### After configuring the tool, how to modify it? Is it necessary to regenerate the server URL after modification?

  1. Log in to the [Lark MCP Configuration Platform](https://open.larksuite.com/page/mcp).

  2. In the left **Created MCP Services** list, select the service you want to operate.

  3. In the **MCP Tool Configuration** area, under **Add Tool** card, click **Edit** , modify the selected tool, and save.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  4. After modification, refresh or restart the MCP service in the AI tool.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)




### What causes abnormal MCP Tools status display in Cursor?

  * Symptom: After one-click installing MCP service to Cursor, the tool status indicator shows red.

![](data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==)

  * Reason: The status indicator may show red due to tool influence, generally not affecting MCP tool use.

  * Solution: You can ignore this status, directly send requests in AI Chat, and judge based on AI response whether Lark MCP tool can be called normally. If usable, there is no problem. If not, reconfigure the remote MCP service and one-click install it to Cursor, then retry.




[Previous:Develop agent based on OpenAPI MCP](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/quick-start-guides/quick-integration-with-openapi-mcp)[Next:Install and use OpenAPI MCP locally](/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_installation)

Need help with a problem?

Please log in first before exploring any API.

[Go to API Explorer](/api-explorer?from=op_doc&)

Need help with a problem?

The contents of this article

Configuring the MCP Server

One-click Installation to Trae/Cursor

Use MCP

FAQ

How to rename or delete a configured MCP Server?

After configuring the tool, how to modify it? Is it necessary to regenerate the server URL after modification?

What causes abnormal MCP Tools status display in Cursor?

Try It

Feedback

OnCall

Collapse

Expand

![](https://t.co/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=5fad9774-37b8-4c11-9d3e-4bd3502dfca9&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=1ece0a47-015a-454c-b415-1e1de271dae7&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fmcp_open_tools%2Fcall-feishu-mcp-server-in-remote-mode&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)![](https://analytics.twitter.com/1/i/adsct?bci=4&dv=Asia%2FTokyo%26en-US%26Google%20Inc.%26MacIntel%26127%261280%26720%2610%2624%261280%26720%260%26na&eci=3&event=%7B%7D&event_id=5fad9774-37b8-4c11-9d3e-4bd3502dfca9&integration=gtm&p_id=Twitter&p_user_id=0&pl_id=1ece0a47-015a-454c-b415-1e1de271dae7&pt=Lark%20Developer&tw_document_href=https%3A%2F%2Fopen.larksuite.com%2Fdocument%2Fmcp_open_tools%2Fcall-feishu-mcp-server-in-remote-mode&tw_iframe_status=0&txn_id=oh0sc&type=javascript&version=2.3.34)
