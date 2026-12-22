# Review r3 — P7-2 stale-claim/doc-drift sweeper (s40)

**Verdict: CHANGES_REQUESTED**  
**Review date (UTC):** 2026-12-20 · **Developer reviewed:** 49142bfb  
**Work reviewed:** `scripts/doc_drift_sweep.py`, `plans/work-p7-doc-drift-s40.md`  
**Prior review:** `plans/review-p7-doc-drift-s40-r2.md`

Read-only re-review except for this file; JSON, stdout, and isolated fixtures were written only under
`/home/node/tmp/opencode/`. Both r2 functional findings are closed when `--json` is supplied: failed `find` no longer
falls back to a false-clean result, and all early missing-member/root failures emit truthful incomplete JSON. The
real corpus, exclusions, rules, determinism, selftest, cache cleanup, and gates pass. Three narrow issues remain:
early failures without the optional `--json` now crash with `TypeError`, failed-`find` stdout falsely claims a glob
fallback, and the report still uses placeholder rather than exact command UTCs.

## 1. Exact artifacts and real-corpus evidence PASS

Hashes stable through **20:47:38Z**:

```text
fceaa9b5e178aa5ccc51ecdbec9fa59735b9fcd99a0d6cc81756fa0d69e15208  scripts/doc_drift_sweep.py
90f36ea1b2d03b7f5a21ef27a9ccbe2b961004a63ba27fd9e28b803868b485b7  plans/work-p7-doc-drift-s40.md
```

Independent commands:

```text
20:46:47Z python3 scripts/check_relative_links.py --root . --strict
rc=0; Scanned 7637 Markdown files; OK=556 WARN=0 FAIL=0

20:46Z python3 scripts/doc_drift_sweep.py --selftest --root .
rc=0; 60 [PASS] lines, 0 [FAIL] lines, SELFTEST OK footer

20:46:50Z python3 scripts/doc_drift_sweep.py --root . \
  --json /home/node/tmp/opencode/review-p7-drift-r3.json
rc=2; exit_code=2; scan_complete=true; findings=51

20:46:52Z python3 scripts/check_relative_links.py --root . --strict
rc=0; Scanned 7637 Markdown files; OK=556 WARN=0 FAIL=0
```

Real JSON census: `find_status=succeeded`, `find_shell_count=11`, `docs_md=10`, `total_scanned=12`,
`expected_from_find_plus_needs=12`, `census_ok=true`. Independent raw `find ... | wc -l` returned rc 0 and 11;
adding NEEDS_USER gives 12. Findings remain DRIFT-STATUS=29, DRIFT-BENCH=16, DRIFT-COUNT=5, DRIFT-HASH-PIN=1.
The report's current count of 51 and its explanation of the earlier 49/50 snapshots are accurate.

## 2. R2 required change 1 — failed `find` is now fail-closed CLOSED

`FIND_FAILED` is distinct from `None`; nonzero exit, timeout, and execution errors produce the sentinel, while only
genuine unavailability permits the glob fallback. The main census calculation sets `census_ok=false` for the
sentinel and the normal JSON carries `find_status="failed"`, `exit_code=1`, and `scan_complete=false`.

An independent fake `find` exiting **42** on a clean fixture produced:

```text
process rc=1; JSON exists=true
exit_code=1; scan_complete=false; census_ok=false; find_status=failed
```

A separate successful `find` emitting too few paths also returned rc 1 with `scan_complete=false`,
`census_ok=false`, and `find_status=succeeded`. Conversely, an actually unavailable `find` used the documented glob
fallback and returned clean rc 0 with `find_status=unavailable`. These distinguish all three intended states.

The old false-clean rc 0 is closed. Only the misleading stdout wording in required correction 2 below remains.

## 3. R2 required change 2 — requested early-failure JSON CLOSED

With a fresh JSON path removed before each invocation, independent fixtures produced:

| Failure | Process | JSON evidence |
|---|---:|---|
| missing README.md | rc 1 | exists; exit_code=1; scan_complete=false; census_ok=false; error present |
| missing docs/ | rc 1 | same truthful incomplete report |
| missing NEEDS_USER.md | rc 1 | same truthful incomplete report |
| missing root | rc 1 | same truthful incomplete report |

The reports have the correct presence flags and explicit error strings. The previous `json_exists=false` defect is
closed. Unwritable-output behavior still returns rc 1, and invalid UTF-8 still returns rc 1 with
`scan_complete=false`.

## 4. Required correction 1 — preserve the optional `--json` CLI on early failures

`--json` is optional, but the missing-root, missing-member, and empty-corpus branches call
`_write_json_report(args.json_out, rep)` unconditionally (`:375`, `:396`, `:405`). When the option is omitted,
`args.json_out` is `None`; `open(None, "w")` raises **TypeError**, which `_write_json_report` does not catch.

Independent no-JSON probes showed:

```text
missing README.md, no --json:
  process rc=1
  stderr ends: TypeError: expected str, bytes or os.PathLike object, not NoneType

missing root, no --json:
  process rc=1
  same TypeError traceback
```

Although the process happens to exit 1, this is an unhandled CLI crash rather than the intended clean error return,
and the 60-test suite misses it because every early-failure selftest supplies a JSON path.

**Required correction:** guard early JSON writes with `if args.json_out:` (or equivalent), retaining rc 1 and the
normal stderr error without traceback when no output was requested. Continue returning rc 1 if a requested JSON is
unwritable. Add missing-member and missing-root selftests **without** `--json` that assert rc 1, no traceback, and
the intended error message. Keep all new with-JSON assertions passing.

## 5. Required correction 2 — remove the false failed-`find` fallback message

On the synthetic exit-42 path, stdout currently prints:

```text
expected (...): find failed (status=failed); glob fallback
```

No glob fallback is used: the run correctly fails rc 1 with `census_ok=false`. This message contradicts the actual
control flow and the report's explanation that only genuine unavailability permits fallback.

**Required correction:** change `_expected_disp`'s failed branch to say that the census failed and no glob fallback
was used (or simply `find failed; scan incomplete`). Reserve the words `glob fallback` for the unavailable branch.
Add a stdout assertion to the exit-42 selftest so the misleading text cannot regress.

## 6. Required correction 3 — replace placeholder UTCs with captured times

R2 required exact command UTCs. The regenerated report still contains:

```text
2026-12-20T20:39:4xZ  --selftest
2026-12-20T20:39:3xZ  strict gate BEFORE
2026-12-20T20:39:3xZ  real sweep
2026-12-20T20:39:3xZ  strict gate AFTER
2026-12-20T20:39:3xZ  git diff --check
```

These are placeholders/ranges, not exact timestamps, despite §6 saying the report uses its own fresh count and UTC.
The command results themselves are supported, but their evidence times are not recorded as required.

**Required correction:** after the code/diagnostic fixes, rerun the commands and record actual captured UTC values
(no `x` placeholders), updating the selftest count, real finding count, and JSON path/snapshot to that final run.
Do not force the count to remain 51 if the independently owned corpus changes again.

## 7. Regression coverage that continues to PASS

- Clean complete fixture: rc 0, complete JSON, zero findings.
- Findings fixture and immediate repeat: rc 2 both times; parsed findings arrays equal.
- All six exclusions (`tmp`, `tmp-scratch`, `tmp_c4_0`, `plans`, `phase5-results`, `.pytest-tmp`): rc 0,
  scanned=3, census_ok=true; the excluded `blocked` claim is not scanned.
- Six-rule positive fixture: rc 2, six findings, all six IDs including DRIFT-HASH-PIN.
- Invalid UTF-8: rc 1, scan_complete=false.
- Wrong successful census: rc 1, census_ok=false.
- Failed find: rc 1 as above; genuinely unavailable find: documented clean fallback.
- `scripts/__pycache__/doc_drift_sweep.cpython-311.pyc` and other `doc_drift_sweep*.pyc` are absent.
- Only the script and report changed in this P7-2 correction stream; concurrent census/review artifacts are separate.

## 8. Gates, scope, and evidence ledger

Fresh final checks at **20:47:38Z**:

```text
python3 scripts/check_relative_links.py --root . --strict
rc=0; Scanned 7637 Markdown files; OK=556 WARN=0 FAIL=0

git diff --check
rc=0
```

`git diff --check` also returned rc 0 at 20:45:57Z. No tracked source file was edited, `docs/release/` was not
created, and no C7 execution, release operation, deletion, or user-only action is requested.

| Probe | UTC | rc | Result |
|---|---|---:|---|
| selftest | 20:46Z | 0 | 60 PASS / 0 FAIL; no-JSON early paths absent |
| real sweep | 20:46:50Z | 2 | 51 findings, complete, 12==12 |
| strict gate before/after | 20:46:47Z / 20:46:52Z | 0 / 0 | OK=556 WARN=0 FAIL=0 |
| missing members/root with JSON | 20:46–20:47Z | 1 each | truthful failure JSON; r2 closed |
| fake find exit 42 | 20:46–20:47Z | 1 | fail-closed JSON; false fallback text on stdout |
| find unavailable / wrong count | 20:46–20:47Z | 0 / 1 | correct fallback / mismatch behavior |
| missing member/root without JSON | 20:46–20:47Z | 1 each | **unhandled TypeError traceback** |
| exclusions / six rules / repeat | 20:46–20:47Z | 0 / 2 / 2 | all pass; deterministic |
| final strict gate / diff-check | 20:47:38Z | 0 / 0 | green / clean |

A `memdio search` attempt at review start returned `database is locked`; direct repository and fixture evidence was
used and no memory result was relied upon.

## Final decision

**CHANGES_REQUESTED**, narrowly. Both r2 findings are functionally resolved under `--json`, and no rework is needed
for the hash rule, exclusions, census logic, determinism, real findings, or cache cleanup. Before approval: preserve
clean rc-1 behavior without `--json`, remove the false failed-`find` “glob fallback” message with regression tests,
and regenerate the report using exact command UTCs and fresh results.
