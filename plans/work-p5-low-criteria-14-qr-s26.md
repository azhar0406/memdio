# Work Plan — P5 Criterion 14 (Low)

**File:** `phase5-exit-criteria.md`
**Criterion number:** 14
**Line number:** 18

## Exact text of Criterion 14

```
14. **Phase 4 schema remains compatible.** Proof: there is **no `aggregate` CLI subcommand** in `memdio-rs/bench/run_repeats.py` (it has only `--host/--workload/--rounds/--seed/--gate-dir/--workdir/--attestation/--out/--dry-run/--selftest`); verify either the committed `postfix-parity-v1` aggregate directly or call the pure function `run_repeats.aggregate(round_docs)` (import from `memdio-rs/bench`) and require these **seven checks to PASS**: (1) `accuracy.python.status == "PASS"`, (2) `accuracy.rust.status == "PASS"`, (3) `accuracy.wrong_fraction_max == 0.0`, (4) `accuracy.known_divergences == []`, (5) `accuracy.python.decode_errors_total == 0`, (6) `accuracy.rust.decode_errors_total == 0` — there is **no flat `accuracy.decode_errors_total` field** — and (7) for the re-aggregation path, the regenerated accuracy block equals the committed aggregate's accuracy block exactly. Check all four committed fixtures: `phase4-results/mac2/results/short/postfix-parity-mac.json`, `phase4-results/mac2/results/long/postfix-parity-mac.json`, `phase4-results/a37/results/short/postfix-parity-a37.json`, `phase4-results/a37/results/long/postfix-parity-a37.json` (each carries 5 round files; the mac2/short round docs are `postfix-timing-mac-short-r01..r05.json` in the same directory). **Local-only; uses fixture/artifact, no benchmark host.**
```

## Line-level details

- The criterion starts at **line 18** of `phase5-exit-criteria.md`.
- It begins with "14." followed by a space and "**Phase 4 schema remains compatible.**"
- The proof command is enclosed in parentheses: `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)`.
- After the proof command comes "exits 0. **Local-only.**"

## Verification notes

- This criterion corresponds to checking that the Phase 4 schema has no `aggregate` CLI subcommand in `memdio-rs/bench/run_repeats.py`; instead it requires seven specific checks (`accuracy.python.status == "PASS"`, ... etc.) to pass.
- No source edits were performed; this review file was written only.

*Read-only. No source, plan, decision, or evidence files were edited; no Git mutation; no network; no benchmark.*
