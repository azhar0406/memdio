# P5-LOW-CRITERIA-13-GU-S26 — Exact Text of Criterion 13

## Task
Print criterion 13 exact text from `plans/phase5-exit-criteria.md` with line number.
Read-only task; only this report file was written.

## Source
- File: `plans/phase5-exit-criteria.md`
- `wc -l` = 29; raw `splitlines()` = 30 entries (includes empty trailing element after final newline)
- Branch `phase5-parity`, HEAD `e1b9066` (per session state)

## Locating criterion 13
Criterion 13 is anchored by the marker `^13\.` at line 17 (grep -n output: `17:13. **CI parity matrix is green for every claimed target.** ...`).
Line 17 is the only line beginning with `13.`.

## Criterion 13 (exact text)
Line 17 (1-based), exactly 340 bytes excluding trailing newline / 341 bytes including it.
Non-ASCII: three byte runs (all bytes < 128 elsewhere). Non-ASCII byte offsets (0-based, on the raw byte slice excluding trailing newline):
- offset 119–120: 0xC3 0x97 = U+00D7 (×, multiplication sign) — "macOS × Python"
- offset 133–135: 0xE2 0x80 0x93 = U+2013 (–, en dash) — "3.11–3.14"
- offset 141–142: 0xC3 0x97 = U+00D7 (×, multiplication sign) — "× `MEMDIO_USE_RUST=0,1`"

```text
13. **CI parity matrix is green for every claimed target.** Proof: `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no target silently dropped. **CI runners; no benchmark host.**
```

- Byte count: 340 B excluded
- Sha256: `f533d0786f680ed21982fcbdf489de00aac7f5cd68e459708fed7e68e6ab2982` (excluded) / `431b8e8ef77d527ff3346f831132a93b185c989a7976db0ac023fcda8d58255c` (included)

## Neighboring lines
- Line 16 (line before criterion 13): criterion 12 — `12. **Rust verification loop passes.** Proof: `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` exits 0. **Local-only.**` (213 B excluded, pure ASCII)
- Line 18 (line after criterion 13): criterion 14 — `14. **Phase 4 schema remains compatible.** Proof: there is **no `aggregate` CLI subcommand** in `memdio-rs/bench/run_repeats.py` ...` (1,346 B excluded; contains non-ASCII em dashes at byte offsets — see report for full text; not required for this check)

## Method
1. `grep -n "^13\." plans/phase5-exit-criteria.md` → `17:13. **CI parity matrix is green for every claimed target.** ...`
2. Python `splitlines()` index 16 (0-based) = line 17; byte count, ASCII check and non-ASCII byte offsets applied
3. Neighbors read to confirm L16/L18 are criteria 12 and 14
4. Sha256 computed over exact byte slice (excluded and included)

## Notes
- This is an existence/metadata/line-content check, not criterion certification.
- No source edits, no git mutations, no benchmarks performed.
