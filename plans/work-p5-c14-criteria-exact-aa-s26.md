# P5-C14-CRITERIA-EXACT-AA-S26 — Criterion 14 exact text from `phase5-exit-criteria.md` (with line number)

**Task:** Quote criterion 14's exact text from `phase5-exit-criteria.md`, with its line number.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `find`, `grep`, `sed`, `nl`, `cat`, `wc`, and `git rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Criterion 14 is on **line 18** of `plans/phase5-exit-criteria.md`. The file is **29 lines / 3,279 bytes**,
tracked and clean (HEAD blob `b7e79fdb…`, SHA-256 `3f72eb3b…08df`). Criterion 14 is the only item on a single
long line: it is a single **1,346-character** line (1,347 bytes including the trailing newline), with two
em dashes (U+2014) separating the "seven checks" list clauses. The exact text is quoted verbatim below.

## File identity

| Property | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Size (bytes) | 6,116 |
| Lines | 29 |
| SHA-256 | `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` |
| Git blob | `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c` |
| Tracked / clean | yes / 0 changes |
| Criterion 14 line | **18** |

## Criterion 14 (verbatim, line 18)

```
14. **Phase 4 schema remains compatible.** Proof: there is **no `aggregate` CLI subcommand** in `memdio-rs/bench/run_repeats.py` (it has only `--host/--workload/--rounds/--seed/--gate-dir/--workdir/--attestation/--out/--dry-run/--selftest`); verify either the committed `postfix-parity-v1` aggregate directly or call the pure function `run_repeats.aggregate(round_docs)` (import from `memdio-rs/bench`) and require these **seven checks to PASS**: (1) `accuracy.python.status == "PASS"`, (2) `accuracy.rust.status == "PASS"`, (3) `accuracy.wrong_fraction_max == 0.0`, (4) `accuracy.known_divergences == []`, (5) `accuracy.python.decode_errors_total == 0`, (6) `accuracy.rust.decode_errors_total == 0` — there is **no flat `accuracy.decode_errors_total` field** — and (7) for the re-aggregation path, the regenerated accuracy block equals the committed aggregate's accuracy block exactly. Check all four committed fixtures: `phase4-results/mac2/results/short/postfix-parity-mac.json`, `phase4-results/mac2/results/long/postfix-parity-mac.json`, `phase4-results/a37/results/short/postfix-parity-a37.json`, `phase4-results/a37/results/long/postfix-parity-a37.json` (each carries 5 round files; the mac2/short round docs are `postfix-timing-mac-short-r01..r05.json` in the same directory). **Local-only; uses fixture/artifact, no benchmark host.**
```

Byte/character counts for line 18:

| Measure | Value |
|---|---|
| Characters (excluding newline) | 1,346 |
| Bytes (including trailing `\n`) | 1,347 |
| Em dashes (U+2014, `—`) | 2 |
| Trailing whitespace | none (line ends directly with `.` then newline) |

## Structure of criterion 14

- **Claim:** `Phase 4 schema remains compatible`.
- **Proof (CLI side):** there is **no `aggregate` CLI subcommand** in `memdio-rs/bench/run_repeats.py` —
  it exposes only `--host/--workload/--rounds/--seed/--gate-dir/--workdir/--attestation/--out/--dry-run/
  --selftest`.
- **Proof (function side):** call the pure `run_repeats.aggregate(round_docs)` (imported from
  `memdio-rs/bench`) and require **seven checks to PASS**:
  1. `accuracy.python.status == "PASS"`
  2. `accuracy.rust.status == "PASS"`
  3. `accuracy.wrong_fraction_max == 0.0`
  4. `accuracy.known_divergences == []`
  5. `accuracy.python.decode_errors_total == 0`
  6. `accuracy.rust.decode_errors_total == 0`
  — with the explicit note **no flat `accuracy.decode_errors_total` field** — and
  7. the re-aggregation path: the regenerated accuracy block equals the committed aggregate's accuracy
     block exactly.
- **Fixtures to check (all four):**
  `phase4-results/mac2/results/short/postfix-parity-mac.json`,
  `phase4-results/mac2/results/long/postfix-parity-mac.json`,
  `phase4-results/a37/results/short/postfix-parity-a37.json`,
  `phase4-results/a37/results/long/postfix-parity-a37.json` (each with 5 round files; mac2/short round
  docs are `postfix-timing-mac-short-r01..r05.json`).
- **Scope note:** `Local-only; uses fixture/artifact, no benchmark host.`

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Criterion 14 of `phase5-exit-criteria.md` is the single line **18**, quoted verbatim above (1,346 chars /
1,347 bytes, two U+2014 em dashes, no trailing whitespace). It asserts that Phase 4's schema remains
compatible — no `aggregate` CLI subcommand exists in `run_repeats.py`, and calling `run_repeats.aggregate`
yields seven passing checks (with no flat `accuracy.decode_errors_total` field) and an exact-match
re-aggregated accuracy block across four committed `postfix-parity` fixtures — marked `Local-only; uses
fixture/artifact, no benchmark host.`
