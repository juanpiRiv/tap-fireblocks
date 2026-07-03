# Plan: tap-fireblocks

Singer tap for the Fireblocks API (`https://developers.fireblocks.com`).

## Status

Scaffolding only — no stream has been run against a real Fireblocks account yet.
License: **pending** (decide before making the repo public).

## Why a local/standalone tap

No official Fireblocks Singer/Meltano tap exists. Built from scratch on `singer-sdk`,
mirroring the structure of `tap-adjust-reports` and `tap-onesignal-reports`
(see https://github.com/takenos-team/takenos-data-stack/tree/main/extraction/taps).

## Two things that make this tap different from the others in the family

### 1. Auth: RS256-signed JWT per request (not a static bearer token)

Every request needs:
- Header `X-API-Key: <api_key>`
- Header `Authorization: Bearer <jwt>`
- JWT claims: `uri`, `nonce`, `iat`, `exp` (`iat + 30s` max), `sub` (api_key), `bodyHash` (hex SHA-256 of the raw request body)
- Signed with an RSA 4096 private key (RS256)

Config needs `api_key` + `secret_key` (PEM content or path — decide which before first real run).

### 2. Pagination: URL in a response header, not a query param

`GET /v1/transactions` returns `next-page` / `prev-page` **headers** containing the full
URL for the next page (default page size 200). No offset/cursor to compute — the tap
must read `response.headers["next-page"]` and stop when it's absent.

`singer_sdk`'s built-in paginators assume the "next" pointer lives in the JSON body
(`BaseHATEOASPaginator`) or is a computable offset. Neither fits — needs a small custom
`BaseAPIPaginator` subclass reading response headers (same shape of problem the
`DatePaginator` in `tap-googleads` solved for a different constraint).

## Rate limits

Per-endpoint, per-minute. 429 on exceed. Standard `singer_sdk` backoff/retry should cover
it — no custom handling needed unless real traffic proves otherwise.

## First stream

Start with **`transactions`** only (`GET /v1/transactions`) — highest value, lets us
validate auth + pagination end to end before adding more (vault accounts, exchange
accounts, etc.).

## Open questions before going further

- [ ] License for the public repo
- [ ] `secret_key` as PEM content via env var vs. mounted file path — check how the rest
      of the org handles RSA private keys in CI/deploy before deciding
- [ ] Base URL varies by workspace region (US/EU/EU2 + sandbox) — needs to be configurable,
      not hardcoded
- [ ] Which streams beyond `transactions` are actually needed downstream
