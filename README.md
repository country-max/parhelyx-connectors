# Parhelyx connectors

Read public web pages as Markdown and extract links with the [Parhelyx API](https://parhelyx.com).

| Connector | Setup |
| --- | --- |
| Python MCP server (local stdio) | [MCP guide](mcp-server/README.md) |
| n8n AI workflow template | [n8n guide](n8n-template/README.md) |

Each user supplies their own Parhelyx API key. Requests use the account's credits and limits. n8n model-provider usage is billed separately. These connectors do not provide a hosted MCP URL or a native n8n community node.

## MCP quick start

Python 3.10+ and uv are required. The existing public release is 0.1.0; this checkout prepares 0.1.1. Until that update is published, test this checkout with:

```sh
uvx --from ./mcp-server parhelyx-mcp
```

Configure your stdio-compatible MCP client:

```json
{"mcpServers":{"parhelyx":{"command":"uvx","args":["--from","/absolute/path/to/parhelyx-connectors/mcp-server","parhelyx-mcp"],"env":{"PARHELYX_API_KEY":"YOUR_API_KEY"}}}}
```

After 0.1.1 is published, replace the args with `["parhelyx-mcp==0.1.1"]`. On Windows use an absolute path to uvx.exe if your client cannot find it. Never commit your client config with its real key.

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
