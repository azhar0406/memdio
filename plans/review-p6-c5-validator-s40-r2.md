# Independent re-review — Phase 6 C5 validator (s40, revision 2)

**Verdict: CHANGES_REQUESTED**  
**Date:** 2026-12-20  
**Developer reviewed:** terminal `3c0b5996`  
**Artifacts reviewed:**

- `plans/phase6-c5-validator/validator.py`
- `plans/phase6-c5-validator/tests/run_tests.py`
- `plans/phase6-c5-validator/tests/build_fixtures.py`
- `plans/phase6-c5-validator/tests/fixtures/` and submitted result records
- `plans/work-p6-c5-validator-s40.md`
- R1 findings: `plans/review-p6-c5-validator-s40.md`

Revision 2 contains real improvements: missing file-like inputs now produce defined errors, the real
160-row frozen table can be parsed, legal spaces and duplicate rows receive coverage, V3 rejects an
absent destination, R1/R2/R3/R4 and image fixtures exist, malformed JSON maps to exit 2, and the live
preflight is truthfully blocked without the former three PASS-by-skip labels.

Nevertheless, **none of the eight R1 correction groups is fully closed**. Independent probes still
produce false PASS results in V1, V2, V4, V6, and V7; V5 cannot consume the pinned checker's actual
JSON; the real prep rewrite table cannot be parsed; and the 50/50 runner accepts incidental exceptions
and wrong nonzero exits as successful negative tests. C5 precondition 1 and overall C5 therefore remain
**BLOCKED**.

This review was read-only in the repository except for this new output file. Tests and generated
fixtures were run only in an external byte-identical copy under `/home/node/tmp/opencode/` because the
submitted runner rewrites its fixtures and result files.

## 1. Reviewed identity and test reproduction

Hashes at 2026-12-20T11:55:33Z:

```text
13d9bbab2af99af9c8f866ac5aed5a49be3ae46e6a8ed879d291456f6be287e3  validator.py
a0bd2cb0d76547994329e7b6faff7cabe75748fd66f171275bc88262327ddac4  tests/run_tests.py
1af6de42c43cb5faeaba52b48e0ba888bcec1bcd3838f3a645401bb5a2072c67  tests/build_fixtures.py
4955388fd1498421ea1e9f55f53858672e471489e0879b2bd708f849d44ea505  tests/results-s40.json
6ac16689b2b8b8a4b5596762ced7ee421bcd3646d7274c3017c71ba021bc6785  tests/results-s40.md
6ef91e251828e0a8627e334d33ae7d8c872e4c1b88d029fb88c9007ffc9701d1  work-p6-c5-validator-s40.md
322108d467e7fdacb4ffbed86430750059c803c79061495d96f5c1e316079541  review-p6-c5-validator-s40.md
```

The external copy's three implementation files hashed identically to the reviewed repository files.
The requested test command was run from that copy:

```text
$ cd /home/node/tmp/opencode/review-c5-validator-r2/run
$ python3 plans/phase6-c5-validator/tests/run_tests.py
Total: 50  Passed: 49  Failed: 1
  FAIL: V2-clean-match (exit=2)
exit_code=1
```

That fixture is not Git-independent: `git status` searches parent directories. After initializing Git
metadata only in the external run root, the same copied test command reproduced the submitted total:

```text
$ git init -q
external_git_init_rc=0
$ python3 plans/phase6-c5-validator/tests/run_tests.py
Total: 50  Passed: 50  Failed: 0
All tests PASSED
exit_code=0
cli_cases=11  direct_cases=39
```

Thus 50/50 is reproducible only with an undocumented surrounding Git worktree; it is not a hermetic
fixture result. The repository's submitted result files were not rewritten. Their before/after hashes
remained `4955388f...` and `6ac16689...` respectively. External compilation also passed:

```text
$ python3 -m py_compile <external-copy>/validator.py \
    <external-copy>/tests/run_tests.py <external-copy>/tests/build_fixtures.py
external_py_compile_rc=0  stderr_lines=0
```

## 2. Eight-group acceptance matrix

| R1 correction group | R2 result | Decisive evidence |
|---|---|---|
| 1. Mandatory mode inputs; no PASS-by-skip | **NOT CLOSED** | V1 without root/date and V2 without root pass; no explicit lifecycle modes |
| 2. Real prep grammar and complete V1 | **NOT CLOSED** | 160 frozen rows parse, but phase-A tracking/collision/protected/C2 checks are absent |
| 3. V2 five-source/per-row reconciliation | **NOT CLOSED** | Two-column log without root exits 0; Git rename set is computed but unused |
| 4. Complete V3/V4 and every rewrite class/kind | **NOT CLOSED** | Submitted table self-approves; old target elsewhere passes; real prep rewrite parse fails |
| 5. Complete V5 identities/schema/fail-closed evidence | **NOT CLOSED** | Real checker JSON rejected; unchanged warning passes absolute gate |
| 6. V6 operations/content/dates/links | **NOT CLOSED** | Dummy decision/date and no actual operation rows exit 0 |
| 7. Full V7 tree hygiene | **NOT CLOSED** | Unapproved untracked extra exits 0 when approved list is omitted |
| 8. Real exit evidence and complete condition matrix | **NOT CLOSED** | 11 CLI cases, not 12; any nonzero/exception satisfies negatives; required fixtures absent |

The following sections state both the independent reproductions and every correction still required.

## 3. Group 1 — mandatory inputs and lifecycle modes: NOT CLOSED

The CLI now rejects a completely empty full-suite invocation and missing V1 frozen table, V2 execution
log, V3/V4 root, V5 JSON, V6 summary, and V7 root/protected list. Those are verified improvements.
However, there are still no explicit preflight and post-move modes, and inputs essential to a selected
predicate remain optional.

Using the external validator (`$V`) and generated fixtures (`$FX`), the probe harness invoked these CLI
arguments and observed:

```text
$ python3 "$V" --validators V1 \
    --manifest "$FX/v1_wrong_date/manifest.txt" \
    --frozen-table "$FX/v1_wrong_date/frozen_table.md"
V1 PASS: 1 manifest rows match frozen table exactly
RESULT: PASS  pass=1 fail=0 error=0
exit_code=0
```

The manifest date is `1999-01-01`; with neither `--expected-date` nor `--root`, neither execution-day
nor current-source validation occurs. V2 is more direct:

```text
$ python3 "$V" --validators V2 --manifest "$FX/clean/manifest.txt" \
    --exec-log <two-column-source-destination-log>
V2 PASS: manifest set == exec log set (2 moves), filesystem verified
RESULT: PASS  pass=1 fail=0 error=0
exit_code=0
```

No root was supplied, so the words `filesystem verified` are false: no filesystem or Git reconciliation
ran. V6 similarly makes manifest operation checks and link checks conditional on optional arguments.

**Required correction:** define explicit preflight and post-move modes and make every input required by
the selected predicate mandatory. A preflight must parse approved prep/current Git/filesystem state
without requiring a future manifest; post-move mode must require its actual evidence. Reject omitted,
empty, malformed, and inaccessible inputs before claiming PASS. Add exact CLI exit-2 tests for every
omitted mode-specific input, including root, expected execution date, manifest/operation evidence, and
approved tree-change evidence.

## 4. Group 2 — real grammar and complete V1: NOT CLOSED

Direct parsing of `plans/phase6-c5-prep-s23.md` now returns **160 frozen rows**, matching its §2 heading;
the legal-space fixture also passes. This closes only the parser-shape portion of R1.

`v1_manifest_vs_frozen()` checks current hashes and line counts only when root is supplied. Even with a
root it does not validate current Git tracking state, existing destination collisions, protected-path
overlap, C2 decision status, or the complete current top-level partition. It remains a generated-manifest
comparison, not audit §1 phase-A preflight, and does not reconcile all applicable C1/C2/C3 operations.

The group-1 wrong-date/no-root PASS independently demonstrates the missing mandatory execution-day and
current-source checks. The suite has no destination-collision, changed-tracking, protected-overlap,
missing-C2, line-count, or real 160-row preflight case.

**Required correction:** implement direct, section-aware preflight against the approved prep and current
filesystem/Git facts, with all phase-A stop conditions. Validate current source bytes/hash/line count and
tracking, unique and collision-free destinations, protected paths, current C2 decisions, and all
applicable C1/C2/C3 rows. Keep the distinct post-move manifest comparison, and add real-grammar positive
and negative fixtures for every required stop condition.

## 5. Group 3 — V2 five-source reconciliation: NOT CLOSED

The new `_parse_exec_log()` rejects duplicate source/destination pairs, but accepts only two columns;
tracking, operation, timestamp, and resulting state default to empty strings and are never validated.
The two-column/no-root PASS above proves this is not the required strict six-field execution-log schema.

With a root, V2 checks filesystem source/destination state and unapproved archive Markdown. It invokes
`git status --porcelain=v2 -z`, but the resulting `git_changes` set is never compared with anything.
There is no cached/unstaged `git diff --name-status -M`, no committed rename history, and no per-row
expected state derived from pre-move tracking. The tests contain no tracked, untracked, committed,
staged, or unstaged Git fixture. Their reliance on parent Git metadata also explains the initial 49/50
external run.

**Required correction:** require and validate the exact execution-log schema and derive each row's
expected transition from its recorded pre-move tracking and approved operation. Reconcile manifest,
execution log, filesystem, staged/unstaged status and diff, and committed rename evidence in both
directions without equating unlike datasets. Reject duplicates, extra/missing moves, collisions,
tracking changes, and unapproved archive files. Build isolated tracked/untracked/committed/staged/
unstaged Git fixtures, including space-containing paths, with exact expected exits.

## 6. Group 4 — V3/V4 approved rewrites and coverage: NOT CLOSED

V3 now rejects an absent post-move destination and uses exact-hash/inverse-reconstruction logic. V4 has
useful R1/R2/R3/R4 link positives and an image positive. These improvements do not establish the exact
approved 69-row predicate.

### Real governing input does not parse

```text
V.parse_frozen_table(plans/phase6-c5-prep-s23.md) -> 160 rows
V.parse_rewrite_rows(plans/phase6-c5-prep-s23.md)
  -> ValidatorError: rewrite table line 64: bad grammar:
     | 1 | `plans/action-items.md` → `plans/archive/action-items.md` | ...
```

The rewrite parser starts at the frozen §2 table and fails before reaching the rewrite section. The CLI
therefore cannot validate the governing prep file directly as claimed.

### The submitted set approves itself

At `validator.py:991-997`, the CLI parses `--rewrite-table` and then executes
`approved_rewrite_rows = list(rewrite_rows)`. Exact-set comparison is consequently self-comparison, not
comparison with an independent approved 69-row source. Reproduction:

```text
submitted_positive_rows=1
$ python3 "$V" --validators V4 --root "$FX/v4_r1_link_ok/repo" \
    --rewrite-table "$FX/v4_r1_link_ok/rewrite_table.md"
V4 PASS: 1 rewrites verified, 0 remaining old-target occurrences
RESULT: PASS  pass=1 fail=0 error=0
exit_code=0
```

### “Entire moved tree” scan still visits only listed files

The aggregate loop at lines 691-703 iterates over `rewrite_rows` and reopens each row's file; it does not
enumerate the moved tree. Adding an unlisted `plans/archive/unlisted.md` containing the old target to a
copy of the otherwise-valid R1 fixture produced:

```text
V4_old_target_elsewhere_ok=True
V4 PASS: 1 rewrites verified, 0 remaining old-target occurrences
```

The suite still lacks a definition-kind positive, class/kind negative matrix, wrong-owner, missing/extra
approved row, wrong-line, and out-of-scope cases. V3 has no positive exact-preservation or approved
inverse-rewrite case; its `difflib` block contains no assertion.

**Required correction:** parse the actual §7 rewrite table independently of other prep tables; supply an
independent authoritative approved 69-row set to both V3 and V4; validate every
source/line/kind/old/new/class/owner occurrence; and enumerate the entire moved tree for class-specific
old-target occurrences. Reject empty, duplicate, missing, extra, wrong-kind, wrong-owner, unresolved,
and out-of-scope rewrites. Add R1/R2/R3/R4 link/image/definition positive and negative fixtures, R4 label
retention, old targets in unlisted files, and positive/negative V3 exact-content cases.

## 7. Group 5 — actual checker schema and full identities: NOT CLOSED

The pinned checker serializes `broken` and `warnings`, not the synthetic `findings` array required at
`validator.py:723`. A fresh real checker JSON report was generated externally and then supplied as both
pre and post input, which should be a no-new-identities comparison:

```text
$ python3 scripts/check_relative_links.py --root . --json <external-real-report>
checker_exit_code=2
keys=['broken','fail','ok','root','scanned_files','total_targets','warn','warnings']
broken=402  warnings=0

$ python3 "$V" --validators V5 --pre-json <external-real-report> \
    --post-json <external-real-report>
V5 ERROR: JSON missing required keys: {'findings'}
RESULT: FAIL  pass=0 fail=0 error=1
validator_exit_code=2
```

The validator is therefore incompatible with the evidence it is required to validate. Its synthetic
schema tests do not close this gap. It also treats warnings as a set difference: an unchanged warning
is accepted even though absolute acceptance requires `WARN=0`.

```text
pre=post=synthetic report with one identical warning
V5_preexisting_warning_absolute_gate_ok=True
V5 PASS: 0 new broken identities; pre=0 post=0 repaired=0
```

Malformed JSON now correctly maps to exit 2 and counter/array checks are useful improvements, but they
operate on the wrong schema.

**Required correction:** consume and strictly validate the pinned checker's actual complete JSON schema,
including both `broken` and `warnings`, root/counters and full source/line/kind/target/resolved evidence
under an explicit approved evidence contract. Compare introduced, repaired, and unchanged full
identities without silently dropping fields, and enforce post `FAIL=0 WARN=0` for absolute acceptance.
Add real-checker positive/negative reports, malformed/wrong-type/missing evidence, counter/human-output
mismatch, unchanged and new warnings, resolved-status drift, and evidence-write failure tests with exact
exit codes.

## 8. Group 6 — V6 actual operation records: NOT CLOSED

V6 remains token-oriented. Any `v\d{10}` is accepted as a C2 decision, any date-shaped string as an
actual date, and `C4` or `phase-plan` as an edit list. For each manifest row it fails only when **both**
source and destination are absent (`and` at lines 862-866); source-only prose is enough. It does not
parse operation rows or reject duplicates/extras. Link validation is skipped without root.

The independent fake summary contained date `1999-01-01`, dummy decision `v0000000000`, the required
README tokens, and only the two source paths. It had no destination-bearing actual operation rows:

```text
$ python3 "$V" --validators V6 --summary <fake-summary> \
    --manifest "$FX/clean/manifest.txt" --root <external-probe-root>
V6 PASS: summary content verified
RESULT: PASS  pass=1 fail=0 error=0
exit_code=0
```

The submitted V6 positive test calls `v6_summary_content(summary_path)` without manifest or root, so it
does not execute operation or link validation. There are no wrong/duplicate/extra operation, wrong-date,
missing-C4, or missing-flat-pointer cases.

**Required correction:** validate the settled summary schema and exact expected C2 IDs, C4 edits, actual
execution dates, and preserved-flat-draft pointer. Parse exactly one actual source→destination operation
record per approved manifest row, including required metadata, and reject missing, duplicate, extra, or
proposed-only records. Make relative-link checking mandatory using checker semantics. Add all listed
negative fixtures and a positive fixture that passes manifest and root.

## 9. Group 7 — full V7 tree hygiene: NOT CLOSED

At lines 955-959, unapproved changes are reported only under `if unapproved and approved`. Omitting
`--approved-changes` therefore disables the central overall-status predicate. A controlled external Git
repository contained a clean protected `README.md` plus one unapproved untracked `extra.md`:

```text
controlled_git_status_entries=1
$ python3 "$V" --validators V7 --root <controlled-repo> --protected-list README.md
V7 PASS: 1 protected paths checked, no violations
RESULT: PASS  pass=1 fail=0 error=0
exit_code=0
```

Allowed protected paths are skipped rather than checked for exact approved C4 content. Rename handling
does not reconcile the complete source/destination operation set. Although a `v7_clean_tree` fixture is
built, no V7 positive test executes it; the three V7 cases cover only missing protected file/root/list.

**Required correction:** require an explicit exact approved overall change set, including approved moves,
C4 edits, indexes, manifest, summary, and evidence outputs; compare the complete NUL-safe Git/filesystem
state in both directions and reject everything else. Validate both protected and allowed-edit paths,
including exact allowed C4 content and both sides of renames. Add executed clean/allowed-set,
unexpected-change, untracked-extra, deletion, rename, legal-space, allowed-C4, and disallowed-LIVE cases.

## 10. Group 8 — test matrix and exit evidence: NOT CLOSED

There are 50 cases, but only **11** invoke the CLI, not the 12 stated in the work report. The runner's
negative predicate is merely `actual_exit != 0`. Direct-call `ValidatorError` and every other exception
are also marked as passing any negative case. Consequently, the recorded exit does not establish the
required reason or exact code.

Focused runner probes:

```text
negative function raises RuntimeError('incidental internal failure')
negative_runtime_error_marked_passed=True  recorded_exit=2

negative CLI function returns actual exit 1 where exit 2 is required
negative_cli_exit1_marked_passed=True  recorded_exit=1
```

Coverage census from the reproduced result JSON:

```text
V1: 6 cases (2 positive), V2: 5 (1), V3: 2 (0), V4: 10 (5)
V5: 7 (1), V6: 6 (1), V7: 3 (0), CLI group: 11 (1 positive)
total=50 passed=50 failed=0 cli=11 direct=39 fixture_dirs=37
```

The missing predicates and fixtures identified in groups 1-7 are themselves group-8 failures: no V3 or
V7 positive, no tracked/untracked/committed/staged/unstaged V2 matrix, no real checker JSON, no real 69-row
approved-set test, no definition positive, and no full V6 operation matrix. The initial 49/50 external
run also shows that the environment and Git prerequisite are not adequately controlled/documented.

**Required correction:** make every test assert its exact expected exit code and error/predicate class;
incidental exceptions and wrong nonzero exits must fail the test. Add all missing audit §1 conditions as
executed positive and negative fixtures, with isolated Git repositories where needed. Exercise CLI exit
codes for every validator's clean and failure paths, document the environment, and correct the report's
CLI-case count and claims to match executed evidence.

## 11. Live blocked status, scope, and hygiene: PASS

The live preflight command is now truthful and uses defined missing-input errors rather than incidental
`AttributeError` or PASS-by-skip labels:

```text
$ python3 plans/phase6-c5-validator/validator.py \
    --validators V1 V2 V3 V4 V5 V6 V7 --root .
V1 ERROR: V1 manifest: path is required
V2 ERROR: V2 manifest: path is required
V3 ERROR: V3 manifest: path is required
V4 FAIL: empty rewrite set
V5 ERROR: V5: pre_json path is required
V6 ERROR: V6 summary: path is required
V7 ERROR: V7: protected_paths is required
RESULT: FAIL  pass=0 fail=1 error=6
live_preflight_rc=2
```

This confirms **live C5 BLOCKED**, but it is not evidence that a complete manifest-free phase-A preflight
is implemented.

Scoped repository checks at 2026-12-20T11:49:41Z:

```text
$ git status --short -- plans/phase6-c5-validator plans/work-p6-c5-validator-s40.md
?? plans/phase6-c5-validator/
?? plans/work-p6-c5-validator-s40.md

$ git diff --name-only -- scripts/check_relative_links.py scripts/c3_link_gate.py
checker_diff_rc=0
(empty output)

$ git diff --check
diff_check_rc=0
```

The scoped status shows only the declared validator directory and report; no tracked checker-script edit
was found. Other shared-worktree changes are not attributed to this developer. This R2 review adds only
`plans/review-p6-c5-validator-s40-r2.md`; all generated probes, JSON, fixtures, Git metadata, and bytecode
were kept outside the repository.

## Final decision

**CHANGES_REQUESTED.** The accurate live blocked result, 50/50 headline, and additional fixtures do not
override the reproduced false PASS paths and incompatible real input schemas. Close every correction in
sections 3-10, rerun the expanded exact-exit matrix in a controlled environment, and preserve the live
blocked status until the absolute acceptance predicates genuinely pass.
