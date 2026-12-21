# Review r4 — P7-2 stale-claim/doc-drift sweeper (s40)

**Verdict: APPROVED**  
**Review date (UTC):** 2026-12-20 · **Developer reviewed:** 49142bfb  
**Work reviewed:** `scripts/doc_drift_sweep.py`, `plans/work-p7-doc-drift-s40.md`  
**Prior review:** `plans/review-p7-doc-drift-s40-r3.md`

Read-only re-review except for this file; JSON, stdout, and isolated fixtures were written only under
`/home/node/tmp/opencode/`. All three r3 findings are closed. Early failures without `--json` now return clean rc 1
errors without traceback, failed-`find` stdout correctly says no fallback was used, and the report has exact numeric
UTCs with fresh results. All prior fail-closed, census, exclusion, rule, determinism, cache, ownership, and gate
checks continue to pass. No further changes are required.

## 1. Exact artifacts and real-corpus result PASS

Hashes stable through **20:59:26Z**:

```text
5132e9288621feb90afa635448812f530ee92297ebc37bffd2a8c660e1b36b48  scripts/doc_drift_sweep.py
5ca2f5331b464187de628f02ae0e6456a9a299d9c8665abef30dbe14f7864abe  plans/work-p7-doc-drift-s40.md
```

Independent commands:

```text
20:58:39Z python3 scripts/check_relative_links.py --root . --strict
rc=0; Scanned 7639 Markdown files; OK=556 WARN=0 FAIL=0

20:58Z python3 scripts/doc_drift_sweep.py --selftest --root .
rc=0; 73 [PASS] lines, 0 [FAIL] lines, SELFTEST OK footer

20:58:41Z python3 scripts/doc_drift_sweep.py --root . \
  --json /home/node/tmp/opencode/review-p7-drift-r4.json
rc=2; exit_code=2; scan_complete=true; findings=51

20:58:43Z python3 scripts/check_relative_links.py --root . --strict
rc=0; Scanned 7639 Markdown files; OK=556 WARN=0 FAIL=0
```

Real JSON census: `find_status=succeeded`, `find_shell_count=11`, `docs_md=10`, `total_scanned=12`,
`expected_from_find_plus_needs=12`, `census_ok=true`. Independent raw `find ... | wc -l` returned rc 0 and 11;
adding root NEEDS_USER gives 12. Rule totals are DRIFT-STATUS=29, DRIFT-BENCH=16, DRIFT-COUNT=5,
DRIFT-HASH-PIN=1. The report's 51-finding result and historical 49/50 explanation remain accurate.

## 2. R3 correction 1 — optional `--json` CLOSED

Every early fail-closed branch now guards writing with `if args.json_out:`. Independent no-JSON probes produced:

| Failure | Process rc | Traceback / TypeError | Intended stderr |
|---|---:|---|---|
| missing README.md | 1 | absent / absent | required-member ERROR present |
| missing docs/ | 1 | absent / absent | required-member ERROR present |
| missing NEEDS_USER.md | 1 | absent / absent | required-member ERROR present |
| missing root | 1 | absent / absent | corpus-root ERROR present |

A separate missing-member run **with** `--json` still returned rc 1 and wrote `exit_code=1`,
`scan_complete=false`, `census_ok=false`, and an error. Thus the fix preserves both sides of the contract: no output
path means a clean error return, while a requested writable path receives truthful failure JSON. The 73-test suite
includes dedicated no-JSON coverage, and independent probes confirm it.

## 3. R3 correction 2 — failed-`find` diagnostic CLOSED

A synthetic `find` exiting **42** on a clean fixture produced:

```text
process rc=1; JSON exit_code=1; scan_complete=false
census_ok=false; find_status=failed
stdout contains "no fallback used" = true
stdout contains "glob fallback" = false
```

This now agrees with actual control flow. A genuinely unavailable `find` still uses the documented glob fallback and
returned clean rc 0 with `find_status=unavailable`. A successful `find` emitting too few paths returned rc 1 with
`scan_complete=false` and `census_ok=false`. All three census states remain correctly distinguished.

## 4. R3 correction 3 — exact UTCs and fresh report CLOSED

The report now records numeric timestamps `20:54:45Z`, `20:54:47Z`, and `20:54:50Z` for selftest/gates, real sweep,
and diff-check. An independent placeholder search for `xZ`/partial-time forms returned no matches (expected
no-match rc 1). The report contains the same 51 findings, 12==12 census, and 73/73 selftest result independently
reproduced here.

The retained developer JSON at `/home/node/tmp/opencode/p7-drift-r3.json` was created at 20:54:07Z and later
regenerated at **20:57:10Z**, after the report's 20:57:07Z mtime. Its current `generated_utc` therefore refers to a
later same-result regeneration, not the exact 20:54:47Z invocation documented in the report. It still says rc 2,
51 findings, complete scan, and find count 11, and this review's separate 20:58:41Z run again reproduced those
values. The later overwrite does not falsify the earlier command record and needs no further edit.

## 5. Prior regression checks remain PASS

- Complete clean fixture behavior remains rc 0; findings fixtures remain rc 2.
- Two runs of the six-rule fixture returned rc 2, all six rule IDs, and identical parsed findings arrays.
- All six exclusion fixtures (`tmp`, `tmp-scratch`, `tmp_c4_0`, `plans`, `phase5-results`, `.pytest-tmp`)
  returned rc 0, scanned=3, census_ok=true, and zero findings; the excluded `blocked` claims were not scanned.
- Missing-member/root JSON, failed-`find` JSON, wrong-census failure, and unavailable-`find` fallback all behave as
  specified above.
- `scripts/__pycache__/doc_drift_sweep.cpython-311.pyc` and other `doc_drift_sweep*.pyc` are absent.
- Narrow filesystem probes around the two correction mtimes found only `scripts/doc_drift_sweep.py` and
  `plans/work-p7-doc-drift-s40.md`, respectively. Concurrent census/review artifacts belong to other streams.
- No tracked source file was edited, and no C7 execution, docs/release creation, deletion, release operation, or
  user-only action occurred.

## 6. Gates and independent evidence ledger

Fresh final checks at **20:59:26Z**:

```text
python3 scripts/check_relative_links.py --root . --strict
rc=0; Scanned 7639 Markdown files; OK=556 WARN=0 FAIL=0

git diff --check
rc=0
```

`git diff --check` also returned rc 0 at 20:57:35Z and after the fixture probes.

| Probe | UTC | rc | Result |
|---|---|---:|---|
| selftest | 20:58Z | 0 | 73 PASS / 0 FAIL |
| real sweep | 20:58:41Z | 2 | 51 findings, complete, 12==12 |
| strict gate before/after | 20:58:39Z / 20:58:43Z | 0 / 0 | OK=556 WARN=0 FAIL=0 |
| four early failures without JSON | 20:58–20:59Z | 1 each | intended errors; no traceback/TypeError |
| missing member with JSON | 20:58–20:59Z | 1 | truthful incomplete JSON |
| fake find exit 42 | 20:58–20:59Z | 1 | fail closed; no-fallback text correct |
| unavailable find / wrong census | 20:58–20:59Z | 0 / 1 | correct fallback / failure |
| six exclusions / six rules / repeat | 20:58–20:59Z | 0 / 2 / 2 | all pass; deterministic |
| report placeholder search | 20:59Z | 1 (no match) | exact numeric UTCs present |
| final strict gate / diff-check | 20:59:26Z | 0 / 0 | green / clean |

## Final decision

**APPROVED.** All r1–r3 required corrections are closed and independently verified. The sweeper now honors the
0/1/2 exit contract, fails closed on incomplete corpus/census cases, keeps `--json` optional without crashes,
reports fallback behavior truthfully, scans the exact corpus with consistent exclusions/census, and produces
deterministic findings. The report and hygiene evidence are acceptable; no C7 or user-only authorization is implied.
