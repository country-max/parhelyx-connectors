# Release preparation

## Current state

PyPI already hosts `parhelyx-mcp` 0.1.0 (owner `parhelyx`, uploaded 2026-11-25). This repository prepares 0.1.1. Do not overwrite or try to republish 0.1.0.

This directory is an independent, allowlisted export from WEB-to-LLM/connectors, not a copy of the backend repository/history. The source checkout was dirty; its existing n8n safety improvements were preserved. Do not push the backend repository to make these connectors public.

## Public repository

Proposed repository name: `parhelyx-connectors`. Choose the actual account/organization before creating it. All files here are intended for public distribution except ignored local environments and build outputs. Review `git ls-files` and the built archives before publication. Add the final repository, issues and documentation URLs to `mcp-server/pyproject.toml` once they exist.

Create the remote only after reviewing the prepared files. Set origin to that new repository, push main, and enable CI. Do not reuse the private backend origin. A local Git repository is prepared; no remote is configured automatically.

## Build and validate

Run the README commands. Inspect `dist/` and `SHA256SUMS.txt`. Install the wheel into a separate environment and run the subprocess protocol test from outside the source tree. Build the sdist too. Review docs/VALIDATION.md for actual evidence and outstanding acceptance.

## PyPI publishing

Configure a Trusted Publisher on the existing PyPI project `parhelyx-mcp`: actual GitHub owner/repository, workflow `publish-pypi.yml`, environment `pypi`. Restrict that environment to the release branch and require a reviewer. No API token needs to be pasted into chat or committed.

The workflow is manual-only (`workflow_dispatch`), accepts a version, verifies it matches package metadata, runs tests, builds and checks distributions, then uses OIDC to publish. An ordinary push or PR does not upload to PyPI. First run CI on the exact commit to release, then manually dispatch with `0.1.1`. Review the environment deployment before approving it. This will build fresh artifacts; compare with the reviewed source and retain resulting hashes/attestations.

After publication, verify the PyPI owner, version and hashes; install `parhelyx-mcp==0.1.1` from PyPI in a fresh environment and test client initialization and both tools. Then update the quick-start docs and create the matching release/tag.

## n8n template

Import and execute manually in a test instance using your own credentials and a public example URL. Record the n8n version and results. Do not publish a public chat during acceptance. Submit through the Creator Portal only after acceptance. No native node/npm package is part of this phase.

## Future distribution

MCP Registry metadata, a hosted MCP with per-user OAuth, Claude/ChatGPT directory submissions, and a native verified n8n node are later phases. No remote endpoint or directory approval is claimed here.
