# P5 C14 round consistency — FIX (s25)

**Task:** revise `plans/work-p5-c14-round-consistency-s25.md` to address the two required changes in
`plans/review-work-p5-c14-round-consistency-s25.md` (CHANGES_REQUESTED), keeping everything the review
verified correct.
**Mode:** READ-ONLY. Only this file was written: no fixture, round doc, evidence file, source or Git
change; no benchmark.
**HEAD:** `e1b9066` · branch `phase5-parity` · all checks re-run live 2026-12-17 (UTC).

## 0. Changes made (review → fix)

| # | Review item | Fix in this report |
|---|---|---|
| 1 | `claim_eligible` wrongly attributed to the round docs | Removed from the round-doc sentence in Limits; now states that **0/20** round docs contain the field and that it exists only in the **aggregate** documents (`workloads.<wl>.claim_eligible: true`). |
| 2 | Older `mac/` tree count "4 aggregates + 20 round docs" is wrong | Rewritten with exact, re-verified counts: **2** JSON aggregates (4 `postfix-parity-*` files incl. the two `postfix-parity-summary.md` companions), **10** live round docs, plus **5** archived pre-rerun round docs = **15** recursively, not 20. |
| minor | `per_round` / `median_of_rounds` paths not reproducible | Both are now given with their full path, `workloads.<workload>.speedup.*`. |

One extra precision item (same evidence, not a review finding): the gate-failure wording now quotes
the recorded `gate_snapshot.gate.failures` strings and the `gate_snapshot.required_speedup` value.

---

# Corrected report

## Scope

The 24 fixture JSON files are the four aggregate `postfix-parity-*.json` files plus their 20
`postfix-timing-*-r*.json` round documents (5 per aggregate), as listed in
`phase5-results/c14-phase4-schema-fixture.json` and in the s24 manifest
(`plans/work-p5-c14-live-fixture-manifest-s24.md`):

| Aggregate | Round docs |
|---|---|
| `phase4-results/mac2/results/short/postfix-parity-mac.json` | `postfix-timing-mac-short-r01..r05` |
| `phase4-results/mac2/results/long/postfix-parity-mac.json` | `postfix-timing-mac-long-r01..r05` |
| `phase4-results/a37/results/short/postfix-parity-a37.json` | `postfix-timing-a37-short-r01..r05` |
| `phase4-results/a37/results/long/postfix-parity-a37.json` | `postfix-timing-a37-long-r01..r05` |

(An older `phase4-results/mac/` tree is **not** part of the C14 fixture set, which references `mac2`.
`phase4-results/mac/results/` holds **2** live aggregate JSON documents
(`results/short/postfix-parity-mac.json`, `results/long/postfix-parity-mac.json`, each with a
`postfix-parity-summary.md` companion — 4 files matching `postfix-parity-*`, but only 2 JSON
aggregates) and **10** live round docs (`postfix-timing-mac-{short,long}-r01..r05.json`). A
pre-rerun directory, `phase4-results/mac/archive-pre-rerun-20261212/`, additionally holds **5**
superseded `postfix-timing-mac-short-r0*.json` files. Counting every `postfix-timing-*` file
recursively therefore gives **15** round docs (10 live + 5 archived), not 20.)

## Checks run (Python, read-only; re-executed live this pass)

1. **Parsing:** all 24 files (and the 9,403 B evidence record) load as JSON. **0 parse failures.**
2. **Counts:** 4 aggregates + 20 round docs = 24; every aggregate directory holds exactly 5 round
   docs (`r01`–`r05`, `rounds_total: 5`, `valid: true` in each).
3. **Aggregate `artifacts` vs round docs:** each aggregate's top-level `artifacts` array lists
   exactly its 5 round docs, in role order `r01`–`r05`, and each entry's recorded `bytes` and
   `sha256` match the file on disk. **20/20 bytes OK, 20/20 sha256 OK, 0 missing**; each aggregate's
   `artifacts[].file` basename set equals its `workloads.<wl>.round_files` basename set.
4. **Aggregate `round_files` vs actual files:** identical basenames for all four aggregates
   (`workloads.<wl>.round_files`).
5. **Per-round speedups vs aggregate:** each round doc's `gate_snapshot.codec.speedup` equals the
   corresponding `workloads.<wl>.speedup.per_round[i]` entry, and the median of the five round
   values equals `workloads.<wl>.speedup.median_of_rounds`:
   - mac2/short: median `0.9710127329896368`
   - mac2/long: median `0.9700022028564146`
   - a37/short: median `1.2577068955445934`
   - a37/long: median `0.9385577780568831`
6. **Shared provenance:** each round doc's `harness` block equals the aggregate's, and its
   `gate_artifact` and `seed` match the aggregate `workloads.<wl>` entry. Verified for all 20 round
   docs.
7. **Evidence record:** `phase5-results/c14-phase4-schema-fixture.json` (9,403 B; `criterion: 14`,
   `overall: PASS`) has 4 fixtures, each with 7 PASS checks (28 PASS rows), `n_round_docs: 5`, a PASS
   `reaggregation` verdict, and `cli_subcommand_check` PASS. Every listed aggregate path and every
   listed round doc exists.

## Result

**PASS.** All 24 fixture JSON files parse, and each matches its evidence aggregate by count, file
list, size, sha256, per-round speedup sequence and median. No mismatch was found.

## Limits (recorded, not failures)

- This is identity/consistency verification, not a re-execution of the benchmark; the aggregates
  were not regenerated.
- The round docs carry `exit_code: 1` and `gate_snapshot.gate.passed: false` while `valid: true`.
  The frozen gate's `gate_snapshot.required_speedup` is `1.3`, and the recorded gate failures are
  `"semantic: real Rust measurement missing (…)"` and `"semantic speedup >= 1.3x: data missing"`.
  **`claim_eligible` is not a round-doc field:** none of the 20 round docs contains the key
  (**0/20**); the flag exists only in the aggregates, where `workloads.<wl>.claim_eligible` is
  `true` for all four. The aggregates are consistent with their rounds; this check does not assess
  the speedup claim.
- The `a37` aggregates have `decision_grade: false`; the `mac2` ones `true`. Recorded as-is.
- Counts and hashes are a point-in-time observation of the shared worktree.

---

## Appendix A — how each correction was verified (read-only)

**A1 — `claim_eligible` (review item 1).** Walked every JSON object in the 20 in-scope round docs and
in all 30 `postfix-timing-*` files repo-wide:

```
in-scope round docs: 20 | containing 'claim_eligible': 0
all round docs     : 30 | containing 'claim_eligible': 0
```

It is present only in the aggregates, at:

```
phase4-results/mac2/results/short/postfix-parity-mac.json   workloads.short.claim_eligible = true
phase4-results/mac2/results/long/postfix-parity-mac.json    workloads.long.claim_eligible  = true
phase4-results/a37/results/short/postfix-parity-a37.json    workloads.short.claim_eligible = true
phase4-results/a37/results/long/postfix-parity-a37.json     workloads.long.claim_eligible  = true
```

**A2 — older `mac/` tree (review item 2).** Recursive globs under `phase4-results/mac/`:

```
postfix-parity-*.json                     2   (results/short, results/long)
postfix-parity-*                          4   (+ 2 postfix-parity-summary.md companions)
postfix-timing-*.json (recursive)        15
  postfix-timing-*.json under results/   10   (short r01..r05, long r01..r05)
  postfix-timing-*.json under archive/    5   (archive-pre-rerun-20261212/postfix-timing-mac-short-r0*.json)
```

So the tree has 2 JSON aggregates and 15 round docs only when the pre-rerun archive is counted
(10 otherwise). The 20 figure in s25 matches no glob.

**A3 — unchanged checks.** Parsing (24/24), 20/20 artifact bytes+sha256, `round_files` basenames,
per-round speedups, medians, provenance (harness/gate_artifact/seed), and the evidence record were
all re-derived live and reproduce s25's PASS result.

---

*Read-only fix. Only this file was written inside the repository: `phase4-results/`,
`phase5-results/c14-phase4-schema-fixture.json`, the s25 report, the review and `plans/` were not
modified; no git-mutating command was run; no benchmark was executed.*