# P5-LOW-CRITERIA-14-BD-S26 — Criterion 14 exact text

**Task**: Print criterion 14 exact text from `plans/phase5-exit-criteria.md` with line number; write `plans/work-p5-low-criteria-14-bd-s26.md`.

## Identity

- File: `/home/node/work/memdio/plans/phase5-exit-criteria.md`
- Path (tracked): `plans/phase5-exit-criteria.md`
- Total lines: 29
- Total bytes: 6,116
- sha256: `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`
- mtime: `2026-12-16 12:49:57.732389290 +0000`
- Last commit: `c1ec536` ("docs(phase5): exit criteria, plans, reviews, reports and session status")
- Working tree: tracked clean (`git status --porcelain --untracked-files=no` returned empty for this file)

## Line verified

Criterion 14 is **line 18** of `plans/phase5-exit-criteria.md` (verified via `grep -n "14\. \*\*"`, which returned `18:` — a single match).

**Exact text (1,346 content bytes, 1,347 bytes incl. trailing newline, 6 non-ASCII bytes):**

```
14. **Phase 4 schema remains compatible.** Proof: there is **no `aggregate` CLI subcommand** in `memdio-rs/bench/run_repeats.py` (it has only `--host/--workload/--rounds/--seed/--gate-dir/--workdir/--attestation/--out/--dry-run/--selftest`); verify either the committed `postfix-parity-v1` aggregate directly or call the pure function `run_repeats.aggregate(round_docs)` (import from `memdio-rs/bench`) and require these **seven checks to PASS**: (1) `accuracy.python.status == "PASS"`, (2) `accuracy.rust.status == "PASS"`, (3) `accuracy.wrong_fraction_max == 0.0`, (4) `accuracy.known_divergences == []`, (5) `accuracy.python.decode_errors_total == 0`, (6) `accuracy.rust.decode_errors_total == 0` — there is **no flat `accuracy.decode_errors_total` field** — and (7) for the re-aggregation path, the regenerated accuracy block equals the committed aggregate's accuracy block exactly. Check all four committed fixtures: `phase4-results/mac2/results/short/postfix-parity-mac.json`, `phase4-results/mac2/results/long/postfix-parity-mac.json`, `phase4-results/a37/results/short/postfix-parity-a37.json`, `phase4-results/a37/results/long/postfix-parity-a37.json` (each carries 5 round files; the mac2/short round docs are `postfix-timing-mac-short-r01..r05.json` in the same directory). **Local-only; uses fixture/artifact, no benchmark host.**
```

## Encoding check

- bytes incl newline: 1,347 (`wc -c`)
- content bytes (strip one trailing `\n`): 1,346
- non-ASCII bytes: 6, in two 3-byte UTF-8 sequences:
  - byte offsets 700–702 (`0xe2 0x80 0x94`): U+2014 em dash “—”
  - byte offsets 762–764 (`0xe2 0x80 0x94`): U+2014 em dash “—”
- `cat -A` confirms a clean line ending (`$`, no trailing whitespace); the em dashes appear as `M-bM-^@M-^T` at offsets 700 and 762
- decoded UTF-8 content (verified by Python decode):

```
14. **Phase 4 schema remains compatible.** Proof: there is **no `aggregate` CLI subcommand** in `memdio-rs/bench/run_repeats.py` (it has only `--host/--workload/--rounds/--seed/--gate-dir/--workdir/--attestation/--out/--dry-run/--selftest`); verify either the committed `postfix-parity-v1` aggregate directly or call the pure function `run_repeats.aggregate(round_docs)` (import from `memdio-rs/bench`) and require these **seven checks to PASS**: (1) `accuracy.python.status == "PASS"`, (2) `accuracy.rust.status == "PASS"`, (3) `accuracy.wrong_fraction_max == 0.0`, (4) `accuracy.known_divergences == []`, (5) `accuracy.python.decode_errors_total == 0`, (6) `accuracy.rust.decode_errors_total == 0` — there is **no flat `accuracy.decode_errors_total` field** — and (7) for the re-aggregation path, the regenerated accuracy block equals the committed aggregate's accuracy block exactly. Check all four committed fixtures: `phase4-results/mac2/results/short/postfix-parity-mac.json`, `phase4-results/mac2/results/long/postfix-parity-mac.json`, `phase4-results/a37/results/short/postfix-parity-a37.json`, `phase4-results/a37/results/long/postfix-parity-a37.json` (each carries 5 round files; the mac2/short round docs are `postfix-timing-mac-short-r01..r05.json` in the same directory). **Local-only; uses fixture/artifact, no benchmark host.**
```

## Note

Existence/metadata verification only — this is not a certification of the criterion's outcome. The criterion's proof is not executed in this task.

## Method

Read-only: `grep -n`, `sed -n '18p'`, `wc -c`, Python byte-length/ASCII scan and UTF-8 decode, `cat -A`, `git status --porcelain --untracked-files=no`, `sha256sum`, `stat`, `git log --oneline -1`. No files were edited.
