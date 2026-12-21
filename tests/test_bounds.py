"""Bounded governed transport (R003): origins, redirects, attempts, bound.

Requests carry the operator base URL and TLS profile, a finite timeout,
exactly one attempt, refused redirects, origin containment, and a bounded
response size before any tool output is produced. Exercised through the real
client with a mock transport.
"""

from __future__ import annotations

import httpx
import pytest
from fastmcp import Client

from frigate_mcp.auth import TIMEOUT_S
from frigate_mcp.bounds import MAX_BYTES, ResponseTooLarge, _BoundedStream

from .conftest import ORIGIN

pytestmark = pytest.mark.spec("CONN-FRIGATE-MCP-R003")


class _ChunkStream(httpx.AsyncByteStream):
    def __init__(self, chunks: list[bytes]) -> None:
        self.chunks = chunks

    async def __aiter__(self):
        for chunk in self.chunks:
            yield chunk

    async def aclose(self) -> None:
        return None


async def test_declared_oversize_response_is_refused(governed):
    oversized = b"x" * (MAX_BYTES + 1)
    client, _recorder = governed(
        lambda request: httpx.Response(
            200, content=oversized, headers={"content-type": "application/json"}
        )
    )
    with pytest.raises(ResponseTooLarge, match="^FRIGATE_RESPONSE_TOO_LARGE: "):
        await client.get("/events")


async def test_streamed_oversize_response_is_refused():
    stream = _BoundedStream(
        _ChunkStream([b"x" * (MAX_BYTES // 2 + 1), b"y" * (MAX_BYTES // 2 + 1)]),
        MAX_BYTES,
    )
    with pytest.raises(ResponseTooLarge):
        async for _chunk in stream:
            pass


async def test_under_bound_response_streams_through(governed):
    client, _recorder = governed(
        lambda request: httpx.Response(
            200, content=b"{}", headers={"content-type": "application/json"}
        )
    )
    response = await client.get("/events")
    assert response.status_code == 200


async def test_redirects_are_refused(governed):
    def respond(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            302, headers={"location": "https://elsewhere.example.invalid/steal"}
        )

    client, recorder = governed(respond)
    response = await client.get("/events")
    assert response.status_code == 302
    assert recorder.request_count == 1
    assert not response.history


async def test_exactly_one_attempt(governed):
    from scion_sdk.http.errors import UpstreamUnavailableError

    def respond(request: httpx.Request) -> httpx.Response:
        raise httpx.ConnectError("backend down")

    client, recorder = governed(respond)
    # The governed client reports the dead upstream as its own error type;
    # the attempt policy sent exactly one request before doing so.
    with pytest.raises(UpstreamUnavailableError):
        await client.get("/events")
    assert recorder.request_count == 1


async def test_timeout_is_finite(governed):
    client, _recorder = governed(lambda request: httpx.Response(200, json={}))
    assert client.timeout.read == TIMEOUT_S


async def test_origin_containment(backend):
    server, recorder = backend(lambda request: httpx.Response(200, json=[]))
    async with Client(server) as mc:
        await mc.call_tool("frigate_get_events", {"camera": "front_door"})
    request = recorder.requests[0]
    expected = httpx.URL(ORIGIN)
    assert request.url.scheme == expected.scheme
    assert request.url.host == expected.host


async def test_unconfigured_client_never_leaves_the_building(backend):
    server, recorder = backend(
        lambda request: httpx.Response(200, json=[]), configured=False
    )
    async with Client(server) as mc:
        result = await mc.call_tool("frigate_get_events", {})
    assert result.structured_content["reason"] == "FRIGATE_NOT_CONFIGURED"
    assert recorder.request_count == 0


async def test_malformed_upstream_output_surfaces_as_an_error(backend):
    server, _recorder = backend(
        lambda request: httpx.Response(
            200, content=b"not-json{{", headers={"content-type": "application/json"}
        )
    )
    async with Client(server) as mc:
        # The malformed body never becomes fabricated typed data: the call
        # fails instead of serving content that cannot be validated.
        with pytest.raises(RuntimeError, match="structured content"):
            await mc.call_tool("frigate_get_events", {})
