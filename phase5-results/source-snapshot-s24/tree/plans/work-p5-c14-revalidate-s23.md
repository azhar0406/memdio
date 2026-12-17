# PHASE5-C14-REVALIDATE — report

Date: 2026-12-17 UTC. Scope: inspected `phase5-results/c14-phase4-schema-fixture.json` and `plans/work-p5-c14-s23.md` against criterion 14 and the current source state after re-applied fixes; reran the checks read-only. No source edits and no git mutating commands were performed.

## Current source state relevance

- `memdio-rs/bench/run_repeats.py` is unchanged in the worktree (not listed by `git status --porcelain -- memdio-rs/bench/run_repeats.py`), SHA-256 `771cd858bfc664bb98e4582da323f9f9089b865c0918051bce325f7753d1a97b`.
- The four `phase4-results/**/postfix-parity-*.json` fixtures and their round docs are unchanged (clean in git; all round files present).
- Re-applied fixes touched other files (Rust DSP/lib/tests, parity tests, workflow, scripts, etc.), not the Phase 4 repeat harness or Phase 4 fixtures. Therefore the committed c14 observed values are not source-affected, and the existing evidence file was not modified (per instruction: update evidence only if source changes affect it).

## Re-run results (current source state)

### CLI subcommand check
`python memdio-rs/bench/run_repeats.py --help` exits 0 and lists only:
`--host --workload --rounds --seed --gate-dir --workdir --attestation --out --dry-run --selftest`.
No `aggregate` subcommand/flag appears (`has_aggregate_subcommand: false`). `run_repeats.aggregate` is a pure function at line 628 with no argparse wiring. **PASS.**

### Fixture checks and re-aggregation
Re-ran `run_repeats.aggregate(round_docs)` on the five committed round docs per fixture and compared the regenerated `workloads[<wl>].accuracy` block to the committed aggregate's accuracy block:

| Aggregate fixture | Schema | Round docs | Six field checks | Flat `decode_errors_total` absent | Re-aggregation equality |
|---|---|---:|---|---|---|
| `phase4-results/mac2/results/short/postfix-parity-mac.json` | `postfix-parity-v1` | 5 | PASS (python/rust status PASS, wrong_fraction_max 0.0, known_divergences [], per-backend decode_errors_total 0) | PASS | PASS (`MATCH True`) |
| `phase4-results/mac2/results/long/postfix-parity-mac.json` | `postfix-parity-v1` | 5 | PASS (same values) | PASS | PASS (`MATCH True`) |
| `phase4-results/a37/results/short/postfix-parity-a37.json` | `postfix-parity-v1` | 5 | PASS (same values) | PASS | PASS (`MATCH True`) |
| `phase4-results/a37/results/long/postfix-parity-a37.json` | `postfix-parity-v1` | 5 | PASS (same values) | PASS | PASS (`MATCH True`) |

Also verified every recorded `observed` value in `c14-phase4-schema-fixture.json` matches the current committed aggregates (all checks pass; top-level `overall: PASS`).

## Verdict

**Criterion 14 remains PASS.** Existing `phase5-results/c14-phase4-schema-fixture.json` is valid for the current source state and was left unchanged; `plans/work-p5-c14-s23.md` accurately documents the method and results.

## Non-blocking observations (not edited)

- `plans/work-p5-c14-s23.md` calls the section "Seven required checks" but enumerates 8 assertions: criterion 14's seven are six field predicates + re-aggregation equality (the no-flat-field clause is explanatory within check 6); the JSON records that clause as a separate 7th `checks` entry plus `reaggregation` (8 assertions total). All pass; only the numbering/count phrasing differs.
- `phase5-results/c14-phase4-schema-fixture.json` does not start with the section-0 evidence header (exact command line, tool version, host OS, UTC timestamp) from `plans/phase5-ci-evidence-plan.md`. This is a metadata gap only, unrelated to source changes, so it was left untouched as instructed.
