# Independent re-review — Phase 6 C5 validator (s40, R5)

**Verdict: APPROVED**  
**Date:** 2026-12-20  
**Developer reviewed:** terminal `3d3fc688`  
**Artifacts:** `plans/phase6-c5-validator/` and `plans/work-p6-c5-validator-s40.md`  
**Prior findings:** `plans/review-p6-c5-validator-s40-r4.md`

All four R4 `CHANGES_REQUESTED` items are closed. I reproduced the 94-case suite from an external copy
with no parent Git metadata, reran the R4 probes, and added independent adversarial cases for each
finding. The fresh suite is 94/94 PASS; my 48 probe assertions and four additional V7 CLI checks all
passed. Live preflight remains truthfully blocked (exit 2 for missing authoritative inputs and exit 1
for real-prep predicate failures). No validator or report source was edited during this review.

This was read-only in the repository except for this R5 output. Generated repositories, fixtures,
JSON, logs, scripts, and bytecode were confined to `/home/node/tmp/opencode/review-c5-validator-r5*`.

## 1. Reviewed identity

The reviewed files had these SHA-256 identities:

```text
dd53cb109bf5d4d1d9447b60f454707febc210f4f1e7602aacca759d6e026632  validator.py
67b2a0dbcba95693aee12f6c4a878a0ba01494c5ac75c6cc6aa567f5cf9f7083  tests/run_tests.py
cf231d43925d95e3a7b49b59a8ee82f34b6ee5ef4c5aeb559c1a6cc44dd42339  tests/build_fixtures.py
bf97a94ad6833be51d6d085fc672b4b95ba194821e4a811740953682a381a169  tests/results-s40.json
86ce933957a4255314ae41efc65a87f9a8084527c2dbfd4ef4b6dfa7bd4b9e06  tests/results-s40.md
657e294dad59bbc3c33421b531b0f838b024e55e3d6022ad8fa9a04b301dd932  work-p6-c5-validator-s40.md
```

The validator and runner hashes differ from R4 where expected; the fixture builder is unchanged
from R4. The reviewed report is the round-4 remediation report dated 2026-12-20T13:54:09Z.

## 2. Isolated reproduction without parent Git metadata

I copied `plans/phase6-c5-validator/` and the real `plans/phase6-c5-prep-s23.md` to
`/home/node/tmp/opencode/review-c5-validator-r5/plans/`, removed copied bytecode caches, and ran:

```text
$ git -C /home/node/tmp/opencode/review-c5-validator-r5 rev-parse --git-dir
parent_git=ABSENT

$ PYTHONDONTWRITEBYTECODE=1 python3 \
    /home/node/tmp/opencode/review-c5-validator-r5/plans/phase6-c5-validator/tests/run_tests.py
Total: 94  Passed: 94  Failed: 0
All tests PASSED
isolated_suite_rc=0

result_census total=94 passed=94 failed=0 cli=22 direct=72 all_pass=True
```

All 14 submitted `R4-` regression cases appeared in the fresh JSON with their expected actual exits and
`passed=True`. The real-prep cases executed rather than skipped:

```text
G2-real-prep-sec7-grammar: expected=0 actual=0 passed=True
messages=['sec7 rows=69 row68_open=True']
G2-CLI-V1-real-prep-past-sec7: expected=1 actual=1 passed=True
```

Compilation also succeeded only in the external copy:

```text
$ python3 -m py_compile <isolated>/validator.py <isolated>/tests/run_tests.py \
    <isolated>/tests/build_fixtures.py
isolated_py_compile_rc=0
```

## 3. R4 closure matrix

| R4 item | R5 result | Independent evidence |
|---|---|---|
| G4 executed-owner predicate | **CLOSED** | Open authoritative row accepts settled C3 and C4; open execution and C6 fail; settled-authority and non-owner mismatch controls retain exact behavior |
| G6 proposed-only records forbidden | **CLOSED** | Extra/coexisting, replacement, duplicate, same-pair coexisting, and `will move` proposed records fail; valid control passes; settled duplicates/extras still fail |
| G7 authoritative baseline/tree hygiene | **CLOSED** | Committed add/modify/delete/rename negatives fail; approved counterparts pass; protected∩allowed exact content passes in worktree and committed forms; wrong/unauthorized content fails |
| G8 mandatory explicit error class | **CLOSED** | All 22 direct exit-2 cases declare `ValidatorError`; unspecified and mismatched declarations fail; message text is not inferred; incidental `RuntimeError` remains a failure with `actual_exit=None` |

## 4. G4 — selected settled execution owner: CLOSED

The predicate at `validator.py:739-750` still compares every non-owner row field, rejects every
submitted `owner_open=True`, extracts the authorized C3/C4 alternatives only from an authoritative open
row, and requires equality when the authoritative owner is already settled.

I independently rewrote the owner cell in the synthetic rewrite table and invoked the actual CLI with
separate approved and submitted files. These were process exit codes, not runner-inferred values:

```text
G4-open-authority-settled-C3          actual=0 expected=0 verdict=PASS
G4-open-authority-settled-C4          actual=0 expected=0 verdict=PASS
G4-open-authority-open-execution      actual=1 expected=1 verdict=PASS
G4-open-authority-wrong-C6            actual=1 expected=1 verdict=PASS
G4-settled-authority-same-C3          actual=0 expected=0 verdict=PASS  (new)
G4-settled-authority-wrong-C4         actual=1 expected=1 verdict=PASS  (new)
G4-settled-authority-open-execution   actual=1 expected=1 verdict=PASS  (new)
G4-open-authority-kind-mismatch       actual=1 expected=1 verdict=PASS  (new)
```

The fresh submitted regression also fails for the intended reason, not an incidental parse/link error:

```text
R4-G4-CLI-unresolved-submitted-exit1: actual=1 passed=True
V4 FAIL: row 1 submitted execution owner unresolved (open assignment is not an executed owner)
RESULT: FAIL  pass=0 fail=1 error=0
```

Thus the original R4 false PASS is reversed, both authorized settled alternatives have positive
coverage, and the independent approved/submitted table wiring remains intact.

## 5. G6 — every proposed-only operation is forbidden: CLOSED

`validator.py:831-855` retains proposed rows as a list, checks settled multiplicity and exact set
equality, emits a failure for every proposed pair, and separately detects proposed duplicates. It no
longer uses proposed rows merely as annotations for missing settled operations.

Independent actual CLI exits against the valid V6 fixture were:

```text
G6-valid-control                    actual=0 expected=0 verdict=PASS
G6-extra-proposed-coexistence       actual=1 expected=1 verdict=PASS
G6-proposed-replacement             actual=1 expected=1 verdict=PASS
G6-duplicate-proposed               actual=1 expected=1 verdict=PASS
G6-extra-settled                    actual=1 expected=1 verdict=PASS
G6-duplicate-settled                actual=1 expected=1 verdict=PASS
G6-proposed-same-pair-coexistence   actual=1 expected=1 verdict=PASS  (new)
G6-will-move-alias-forbidden        actual=1 expected=1 verdict=PASS  (new)
```

The coexisting extra-proposed probe fails with the explicit predicate:

```text
V6: forbidden non-settled evidence (proposed record) in final summary: plans/evil.md -> plans/archive/evil.md
RESULT: FAIL  pass=0 fail=1 error=0
```

This closes extra, duplicate, coexistence, and replacement forms without weakening the settled-row
checks or the valid-summary control.

## 6. G7 — complete baseline and protected/allowed hygiene: CLOSED

The implementation at `validator.py:868-932` now requires content evidence and an authoritative
baseline, unions NUL-parsed porcelain-v2 worktree records with `git diff --name-status -M -z
<baseline> --`, walks ordinary and rename/copy records, checks both change-set directions, and permits
a changed protected path only when it is also allowed and its current bytes match the authoritative
SHA-256. Missing and invalid baselines are defined `ValidatorError` inputs.

### Independent committed-history probes

For each case I created a new temporary Git repository, recorded the pre-change SHA, committed the
operation, and called V7 against that SHA. Direct probes map predicate `True/False` to equivalent exits
0/1 and `ValidatorError` to 2; actual CLI wiring is checked separately below.

```text
G7-committed-add-unapproved        actual=1 expected=1 verdict=PASS
G7-committed-modify-unapproved     actual=1 expected=1 verdict=PASS
G7-committed-delete-unapproved     actual=1 expected=1 verdict=PASS
G7-committed-rename-unapproved     actual=1 expected=1 verdict=PASS
G7-committed-add-approved          actual=0 expected=0 verdict=PASS  (new)
G7-committed-modify-approved       actual=0 expected=0 verdict=PASS  (new)
G7-committed-delete-approved       actual=0 expected=0 verdict=PASS  (new)
G7-committed-rename-approved       actual=0 expected=0 verdict=PASS  (new; both endpoints approved)
```

The original R4 committed-addition false PASS now has the intended diagnostic:

```text
R4-G7-committed-addition-exit1: actual=1 passed=True
V7 FAIL: unapproved change: evil.md
```

### Protected∩allowed and baseline probes

```text
G7-worktree-protected-allowed-exact              actual=0 expected=0 verdict=PASS
G7-committed-protected-allowed-exact             actual=0 expected=0 verdict=PASS  (new)
G7-protected-allowed-wrong-evidence              actual=1 expected=1 verdict=PASS
G7-protected-unallowed-even-with-current-evidence actual=1 expected=1 verdict=PASS (new)
G7-missing-baseline-is-error                     actual=2 expected=2 verdict=PASS
G7-invalid-baseline-is-error                     actual=2 expected=2 verdict=PASS  (new)
```

The exact-content positive is accepted for the stated reason:

```text
V7: allowed C4 edit on protected path verified by exact authoritative content: README.md
V7 PASS: 1 protected, 1 approved changes verified
```

### Actual V7 CLI wiring checks

A separate external repository exercised `--baseline`, `--content-evidence`, protected/allowed lists,
and approved changes through `validator.py` itself:

```text
clean tree + --baseline HEAD                  v7_cli_clean_baseline_rc=0
same command with baseline omitted            v7_cli_missing_baseline_rc=2
  V7 ERROR: V7: authoritative baseline rev/range is required
protected∩allowed exact worktree content      v7_cli_allowed_protected_exact_rc=0
unapproved other.md modification              v7_cli_unapproved_modification_rc=1
  V7 FAIL: unapproved change: other.md
```

These results close both sides of R4 G7: committed non-rename changes are visible, and a valid
protected∩allowed edit is no longer falsely rejected.

## 7. G8 — explicit class and incidental-exception behavior: CLOSED

`tests/run_tests.py:37-64` maps a raised `ValidatorError` to actual exit 2 but marks it PASS only when
`expected_exit == 2` and `expected_error == "ValidatorError"`; all other exceptions produce
`actual_exit=None` and FAIL. The normal-return path compares only the real 0/1 result and never infers
an error from message text.

I instantiated the reviewed `TestCase` directly with independent functions:

```text
G8-unspecified-class:    marked=False expected=False; actual_exit=2; raised=ValidatorError
G8-mismatched-class:     marked=False expected=False; actual_exit=2; raised=ValidatorError (new)
G8-correct-class:        marked=True  expected=True;  actual_exit=2; raised=ValidatorError
G8-incidental-exception: marked=False expected=False; actual_exit=None; raised=RuntimeError
G8-no-message-inference: marked=False expected=False; actual_exit=1; raised=None (new)
```

For the last probe, the function returned `(False, ["ERROR: ValidatorError-looking text"])` while
declaring `expected_error="ValidatorError"`; it still failed because no defined exception was raised.

Finally, I constructed the complete case list without running it and inspected every direct exit-2
case object:

```text
G8-direct-exit2-census actual=22 expected=22 verdict=PASS missing=[] wrong=[]
G8-direct-exit2-missing-declarations actual=0 expected=0 verdict=PASS
G8-direct-exit2-wrong-declarations actual=0 expected=0 verdict=PASS
PROBE_SUMMARY total_failures=0 names=[]
independent_probes_rc=0
```

The full independent probe command was:

```text
$ PYTHONDONTWRITEBYTECODE=1 python3 \
    /home/node/tmp/opencode/review-c5-validator-r5-probes.py
PROBE_SUMMARY total_failures=0 names=[]
independent_probes_rc=0
```

## 8. Live preflight remains truthfully blocked

With no fabricated inputs, the live tree produces seven defined errors and exit 2:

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
live_missing_inputs_rc=2
```

Supplying the real prep and an external C2-decisions JSON lets V1 parse fully and fail on current
preflight facts rather than fabricating PASS:

```text
$ PYTHONDONTWRITEBYTECODE=1 python3 plans/phase6-c5-validator/validator.py \
    --mode preflight --validators V1 --prep plans/phase6-c5-prep-s23.md --root . \
    --expected-date 2026-12-20 --c2-decisions <external>/live-c2-decisions.json
V1 FAIL: 14 preflight stop conditions
  V1 FAIL: tracking state mismatch plans/review-d13-lazy-imports-20261212 2.md (expected tracked=False)
  V1 FAIL: tracking state mismatch plans/review-phase2-ci-fix-20261212 2.md (expected tracked=False)
  V1 FAIL: tracking state mismatch plans/review-phase5-ci-capture-recipe-session21.md (expected tracked=False)
RESULT: FAIL  pass=0 fail=1 error=0
live_real_prep_rc=1
parse_or_internal_error_lines=0
```

This R5 approval covers the validator remediation, not live C5 sign-off; the live preflight predicates
remain blocked until their actual inputs and tree state satisfy the plan.

## 9. Scope and hygiene

Before and after the live checks I hashed every file under `plans/phase6-c5-validator/` plus the work
report. The manifests were byte-identical:

```text
source_hash_stability_rc=0
```

Scoped status before this R5 output contained only the declared developer artifacts; the R5 file was
absent. The shared worktree has unrelated concurrent changes outside this scope, which I did not touch
or attribute to this stream.

```text
$ git status --short -- plans/phase6-c5-validator plans/work-p6-c5-validator-s40.md \
    plans/review-p6-c5-validator-s40-r5.md
?? plans/phase6-c5-validator/
?? plans/work-p6-c5-validator-s40.md
r5_output_exists_before_write=no

$ git diff --name-only HEAD -- scripts/check_relative_links.py scripts/c3_link_gate.py
<empty>
checker_diff_rc=0

$ git diff --check
<empty>
git_diff_check_rc=0
```

This review adds only `plans/review-p6-c5-validator-s40-r5.md`; all probe writes were external.

Operational memory note: `memdio search` found related notes, but `memdio decode` of the R4 note failed
with a CRC mismatch. No decoded memory content was used as review evidence.

## Final decision

**APPROVED.** G4, G6, G7, and G8 are independently verified closed, the isolated 94/94 result is
reproducible, live blocking is truthful, and no further validator change is required by the four R4
findings.
