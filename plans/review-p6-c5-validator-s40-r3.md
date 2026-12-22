# Independent re-review — Phase 6 C5 validator (s40, revision 3)

**Verdict: CHANGES_REQUESTED**  
**Date:** 2026-12-20  
**Developer reviewed:** terminal `3c0b5996`  
**Artifacts:** `plans/phase6-c5-validator/` and `plans/work-p6-c5-validator-s40.md` rev3  
**Prior findings:** `plans/review-p6-c5-validator-s40-r2.md`

Revision 3 has substantial improvements. The submitted 52-case suite passes from an isolated copy with
no parent Git metadata; all 52 recorded expected/actual exits match, and the CLI census is accurately
reported as 9 CLI plus 43 direct cases. Explicit preflight/post-move dispatch, strict six-field log
parsing, current-source V1 checks, entire-archive V4 scanning, real checker JSON consumption, mandatory
V6 link checking, and explicit V7 approved/untracked inputs are all real improvements.

The eight R2 groups are nevertheless not closed. Independent probes still produce false PASS results in
V2, V4, V6, and V7; V6's independent expected inputs can be omitted; the real approved prep still cannot
be parsed; and the direct test runner still marks an incidental `RuntimeError` as a passing exit-2 case.
Only **G5 (V5)** is fully closed by this review. C5 precondition 1 therefore remains **BLOCKED**.

This review was read-only in the repository except for this new R3 output file. The suite, generated
fixtures, synthetic Git repositories, checker outputs, and bytecode were created only under
`/home/node/tmp/opencode/review-c5-validator-r3/`.

## 1. Reviewed identity and hermetic test reproduction

Reviewed hashes:

```text
4cfd4dc4e40342fe47e6944bd6bc41926af7b1500b0ca42cb2eaecdc3ddc2a98  validator.py
f51863f32019a54dba4c087b54550eec44a0cb47da53fdb508b408f80e7e1ff7  tests/run_tests.py
40f519436bd4f55d7cbc1d25b7f6658ff57ec4416dcad9d28c2bc34f0403fe9f  tests/build_fixtures.py
a1f903da5d7fb913c82be89e23f842f0d16664c3b7e27baf360da3594e5c4e79  tests/results-s40.json
4ed37c0b38d7f65af196571244d360ed08c60063e4d364235da2942ae517ab3e  tests/results-s40.md
c8798421148b2f0fe51ee57cb3d1b4b0801a7d5c8b12c5e8a6f54d5da030a2d3  work-p6-c5-validator-s40.md
```

The implementation version is `3.0.0-s40`. A byte-copied validator directory was run outside the live
repository and outside any parent Git worktree:

```text
$ python3 /home/node/tmp/opencode/review-c5-validator-r3/run/plans/phase6-c5-validator/tests/run_tests.py
Total: 52  Passed: 52  Failed: 0
All tests PASSED
external_tests_rc=0
parent_git_absent

$ python3 -m py_compile <external-copy>/validator.py \
    <external-copy>/tests/run_tests.py <external-copy>/tests/build_fixtures.py
external_py_compile_rc=0
```

The external result JSON reports:

```text
RESULT_CENSUS 52 52 0 cli 9 direct 43 all_pass True
EXACT_EXIT_MISMATCHES []
```

Thus the hermetic 52/52 and accurate 9-CLI claims reproduce. They do not cover the false-PASS probes
below. Repository result-file hashes were unchanged after the external run.

## 2. Eight-group acceptance matrix

| R2 correction group | R3 result | Decisive evidence |
|---|---|---|
| 1. Mandatory mode inputs; no PASS-by-skip | **NOT CLOSED** | Modes exist, but omitted V6 expected C2/C4 sets become empty lists and a summary lacking both passes CLI exit 0 |
| 2. Real prep grammar and complete V1 | **NOT CLOSED** | Real §7 row 68 owner is rejected; real-prep V1 exits 2 before phase-A validation |
| 3. V2 five-source/per-row reconciliation | **NOT CLOSED** | A tracked `git mv` manifest/log passes with zero Git rename evidence |
| 4. Complete V3/V4 independent approved set | **NOT CLOSED** | CLI supplies the same parsed rows as submitted and approved; real 69-row input does not parse |
| 5. Complete V5 identities/schema/absolute gate | **CLOSED** | Real pinned-checker pre/post JSON+human output validates; repair passes and non-green post fails |
| 6. V6 exact operations/content/dates/links | **NOT CLOSED** | Duplicate and extra summary operation records both pass |
| 7. Full V7 tree hygiene | **NOT CLOSED** | Approved-but-missing changes and arbitrary allowed-C4 content both pass |
| 8. Exact exits, no exception tolerance, complete matrix | **NOT CLOSED** | Expected/actual exits match, but an incidental `RuntimeError` is marked as a passing exit-2 test |

The following sections give the reproductions and required corrections.

## 3. Group 1 — mandatory inputs and lifecycle modes: PARTIAL, NOT CLOSED

`--mode preflight|postmove` now exists, and the tested missing root/date/manifest/log/JSON/summary/
protected/approved inputs produce defined errors. This closes much of the R2 skip-by-optional problem.

V6 is still an exception. `run_validators()` converts omitted `--expected-c2-ids` and
`--expected-c4-edits` to `[]`; `v6_summary_content()` rejects only `None`. An external copy of the valid
V6 summary with both C2 and C4 lines removed was submitted without either expected-set option:

```text
$ python3 validator.py --validators V6 --summary <summary-without-C2-or-C4> \
    --manifest <v6-valid-manifest> --root <fixture-repo> --expected-date 2026-12-20
V6 PASS: summary content verified
RESULT: PASS  pass=1 fail=0 error=0
V6_CLI_OMITTED_EXPECTED_SETS_RC 0
```

This is not validation against exact independent C2 IDs and C4 edits.

**Required change:** preserve omission as `None` and reject missing independent expected sets before V6
can pass. If an empty set is genuinely valid for a selected mode, require an explicit authoritative
empty-set input rather than silently treating omission as empty. Add exact CLI exit-2 cases for each
omitted expected input and for a summary lacking required tokens.

## 4. Group 2 — real prep grammar and complete V1: NOT CLOSED

The section-aware parsers now recover substantial real prep structure:

```text
REAL_PREP frozen_C3 160
REAL_PREP protected 94
REAL_PREP C1 4
REAL_PREP C2 0
REAL_SECTION7_ROWS 69 classes {'R1': 57, 'R2': 10, 'R3': 1, 'R4': 1}
```

But the actual §7 table still cannot be parsed. Row 68 has the documented owner
`C3 or C4 (assignment open)`, which `parse_rewrite_rows()` rejects because its owner vocabulary accepts
only one settled token:

```text
REAL_PREP rewrite_rows ERROR ValidatorError sec7 bad owner 'C3 or C4 (assignment open)'
```

A complete real-prep V1 invocation therefore stops before its current-filesystem/Git checks:

```text
$ python3 <external-validator> --mode preflight --validators V1 \
    --prep plans/phase6-c5-prep-s23.md --root . --expected-date 2026-12-20 \
    --c2-decisions <external-c2-json>
V1 ERROR: sec7 bad owner 'C3 or C4 (assignment open)'
RESULT: FAIL  pass=0 fail=0 error=1
real_prep_v1_rc=2
```

The small synthetic preflight positive and hash/collision negatives pass, but they do not establish the
required real-grammar phase-A predicate.

**Required change:** parse the actual §7 owner grammar without losing the documented open-assignment
state, then apply the appropriate owner-resolution predicate for the selected lifecycle/evidence mode.
Run V1 against the real prep and add real-grammar positive/negative coverage. Do not silently discard
malformed C1/C2 tables through the current broad `except ValidatorError: return []` paths; malformed
applicable input must remain fail-closed.

## 5. Group 3 — V2 five-source reconciliation: NOT CLOSED

The six TAB-field schema and tracking/operation compatibility checks are implemented. The clean fixture
now uses hermetic Git repositories and committed moves. However, Git evidence is checked only for
**extra** rename pairs. There is no corresponding required-pair check for tracked manifest operations;
`tracked_manifest` is incorrectly populated from every manifest row regardless of execution-log
tracking.

An external repository was created with the clean fixture's final destination files committed directly,
with no rename in status, diff, or history. The same manifest and six-field log still claimed two tracked
`git mv` operations:

```text
V2_GIT_RENAME_EVIDENCE []
V2_NO_RENAME_EVIDENCE_PASS True exit 0
V2 PASS: 2 moves reconciled across manifest/log/fs/git
```

The PASS message is therefore false: manifest/log/filesystem agree, but the required Git rename evidence
is absent. Git log/diff command failures also degrade to empty sets in helper functions instead of
remaining hard errors.

**Required change:** derive expected Git rename pairs only from rows recorded as tracked `git mv`, and
compare those pairs with status, cached/unstaged diff, and committed rename evidence in both directions.
Reject missing required pairs as well as extras, validate per-row tracking rather than treating all
manifest rows as tracked, and make Git command failures exit 2. Add this no-rename false-PASS regression
plus tracked/untracked/staged/unstaged/committed and legal-space cases.

## 6. Group 4 — V3/V4 independent approved rewrites: NOT CLOSED

The direct `v4_rewrite_identity()` function can compare two supplied sets and now scans the entire
archive tree. Definition and unlisted-file fixtures are useful improvements. The CLI, however, still
does not supply an independent approved set:

```python
ok, msgs = v4_rewrite_identity(approved_rws or [], approved_rws, root)
```

Both arguments are the same object parsed from the single `--rewrite-table`. V3 receives that same one
source as its approved rows. There is no independent authoritative 69-row input and no separate
submitted execution-rewrite evidence.

A controlled owner mismatch demonstrates the difference:

```text
V4_INDEPENDENT_OWNER_MISMATCH_PASS False exit 1
V4_CLI_SINGLE_TABLE_RC 0
V4 PASS: 1 rewrites verified, 0 old-target occurrences in tree
RESULT: PASS  pass=1 fail=0 error=0
```

The direct independent comparison rejects the changed owner; the CLI has no way to perform that
comparison and approves its sole input. The real 69-row prep parse failure in section 4 further blocks
the claimed authoritative source.

**Required change:** expose and require distinct authoritative approved-69-row and submitted-execution
inputs for V3/V4, compare exact full-row identities both directions, and validate every required
source/line/kind/old/new/class/owner occurrence. Reuse the real §7 parser after correcting it. Add CLI
missing/extra/wrong-owner/wrong-kind tests proving that the submitted table cannot approve itself.

## 7. Group 5 — real checker schema and absolute gate: CLOSED

The pinned checker was run against an external one-file root with one broken link, then against the
repaired root. Both real JSON and real human output were supplied to V5:

```text
REAL_CHECKER real-pre rc 2
Scanned 1 Markdown files, 1 relative link(s).
OK=0  WARN=0  FAIL=1

REAL_CHECKER real-post rc 0
Scanned 2 Markdown files, 1 relative link(s).
OK=1  WARN=0  FAIL=0

V5_REAL_CHECKER_REPAIR_PASS True exit 0
V5: 1 identities repaired (allowed)
V5 PASS: 0 new identities; FAIL=0 WARN=0; pre=1 post=0

V5_REAL_CHECKER_ABSOLUTE_GATE_PASS False exit 1
V5 FAIL: absolute gate not green (FAIL=1 WARN=0)
```

This confirms compatibility with the actual `broken`/`warnings` schema, full identity/resolved-output
cross-validation, repair handling, and the absolute post `FAIL=0 WARN=0` requirement. The submitted
malformed/missing/counter/wrong-schema/new-fail/warning cases also pass their expected exits. No further
V5 correction is required by this review.

## 8. Group 6 — V6 operation records and settled summary: NOT CLOSED

V6 now requires manifest/root/date in direct calls and checks relative links, but it still searches for
each manifest source/destination pair as arbitrary text. Its `dup_check` counts manifest rows, not
operation rows in the summary. It never parses a summary operation set.

Starting from the valid V6 fixture, both an exact duplicate operation and an unapproved extra operation
pass:

```text
V6_DUPLICATE_OPERATION_PASS True exit 0
V6 PASS: summary content verified

V6_EXTRA_OPERATION_PASS True exit 0
V6 PASS: summary content verified
```

The extra record was `plans/evil.md -> plans/archive/evil.md`, which is absent from the manifest.
Section 3 also demonstrates that independent expected C2/C4 sets can be omitted.

**Required change:** parse exactly one settled source→destination operation record per manifest row,
compare the complete summary operation set both directions, and reject missing, duplicate, extra, or
proposed-only records. Require the independent exact C2/C4/date inputs described above and retain the
now-mandatory relative-link check. Add duplicate/extra/wrong-date/missing-C4/flat-pointer cases.

## 9. Group 7 — exact V7 tree/content hygiene: NOT CLOSED

Requiring an explicit approved list and rejecting unapproved untracked/protected modifications are
useful fixes. The implementation still computes only `changed_paths - approved`; it never checks
`approved - changed_paths`. Allowed C4 content is not compared with approved bytes or patch content:
the `git diff` result is read and ignored.

Two independent false-PASS probes:

```text
# Clean repo; approved_changes names a required path that has no change
V7_APPROVED_MISSING_PASS True exit 0
V7 PASS: 1 protected, 1 approved changes verified

# README changed to completely unapproved content, but listed as allowed C4
V7_ARBITRARY_ALLOWED_CONTENT_PASS True exit 0
V7 PASS: 1 protected, 1 approved changes verified
```

The current V7 positive itself supplies `README.md` as approved on a clean tree, so the suite blesses
the first defect rather than detecting it.

**Required change:** compare the exact approved change set and complete Git/filesystem state both
directions, including approved-but-missing changes, committed state, and both sides of renames. Validate
protected and allowed-edit paths against authoritative exact content/patch evidence; never let an
`allowed` label make arbitrary content acceptable. Correct the positive fixture and add missing-approved,
wrong-C4-content, deletion, rename, legal-space, and committed-change regressions.

## 10. Group 8 — exact exits, exception strictness, and matrix: NOT CLOSED

The recorded suite has no expected/actual exit mismatches and accurately reports 9 CLI cases. CLI tests
use subprocess return codes. The direct runner still contains:

```python
except Exception as e:
    self.actual_exit = 2
...
self.passed = (self.actual_exit == self.expected_exit)
```

Consequently any incidental exception is converted to exit 2 and passes every direct test whose expected
exit is 2. A focused external probe using the submitted `TestCase` class observed:

```text
negative function raises RuntimeError('incidental internal failure')
RUNNER_RUNTIME_ERROR_MARKED_PASS True recorded_exit 2
messages ['Exception: RuntimeError: incidental internal failure']
```

This is the same exception-tolerance class identified in R2, despite the revised docstring claiming the
opposite. The suite also lacks the false-PASS regressions demonstrated above, so 52/52 is not the full
required condition matrix.

**Required change:** incidental exceptions must fail the test regardless of the expected exit. Only the
explicit expected `ValidatorError`/defined error class may map to direct exit 2, and tests should assert
the expected predicate/error class as well as code. Add the probes in sections 3-10 as executed positive
and negative cases while preserving the now-working hermetic Git setup and accurate CLI census.

## 11. Live blocked status, scope, and hygiene: PASS

The actual live command remains truthfully blocked with defined errors:

```text
$ PYTHONDONTWRITEBYTECODE=1 python3 plans/phase6-c5-validator/validator.py \
    --validators V1 V2 V3 V4 V5 V6 V7 --root .
V1 ERROR: V1 manifest: path is required
V2 ERROR: V2 manifest: path is required
V3 ERROR: V3 manifest: path is required
V4 ERROR: V4: submitted rewrite rows are required
V5 ERROR: V5: pre_json path is required
V6 ERROR: V6 summary: path is required
V7 ERROR: V7: protected_paths is required
RESULT: FAIL  pass=0 fail=0 error=7
live_preflight_rc=2
```

Scoped checks:

```text
$ git status --short -- plans/phase6-c5-validator plans/work-p6-c5-validator-s40.md \
    plans/review-p6-c5-validator-s40-r3.md
?? plans/phase6-c5-validator/
?? plans/work-p6-c5-validator-s40.md
# R3 review absent before this output was written

$ git diff --name-only HEAD -- scripts/check_relative_links.py scripts/c3_link_gate.py
checker_diff_rc=0
(empty output)

$ git diff --check
diff_check_rc=0
```

Within scoped shared-worktree evidence, only the declared validator directory and work report changed;
no pinned-checker edit was found. Other worktree activity is not attributed to this developer. This R3
review adds only `plans/review-p6-c5-validator-s40-r3.md`.

## Final decision

**CHANGES_REQUESTED.** Close the mandatory-input, real-prep, V2, independent-approval, V6, V7, and
exception-strictness defects in sections 3-10, then rerun the expanded hermetic matrix with the false-
PASS probes included. V5, the 52/52 reproduction, the accurate 9-CLI count, the live blocked exit, and
scoped hygiene pass, but they do not satisfy C5 precondition 1 while the reproduced false PASS results
remain.
