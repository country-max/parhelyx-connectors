# Official MCP Registry

Status: **active**, latest version **0.1.2**, published 2026-12-17. Verified through both the exact-version/latest API and public name search. Public record: https://registry.modelcontextprotocol.io/v0.1/servers/io.github.country-max%2Fparhelyx/versions/latest

Server identity: `io.github.country-max/parhelyx`. Display name: **Parhelyx**.

This entry distributes the Python package `parhelyx-mcp` through PyPI, using uvx and local stdio. Each user supplies a secret PARHELYX_API_KEY; account credits and limits apply. The manifest contains no actual credentials or remote endpoint.

The 0.1.2 package is functionally identical to 0.1.1; it adds the README ownership marker required by the Registry and version metadata. Existing PyPI releases are immutable and remain available.

## Publishing

1. Update package version, README marker and server.json together. Validate with `python scripts/check-registry.py`.
2. Publish the exact package version through the existing protected PyPI workflow.
3. Run **Publish to official MCP Registry** manually from main. It checks the public PyPI release and marker before authenticating through GitHub Actions OIDC. No PAT or persistent Registry token is needed.
4. Approve the protected pypi environment deployment. The Registry CLI is version-pinned and its archive is verified using the official Sigstore bundle.
5. Verify the exact version and latest record through the Registry public API, not just the workflow exit code.

Registry inclusion supports discovery by ecosystem clients and downstream catalogs. It is not approval by Claude or ChatGPT, and it does not guarantee inclusion in their directories or immediate indexing by all clients.
