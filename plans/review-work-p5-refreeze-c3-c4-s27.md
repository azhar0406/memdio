# Review — Phase 5 refreeze C3/C4 evidence (s27)

**Verdict: APPROVED**

Reviewed the three refreeze evidence files against criterion 3 (`plans/phase5-exit-criteria.md:7`) and criterion 4 (`:8`), re-running each command live. Read-only; only this file written.

Working tree: HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (branch `phase5-parity`), `M memdio_rs/__init__.py` (uncommitted D3-ECC fix).

## Criterion 3 — Python/native byte parity (APPROVED)

**Evidence file:** `phase5-results/c3-native-python-byte-parity-refreeze-s27.txt`
**SHA-256:** `1d8044bd208f4860971b029a13ad5c3dba2b00db2558f4fde8078d63e8854e82`
**Criterion** (`:7`): `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0. Local-only.
**Artifact result:** 11 passed, exit 0, `C3-VERDICT=PASS` (`:44`).
**Live re-run:** `11 passed in 1.24s`, exit 0. Matches.

## Criterion 4 — Codec matrix (APPROVED)

### USE_RUST=0 leg
**Evidence file:** `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0-refreeze-s27.txt`
**SHA-256:** `18c235e7b2744cf5b9ac350291b836a510eb550a172484dff6435ac6ee81499a`
**Criterion** (`:8`): `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. Local-only.
**Artifact result:** 12 passed, exit 0, `Result: PASS` (`:32`).
**Live re-run:** `12 passed in 8.14s`, exit 0. Matches.

### USE_RUST=1 leg
**Evidence file:** `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1-refreeze-s27.txt`
**SHA-256:** `1b6ef69b1215f29eb36b5d32b592b6bc05f8bb558d32b26d7ac89f4b7dc9581e`
**Artifact result:** 12 passed, exit 0, `Result: PASS` (`:32`).
**Live re-run:** `12 passed in 8.26s`, exit 0. Matches.

## Summary

| Criterion | File | SHA-256 | Artifact | Live re-run | Verdict |
|---|---|---|---|---|---|
| 3 | `c3-…-refreeze-s27.txt` | `1d8044bd…4e82` | 11 passed, exit 0 | 11 passed, exit 0 | APPROVED |
| 4 (RUST=0) | `c4-…-USE_RUST0-…txt` | `18c235e7…499a` | 12 passed, exit 0 | 12 passed, exit 0 | APPROVED |
| 4 (RUST=1) | `c4-…-USE_RUST1-…txt` | `1b6ef69b…581e` | 12 passed, exit 0 | 12 passed, exit 0 | APPROVED |

Both artifacts pin HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` and record the `M memdio_rs/__init__.py` working-tree state. The native `.so` provenance (`d70bd1e9…`) is recorded in the C3 artifact. All commands match the exit-criteria proofs exactly.
