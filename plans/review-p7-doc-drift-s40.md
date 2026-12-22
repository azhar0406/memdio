# Review — P7-2 stale-claim/doc-drift sweeper (s40)

**Verdict: CHANGES_REQUESTED**  
**Review date (UTC):** 2026-12-20 · **Developer reviewed:** 49142bfb  
**Work reviewed:** `scripts/doc_drift_sweep.py`, `plans/work-p7-doc-drift-s40.md`  
**Authority:** APPROVED Phase 7 plan, chunk P7-2

Read-only review except for this file; JSON, stdout captures, and isolated fixtures were written only under
`/home/node/tmp/opencode/`. The real-corpus headline reproduces exactly: rc 2, 49 findings, 12==12 census, and green
strict gates. The implementation nevertheless fails closedness and rule-coverage acceptance on isolated inputs:
missing required corpus members return a false-clean rc 0, `tmp*` handling is broken, and the git-hash rule cannot
match its documented normal forms. A task-created ignored bytecode cache also contradicts the two-file scope claim.

## 1. Real-corpus execution and report evidence PASS

Reviewed hashes, stable through 20:12:30Z:

```text
09ff7f66411388c7590f92e3d0dec49685a8e487813f81038efe055a3d3e6618  scripts/doc_drift_sweep.py
59ea02a0643b91b723141a11f070bf0517529ac915a8fae51da8ac662572f07d  plans/work-p7-doc-drift-s40.md
```

Independent commands and results:

```text
20:10:06Z python3 scripts/check_relative_links.py --root . --strict
rc=0; Scanned 7628 Markdown files; OK=556 WARN=0 FAIL=0

20:10:08Z python3 scripts/doc_drift_sweep.py --root . \
  --json /home/node/tmp/opencode/review-p7-drift.json
rc=2

20:10:10Z python3 scripts/check_relative_links.py --root . --strict
rc=0; Scanned 7628 Markdown files; OK=556 WARN=0 FAIL=0
```

The JSON agrees with the process exit and report:

```text
exit_code=2; scan_complete=true
summary.total_findings=49; files_with_findings=12; has_stale_claims=true
by_rule: DRIFT-STATUS=28, DRIFT-BENCH=16, DRIFT-COUNT=5
census: docs_md=10, find_shell_count=11, needs_user_present=true,
        total_scanned=12, expected_from_find_plus_needs=12, census_ok=true
```

Independent `find README.md docs -name '*.md' | wc -l` returned rc 0 and **11**; adding root `NEEDS_USER.md` gives
**12**. All 12 corpus files have findings, and the JSON paths are exactly README, NEEDS_USER, and the ten docs
Markdown files. The report's six rules, JSON schema, command, ownership-handoff note, and no-C7-execution statement
are present and clear. It correctly says findings are claim-like review candidates, not automatic truth judgments.

### Concurrent P7-3 rewrite assessed

`NEEDS_USER.md` changed from its old mtime to **20:08:44Z**, between the developer run and this review. That is the
independently owned P7-3 file, not a P7-2 source edit. The 20:10 review run still returned 49 findings with the same
28/16/5 rule totals and six NEEDS_USER findings, but six old NEEDS_USER finding rows were replaced by six new ones.
Therefore the current 49-count agreement is genuine, not evidence that the file stayed unchanged. The report's old
C5/C6 examples are historical to its earlier run; any post-fix report must be regenerated against the then-current
corpus rather than freezing the number 49 as a requirement.

## 2. Required change 1 — missing required corpus members must fail closed

The exact corpus requires root `README.md`, `docs/**/*.md`, and root `NEEDS_USER.md`. `main` currently fails only
when the root is missing or the entire corpus is empty. It does not require any individual corpus member to exist.
`find_corpus_count` also runs `find ... 2>/dev/null | wc -l`: the pipeline returns wc's rc 0 even when `find` reports
a missing path, hiding the failure.

Isolated external fixtures produced:

| Fixture | Expected for exact-corpus/fail-closed contract | Actual |
|---|---|---|
| missing root `README.md`, docs and NEEDS_USER present | rc 1 incomplete | **rc 0**, `scan_complete=true`, 0 findings |
| missing `docs/`, README and NEEDS_USER present | rc 1 incomplete | **rc 0**, `scan_complete=true`, 0 findings |
| missing root `NEEDS_USER.md`, README/docs present | rc 1 incomplete | **rc 0**, `scan_complete=true`, 0 findings |

These are false-clean results: an incomplete scan is reported as clean. Require README, the docs directory, and
NEEDS_USER explicitly, and propagate `find` failures rather than wc's success. On every incomplete scan, return rc 1
and make any requested JSON say `exit_code=1`, `scan_complete=false`; never emit a clean rc 0. Add regression tests
for each missing member. The existing missing-root, invalid-UTF-8, and unwritable-JSON rc 1 behavior is correct and
should be retained.

## 3. Required change 2 — implement `tmp*` and make census/exclusions consistent

`EXCLUDED_GLOBS` is `("tmp",)`, while the documentation says `tmp*`. `fnmatch(part, "tmp")` matches only the exact
component `tmp`, not `tmp-scratch`, `tmp_c4_0`, or other prefixed names.

External fixtures demonstrated two distinct failures:

| Fixture containing a `blocked` finding | Actual | Contract problem |
|---|---|---|
| `docs/tmp-scratch/bad.md` | **rc 2**, scanned=4, finding included | `tmp*` file was not excluded |
| `docs/tmp/bad.md` | **rc 1**, `census_ok=false` | File was excluded from corpus but still counted by raw `find`, so a valid excluded file makes the scan incomplete |

Use the documented `tmp*` pattern and make the census enumerator apply exactly the same exclusion semantics as the
corpus builder. Excluded files must neither be scanned nor cause a spurious census failure. Add nested
`docs/tmp`, `docs/tmp-*`, `docs/plans`, `docs/phase5-results`, and `docs/.pytest-tmp` fixtures, plus a root outside
`/tmp/...` checkout-name test to preserve the correct relative-path guard. The real repository's 12==12 result must
continue to hold when no additional excluded docs files exist.

## 4. Required change 3 — repair and test the dead git-hash rule

`DRIFT-HASH-PIN` uses lookaheads for `:`, `=`, whitespace, or ` is ` but never consumes the delimiter before trying
to match the hex digest. Direct probes against the unchanged rule all returned false:

```text
HEAD=abcdef       False
HEAD:abcdef       False
HEAD is abcdef    False
commit abcdef     False
rev:abcdef        False
hash abcdef       False
```

A six-rule fixture containing one intended example per rule returned rc 2 with only **five** rule IDs;
`DRIFT-HASH-PIN` was the missing ID. This is not merely a theoretical recall limitation. Current
`NEEDS_USER.md:4` says `HEAD is \`8b052b2\``, an intended pinned-HEAD claim, yet the real sweep reports zero
hash-pin findings. The report's broad statement that the corpus has no pinned SHAs is therefore not reliable after
the P7-3 rewrite.

Consume the separator and optional Markdown quote correctly, and add positive tests for `HEAD=`, `HEAD:`, `HEAD is`,
`commit`, `sha`, `rev`, and `hash` forms with both 6- and 40-hex values, plus negative non-hex/non-pin controls.
Regenerate the real JSON/report after the fix; the finding total may increase and must not be forced to remain 49.
The other five rules matched their constructed positive examples.

## 5. Required change 4 — reconcile the generated cache and report-only scope

The two owned deliverables have stable hashes and no existing tracked source/docs file was modified by P7-2. However,
filesystem birth evidence shows an additional ignored file created during the task, before this review began:

```text
scripts/__pycache__/doc_drift_sweep.cpython-311.pyc
birth=2026-12-20 20:02:32.131645109 +0000
script mtime=20:02:24Z; report birth=20:04:29Z; review started=20:08:44Z
git status --ignored: !! scripts/__pycache__/
```

Thus “only these two created” is not literally true at filesystem scope. Resolve disposition of this task-created
bytecode through the authorized generated-artifact cleanup path, without touching unrelated caches or performing a
general deletion, and correct the report's scope statement. Use `PYTHONDONTWRITEBYTECODE=1` for future module-import
tests so the artifact is not recreated. Concurrent P7-1's plan and P7-3's NEEDS_USER rewrite are separately owned
and are not attributed to P7-2.

`docs/release/` remains absent. The script and JSON runs do not edit corpus content. `git diff --check` returned rc 0
at 20:08:44Z, 20:10Z, 20:11Z, and 20:12:30Z; a final strict gate at 20:12:30Z also returned rc 0 with
`OK=556 WARN=0 FAIL=0`.

## 6. Contract tests that PASS and must be retained

All fixtures were outside the repository under `/home/node/tmp/opencode/review-p7-fixtures/`:

| Probe | Actual PASS result |
|---|---|
| complete clean fixture (README + docs/a.md + NEEDS_USER) | rc 0, scan_complete=true, findings=0 |
| same fixture plus `docs/b.md` containing `blocked` | rc 2, scan_complete=true, findings=1, JSON exit=2 |
| immediate repeat of findings fixture | findings arrays byte-equivalent after parsing; deterministic |
| invalid UTF-8 docs file | rc 1, scan_complete=false, JSON exit=1 |
| nonexistent root | rc 1 with corpus-root error |
| unwritable JSON parent | rc 1 with output-write error |
| version/manifest/status/count/benchmark positive examples | corresponding five rules match |

These demonstrate the basic 0/1/2 mechanism and deterministic output, but do not cure the false-clean and exclusion
cases above.

## 7. Independent evidence ledger

| Probe | UTC | rc | Result |
|---|---|---:|---|
| real drift command with required JSON path | 20:10:08Z | 2 | complete, 49 findings, 28/16/5 by rule |
| independent find census | 20:10Z | 0 | 11 + NEEDS_USER = 12; JSON 12==12 |
| strict gate before/after real sweep | 20:10:06Z / 20:10:10Z | 0 / 0 | OK=556 WARN=0 FAIL=0 both |
| clean/findings/repeat fixtures | 20:10–20:11Z | 0 / 2 / 2 | basic contract and determinism pass |
| missing README/docs/NEEDS_USER fixtures | 20:10–20:12Z | **0 each** | required rc 1; false-clean defect reproduced |
| `tmp-scratch` / exact `tmp` fixtures | 20:10–20:11Z | **2 / 1** | exclusion and census defects reproduced |
| six-rule positive fixture | 20:10–20:11Z | 2 | only five IDs; DRIFT-HASH-PIN absent |
| invalid UTF-8 / missing root / unwritable JSON | 20:10–20:11Z | 1 each | fail-closed behavior passes |
| final strict gate | 20:12:30Z | 0 | 7,628 files; OK=556 WARN=0 FAIL=0 |
| `git diff --check` | through 20:12:30Z | 0 | clean |

## Final decision

**CHANGES_REQUESTED.** The real 49-finding run, census, strict gates, ownership handoff, and basic exit-code behavior
are truthful, but the tool is not yet fail-closed or contract-complete. Require all four fixes above: fail on every
missing required corpus member, implement `tmp*` with consistent census exclusions, repair/test DRIFT-HASH-PIN, and
resolve/report the generated bytecode cache. Re-run the real corpus and update the report/JSON counts and UTCs after
the fixes. No docs content remediation, C7 execution, or user-only action is requested.
