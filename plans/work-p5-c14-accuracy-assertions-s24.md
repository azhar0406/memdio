# P5 C14 — Accuracy Assertions and Phase 4 Fixture Map (s24)

**Mode:** Read-only inventory. Sources read: criterion 14 in
`plans/phase5-exit-criteria.md:18` and `phase5-results/c14-phase4-schema-fixture.json`.
No benchmark was run; the JSON's recorded PASS results are reported as recorded evidence, not
re-executed here.

## Seven accuracy assertions in criterion 14

The criterion requires the following seven checks to PASS for each of the four committed aggregate
fixtures. The JSON records these as seven check rows per fixture (28 PASS rows total):

| # | Assertion | Where documented | Fixture JSON representation |
|---:|---|---|---|
| 1 | `accuracy.python.status == "PASS"` | `plans/phase5-exit-criteria.md:18` | `checks[]`: `accuracy.python.status`; asserted string `accuracy.python.status == PASS`; observed `PASS`. |
| 2 | `accuracy.rust.status == "PASS"` | `plans/phase5-exit-criteria.md:18` | `checks[]`: `accuracy.rust.status`; asserted string `accuracy.rust.status == PASS`; observed `PASS`. |
| 3 | `accuracy.wrong_fraction_max == 0.0` | `plans/phase5-exit-criteria.md:18` | `checks[]`: `accuracy.wrong_fraction_max`; observed `0.0`. |
| 4 | `accuracy.known_divergences == []` | `plans/phase5-exit-criteria.md:18` | `checks[]`: `accuracy.known_divergences`; observed empty array. |
| 5 | `accuracy.python.decode_errors_total == 0` | `plans/phase5-exit-criteria.md:18` | `checks[]`: Python-side decode error count; observed `0`. |
| 6 | `accuracy.rust.decode_errors_total == 0` | `plans/phase5-exit-criteria.md:18` | `checks[]`: Rust-side decode error count; observed `0`. |
| 7 | For the re-aggregation path, regenerated accuracy block equals the committed aggregate accuracy block **exactly**. | `plans/phase5-exit-criteria.md:18` | Separate `reaggregation` object per fixture; asserted `regenerated accuracy block == committed accuracy block`; verdict `PASS`, `diff: {}`. |

The fixture JSON also has an additional schema guard in each fixture's `checks[]`: there must be
**no flat** `accuracy.decode_errors_total` key (`'decode_errors_total' not in accuracy`). This is
not a separate eighth criterion assertion: criterion 14 explicitly says there is no flat field and
requires the two language-specific counts. The JSON's “7 checks” count includes this flat-field
guard but does **not** include exact re-aggregation equality, which is recorded separately.
Consequently, the JSON records **seven accuracy/schema check rows plus one re-aggregation check per
fixture**; the criterion's seven proof obligations are the six value checks and the exact
re-aggregation check.

## Four Phase 4 aggregate fixtures

Each aggregate has five round documents. Fixture paths and the JSON's recorded status:

| # | Fixture aggregate | Workload | Round documents | Seven JSON `checks[]` | Re-aggregation evidence |
|---:|---|---|---:|---|---|
| 1 | `phase4-results/mac2/results/short/postfix-parity-mac.json` | short | 5 (`postfix-timing-mac-short-r01..r05.json` in the same directory) | All 7 verdicts `PASS` | `run_repeats.aggregate(<5 round docs>)`; recorded `PASS`, `diff: {}`. |
| 2 | `phase4-results/mac2/results/long/postfix-parity-mac.json` | long | 5 (`postfix-timing-mac-long-r01..r05.json` in the same directory) | All 7 verdicts `PASS` | Recorded `PASS`, `diff: {}`. |
| 3 | `phase4-results/a37/results/short/postfix-parity-a37.json` | short | 5 (`postfix-timing-a37-short-r01..r05.json` in the same directory) | All 7 verdicts `PASS` | Recorded `PASS`, `diff: {}`. |
| 4 | `phase4-results/a37/results/long/postfix-parity-a37.json` | long | 5 (`postfix-timing-a37-long-r01..r05.json` in the same directory) | All 7 verdicts `PASS` | Recorded `PASS`, `diff: {}`. |

The fixture JSON names all 20 round-doc paths individually in each fixture's `round_docs` array.
The compact `r01..r05` notation in this table is only shorthand for the exact full paths listed
there; it is not a path glob or a benchmark invocation.

## Other criterion-14 checks and interpretation

Criterion 14 also requires confirming there is **no `aggregate` CLI subcommand**. The JSON records
`cli_subcommand_check.invocation` as `python memdio-rs/bench/run_repeats.py --help`,
`has_aggregate_subcommand: false`, ten listed options, and `verdict: PASS`. Per
`plans/work-p5-c14-repro-fix2-s24.md:22–45`, CLI help/rejection and the fixture/re-aggregation
checks are separately captured parts; the `--help` invocation alone is not the fixture execution
command and does not prove the re-aggregation result.

The criterion and fixture JSON document the assertions and their recorded observations. The
execution/re-aggregation evidence is described in `plans/work-p5-c14-repro-recheck-fix-s24.md`
(Part B), while exact full paths and prior executed status are consolidated in
`plans/work-p5-c14-live-fixture-manifest-s24.md:21–65`. The latter explicitly says its own
read-only manifest did **not** rerun aggregation; it cross-checks the JSON with the earlier
08:20Z recheck. `plans/work-p5-c14-partb-audit-s24.md` documents why abbreviated `.../r02.json`
placeholders in an earlier snippet were not executable and why the full paths in the corrected
recheck matter.

**Evidence limitation:** `phase5-results/c14-phase4-schema-fixture.json` is a result/summary
artifact, not a complete execution header; it has no command/tool/host/UTC header, and its
`invocation` string is only `run_repeats.py --help`. Accordingly, this note distinguishes the
JSON's assertions/recorded verdicts from the separate recheck that executed the fixture path. It
does not claim to have rerun the fixture aggregation or any benchmark.
