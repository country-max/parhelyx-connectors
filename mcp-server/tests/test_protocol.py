"""Exercise the installed subprocess over real MCP stdio; no HTTP calls."""
import asyncio
import os
import sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


def test_stdio_discovery_and_missing_credentials():
    async def scenario():
        env = {**os.environ, "PARHELYX_API_KEY": "", "WEB2LLM_API_KEY": ""}
        async with stdio_client(StdioServerParameters(command=sys.executable, args=["-m", "parhelyx_mcp"], env=env)) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                tools = (await session.list_tools()).tools
                assert {t.name for t in tools} == {"scrape_url", "extract_links"}
                assert all(set(t.inputSchema["properties"]) == {"url"} for t in tools)
                assert all(t.annotations.openWorldHint for t in tools)
                result = await session.call_tool("scrape_url", {"url": "https://example.com"})
                assert result.isError is True
                assert "PARHELYX_API_KEY is not set" in result.content[0].text
    asyncio.run(scenario())


def test_stdio_success_and_api_failure_with_mocked_http():
    bootstrap = """
import httpx, json
from parhelyx_mcp import server
original = httpx.AsyncClient

def handler(request):
    assert request.headers['authorization'] == 'Bearer protocol-test-key'
    data = json.loads(request.content)
    assert set(data) == {'url', 'formats'}, 'The connector must inherit account extraction settings'
    if data['url'].endswith('/fail'):
        return httpx.Response(200, json={'success': False, 'error': 'blocked'})
    if data['formats'] == ['links']:
        return httpx.Response(200, json={'success': True, 'data': {'links': ['https://example.com/docs']}})
    assert data['formats'] == ['markdown']
    return httpx.Response(200, json={'success': True, 'data': {'markdown': '# Protocol fixture'}})

def factory(*args, **kwargs):
    kwargs['transport'] = httpx.MockTransport(handler)
    return original(*args, **kwargs)
server.httpx.AsyncClient = factory
server.main()
"""
    async def scenario():
        env = {**os.environ, 'PARHELYX_API_KEY': 'protocol-test-key', 'PARHELYX_API_URL': 'https://api.example.test'}
        params = StdioServerParameters(command=sys.executable, args=['-c', bootstrap], env=env)
        async with stdio_client(params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                markdown = await session.call_tool('scrape_url', {'url': 'https://example.com'})
                assert not markdown.isError
                assert markdown.content[0].text == '# Protocol fixture'
                links = await session.call_tool('extract_links', {'url': 'https://example.com'})
                assert not links.isError
                assert 'https://example.com/docs' in links.content[0].text
                failed = await session.call_tool('scrape_url', {'url': 'https://example.com/fail'})
                assert failed.isError is True
                assert 'blocked' in failed.content[0].text
    asyncio.run(scenario())
