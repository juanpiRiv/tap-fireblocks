"""RS256 JWT request signing for the Fireblocks API."""

from __future__ import annotations

import hashlib
import time
import uuid
from typing import Any

import jwt
from singer_sdk.authenticators import APIAuthenticatorBase


class FireblocksAuthenticator(APIAuthenticatorBase):
    """Signs each request with a fresh RS256 JWT.

    Fireblocks requires uri/nonce/iat/exp/sub/bodyHash claims, signed with the
    workspace's RSA private key. exp must be within 30s of iat, so the token
    cannot be cached/reused across requests like a normal bearer token.
    """

    def __init__(self, stream: Any) -> None:
        super().__init__(stream=stream)
        self._api_key: str = stream.config["api_key"]
        self._private_key: str = stream.config["secret_key"]

    def _sign(self, uri: str, body: bytes = b"") -> str:
        now = int(time.time())
        claims = {
            "uri": uri,
            "nonce": uuid.uuid4().int,
            "iat": now,
            "exp": now + 25,
            "sub": self._api_key,
            "bodyHash": hashlib.sha256(body).hexdigest(),
        }
        return jwt.encode(claims, self._private_key, algorithm="RS256")

    @property
    def auth_headers(self) -> dict:
        raise NotImplementedError(
            "Fireblocks needs the request URI to sign the JWT — auth must happen "
            "per-request in the stream's prepare_request, not via a static header dict. "
            "See FireblocksStream.prepare_request in client.py."
        )
