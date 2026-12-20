# P5 C14 assertion evidence audit (s24)

**Task:** read `plans/work-p5-c14-accuracy-assertions-s24.md` and re-check its cited round docs and
values against `phase5-results/c14-phase4-schema-fixture.json`, read-only; list unverifiable or
mismatched assertions. No benchmark.
**Mode:** READ-ONLY. This file is the only write.
**Capture:** 2026-12-17T10:2xZ · HEAD moving.

## 1. Verified against the JSON and the live tree

| Claim in the assertions note | JSON / live check | Result |
|---|---|---|
| Four aggregate fixtures | `fixtures` has 4 entries, `overall: PASS` | ✅ |
| Each aggregate exists | all 4 `aggregate_path` files exist | ✅ |
| Five round documents each, all named individually | `round_docs` = 5 per fixture; **0 missing on disk**; `n_round_docs: 5` | ✅ |
| Seven `checks[]` per fixture, all PASS | 7 per fixture, all `PASS` (28 rows) | ✅ |
| Checks = 6 accuracy values + flat-field guard | `accuracy.{python,rust}.status`, `wrong_fraction_max`, `known_divergences`, `python/rust.decode_errors_total`, `accuracy has no flat decode_errors_total` | ✅ (guard is 7th, not an 8th criterion item) |
| Re-aggregation recorded separately, `PASS`, `diff: {}` | all 4 `reaggregation.verdict: PASS` with `diff: {}` | ✅ |
| No `aggregate` CLI subcommand | `has_aggregate_subcommand: false`, `verdict: PASS` | ✅ |
| Ten CLI options listed | `options_listed` has **10** (`--host … --selftest`) | ✅ (see §2.2 wording) |
| JSON is a summary artifact without command/tool/host/UTC header | top keys: `criterion, plan, cli_subcommand_check, fixtures, overall` — no header block | ✅ |
| Criterion 14 text at `plans/phase5-exit-criteria.md:18` | matches (no aggregate subcommand; seven checks) | ✅ |

## 2. Unverifiable or needing qualification

1. **Re-aggregation equality was not re-executed here.** The JSON records `PASS`/`diff: {}`, but no
   benchmark may run in this audit, so I verify only the *recorded* verdict. The note already says
   this; it stays an evidence limitation: the JSON's `reaggregation.invocation` is a template
   string (`run_repeats.aggregate(<5 round docs …>)`), not a captured command.
2. **"ten listed options" wording.** The count 10 is right, but the field is `options_listed` and
   the JSON does not say they are the *complete* argparse surface; it is the criterion that lists
   exactly those ten. The observation is a snapshot, not a proof of no hidden options (the
   `--help` invocation is the only support, and it was not re-run).
3. **The `--help` invocation is not the fixture execution command** (as the note states). It proves
   the absence of an `aggregate` subcommand only insofar as the recorded output is trusted; the
   re-aggregation result comes from a different, separately recorded run.
4. **Recorded values are historical.** The JSON is dated 2026-12-16 18:47:20Z; the round docs and
   aggregate are inputs from then. Nothing here shows they are unchanged bytes today (the
   aggregate/round docs could have been edited since). A source-matched rebuild would be needed to
   claim current equivalence; not done here.
5. **The seven proof obligations vs seven JSON rows.** The criterion's 7th obligation is exact
   re-aggregation equality, while the JSON's 7th `checks[]` row is the flat-field guard and
   re-aggregation is a separate object. The note states this correctly; it means a naive
   "7 checks = 7 obligations" reading is wrong, and the note avoids it.

## 3. Summary

No assertion in the note contradicts the JSON or the live files: 4 fixtures, 20 round docs (all
present), 28 check rows PASS, 4 re-aggregation PASS with empty diffs, no aggregate subcommand, ten
options. The unverifiable parts are the *execution* behind the recorded verdicts (re-aggregation and
`--help` not re-run here), the completeness of the option list, and whether the input bytes are still
those of the 2026-12-16 capture. C14's recorded evidence is internally consistent; that is not the
same as re-proving it.

*Read-only; no benchmark, no source/evidence edit, no git mutation.*
