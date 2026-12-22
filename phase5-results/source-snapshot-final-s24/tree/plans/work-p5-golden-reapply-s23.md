# P5-GOLDEN-REAPPLY — Reviewed Drift Fix (Session 23)

## Change

Reapplied the reviewed fix only in `memdio-rs/tests/gen_parity_goldens.py`.

- `--check` now parses generated and committed JSON, then compares the stable projection: `vectors`, `signal_refs`, `bench`, and metadata keys `generator`, `signal_sidecar`, and `signals_sha256`. Host-dependent `zlib_version`, `python_version`, and `platform` are ignored.
- Rust goldens are compared as tokens, ignoring comments, whitespace, and optional trailing commas before `]`. Token/literal contents remain significant.
- The `signals.bin` check remains byte-exact and unchanged.
- No golden artifacts were regenerated or edited.

## Verification

Environment at verification: `uv 0.13.5 (x86_64-unknown-linux-gnu)`, Python `3.11.2`; run time `2026-12-16T18:55:48Z` UTC.

1. `uv run python -m py_compile memdio-rs/tests/gen_parity_goldens.py` — exit 0.
2. `uv run python memdio-rs/tests/gen_parity_goldens.py --check` — run 1, exit 0: `--check OK: no drift`.
3. `uv run python memdio-rs/tests/gen_parity_goldens.py --check` — run 2, exit 0: `--check OK: no drift`.
4. In-memory contract probes — exit 0: verified volatile metadata changes are ignored; stable vector/hash mutations are detected; comments, whitespace, and trailing commas are ignored in Rust tokens; literal/value changes are detected.
5. `git diff --check -- memdio-rs/tests/gen_parity_goldens.py` — exit 0.

Status check showed only `memdio-rs/tests/gen_parity_goldens.py` changed among the generator, JSON/Rust/binary golden artifacts, and this report path. No source golden files were changed.
