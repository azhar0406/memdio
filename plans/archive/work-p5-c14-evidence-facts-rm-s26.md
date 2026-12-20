# P5 C14 — Phase 4 schema-fixture evidence facts (rm, s26)

**Task:** verify live that `phase5-results/c14-phase4-schema-fixture.json` is 9,403 B / 275 LF with
SHA-256 prefix `8828a0f0`; write `plans/work-p5-c14-evidence-facts-rm-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build and no benchmark. The record's own
re-aggregation path was reproduced by importing `run_repeats.aggregate` (a pure function) and calling
it on the already-committed round docs — it writes nothing.
**Capture:** 2026-12-18T04:13–04:18Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citation.** `c14 :N` = a line of the JSON record; `f[i]` = `c14.fixtures[i]`;
`aggr` = the four committed `postfix-parity-*.json` aggregates.

---

## 0. Verdict

**The record is exactly as stated: 9,403 bytes, 275 LF line terminators, SHA-256 `8828a0f0…` — and all
four fixtures re-aggregate to the committed accuracy block today.**

| Property | Value |
|---|---|
| Path | `phase5-results/c14-phase4-schema-fixture.json` |
| Bytes | **9,403** (`stat -c %s`, `wc -c`, `git cat-file -s`, two snapshot copies — all agree) |
| Lines | **275** (`wc -l` 275, `tr -cd '\n' \| wc -c` 275 — i.e. 275 LF; the file has **no trailing newline**, so `grep -c ""` and `awk NR` both report 276) |
| SHA-256 | **`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`** (prefix `8828a0f0`) |
| Git blob | `dd901da2e0b2493b88a89f1dae1aac176a555dd4`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z |
| mtime (UTC) | 2026-12-16 18:47:20 |
| Snapshot copies | **both** trees, 9,403 B each, identical SHA-256 |
| Parses as JSON | yes — top level `criterion`, `plan`, `cli_subcommand_check`, `fixtures`, `overall` |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 9,403 B | **VERIFIED** | Four independent readings return 9,403 |
| K2 275 LF | **VERIFIED** | `wc -l` 275 and LF count 275; the 276th "line" exists only because the last byte is `}` with no trailing `\n` (D1) |
| K3 SHA-256 starts `8828a0f0` | **VERIFIED** | Full digest `8828a0f0326a…50bdefcb`; both snapshot copies carry it |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `dd901da2…` from `dfdef82`; porcelain empty; mtime 2026-12-16 18:47:20Z |
| K5 The file is valid JSON that names criterion 14 and its plan (`c14` top level) | **VERIFIED** | `json.load` succeeds; `"criterion": 14`, `"plan": "plans/phase5-exit-criteria.md"`, `"overall": "PASS"` |
| K6 Criterion-14 part 1 — no `aggregate` CLI subcommand — reproduces | **VERIFIED** | `--help` lists exactly the ten options and **0** occurrences of "aggregate"; source has **0** `add_parser`/`add_subparsers`; running `run_repeats.py aggregate` exits **2** with `unrecognized arguments: aggregate`. The record's `cli_subcommand_check` mirrors this (`has_aggregate_subcommand: false`, the same 10-option list, `PASS`) |
| K7 Each fixture carries the criterion's **seven** checks, in the criterion's wording | **VERIFIED** | All four fixtures have exactly 7 check objects; the `asserted` strings match `plans/phase5-exit-criteria.md:18` item-by-item, including item 6 "no flat `accuracy.decode_errors_total`" and item 7 "regenerated == committed" |
| K8 The four fixtures are exactly criterion 14's four paths | **VERIFIED** | `mac2/short/postfix-parity-mac.json`, `mac2/long/postfix-parity-mac.json`, `a37/short/postfix-parity-a37.json`, `a37/long/postfix-parity-a37.json` — same four, same order, all present, all clean |
| K9 Each fixture names **5** round docs and all five exist | **VERIFIED** | `n_round_docs: 5` and `len(round_docs) == 5` for every fixture; no missing path; the mac2/short list is `postfix-timing-mac-short-r01..r05.json`, exactly as the criterion specifies |
| K10 Re-aggregation reproduces the committed accuracy block **exactly**, all four fixtures | **VERIFIED (re-executed)** | `run_repeats.aggregate(round_docs)` (imported from `memdio-rs/bench`) returns an accuracy block byte-identical, under sorted-key JSON, to `workloads.<wl>.accuracy` of the committed aggregate for **4/4** fixtures; the record's `reaggregation.diff` is `{}` and `verdict: PASS` in each |
| K11 The committed aggregates themselves pass all seven checks | **VERIFIED** | Live values: python `PASS`, rust `PASS`, `wrong_fraction_max` `0.0`, `known_divergences` `[]`, python/rust `decode_errors_total` `0`/`0`, and no flat `decode_errors_total` key. The record's `observed` fields equal these values in all 28 check rows |
| K12 The aggregates are committed, clean artefacts that predate the capture | **VERIFIED** | All four have `schema: postfix-parity-v1`, `status: COMPLETE`, `git status --porcelain` empty, mtime 2026-12-16 12:27:45Z (42 min before the fixture was written), introduced by `27976d7`; every round doc is clean too (`git status --porcelain phase4-results` → 0 lines) |
| K13 `overall: PASS` is what the parts imply | **VERIFIED** | `cli_subcommand_check.verdict` PASS + 4 × `fixtures[i].verdict` PASS + 4 × `reaggregation.verdict` PASS → `overall` PASS; no fixture carries a failing row |

**Count:** 13 of 13 claims verified (K10 by re-executing the recorded re-aggregation, K11 by comparing
all 28 observed/asserted rows against the live aggregates), 0 partial, 0 wrong. Three notes (D1–D3).

## 1. Shape of the record (275 LF / 276 text lines)

| Region | Content |
|---|---|
| top level | `criterion: 14`, `plan`, `cli_subcommand_check` (`invocation`, `has_aggregate_subcommand: false`, 10-option `options_listed`, `verdict: PASS`), `fixtures` (4), `overall: PASS` |
| each fixture | `aggregate_path`, `round_docs` (5 paths), `workload`, `n_round_docs`, `checks` (7: name, `asserted`, `observed`, `verdict`), `reaggregation` (`invocation`, `asserted`, `verdict`, `diff`), `verdict` |
| coverage | mac2 short + long, a37 short + long — the four cells criterion 14 names |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor (format)** | The file has **no trailing newline**, so `wc -l` reports 275 while `grep -c ""`/`awk NR` report 276. The stated "275 LF" is right, but a checker that counts with `awk`/`grep` sees one more line than `wc` and could score a false mismatch. The record also has no textual evidence header — no host, tool versions, UTC stamp or interpreter path; identity rests entirely on JSON content plus the Git blob |
| D2 | **Minor (substantive)** | Two of the four aggregates are not decision-grade: `mac2` short and long carry `decision_grade: true`, but `a37` short and long carry `decision_grade: false` (both `status: COMPLETE`). Criterion 14 asks only for the seven accuracy checks, which all pass, so the record's `overall: PASS` is correct for its own scope — but a reader could take "four committed fixtures PASS" as decision-grade evidence for all four cells when half of them are explicitly flagged otherwise. The record never surfaces `decision_grade` |
| D3 | Informational | `phase5-results/INDEX.md` row 14 (`:24`) is **accurate** for this artefact — "PRESENT … proper evidence header (JSON with fixture paths, checks, verdicts)" — which makes it the exception among the phase-5 rows. `INDEX.md:5` is still stale ("only `local-evidence.md` and `INDEX.md` committed") and `:69`'s "not a text header but sufficient" phrasing is a softer restatement of the same fact |

None of the notes changes the fact set: size, LF count and hash are exact, both snapshot copies are
byte-identical, the record parses, its four fixtures are criterion 14's four paths with five round docs
each, and re-running the recorded aggregation path reproduces the committed accuracy block for 4/4.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark. Facts came from `stat`, `wc`, `tr`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git rev-parse`, `git log`, `git status`, `ls`, `grep`, `sed`, `.venv/bin/python --version`, a
read-only `json.load` of the record and the four committed aggregates, one read-only `--help`
invocation of `memdio-rs/bench/run_repeats.py`, one intentional failing invocation
(`run_repeats.py aggregate` → exit 2, argument parsing only, no work performed, output outside the
repo in `/tmp/opencode/`), and four read-only calls to the pure function
`run_repeats.aggregate(round_docs)` on already-committed round docs. Caveats: (a) the worktree is shared
and volatile, so HEAD and status are point-in-time; (b) the fixture is tracked and clean, so any later
edit would appear in `git status`; (c) the re-aggregation uses the round docs as they exist today —
they are clean and their mtimes (12:27Z range) precede the fixture, so no drift is expected, and none
was observed.
