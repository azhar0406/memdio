# P5-C7-OPTOUT-EXIT-S26 — C7 opt-out leg evidence: exit marker + file hash (live)

**Task:** Verify the criterion-7 opt-out-leg evidence — its final exit-code marker and its file
hash/size — read-only against the live tree.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision or evidence
file edited; no Git mutation; no benchmark; no network; no pytest re-run (marker + hash only).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Evidence file

`phase5-results/c7-optout-leg-s24.txt` — git-tracked, re-measured live:

| Fact | Value |
|---|---|
| Path | `phase5-results/c7-optout-leg-s24.txt` |
| SHA-256 (live) | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` |
| Lines | 16 |
| Bytes | 1,256 |
| git status | tracked (`git ls-files --error-unmatch` clean) |

## Key exit marker (verbatim, with line numbers)

```
 L1  Command: MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q \
             tests/test_codec_parity_matrix.py tests/test_codec_determinism.py
 L2  Versions: Python 3.11.2, pytest 9.2.0
 L5  HEAD: 64fae9b
 L14 16 passed in 14.72s
 L16 Exit Code: 0          <- exit marker
```

- Command line (L1): pure-Python / no-Rust-extension mode — `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0`,
  exactly the criterion-7 opt-out selector.
- Result line (L14): `16 passed in 14.72s`.
- Exit marker line (L16): `Exit Code: 0`.

So the recorded verdict is all-green / exit 0.

## Cross-checks (live)

- Both named test files exist:
  - `tests/test_codec_parity_matrix.py` → 12 `def test_`
  - `tests/test_codec_determinism.py` → 4 `def test_`
  - 12 + 4 = **16**, matching the `16 passed` result line.
- The header snapshot (`HEAD: 64fae9b`, Python 3.11.2, pytest 9.2.0) is internally consistent
  with the capture environment recorded elsewhere for the s24 pass.

## Note on freshness

This is a re-read of the s24 evidence, not a fresh pytest run: the evidence was captured at
HEAD `64fae9b`, which is an ancestor of the current HEAD `e1b9066`. Nothing Rust/native was
touched by that drift, so the pure-Python opt-out result is unaffected, but a fresh
`MEMDIO_USE_RUST=0` re-run at HEAD `e1b9066` would still be required to close the criterion at
the current HEAD (tracked as gap G8 elsewhere).

## Conclusion

File hash `7cf06505…3ca58`, 16 lines, 1,256 bytes, tracked. Exit marker is `Exit Code: 0`, with
`16 passed in 14.72s` on the exact criterion-7 opt-out command (`MEMDIO_USE_RUST=0`, both codec
test files, 16 tests = 12 + 4). The evidence file's hash, size and green exit are all
consistent and intact.