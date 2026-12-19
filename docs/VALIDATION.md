# Validation - updated 2026-12-19

## Current release: 0.2.0 and deployed account configuration

- PyPI 0.2.0 publication succeeded from commit `2d160c8c2b97264978e96b7e708c79e4849aa4b9`: https://github.com/country-max/parhelyx-connectors/actions/runs/50437912868
- Connector CI succeeded on Linux/Windows and Python 3.10/3.12: https://github.com/country-max/parhelyx-connectors/actions/runs/50325675051
- Public wheel and sdist match the SHA-256 digests advertised by PyPI. The wheel's server.py matches reviewed source. Evidence: PUBLICATION_0.2.0.json.
- Installed `parhelyx-mcp==0.2.0` by name from the public index, with uv caching disabled and an isolated environment. All 27 MCP tests passed against that installed package, including real stdio discovery and URL-only tool schemas. HTTP responses in those tests are fixtures; no inherited API key was used for live MCP extraction.
- The backend at https://www.parhelyx.com/health serves `e809e6cdc9082381677c5a8423ad1a7d3f76b631`, with browser ready. All ten public deployment smoke checks passed. Runtime logs confirm a consistent SQLite backup with integrity=ok before schema migration.
- The revised n8n workflow was manually executed against production: URL/formats-only request, one successful extraction, Markdown result and summary with source citation, 1 credit used. Private draft remains inactive and unsubmitted.
- Assigned-policy alternatives, plan downgrade, account isolation and cache separation were tested offline. Live customer account assignments were not changed for testing. The authenticated landing demo's account/credit behavior is covered offline; no live customer session demo extraction was claimed.
- Official Registry workflow succeeded: https://github.com/country-max/parhelyx-connectors/actions/runs/50438362982 . Public latest and search endpoints confirm active/latest 0.2.0, with a manifest identical to server.json. Evidence: REGISTRY_ENTRY_0.2.0.json.
- n8n library submission is still paused until web, MCP and prices are ready/approved. See ACCOUNT_CONFIG_CHANGE.md for rollout details.

The sections below preserve the original release evidence and acceptance gaps as historical snapshots.

## Historical release: 0.1.2 and official Registry

- Published package: https://pypi.org/project/parhelyx-mcp/0.1.2/
- Registry identity: `io.github.country-max/parhelyx`, active and latest at 0.1.2. Public latest and name-search API responses were both checked and the returned manifest matches server.json exactly.
- Evidence: REGISTRY_ENTRY_0.1.2.json and PUBLICATION_0.1.2.json. The Registry workflow passed official CLI validation, verified the publisher archive through Sigstore and authenticated with short-lived GitHub OIDC.
- CI passed all four Linux/Windows and Python 3.10/3.12 combinations for publishing commit `688b46d3be0b70600a40b96a0a8f918708bb17e8`.
- The 0.1.2 wheel's server.py matches released 0.1.1 byte-for-byte after newline normalization. Only ownership metadata, version and installation documentation changed.
- The Registry-advertised command `uvx parhelyx-mcp==0.1.2` installed from public PyPI and completed MCP stdio initialization. Both tools were discovered; a call with explicitly empty credentials returned an MCP error without an extraction. No inherited API key was used for this check.

## Published release: 0.1.1 (historical evidence)

- PyPI: https://pypi.org/project/parhelyx-mcp/0.1.1/
- Public repository: https://github.com/country-max/parhelyx-connectors
- Release: https://github.com/country-max/parhelyx-connectors/releases/tag/v0.1.1
- Publishing commit: `d90d26ac539b72a0c338af65d9bc825d20a1c111`.
- GitHub CI passed all four Linux/Windows and Python 3.10/3.12 combinations: https://github.com/country-max/parhelyx-connectors/actions/runs/50103351863
- The publishing workflow passed tests, template checks, build and metadata validation, then uploaded via the limited Trusted Publisher: https://github.com/country-max/parhelyx-connectors/actions/runs/50103533679
- Both public PyPI downloads match the reviewed GitHub release artifacts by SHA-256. PyPI records provenance for both. See PUBLICATION_0.1.1.json and distribution-sha256.txt.
- Trusted Publisher: owner `country-max`, repository `parhelyx-connectors`, workflow `publish-pypi.yml`, environment `pypi`. GitHub allows only main and requires release approval. No persistent PyPI token was created or committed.

## Connector checks

27 tests cover HTTP request payloads/authentication, API failures, malformed success responses, redirects, HTTPS API-base validation, real stdio discovery and both tools. Successful page responses are HTTP fixtures; tests do not extract external pages. Failures propagate as MCP isError=true.

The deployed OpenAPI returned 200 and advertises the fields used by the connector. A scoped public-schema snapshot is retained. Live unauthenticated checks returned 401 without a key, 401 with a deliberately invalid key and 200 for registration. This checks the advertised contract and auth rejection, not the deployed source SHA or successful extraction.

The n8n export passed graph and expression checks (including quoting/newlines), and read-only node schema validation against the connected instance. Agent validation mapped JSON connections to validator subnodes. These checks do not constitute an import or runtime chat. The template is private, inactive and contains no credentials.

The initial remote build exposed Twine 6 incompatibility with metadata 2.5. The dev dependency was corrected to Twine 7; all final CI jobs and publishing checks passed.

## Post-publication installation

Installed `parhelyx-mcp==0.1.1` by name from `https://pypi.org/simple` into a fresh environment using uv with caching disabled. The initial attempt reached an index before propagation; after the Simple API listed both 0.1.1 files, installation succeeded.

The installed public package completed stdio initialization and exposed exactly `scrape_url` and `extract_links`. All 27 tests then passed against that installed package on Windows/Python 3.12.10, including both tools with mocked HTTP. This was an index installation, not an editable checkout or local wheel installation.

## Acceptance outstanding at the original 2026-12-17 snapshot (historical)

Authenticated production extraction, revocation and credit accounting were not run because no authorized API key was injected. No backend .env was loaded. The public package is a local stdio connector; no remote MCP service was deployed.

The n8n template still requires import and manual chat with selected Parhelyx/OpenAI credentials. No workflow was created, activated or published in n8n, and no directory submission was made.

## Source provenance

Independent export from WEB-to-LLM/connectors, original HEAD `f8804a78779092f656e3b89b912b29c3eebf8af7`, with the existing uncommitted n8n safety improvements preserved. The backend checkout was not modified or published. The 0.1.1 release deliberately requires HTTPS custom API bases and MCP SDK >=1.30.0. Public 0.1.0 remains available on PyPI.
