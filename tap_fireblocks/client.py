"""Base REST stream for the Fireblocks API."""

from __future__ import annotations

from singer_sdk.streams import RESTStream

from tap_fireblocks.auth import FireblocksAuthenticator
from tap_fireblocks.pagination import NextPageHeaderPaginator


class FireblocksStream(RESTStream):
    """Base stream for Fireblocks."""

    @property
    def url_base(self) -> str:
        return self.config.get("base_url", "https://api.fireblocks.io")

    @property
    def authenticator(self) -> FireblocksAuthenticator:
        return FireblocksAuthenticator(self)

    def get_new_paginator(self) -> NextPageHeaderPaginator:
        return NextPageHeaderPaginator()

    def get_url_params(self, context, next_page_token) -> dict:
        # When next_page_token is set, the paginator returns the full URL from
        # the next-page header. The request building should use it directly.
        # TODO: override build_prepared_request or prepare_request to use
        # the full URL when next_page_token is present.
        return {}
