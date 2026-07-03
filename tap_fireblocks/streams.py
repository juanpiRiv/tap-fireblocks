"""Fireblocks stream definitions."""

from __future__ import annotations

from singer_sdk import typing as th

from tap_fireblocks.client import FireblocksStream


class TransactionsStream(FireblocksStream):
    """GET /v1/transactions — first stream to validate auth + pagination."""

    name = "transactions"
    path = "/v1/transactions"
    primary_keys = ["id"]
    replication_key = None  # TODO: confirm a usable bookmark field (createdAt?)

    schema = th.PropertiesList(
        th.Property("id", th.StringType, required=True),
        th.Property("status", th.StringType),
        th.Property("assetId", th.StringType),
        th.Property("createdAt", th.IntegerType),
        th.Property("lastUpdated", th.IntegerType),
        # TODO: rest of the schema — need a real response sample first.
    ).to_dict()
