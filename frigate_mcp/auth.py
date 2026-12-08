"""The backend client: SDK credential references, TLS and bounded transport.

CONN-FRIGATE-MCP-R002 (credential boundary) and CONN-FRIGATE-MCP-R003
(bounded transport). Frigate authenticates with an HttpOnly ``frigate_token``
cookie -- a JWT the operator obtains from the NVR's own login -- and the SDK's
header/query API-key helpers cannot carry a cookie, so this module adds the
one small cookie auth on top of the SDK's credential-reference grammar: the
token is a ``env://NAME`` or ``openbao://mount/path#field`` reference read
server-side, never a tool argument, and a literal is refused by the grammar.
The SDK owns HTTP, TLS and governance; this module only picks the settings,
adds the response-size bound and the binary-media conversion.
"""

from __future__ import annotations

from contextlib import ExitStack
from urllib.parse import urlsplit

import httpx
from scion_sdk.auth.values import header_safe, resolved_credential
from scion_sdk.config import load_config, setting
from scion_sdk.http.client import build_http_client
from scion_sdk.http.options import HttpClientOptions
from scion_sdk.http.retry import RetryPolicy
from scion_sdk.tls.resolve import resolve_tls_profile

from .bounds import MAX_BYTES, ResponseTooLarge, bound_response
from .media import wrap_media_responses

__all__ = [
    "MAX_BYTES",
    "PLACEHOLDER_ORIGIN",
    "TIMEOUT_S",
    "TOKEN_COOKIE",
    "FrigateCookieAuth",
    "FrigateSettings",
    "ResponseTooLarge",
    "build_client",
    "close_client",
    "frigate_settings",
]

TIMEOUT_S = 30.0
#: The origin an unconfigured connector's tools are built against; every call
#: is refused before it is used.
PLACEHOLDER_ORIGIN = "https://frigate.not-configured.invalid"

#: The cookie name the published security schemes declare.
TOKEN_COOKIE = "frigate_token"

_resources = ExitStack()


class FrigateCookieAuth(httpx.Auth):
    """Sends the resolved Frigate session token as the ``frigate_token`` cookie."""

    def __init__(self, token: str) -> None:
        self._token = header_safe(token, what="Frigate session token")

    def __repr__(self) -> str:
        return "FrigateCookieAuth(token=<redacted>)"

    def auth_flow(self, request: httpx.Request):
        """Attach the session cookie; the resolved token always wins."""
        request.headers["Cookie"] = f"{TOKEN_COOKIE}={self._token}"
        yield request


class FrigateSettings:
    """The operator's backend settings, read once."""

    def __init__(self) -> None:
        load_config()
        self.base_url: str = setting("FRIGATE_MCP_BASE_URL", "")
        self.token_ref: str = setting("FRIGATE_MCP_API_KEY", "")
        self.allow_writes: bool = bool(setting("FRIGATE_MCP_ALLOW_WRITES", False))
        self.allow_plaintext: bool = bool(setting("FRIGATE_MCP_ALLOW_PLAINTEXT", False))

    @property
    def configured(self) -> bool:
        return bool(self.base_url)


def frigate_settings() -> FrigateSettings:
    return FrigateSettings()


def _check_origin(settings: FrigateSettings, credentialed: bool) -> None:
    parsed = urlsplit(settings.base_url)
    if parsed.scheme not in ("http", "https"):
        raise ValueError("Base URL must be http or https")
    if parsed.query or parsed.fragment:
        raise ValueError("Base URL must not carry a query or a fragment")
    if credentialed and parsed.scheme == "http" and not settings.allow_plaintext:
        raise ValueError("Credential-bearing plaintext HTTP requires allow_plaintext")


def frigate_auth(settings: FrigateSettings) -> FrigateCookieAuth | None:
    """The cookie auth for the configured token reference; ``None`` without one.

    Raises:
        SecretReferenceError: the reference is not ``env://`` or ``openbao://``.
        CredentialUnavailableError: the referenced value is missing or unsafe.
    """
    if not settings.token_ref:
        return None
    return FrigateCookieAuth(resolved_credential(settings.token_ref, None))


def _normalized_base(base_url: str) -> str:
    """A trailing slash, so the client's path prefix (``/api``) survives joins."""
    return base_url if base_url.endswith("/") else base_url + "/"


def build_client(
    settings: FrigateSettings, *, transport: httpx.AsyncBaseTransport | None = None
) -> httpx.AsyncClient:
    """The governed async client the backend tools send through.

    One attempt, no redirects, a 30 s timeout, a 16 MiB response bound and
    the binary-media conversion. An unconfigured backend gets a client on a
    placeholder origin that the governance middleware never lets a call reach.
    """
    global _resources
    if not settings.configured:
        return httpx.AsyncClient(base_url=PLACEHOLDER_ORIGIN, transport=transport)
    with ExitStack() as resources:
        auth = frigate_auth(settings)
        _check_origin(settings, credentialed=auth is not None)
        tls = resolve_tls_profile("frigate-mcp")
        resources.callback(tls.cleanup)
        client = build_http_client(
            HttpClientOptions(
                base_url=_normalized_base(settings.base_url),
                auth=auth,
                tls=tls,
                retry=RetryPolicy(max_attempts=1),
                allow_plaintext=settings.allow_plaintext,
                timeout=TIMEOUT_S,
            ),
            async_=True,
            transport=transport,
        )
        client.follow_redirects = False
        client.event_hooks["response"].append(bound_response)
        wrap_media_responses(client)
        _resources = resources.pop_all()
    return client


def close_client() -> None:
    """Release the TLS material of the last built client."""
    _resources.close()
