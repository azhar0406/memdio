# P5 Low Criteria — Criterion 15 (EP, s26)

**Task:** Print criterion 15 exact text from `plans/phase5-exit-criteria.md` with line number; write this report only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T16:15Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Source file

`plans/phase5-exit-criteria.md` — 29 lines, 6,116 bytes.

## Criterion 15 — line number and exact text

**Line 19:**

```
15. **Shipped parity documentation matches the test suite.** Proof: a set-equality check confirms filenames listed in `PARITY.md` equal the existing `tests/test_*parity*.py` files; confirm no “approximate parity” wording. **Local-only.**
```

**Byte accounting (line 19, excluding trailing newline):** 241 bytes; **242 bytes** including the trailing `\n`.

**Encoding:** mostly ASCII with two non-ASCII runs — bytes at offsets 192–194 (0xe2 0x80 0x9c) and 213–215 (0xe2 0x80 0x9d), the UTF-8 encodings of U+201C (left double quote `“`) and U+201D (right double quote `”`), respectively, in the phrase `no “approximate parity” wording`. No other non-ASCII bytes.

**SHA-256 of the line-19 byte string (excluding trailing newline):** `2af3d113a9e39cf7842493de547512059b0bf2f68df2e0bae626ccf736cb32f3`

**Neighbor lines:**
- Line 18: criterion 14 — `14. **Phase 4 schema remains compatible.** Proof: there is **no `aggregate` CLI subcommand** in `memdio-rs/bench/run_repeats.py` (it has only `--host/--workload/--rounds/--seed/--gate-dir/--workdir/--attestation/--out/--dry-run/--selftest`); verify either the committed `postfix-parity-v1` aggregate directly or call the pure function `run_repeats.aggregate(round_docs)` (import from `memdio-rs/bench`) and require these **seven checks to PASS**: (1) `accuracy.python.status == "PASS"`, (2) `accuracy.rust.status == "PASS"`, (3) `accuracy.wrong_fraction_max == 0.0`, (4) `accuracy.known_divergences == []`, (5) `accuracy.python.decode_errors_total == 0`, (6) `accuracy.rust.decode_errors_total == 0` — there is **no flat `accuracy.decode_errors_total` field** — and (7) for the re-aggregation path, the regenerated accuracy block equals the committed aggregate's accuracy block exactly. Check all four committed fixtures: `phase4-results/mac2/results/short/postfix-parity-mac.json`, `phase4-results/mac2/results/long/postfix-parity-mac.json`, `phase4-results/a37/results/short/postfix-parity-a37.json`, `phase4-results/a37/results/long/postfix-parity-a37.json` (each carries 5 round files; the mac2/short round docs are `postfix-timing-mac-short-r01..r05.json` in the same directory). **Local-only; uses fixture/artifact, no benchmark host.**`
- Line 20: criterion 16 — `16. **No divergent shipped path or unapproved exception remains.** Proof: record manual code-path review and confirm every intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5 evidence. **Local-only.**`

**Note:** This is an existence/metadata check, not criterion certification. The file bytes and the line-number mapping were verified live on 2026-12-17; no grep/proof was run.
