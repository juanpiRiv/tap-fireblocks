"""Tests for streams.py — schema and stream definitions."""

from __future__ import annotations

from tap_fireblocks.streams import TransactionsStream


class TestTransactionsSchema:
    """Verify the TransactionsStream schema shape."""

    def test_schema_is_dict(self):
        """schema is a valid JSON Schema dict."""
        schema = TransactionsStream.schema
        assert isinstance(schema, dict)
        assert "$schema" in schema or "type" in schema

    def test_id_is_required(self):
        """id is the primary key and marked required."""
        assert TransactionsStream.primary_keys == ["id"]

    def test_required_fields(self):
        """Fields marked required=True appear in the schema properly."""
        schema = TransactionsStream.schema
        props = schema.get("properties", {})
        assert "id" in props
        assert props["id"]["type"] == ["string"]

    def test_schema_has_expected_fields(self):
        """Core fields we already defined."""
        schema = TransactionsStream.schema
        props = schema.get("properties", {})
        expected = {"id", "status", "assetId", "createdAt", "lastUpdated"}
        assert expected.issubset(props.keys())

    def test_path_is_transactions(self):
        assert TransactionsStream.path == "/v1/transactions"
