# Release preparation

## Current state

PyPI hosts `parhelyx-mcp` 0.2.0, published 2026-12-19 through the limited GitHub Trusted Publisher. Release commit: `2d160c8c2b97264978e96b7e708c79e4849aa4b9`. Both tools inherit account extraction configuration; scrape_url no longer exposes tier/content-scope overrides. The matching backend is deployed. The official Registry entry `io.github.country-max/parhelyx` is active/latest at 0.2.0. See PUBLICATION_0.2.0.json, REGISTRY_ENTRY_0.2.0.json and VALIDATION.md. Earlier immutable releases remain available with historical evidence. Do not republish an existing version.

This directory is an independent, allowlisted export from WEB-to-LLM/connectors, not a copy of the backend repository/history. The source checkout was dirty; its existing n8n safety improvements were preserved. Do not push the backend repository to make these connectors public.

## Public repository

Public repository: https://github.com/country-max/parhelyx-connectors. All files here are intended for public distribution except ignored local environments and build outputs. Review `git ls-files` and the built archives before publication. The package metadata already links to the repository, issues and MCP documentation.

The public origin is configured and CI is enabled. Keep the backend repository/history separate.

## Build and validate

Run the README commands. Inspect `dist/` and `SHA256SUMS.txt`. Install the wheel into a separate environment and run the subprocess protocol test from outside the source tree. Build the sdist too. Review docs/VALIDATION.md for actual evidence and outstanding acceptance.

## Future PyPI releases

The existing Trusted Publisher is limited to `country-max/parhelyx-connectors`, workflow `publish-pypi.yml`, environment `pypi`. That GitHub environment allows only branch `main` and requires a reviewer. Preserve these limits for future releases. No API token needs to be pasted into chat or committed.

The workflow is manual-only (`workflow_dispatch`), accepts a version, verifies it matches package metadata, runs tests, builds and checks distributions, then uses OIDC to publish. An ordinary push or PR does not upload to PyPI. First run CI on the exact commit to release, then manually dispatch with the new version. Review the environment deployment before approving it. This will build fresh artifacts; compare with the reviewed source and retain resulting hashes/attestations.

After publication, verify the PyPI owner, version and hashes; install the exact new version from PyPI in a fresh environment and test client initialization and both tools. Then update the quick-start docs and create the matching release/tag.

## n8n template

Import and execute manually in a test instance using your own credentials and a public example URL. Record the n8n version and results. Do not publish a public chat during acceptance. Submit through the Creator Portal only after acceptance. No native node/npm package is part of this phase.

## Future distribution

Official MCP Registry publication is complete; see REGISTRY.md. A hosted MCP with per-user OAuth, Claude/ChatGPT directory submissions, and a native verified n8n node are later phases. No remote endpoint or Claude/ChatGPT directory approval is claimed here.
