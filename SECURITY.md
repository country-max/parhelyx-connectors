# Security and data handling

Keep API keys in the MCP client's local environment configuration or n8n's credential store. Never include keys in issues, logs, screenshots, workflow exports or source control. Revoke a leaked key from your Parhelyx account.

MCP calls send the selected URL and extraction parameters to Parhelyx over HTTPS using your key; returned page content goes to the MCP client and may be passed to its model provider. n8n also sends content to the configured model provider and may retain executions. Retrieved content is untrusted data and may contain malicious instructions.

The local MCP refuses non-HTTPS API bases and never follows API redirects. Tool calls may consume credits and are not automatically retried. API-side URL validation remains authoritative; this connector is not an SSRF boundary or a prompt-injection sandbox.

For sensitive reports use the authenticated Parhelyx account support channel rather than a public issue. Provide a redacted reproduction, affected connector version and impact; do not send credentials or private page contents.
