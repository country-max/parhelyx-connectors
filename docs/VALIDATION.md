# Validation - 2026-12-17

## Scope and provenance

Independent public-source preparation from WEB-to-LLM/connectors. Source repository HEAD: `f8804a78779092f656e3b89b912b29c3eebf8af7`; source worktree had uncommitted changes. The n8n template was copied from the working tree, preserving its existing private-chat, explicit-URL and redirect/timeout changes. The source checkout was not modified.

## Confirmed

- PyPI JSON API reports `parhelyx-mcp` 0.1.0, owner `parhelyx`, uploaded 2026-11-25. This release preparation uses 0.1.1.
- API OpenAPI returned 200. Its deployed request/response fields agree with the connector's Markdown/links payloads. A scoped public-schema snapshot is saved alongside this report. This checks the advertised contract, not execution behavior or deployed source SHA.
- Live unauthenticated API checks: no key -> 401; deliberately invalid key -> 401; registration page -> 200. No authenticated extraction was performed.
- 27 MCP tests passed on Windows/Python 3.12.10/MCP SDK 1.30.0, including subprocess stdio initialization, discovery, both tools with mocked HTTP, unsuccessful API envelopes and MCP isError propagation. No crawler/provider requests are made by these tests.
- The n8n JSON graph, private/inactive defaults, lack of embedded credential references, and actual JavaScript body expression passed local checks, including quote/newline handling.
- Read-only n8n node-schema checks passed for trigger, model, memory and HTTP tool. The agent also passed after mapping the JSON connections to the validator's SDK subnodes representation. The initial parameter-only agent check correctly requested those subnodes; it is retained in the evidence JSON. These are configuration checks, not a workflow import or runtime chat.
- Wheel/sdist built and passed `twine check`; archive contents were inspected and contain connector source, metadata/license and (sdist) tests/scripts only.

## Installed-package acceptance

- Public PyPI 0.1.0 installed into a fresh environment and completed real stdio initialization and discovery of both tools. No authenticated call was made.
- Prepared 0.1.1 wheel installed into another fresh environment. Both subprocess protocol tests passed (2/2), including successful Markdown/links with mocked HTTP and isError=true on an unsuccessful API envelope. This environment installed the wheel, not an editable source checkout.
- Local runtime environment: Windows, Python 3.12.10, MCP SDK 1.30.0. Remote CI has not run.

## Remaining acceptance

No authorized API credential is injected into this process. Authenticated production calls and credit accounting were not run; no secret values were requested or loaded from the backend .env. A real-key test must verify successful Markdown and links, errors, revocation and observed credit use.

The n8n template still requires import and manual chat in a test instance with selected Parhelyx/OpenAI credentials. No workflow was created, activated or published in the connected n8n instance. Prompt adherence and successful summaries have not been verified by schema validation.

GitHub Actions are prepared but have not run remotely. PyPI 0.1.1 has not been uploaded. A new public GitHub repository and directory submissions have not been created. Configure the final repository identity/URLs and PyPI Trusted Publisher before release.

The prepared package raises ToolError for failures so protocol clients receive isError=true. New HTTPS-only API-base validation is a deliberate compatibility change for self-hosted HTTP users. The dependency floor is the tested MCP SDK 1.30.0; Python 3.10 and Linux are CI targets, not locally verified platforms.

## Publication progress

The public repository is now https://github.com/country-max/parhelyx-connectors.
The first remote Ubuntu/Python 3.12 job passed all 27 tests and n8n checks, but Twine 6 rejected metadata version 2.5. The dev dependency was corrected to Twine 7 (the locally validated version). Final distributions include public repository URLs and pass local Twine 7 checks. PyPI 0.1.1 publication is waiting for account authentication; no upload has been attempted.
