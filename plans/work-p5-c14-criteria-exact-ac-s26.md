# P5-C14-CRITERIA-EXACT-AC-S26 — criterion 14 exact text and byte length

**Task:** quote the exact text of criterion 14 from `plans/phase5-exit-criteria.md` with its line number and record its byte length.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Source identity

| Item | Live value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Size / lines | 6,116 B / 29 lines |
| SHA-256 | `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` |

## Criterion 14 (line 18) — byte length

| Measure | Bytes |
|---|---:|
| Line content without the trailing LF | **1,346** |
| Line including its LF | 1,347 |

## Criterion 14 (line 18, verbatim)

```
14. **Phase 4 schema remains compatible.** Proof: there is **no `aggregate` CLI subcommand** in `memdio-rs/bench/run_repeats.py` (it has only `--host/--workload/--rounds/--seed/--gate-dir/--workdir/--attestation/--out/--dry-run/--selftest`); verify either the committed `postfix-parity-v1` aggregate directly or call the pure function `run_repeats.aggregate(round_docs)` (import from `memdio-rs/bench`) and require these **seven checks to PASS**: (1) `accuracy.python.status == "PASS"`, (2) `accuracy.rust.status == "PASS"`, (3) `accuracy.wrong_fraction_max == 0.0`, (4) `accuracy.known_divergences == []`, (5) `accuracy.python.decode_errors_total == 0`, (6) `accuracy.rust.decode_errors_total == 0` — there is **no flat `accuracy.decode_errors_total` field** — and (7) for the re-aggregation path, the regenerated accuracy block equals the committed aggregate's accuracy block exactly. Check all four committed fixtures: `phase4-results/mac2/results/short/postfix-parity-mac.json`, `phase4-results/mac2/results/long/postfix-parity-mac.json`, `phase4-results/a37/results/short/postfix-parity-a37.json`, `phase4-results/a37/results/long/postfix-parity-a37.json` (each carries 5 round files; the mac2/short round docs are `postfix-timing-mac-short-r01..r05.json` in the same directory). **Local-only; uses fixture/artifact, no benchmark host.**
```

It is L18, between criterion 13 (L17) and criterion 15 (L19). The line contains em dashes (`—`, U+2014): 1,346 bytes is the UTF-8 byte count, so it exceeds the character count because of the multi-byte em dashes.

## Result

Criterion 14 is at `plans/phase5-exit-criteria.md` L18, 1,346 bytes (without LF): the Phase 4 schema-compatibility criterion with the seven accuracy checks and the four C14 fixtures.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c14-criteria-exact-ac-s26.md` | created (this report) |
