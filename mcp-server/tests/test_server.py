"""Offline tests for the Parhelyx MCP server (HTTP is mocked, no credits are spent)."""

from __future__ import annotations

import asyncio
import json

import httpx
import pytest

from parhelyx_mcp import __version__, server

_RealAsyncClient = httpx.AsyncClient


def _install_transport(monkeypatch, handler, captured: list[httpx.Request] | None = None):
    def wrapped(request: httpx.Request) -> httpx.Response:
        if captured is not None:
            captured.append(request)
        return handler(request)

    def factory(*args, **kwargs):
        kwargs["transport"] = httpx.MockTransport(wrapped)
        return _RealAsyncClient(*args, **kwargs)

    monkeypatch.setattr(server.httpx, "AsyncClient", factory)


@pytest.fixture(autouse=True)
def _env(monkeypatch):
    monkeypatch.delenv("WEB2LLM_API_KEY", raising=False)
    monkeypatch.delenv("WEB2LLM_API_URL", raising=False)
    monkeypatch.setenv("PARHELYX_API_KEY", "test-key")
    monkeypatch.setenv("PARHELYX_API_URL", "https://api.example.test/")


def run(coro):
    try:
        return asyncio.run(coro)
    except server.ToolError as exc:
        return str(exc)


def test_scrape_url_sends_expected_request_and_returns_markdown(monkeypatch):
    seen: list[httpx.Request] = []
    _install_transport(
        monkeypatch,
        lambda r: httpx.Response(200, json={"success": True, "data": {"markdown": "# Hello"}}),
        seen,
    )

    out = run(server.scrape_url("https://example.com", only_main_content=False, proxy_tier="datacenter"))

    assert out == "# Hello"
    request = seen[0]
    assert str(request.url) == "https://api.example.test/v1/scrape"
    assert request.headers["authorization"] == "Bearer test-key"
    assert request.headers["user-agent"] == f"parhelyx-mcp/{__version__}"
    assert json.loads(request.content) == {
        "url": "https://example.com",
        "formats": ["markdown"],
        "only_main_content": False,
        "proxy_tier": "datacenter",
    }


def test_extract_links_formats_list(monkeypatch):
    body = {
        "success": True,
        "data": {"links": ["https://a.test/", {"url": "https://b.test/", "text": "B"}]},
    }
    _install_transport(monkeypatch, lambda r: httpx.Response(200, json=body))

    out = run(server.extract_links("https://example.com"))

    assert "Found 2 links" in out
    assert "- https://a.test/" in out
    assert "- [B](https://b.test/)" in out


def test_extract_links_empty(monkeypatch):
    _install_transport(
        monkeypatch, lambda r: httpx.Response(200, json={"success": True, "data": {"links": []}})
    )
    assert run(server.extract_links("https://example.com")) == "No links found on this page."


def test_missing_api_key_is_reported(monkeypatch):
    monkeypatch.delenv("PARHELYX_API_KEY")
    out = run(server.scrape_url("https://example.com"))
    assert out.startswith("Error:") and "PARHELYX_API_KEY is not set" in out


def test_legacy_web2llm_env_vars_are_used_as_fallback(monkeypatch):
    monkeypatch.delenv("PARHELYX_API_KEY")
    monkeypatch.delenv("PARHELYX_API_URL")
    monkeypatch.setenv("WEB2LLM_API_KEY", "legacy-key")
    monkeypatch.setenv("WEB2LLM_API_URL", "https://legacy.example.test/")
    seen: list[httpx.Request] = []
    _install_transport(
        monkeypatch,
        lambda r: httpx.Response(200, json={"success": True, "data": {"markdown": "ok"}}),
        seen,
    )

    assert run(server.scrape_url("https://example.com")) == "ok"
    assert str(seen[0].url) == "https://legacy.example.test/v1/scrape"
    assert seen[0].headers["authorization"] == "Bearer legacy-key"


def test_parhelyx_env_vars_take_precedence_over_legacy(monkeypatch):
    monkeypatch.setenv("WEB2LLM_API_KEY", "legacy-key")
    monkeypatch.setenv("WEB2LLM_API_URL", "https://legacy.example.test/")
    seen: list[httpx.Request] = []
    _install_transport(
        monkeypatch,
        lambda r: httpx.Response(200, json={"success": True, "data": {"markdown": "ok"}}),
        seen,
    )

    run(server.scrape_url("https://example.com"))
    assert str(seen[0].url) == "https://api.example.test/v1/scrape"
    assert seen[0].headers["authorization"] == "Bearer test-key"


def test_default_api_url_when_unset(monkeypatch):
    monkeypatch.delenv("PARHELYX_API_URL")
    assert server._api_url() == "https://parhelyx.com"


@pytest.mark.parametrize(
    ("status", "body", "expected"),
    [
        (401, {"detail": "API key invÃ¡lida o desactivada."}, "Unauthorized (401)"),
        (402, {"detail": "CrÃ©ditos insuficientes."}, "Insufficient credits (402)"),
        (403, {"detail": "Residential proxies require a Pro or Scale plan."}, "Forbidden (403)"),
        (422, {"detail": [{"msg": "bad url", "loc": ["body", "url"]}]}, "bad url"),
        (503, {"success": False, "error": "Busy"}, "temporarily unavailable (503)"),
        (418, {"error": "teapot"}, "API error 418. Details: teapot"),
    ],
)
def test_error_statuses_are_translated(monkeypatch, status, body, expected):
    _install_transport(monkeypatch, lambda r: httpx.Response(status, json=body))
    out = run(server.scrape_url("https://example.com"))
    assert out.startswith("Error:")
    assert expected in out


def test_rate_limit_includes_retry_after(monkeypatch):
    _install_transport(
        monkeypatch,
        lambda r: httpx.Response(429, json={"detail": "slow down"}, headers={"Retry-After": "7"}),
    )
    out = run(server.scrape_url("https://example.com"))
    assert "Rate limit exceeded (429). Retry after 7s." in out


def test_non_json_error_body_is_truncated(monkeypatch):
    _install_transport(monkeypatch, lambda r: httpx.Response(502, text="x" * 2000))
    out = run(server.scrape_url("https://example.com"))
    assert "(502)" in out
    assert len(out) < 600


def test_timeout_and_network_errors(monkeypatch):
    def boom(request):
        raise httpx.ReadTimeout("slow", request=request)

    _install_transport(monkeypatch, boom)
    assert "timed out" in run(server.scrape_url("https://example.com"))

    def down(request):
        raise httpx.ConnectError("refused", request=request)

    _install_transport(monkeypatch, down)
    assert "Could not reach" in run(server.scrape_url("https://example.com"))


@pytest.mark.parametrize("body", [
    {"success": False, "error": "blocked"},
    {"success": True, "data": {}},
    [],
])
def test_invalid_success_payload_is_not_presented_as_content(monkeypatch, body):
    _install_transport(monkeypatch, lambda r: httpx.Response(200, json=body))
    assert run(server.scrape_url("https://example.com")).startswith("Error:")
    assert run(server.extract_links("https://example.com")).startswith("Error:")


def test_html_response_is_not_presented_as_markdown(monkeypatch):
    _install_transport(monkeypatch, lambda r: httpx.Response(200, text="<html>Login</html>"))
    assert "invalid JSON" in run(server.scrape_url("https://example.com"))


def test_redirect_is_not_followed(monkeypatch):
    seen = []
    _install_transport(monkeypatch, lambda r: httpx.Response(307, headers={"Location": "https://other.test"}), seen)
    assert run(server.scrape_url("https://example.com")).startswith("Error:")
    assert len(seen) == 1


@pytest.mark.parametrize("base", ["http://api.example.test", "https://user:pass@api.example.test", "https://api.example.test?token=x", "https://api.example.test#x"])
def test_unsafe_api_base_rejected_before_credentials_are_sent(monkeypatch, base):
    monkeypatch.setenv("PARHELYX_API_URL", base)
    seen = []
    _install_transport(monkeypatch, lambda r: httpx.Response(200, json={}), seen)
    assert run(server.scrape_url("https://example.com")).startswith("Error:")
    assert not seen
