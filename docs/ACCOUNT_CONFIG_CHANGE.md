# Account configuration change — unreleased 0.2.0

The user requires MCP, n8n and demo requests to inherit the authenticated user's effective extraction settings, whether assigned or selected. This supersedes previous statements that the connectors are ready for launch without changes.

## Prepared changes

- MCP `scrape_url` now accepts only `url`, matching `extract_links`. Both send only URL and output format. Proxy tier, render mode, main-content scope and budget are resolved by the API. Removing the old `only_main_content` and `proxy_tier` tool arguments is a schema change, so the local candidate version is **0.2.0**.
- MCP 403 guidance no longer asks the model to retry with another tier.
- The n8n JSON sends only URL and Markdown format, retaining its credential-free, private, inactive state, timeout and no-retry behavior.
- The existing private acceptance workflow `fqO0oPls98Sza7l3` was updated through the official n8n connector to that same request expression, with its credential assignment preserved. Node validation passed and the update reported no warnings. It was not activated or submitted.
- Graph/expression tests require the n8n payload to contain exactly URL and formats. MCP protocol tests require URL-only tool schemas and the same two-field HTTP payload.

## Backend dependency

Backend worktree: `C:\Users\spluc\OneDrive\Documentos\ChatGPT\Parhelyx 2\parhelyx-user-config`, branch `fix/inherit-user-config-20261218`, based on `a592a1f`.

See that worktree's `docs/ACCOUNT_EXTRACTION_CONFIG.md` for the persistent account assignments, resolver, admin assignment routes, migrations, authenticated/anonymous demo behavior and tests. Simply omitting fields against the previously deployed API still uses static defaults; it does not demonstrate account inheritance. Deploy and verify the backend first.

## Publication state

Validation on 2026-12-18: 27 MCP tests passed both against source and against the constructed 0.2.0 wheel installed in an isolated uv environment. Wheel and sdist built successfully and both passed Twine checks. The Registry manifest passed its official schema/version/ownership checks. The n8n graph, credential-free export and exact two-field body expression passed the local JavaScript check; the updated HTTP tool node passed the instance's schema validation. These are not live production inheritance tests.

Backend verification: full CI-scoped offline suite passed 433 tests (1 skipped). The 9 configuration-specific tests passed after the last demo error-propagation fix. See backend documentation for exact scope and the preliminary timing-sensitive load check.

**0.2.0 is a local unreleased candidate.** PyPI/Registry were previously published at 0.1.2 and are not changed by these edits. Installation commands in the working tree refer to the upcoming version and must not be announced as available before release. Local distributions are under `.checks/release-0.2.0/` (ignored by Git).

The successful n8n live runs 22759/22760 belong to the previous datacenter-fixed template. They do not prove the revised backend inheritance. Repeat acceptance after backend rollout, using accounts with different assigned settings; inspect actual request options, results and credits. Do not read or display credential values.

No package/Registry release, backend deployment, production configuration assignment or n8n library submission was performed. The user's gate remains: wait for web, MCP and prices to be ready/approved before sending n8n for review.
