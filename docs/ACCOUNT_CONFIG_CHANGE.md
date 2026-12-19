# Account configuration change — 0.2.0 published, backend deployed

The user requires MCP, n8n and demo requests to inherit the authenticated user's effective extraction settings, whether assigned or selected. This supersedes previous statements that the connectors are ready for launch without changes.

## Released changes

- MCP `scrape_url` now accepts only `url`, matching `extract_links`. Both send only URL and output format. Proxy tier, render mode, main-content scope and budget are resolved by the API. Removing the old `only_main_content` and `proxy_tier` tool arguments is a schema change, so the published version is **0.2.0**.
- MCP 403 guidance no longer asks the model to retry with another tier.
- The n8n JSON sends only URL and Markdown format, retaining its credential-free, private, inactive state, timeout and no-retry behavior.
- The existing private acceptance workflow `fqO0oPls98Sza7l3` was updated through the official n8n connector to that same request expression, with its credential assignment preserved. Node validation passed and the update reported no warnings. It was not activated or submitted.
- Graph/expression tests require the n8n payload to contain exactly URL and formats. MCP protocol tests require URL-only tool schemas and the same two-field HTTP payload.

## Backend dependency

Backend worktree: `C:\Users\spluc\OneDrive\Documentos\ChatGPT\Parhelyx 2\parhelyx-user-config`, branch `fix/inherit-user-config-20261218`, based on `a592a1f`.

See that worktree's `docs/ACCOUNT_EXTRACTION_CONFIG.md` for the persistent account assignments, resolver, admin assignment routes, migrations, authenticated/anonymous demo behavior and tests. The backend is deployed at `e809e6cdc9082381677c5a8423ad1a7d3f76b631`, verified by live health and ten public smoke checks. Runtime logs confirmed a consistent SQLite backup with integrity=ok before migration. Accounts without assignments retain historical API defaults and permissions; deployment does not silently select a more expensive configuration.

## Publication state

Validation on 2026-12-18: 27 MCP tests passed both against source and against the constructed 0.2.0 wheel installed in an isolated uv environment. Wheel and sdist built successfully and both passed Twine checks. The Registry manifest passed its official schema/version/ownership checks. The n8n graph, credential-free export and exact two-field body expression passed the local JavaScript check; the updated HTTP tool node passed the instance's schema validation. These are not live production inheritance tests.

Backend verification: full CI-scoped offline suite passed 433 tests (1 skipped). The 9 configuration-specific tests passed after the last demo error-propagation fix. See backend documentation for exact scope and the preliminary timing-sensitive load check.

**0.2.0 is published on PyPI.** Publication workflow: https://github.com/country-max/parhelyx-connectors/actions/runs/50437912868 . Public distributions were checked against PyPI SHA-256 metadata, source matched, and all 27 tests passed against an isolated installation from the public index with caching disabled. See PUBLICATION_0.2.0.json.

The earlier n8n runs 22759/22760 belong to the datacenter-fixed template. After rollout, revised-template execution 23922 succeeded against production with a URL/formats-only request: Markdown, source-cited summary, HTTP 200, 1 credit. This confirms live compatibility of the revised default path. Alternate assignments and plan restrictions were tested offline; customer assignments were not changed. No credential values were read or displayed.

Backend deployment and PyPI publication are complete. No production customer configuration was reassigned and no n8n library submission was made. The user's gate remains: wait for web, MCP and prices to be ready/approved before sending n8n for review. Registry status is documented in REGISTRY.md.
