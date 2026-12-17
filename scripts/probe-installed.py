"""Probe an installed MCP in a subprocess without credentials or network calls."""
import asyncio
import importlib.metadata
import os
import sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    env = {**os.environ, "PARHELYX_API_KEY": "", "WEB2LLM_API_KEY": ""}
    async with stdio_client(StdioServerParameters(command=sys.executable, args=["-m", "parhelyx_mcp"], env=env)) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            names = sorted(t.name for t in (await session.list_tools()).tools)
            assert names == ["extract_links", "scrape_url"]
            print("PASS installed", importlib.metadata.version("parhelyx-mcp"), "stdio initialize/tools/list:", names)
asyncio.run(main())
