"""Binary media responses, converted at the client boundary (CONN-FRIGATE-MCP-R005).

The published Frigate document declares every response ``application/json``
-- including the endpoints that really serve binary media (event clips,
snapshots, thumbnails, recording segments, the MJPEG live feed). The provider
built from that document is JSON-first, so a binary body surfaces as a decode
error or mojibake text.

The vendor's declaration gap is repaired here, in the API client layer, as one
deterministic rule: a 2xx response whose *actual* content type is unambiguously
binary is replaced by a JSON media envelope carrying the exact bytes
(base64), their media type, size and sha256. Every other response -- JSON,
text, errors, redirects -- passes through untouched, so the served catalog
stays byte-faithful to the pinned document (the repair changes no operation
and no schema).

The same boundary condenses the event summary
(:func:`frigate_mcp.response_shapes.condense_event_summary`).

The bound on the raw body is enforced upstream of this module by
:func:`frigate_mcp.bounds.bound_response`; the envelope therefore never
exceeds ``MAX_BYTES`` of media plus its base64 encoding.
"""

from __future__ import annotations

import base64
import hashlib
from typing import Any

import httpx

from .response_shapes import EVENT_SUMMARY_PATH, condense_event_summary

__all__ = [
    "BINARY_MEDIA_TYPES",
    "is_binary_media",
    "media_envelope",
    "wrap_media_responses",
]

#: Media types whose subtree is always binary.
BINARY_MEDIA_PREFIXES = ("image/", "video/", "audio/")

#: The remaining unambiguously binary media types.
BINARY_MEDIA_TYPES = frozenset(
    {
        "application/octet-stream",
        "application/gzip",
        "application/pdf",
        "multipart/x-mixed-replace",
    }
)

_WRAPPED_ATTRIBUTE = "_frigate_media_wrapped"


def is_binary_media(content_type: str) -> bool:
    """Whether a response content type denotes binary media, not JSON or text."""
    media_type = content_type.split(";", 1)[0].strip().lower()
    if not media_type:
        return False
    return (
        media_type.startswith(BINARY_MEDIA_PREFIXES) or media_type in BINARY_MEDIA_TYPES
    )


def media_envelope(content: bytes, content_type: str) -> dict[str, Any]:
    """The deterministic JSON envelope standing in for a binary body."""
    media_type = content_type.split(";", 1)[0].strip().lower()
    return {
        "media_type": media_type,
        "size_bytes": len(content),
        "sha256": hashlib.sha256(content).hexdigest(),
        "content_base64": base64.b64encode(content).decode("ascii"),
    }


def wrap_media_responses(client: httpx.AsyncClient) -> httpx.AsyncClient:
    """Install the media conversion on a governed client; idempotent.

    Only 2xx responses with an unambiguously binary content type are
    converted; the converted response keeps the original status and carries
    the envelope as ``application/json``. Non-2xx responses pass through so
    the provider's status handling sees the real failure.
    """
    if getattr(client, _WRAPPED_ATTRIBUTE, False):
        return client
    original_send = client.send

    async def send(request: httpx.Request, *args: Any, **kwargs: Any) -> httpx.Response:
        response = await original_send(request, *args, **kwargs)
        if not 200 <= response.status_code < 300:
            return response
        content_type = response.headers.get("content-type", "")
        if request.url.path.endswith(EVENT_SUMMARY_PATH):
            return httpx.Response(
                response.status_code,
                json=condense_event_summary(response.json()),
                request=response.request,
            )
        if not is_binary_media(content_type):
            return response
        envelope = media_envelope(response.content, content_type)
        return httpx.Response(
            response.status_code,
            json=envelope,
            request=response.request,
            headers={"content-type": "application/json"},
        )

    client.send = send
    setattr(client, _WRAPPED_ATTRIBUTE, True)
    return client
