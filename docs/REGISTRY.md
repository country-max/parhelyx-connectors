# Official MCP Registry

Status: **active**, latest version **0.2.0**, published and verified 2026-12-19. Verified through both the exact-version/latest API and public name search. Public record: https://registry.modelcontextprotocol.io/v0.1/servers/io.github.country-max%2Fparhelyx/versions/latest

Server identity: `io.github.country-max/parhelyx`. Display name: **Parhelyx**.

This entry distributes the Python package `parhelyx-mcp` through PyPI, using uvx and local stdio. Each user supplies a secret PARHELYX_API_KEY; account credits and limits apply. The manifest contains no actual credentials or remote endpoint.

The 0.2.0 package inherits extraction settings from the authenticated account: both tools send only URL and output format. The old scrape_url options for proxy tier and main-content scope were removed from the tool schema. The matching backend resolver is deployed. See ACCOUNT_CONFIG_CHANGE.md and PUBLICATION_0.2.0.json. Existing PyPI releases are immutable and remain available.

## Publishing

1. Update package version, README marker and server.json together. Validate with `python scripts/check-registry.py`.
2. Publish the exact package version through the existing protected PyPI workflow.
3. Run **Publish to official MCP Registry** manually from main. It checks the public PyPI release and marker before authenticating through GitHub Actions OIDC. No PAT or persistent Registry token is needed.
4. Approve the protected pypi environment deployment. The Registry CLI is version-pinned and its archive is verified using the official Sigstore bundle.
5. Verify the exact version and latest record through the Registry public API, not just the workflow exit code.

Registry inclusion supports discovery by ecosystem clients and downstream catalogs. It is not approval by Claude or ChatGPT, and it does not guarantee inclusion in their directories or immediate indexing by all clients.
