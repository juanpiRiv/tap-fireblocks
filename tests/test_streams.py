"""Placeholder tests — no real API calls.

TODO: once auth.py is validated against a real workspace, add:
  - JWT claim shape (uri/nonce/iat/exp/sub/bodyHash) for a known request
  - exp - iat <= 30s
  - NextPageHeaderPaginator: has_more True while header present, False when absent
"""
