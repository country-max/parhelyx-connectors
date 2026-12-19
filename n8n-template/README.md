# Summarize a user-provided URL with Parhelyx

Import `parhelyx-ai-agent-workflow.json` using n8n's Import from File menu. This uses built-in HTTP Request Tool and LangChain nodes; no Parhelyx community package is required.

1. Get your API key from https://parhelyx.com/register.
2. On **Parhelyx Scrape**, create a **Header Auth** credential: Name `Authorization`, Value `Bearer YOUR_API_KEY`. Store it in n8n credentials, never in the JSON body or node URL.
3. Select an OpenAI credential on **OpenAI Chat Model**. The template retains `gpt-4o-mini`; select another tool-calling model if unavailable to your account.
4. Open manual chat and send `Summarize https://example.com`.
5. Check that the response cites the URL and corresponds to the page. Test error handling with a dedicated invalid test credential; never revoke a working account key to test this template.

The template is inactive and its chat is private by default. It neither schedules work nor crawls links. The HTTP tool makes a POST to `https://parhelyx.com/v1/scrape`, sending only the URL and Markdown output format. The API resolves extraction settings from the authenticated account's assigned configuration and permissions. The workflow never selects a proxy tier, render mode or spending budget. It disables HTTP retries and API redirects and uses a 120-second timeout. The agent has at most two iterations, but model instructions are not a hard request-count or spending cap. Use account credit limits for budget control.

Successful responses contain `success`, `data.markdown`, and `credits_used`. HTTP errors and `success: false` must be reported as failures. Model-provider charges are separate. Page content, chat messages and execution history may be processed or stored by your n8n instance and model provider; use public URLs and review those providers' retention settings.

The revised template was validated and its private acceptance draft completed a real authenticated chat after the account-configuration backend deployment. It returned Markdown and a summary with source citation, using 1 credit in that test. This does not guarantee compatibility with every n8n version or account policy. See [VALIDATION](../docs/VALIDATION.md). The official n8n library submission remains paused.

## Directory submission draft

Title: Summarize a public web page with Parhelyx and an AI agent

Description: Give the chat a public URL. Parhelyx extracts its Markdown and the AI agent summarizes it with a source link. Requires a Parhelyx account/API key and an OpenAI credential. Configure both credentials after import; usage is billed by the respective providers. No community nodes required.

Submit the sanitized JSON and setup guide through https://creators.n8n.io after runtime acceptance. Never include credentials, execution data or pinned page contents.
