# Parhelyx connectors

Read public web pages as Markdown and extract links with the [Parhelyx API](https://parhelyx.com).

Working tree: **unreleased 0.2.0 candidate**, requiring the account-configuration backend update. The previously published package is 0.1.2. See [change and rollout status](docs/ACCOUNT_CONFIG_CHANGE.md) before using the upcoming installation commands below.

| Connector | Setup |
| --- | --- |
| Python MCP server (local stdio) | [MCP guide](mcp-server/README.md) |
| n8n AI workflow template | [n8n guide](n8n-template/README.md) |

Each user supplies their own Parhelyx API key. Requests use the account's credits and limits. n8n model-provider usage is billed separately. These connectors do not provide a hosted MCP URL or a native n8n community node.

## Official MCP Registry

Registered as [`io.github.country-max/parhelyx`](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.country-max%2Fparhelyx/versions/latest), display name **Parhelyx**. The entry points to the local PyPI package and requires your own API key. Registry inclusion does not automatically list the connector in Claude or ChatGPT. See [Registry details](docs/REGISTRY.md).

## MCP quick start

Python 3.10+ and uv are required. Get your API key from https://parhelyx.com/register.

```sh
uvx parhelyx-mcp==0.2.0
```

Configure a local stdio-compatible MCP client:

```json
{"mcpServers":{"parhelyx":{"command":"uvx","args":["parhelyx-mcp==0.2.0"],"env":{"PARHELYX_API_KEY":"YOUR_API_KEY"}}}}
```

On Windows use an absolute path to uvx.exe if your client cannot find it. Never commit your client config with its real key. To run from this repository instead: `uvx --from ./mcp-server parhelyx-mcp`.

## Development

```sh
uv venv
uv pip install --python .venv/Scripts/python.exe -e "./mcp-server[dev]"
.venv/Scripts/python.exe -m pytest mcp-server/tests -q
node scripts/check-template.mjs
.venv/Scripts/python.exe -m build mcp-server --outdir dist
.venv/Scripts/python.exe -m twine check dist/*.whl dist/*.tar.gz
```

On Linux/macOS replace `.venv/Scripts/python.exe` with `.venv/bin/python`.
See [release instructions](docs/RELEASING.md), [validation evidence](docs/VALIDATION.md), and [security](SECURITY.md). License: MIT.
