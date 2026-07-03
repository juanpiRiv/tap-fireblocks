# tap-fireblocks

Singer tap for the [Fireblocks API](https://developers.fireblocks.com).

**Status: scaffolding, not yet run against a real workspace.** See [PLAN.md](./PLAN.md)
for the design decisions (auth, pagination) and open questions before this is usable.

## Dev setup

```bash
pip install -e ".[dev]"
tap-fireblocks --config config.local.json --discover
```

`config.local.json` (gitignored) needs `api_key`, `secret_key`, `start_date`.
