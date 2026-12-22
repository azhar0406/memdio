# P5-C1-GOLDEN-HASHES-S26 — Golden artifact hashes vs final snapshot manifest

**Mode:** READ-ONLY. Only this file was written. No source, plan, decision or evidence file
edited; no Git mutation; no benchmark; `--check` was **not** re-run (hash proof below is a
static re-hash).
**Capture:** 2026-12-17 (s26 inspection), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Task

Verify the 3 criterion-1 golden artifact hashes (as recorded in
`plans/work-p5-c1-golden-check-s25.md` §3, L36–38) against the final snapshot
`phase5-results/source-snapshot-final-s24/manifest.json`, and re-measure all three hashes
live.

## Golden set (per C1 definition)

Criterion 1 binds to three generated/checked goldens:
1. `tests/parity_vectors/codec_vectors.json`
2. `tests/parity_vectors/signals.bin`
3. `memdio-rs/tests/parity_goldens.rs`

The generator `memdio-rs/tests/gen_parity_goldens.py` is tracked as the 4th artifact; it is
verified here as well for completeness but is not one of the 3 "golden" entries.

## Live re-measurement (all four, at s26 inspection)

| Path | Live sha256 (re-measured) | Live size | Git tracked |
|---|---|---|---|
| `tests/parity_vectors/codec_vectors.json` | `16a46764360f0229971e22d0fa2b9181fd0ac833e44489b04c461bc67e251ef1` | 2,272,381 | ✓ |
| `tests/parity_vectors/signals.bin` | `3c2ad100d35d050d209950c3bd38bcd8dd99535bc742a2a4529fb8218e82d1b1` | 829,440 | ✓ |
| `memdio-rs/tests/parity_goldens.rs` | `ada1c0a5e259b69e21d592005ac17c3524ee43f835c74bd9411cbcbb7823f962` | 324,897 | ✓ |
| `memdio-rs/tests/gen_parity_goldens.py` | `7234676bb8cb10adec0875c40142ac63d9a2ad8537c7536cf47220143751f57a` | 24,047 | ✓ |

Live values are identical to `plans/work-p5-c1-golden-check-s25.md` §3, L36–38, byte-for-byte.

## Final snapshot manifest cross-check

Snapshot of record: `phase5-results/source-snapshot-final-s24/`
- `snapshot_id`: `p5-final-s24-20261217T075112Z-faa149c6`
- `captured_at_utc`: 2026-12-17T07:51:12Z
- `identity_digest`: `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88`
- `repo.base_commit_HEAD`: `64fae9be3e4e729893fcbe87dc66d3e42e71062e`

Per-entry manifest rows (the three goldens, live re-verified in the snapshot tree at
`phase5-results/source-snapshot-final-s24/tree/<path>`):

| Golden | Manifest `sha256` | Live snapshot-tree sha256 | Manifest size | Snapshot size | Match |
|---|---|---|---|---|---|
| `tests/parity_vectors/codec_vectors.json` | `16a4676…51ef1` | `16a4676…51ef1` | 2,272,381 | 2,272,381 | ✓ |
| `tests/parity_vectors/signals.bin` | `3c2ad10…2d1b1` | `3c2ad10…2d1b1` | 829,440 | 829,440 | ✓ |
| `memdio-rs/tests/parity_goldens.rs` | `ada1c0a…3f962` | `ada1c0a…3f962` | 324,897 | 324,897 | ✓ |

(Gen. script: `7234676…3751f57a`, 24,047 B, all four tracked in the live repo.)

All three golden hashes in `manifest.json` **exactly** equal the live re-measured hashes and
the values recorded in `plans/work-p5-c1-golden-check-s25.md:36-38`. Sizes match as well.

## Provenance

- The three goldens + 1 generator are all `origin=tracked` in the manifest.
- `plans/work-p5-c1-golden-check-s25.md` §3 records them as the `--check` scope.
- `c1-goldens-check-final-s24.txt` (captured at the frozen snapshot, 07:52:11Z) records exit 0,
  `--check OK: no drift`, twice — under the canonical 07:51:12Z capture.
- All four are `origin=tracked` in the manifest; `git ls-files --error-unmatch` returns 0 for
  each at live HEAD `e1b9066`.

## Conclusion

**MATCH (3/3)** — Every criterion-1 golden artifact hash in the final snapshot manifest
exactly reproduces its live measured value, and the live values are frozen by
`work-p5-c1-golden-check-s25.md:36-38`. The golden set is byte-identical between the
`64fae9b` capture snapshot and the current live worktree. The live worktree has only
gained plan/review `.md` files and the `status.md` edit (no Rust/pytest/golden drift), so
the C1 golden state remains the capture-time state.

No golden hash is stale, and no C1 golden set divergence was detected.