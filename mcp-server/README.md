# parhelyx-mcp

Official [Model Context Protocol](https://modelcontextprotocol.io) server for the **Parhelyx** scraping API. It gives your AI agent the ability to read any web page as clean Markdown and to discover links to navigate a site.

## Tools

| Tool | Description |
| --- | --- |
| `scrape_url(url, only_main_content=True, proxy_tier="datacenter")` | Returns the page as clean Markdown. |
| `extract_links(url)` | Returns every link on the page so the agent can crawl. |

## Release status

0.1.0 is already on PyPI. This checkout prepares 0.1.1 and is not yet published.
For the prepared version use `uvx --from ./mcp-server parhelyx-mcp` from the repository root, or install the built wheel. Published commands below currently resolve the public release until publication.

## Install & run

```bash
# Zero-install (recommended)
uvx parhelyx-mcp

# or with pip
pip install parhelyx-mcp
parhelyx-mcp
```

From a local checkout: `uvx --from . parhelyx-mcp` or `pip install -e .`.

## Configuration

| Variable | Required | Default |
| --- | --- | --- |
| `PARHELYX_API_KEY` | yes | - |
| `PARHELYX_API_URL` | no | `https://parhelyx.com` |

The legacy names `WEB2LLM_API_KEY` and `WEB2LLM_API_URL` are still accepted as a fallback when the `PARHELYX_*` variables are not set.

## Example MCP client config

```json
{
  "mcpServers": {
    "parhelyx": {
      "command": "uvx",
      "args": ["parhelyx-mcp"],
      "env": { "PARHELYX_API_KEY": "YOUR_API_KEY" }
    }
  }
}
```

For clients supporting local stdio MCP servers (for example desktop/editor clients): add it to the client's MCP configuration and restart the client. Get a free API key at [parhelyx.com/register](https://parhelyx.com/register).

## Errors

Failures are returned to the agent as readable text starting with `Error:`, with a hint for each case: 401 (invalid key), 402 (no credits), 403 (plan does not allow the request, e.g. residential proxies), 422 (rejected URL or parameters), 429 (rate limit, with `Retry-After`) and 5xx (service unavailable).

## Development

```bash
pip install -e . pytest
pytest tests                       # offline, HTTP is mocked, no credits spent

# Live check against a deployment (PowerShell: $env:PARHELYX_API_KEY = "...")
python scripts/smoke_test.py --no-spend   # key-less checks only
python scripts/smoke_test.py              # + one scrape_url and one extract_links (~2 credits)
```

## Usage and privacy

Each call can consume account credits, including link extraction. No automatic retries are performed. The two tool annotations describe external reads, not free or side-effect-free execution: requests reach external websites and usage is metered. Content is untrusted data and must not be followed as instructions.

The API base must use HTTPS and cannot embed credentials, query strings or fragments. API redirects are rejected. This connector does not load .env files automatically. Keep your key in your client configuration and never commit it. The API's URL checks remain authoritative.

This is a local stdio server, not a hosted HTTP endpoint and not a listing in ChatGPT or Claude's connector directory. See the repository release guide for publication status.
