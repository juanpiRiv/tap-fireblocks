"""Base REST stream for the Fireblocks API."""

from __future__ import annotations

from singer_sdk.streams import RESTStream

from tap_fireblocks.auth import FireblocksAuthenticator
from tap_fireblocks.pagination import NextPageHeaderPaginator


class FireblocksStream(RESTStream):
    """Base stream for Fireblocks — TODO: not yet run against a real workspace."""

    @property
    def url_base(self) -> str:
        # TODO: base URL varies by workspace region (US/EU/EU2) + sandbox.
        # Wire this from self.config["base_url"] once decided (see PLAN.md).
        return self.config.get("base_url", "https://api.fireblocks.io")

    @property
    def authenticator(self) -> FireblocksAuthenticator:
        return FireblocksAuthenticator(self)

    def get_new_paginator(self) -> NextPageHeaderPaginator:
        return NextPageHeaderPaginator()

    def get_url_params(self, context, next_page_token) -> dict:
        # When next_page_token is set, it's already a full URL (from the
        # next-page header) — the request should hit that URL directly rather
        # than recomputing params. TODO: handle this in the stream's request
        # building once the JWT signing-per-URI wiring above is settled.
        return {}
