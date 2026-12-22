# Review r2 — P7-2 stale-claim/doc-drift sweeper (s40)

**Verdict: CHANGES_REQUESTED**  
**Review date (UTC):** 2026-12-20 · **Developer reviewed:** 49142bfb  
**Work reviewed:** `scripts/doc_drift_sweep.py`, `plans/work-p7-doc-drift-s40.md`  
**Prior review:** `plans/review-p7-doc-drift-s40.md`

Read-only re-review except for this file; JSON, stdout, and isolated fixtures were written only under
`/home/node/tmp/opencode/`. The corrected hash rule, exclusion/census behavior, missing-member process exits,
selftest headline, and cache cleanup pass. Approval is still blocked by a directly reproduced false-clean path:
a failing `find` is treated exactly like an unavailable `find`, so the scan falls back to globbing and returns rc 0.
The required-member early returns also write no requested failure JSON, contrary to the prior required correction
and the new report's claim that those cases demonstrate `scan_complete: False`.

## 1. Exact artifacts and real-corpus result

Hashes stable through **20:33:25Z**:

```text
72dd733d9fef704e2d1adbdc2c5c0c1812f62c2b14396f19222f45bcac788f5f  scripts/doc_drift_sweep.py
cd8219c0728885c56f1a26091287103231dc4aae98c6cd9442e919f9df134149  plans/work-p7-doc-drift-s40.md
```

Independent commands:

```text
20:32:22Z python3 scripts/check_relative_links.py --root . --strict
rc=0; Scanned 7633 Markdown files; OK=556 WARN=0 FAIL=0

20:32:24Z python3 scripts/doc_drift_sweep.py --selftest --root .
rc=0; 33 [PASS] lines, 0 [FAIL] lines, SELFTEST OK footer

20:32:24Z python3 scripts/doc_drift_sweep.py --root . \
  --json /home/node/tmp/opencode/review-p7-drift-r2.json
rc=2; scan_complete=true; scanned=12; expected=12; census_ok=true

20:32:27Z python3 scripts/check_relative_links.py --root . --strict
rc=0; Scanned 7633 Markdown files; OK=556 WARN=0 FAIL=0
```

The independent raw census command returned rc 0 and 11; adding root `NEEDS_USER.md` gives 12. The real JSON says
`exit_code=2`, `find_shell_count=11`, `docs_md=10`, `total_scanned=12`, and `expected_from_find_plus_needs=12`.

### Finding-count drift is explained, not a hidden nondeterminism defect

The current run has **51** findings: DRIFT-STATUS=29, DRIFT-BENCH=16, DRIFT-COUNT=5, DRIFT-HASH-PIN=1. The retained
JSON snapshots explain the requested 49 and the report's 50:

| JSON snapshot | UTC | Findings | Explanation |
|---|---|---:|---|
| r1 review | 20:10:08Z | 49 | before hash-rule repair; STATUS=28, no HASH-PIN |
| developer re-run | 20:28:58Z | 50 | repaired HASH-PIN=1; before P7-3 r2 edit |
| this r2 review | 20:32:24Z | 51 | same plus one STATUS line from P7-3 r2 |

`NEEDS_USER.md` is independently owned by P7-3 and changed at **20:29:22Z**. Its corrected line 13 now contains
`blocked`, adding one DRIFT-STATUS finding. The new DRIFT-HASH-PIN finding is the expected line 4
`HEAD is \`8b052b2\``. Therefore 49 is not a valid frozen current expectation, and the report's 50 is a historical
snapshot rather than the current corpus result. Any post-fix report must use its own fresh count and exact UTC.

## 2. Required change 1 — a failed `find` must not take the unavailable-`find` fallback

`find_corpus_count` now correctly counts output lines instead of parsing a file list as an integer. However, it
returns `None` both when `find` is unavailable and when `find` exits nonzero (`:149-166`). `main` then computes
`census_ok = (from_count is None) or ...` (`:306-307`), making both cases successful and using the in-process glob
fallback. This does **not** propagate a census failure as claimed.

An isolated clean fixture was run with a synthetic `find` on PATH that printed an error and exited **42**. Actual
result:

```text
process rc=0
json_exists=true; exit_code=0; scan_complete=true
find_shell_count=null; census_ok=true; total_findings=0
```

This is precisely a false-clean incomplete scan. A separate synthetic `find` that exited 0 but emitted too few paths
correctly produced rc 1, JSON `exit_code=1`, `scan_complete=false`, and `census_ok=false`; retain that mismatch
behavior.

**Required correction:** represent “tool unavailable” separately from “tool attempted and failed.” Preserve the
documented glob fallback only for genuine unavailability. On nonzero exit, timeout, or execution failure after the
tool is selected, return rc 1, set `scan_complete=false` and `census_ok=false`, emit requested failure JSON where
writable, and expose the error rather than silently substituting a glob count. Add a regression using a fake `find`
that exits nonzero; the existing 33 tests do not cover this path.

## 3. Required change 2 — emit truthful failure JSON for missing required members

All three previously false-clean process exits are now fixed, but the requested JSON contract remains incomplete:

| Isolated fixture | Process result | Requested JSON |
|---|---:|---|
| missing root README.md | **rc 1** | **not created** |
| missing docs/ | **rc 1** | **not created** |
| missing root NEEDS_USER.md | **rc 1** | **not created** |

Each output filename was removed before invocation, so `json_exists=false` is definitive. The early return at
`:289-292` occurs before report construction/writing. This does not satisfy the r1 requirement that every incomplete
scan with a requested, writable JSON path emit `exit_code=1` and `scan_complete=false`.

The report is consequently inaccurate at §3 item 4 and §5: it says these cases demonstrate
`scan_complete: False`, but there is no JSON object on which that value exists. The selftest also cannot establish
that claim: `read_json` returns `None` for these first early-return cases, and its scan-complete assertion is
conditional on a JSON file happening to exist.

**Required correction:** construct and write the failure report for required-member failures (and other early
failures where the requested output is writable), with explicit presence flags, `exit_code=1`, and
`scan_complete=false`. Keep process rc 1. Make the selftest assert the JSON exists and has those values; remove any
old output before each case so stale JSON cannot satisfy a test. Correct the report to describe actual artifacts.

## 4. Prior findings that are CLOSED

### DRIFT-HASH-PIN repaired

The separator is now consumed. A six-rule fixture returned rc 2 with exactly six findings and all six IDs, including
DRIFT-HASH-PIN. The built-in 10 positive and 5 negative pin tests pass. The real sweep detects the current pinned
HEAD line. No change to this repair is requested.

### `tmp*` and named exclusions/census repaired

External clean-base fixtures each placed a `blocked` claim in an excluded Markdown file. Every case returned rc 0,
scanned only the required three base files, and reported `census_ok=true`:

- `docs/tmp/bad.md`
- `docs/tmp-scratch/bad.md`
- `docs/tmp_c4_0/bad.md`
- `docs/plans/bad.md`
- `docs/phase5-results/bad.md`
- `docs/.pytest-tmp/bad.md`

This verifies both pruning and consistent census behavior under an external root whose absolute path itself contains
a `tmp` component. The canonical basename-prune implementation is correct for these cases.

### Basic exit contract and determinism retained

A complete clean fixture returned rc 0 with JSON `scan_complete=true`; a fixture containing `blocked` returned rc 2
with one finding. An immediate repeat produced equal parsed findings arrays. Invalid UTF-8 returned rc 1 with JSON
`exit_code=1` and `scan_complete=false`. Wrong-count census behavior also fails closed as noted above.

### Generated cache/scope closed

`scripts/__pycache__/doc_drift_sweep.cpython-311.pyc` is absent and no `doc_drift_sweep*.pyc` exists under
`scripts/__pycache__`. The P7-2 correction stream changed only its script and report. The concurrent P7-3
`NEEDS_USER.md` edit is separately owned and is not attributed to P7-2. No tracked source file was edited.

## 5. Report evidence and hygiene

The report's command shapes, selftest count, 20:28:58Z JSON count of 50, rule distribution, handoff note, and cache
cleanup statement are supported. However, §4 records every command time as **`2026-12-20T20:3xZ`**. A range/placeholder
is not an exact command UTC, and the report should not present it as one. In the final regeneration, replace the
placeholders with actual captured UTCs and update the real-corpus count to that run's result rather than forcing 49,
50, or 51.

Fresh final checks at **20:33:25Z**:

```text
python3 scripts/check_relative_links.py --root . --strict
rc=0; Scanned 7633 Markdown files; OK=556 WARN=0 FAIL=0

git diff --check
rc=0
```

`git diff --check` also returned rc 0 at 20:31:40Z and 20:33:00Z. `docs/release/` was not created and no C7
execution, source remediation, release operation, or user-only action is requested.

## 6. Independent evidence ledger

| Probe | UTC | rc | Result |
|---|---|---:|---|
| selftest | 20:32:24Z | 0 | 33 PASS / 0 FAIL; missing find-failure/early-JSON coverage |
| real sweep | 20:32:24Z | 2 | complete, 51 findings, 12==12 census |
| strict gate before/after | 20:32:22Z / 20:32:27Z | 0 / 0 | OK=556 WARN=0 FAIL=0 both |
| clean / findings / repeat fixtures | 20:32–20:33Z | 0 / 2 / 2 | deterministic basic contract |
| three missing required members | 20:32–20:33Z | 1 each | exits fixed; requested JSON absent |
| six exclusion fixtures | 20:32–20:33Z | 0 each | scanned=3, census=true, claim excluded |
| six-rule positive fixture | 20:32–20:33Z | 2 | all six IDs; hash rule closed |
| wrong successful census | 20:32–20:33Z | 1 | incomplete JSON correctly emitted |
| **failing find exit 42** | 20:32–20:33Z | **0** | **false clean; scan_complete=true** |
| invalid UTF-8 | 20:32–20:33Z | 1 | incomplete JSON correctly emitted |
| final strict gate / diff-check | 20:33:25Z | 0 / 0 | green / clean |

## Final decision

**CHANGES_REQUESTED.** Close the remaining false-clean census path by distinguishing failed `find` execution from
unavailability, and emit/assert truthful rc-1 JSON for missing required members. Regenerate the report with exact
UTCs and fresh corpus results. The hash-pin rule, `tmp*`/named exclusions, ordinary 0/1/2 behavior, determinism,
cache cleanup, ownership handoff, and strict/diff gates pass and need no rework.
