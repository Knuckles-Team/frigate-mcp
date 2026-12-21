"""The response-size bound on backend requests (CONN-FRIGATE-MCP-R003)."""

from __future__ import annotations

import httpx

from .response_shapes import EVENT_SUMMARY_PATH

__all__ = ["MAX_BYTES", "SUMMARY_MAX_BYTES", "ResponseTooLarge", "bound_response"]

MAX_BYTES = 16 * 1024 * 1024
#: The event summary is condensed before it is served, so only its raw read
#: needs more room (CONN-FRIGATE-MCP-R014).
SUMMARY_MAX_BYTES = 128 * 1024 * 1024


class ResponseTooLarge(RuntimeError):
    """The backend answered with more than the bound of the request."""

    def __init__(self, detail: str) -> None:
        super().__init__(f"FRIGATE_RESPONSE_TOO_LARGE: {detail}")


def response_limit(request: httpx.Request) -> int:
    """The bound on one request's raw reply."""
    if request.url.path.endswith(EVENT_SUMMARY_PATH):
        return SUMMARY_MAX_BYTES
    return MAX_BYTES


class _BoundedStream(httpx.AsyncByteStream):
    def __init__(self, inner: httpx.AsyncByteStream, limit: int) -> None:
        self.inner = inner
        self.limit = limit

    async def __aiter__(self):
        seen = 0
        async for chunk in self.inner:
            seen += len(chunk)
            if seen > self.limit:
                raise ResponseTooLarge(f"response exceeds {self.limit} bytes")
            yield chunk

    async def aclose(self) -> None:
        await self.inner.aclose()


async def bound_response(response: httpx.Response) -> None:
    """Refuse a declared or streamed body larger than the request's bound."""
    limit = response_limit(response.request)
    declared = response.headers.get("content-length", "")
    if declared.isdigit() and int(declared) > limit:
        await response.aclose()
        raise ResponseTooLarge(f"response declares {declared} bytes")
    response.stream = _BoundedStream(response.stream, limit)
