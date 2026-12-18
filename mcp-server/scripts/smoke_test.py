"""Smoke test of the Parhelyx MCP server against a live deployment.

Usage (PowerShell):

    $env:PARHELYX_API_KEY = "<your key>"     # never commit or paste keys in chat
    python scripts/smoke_test.py             # key-less checks + 1 real scrape
    python scripts/smoke_test.py --no-spend  # key-less checks only (no credits)

Without PARHELYX_API_KEY (or the legacy WEB2LLM_API_KEY) only the unauthenticated checks run. With a key, the
script performs ONE ``scrape_url`` and ONE ``extract_links`` call through the MCP
protocol over stdio (cost depends on the assigned account settings).
"""

from __future__ import annotations

import asyncio
import os
import sys

import httpx
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

API_URL = (
    os.environ.get("PARHELYX_API_URL") or os.environ.get("WEB2LLM_API_URL") or "https://parhelyx.com"
).rstrip("/")
API_KEY = (os.environ.get("PARHELYX_API_KEY") or os.environ.get("WEB2LLM_API_KEY") or "").strip()
TARGET = os.environ.get("SMOKE_TARGET_URL", "https://example.com")


def short(text: str) -> str:
    """Compact one-line preview; error messages are shown in full (up to 400 chars)."""
    flat = text.replace("\n", " ")
    return flat[:400] if text.startswith("Error:") else flat[:80]


def check(label: str, ok: bool, extra: str = "") -> bool:
    print(f"[{'PASS' if ok else 'FAIL'}] {label}" + (f" - {extra}" if extra else ""))
    return ok


def keyless_checks() -> bool:
    results = []
    with httpx.Client(timeout=30) as client:
        r = client.post(f"{API_URL}/v1/scrape", json={"url": TARGET})
        results.append(check("POST /v1/scrape without key returns 401", r.status_code == 401, f"got {r.status_code}"))
        r = client.post(
            f"{API_URL}/v1/scrape",
            headers={"Authorization": "Bearer invalid-key-smoke-test"},
            json={"url": TARGET},
        )
        results.append(check("POST /v1/scrape with invalid key returns 401", r.status_code == 401, f"got {r.status_code}"))
        r = client.get(f"{API_URL}/register")
        results.append(check("GET /register (signup link used in README) is 200", r.status_code == 200, f"got {r.status_code}"))
        r = client.get(f"{API_URL}/signup", follow_redirects=False)
        print(f"[INFO] GET /signup -> {r.status_code} (README no longer links to it)")
    return all(results)


async def mcp_checks() -> bool:
    params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "parhelyx_mcp"],
        env={**os.environ, "PARHELYX_API_URL": API_URL},
    )
    results = []
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = {t.name for t in (await session.list_tools()).tools}
            results.append(check("MCP exposes scrape_url and extract_links", {"scrape_url", "extract_links"} <= tools, str(sorted(tools))))

            res = await session.call_tool("scrape_url", {"url": TARGET})
            text = "".join(getattr(c, "text", "") for c in res.content)
            results.append(check("scrape_url returns Markdown", bool(text) and not text.startswith("Error:") and not res.isError, short(text)))

            res = await session.call_tool("extract_links", {"url": TARGET})
            text = "".join(getattr(c, "text", "") for c in res.content)
            results.append(check("extract_links returns links", not text.startswith("Error:") and not res.isError, short(text)))
    return all(results)


def main() -> int:
    print(f"Target API: {API_URL}\n")
    ok = keyless_checks()
    if "--no-spend" in sys.argv:
        print("\n--no-spend: skipping authenticated checks.")
    elif not API_KEY:
        print("\nPARHELYX_API_KEY not set: skipping authenticated checks.")
    else:
        print()
        ok = asyncio.run(mcp_checks()) and ok
    print("\nRESULT:", "OK" if ok else "FAILURES")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
