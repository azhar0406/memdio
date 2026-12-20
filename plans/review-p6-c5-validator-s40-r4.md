# Independent re-review — Phase 6 C5 validator (s40, R4)

**Verdict: CHANGES_REQUESTED**  
**Date:** 2026-12-20  
**Developer reviewed:** terminal `3d3fc688`  
**Artifacts:** `plans/phase6-c5-validator/` and `plans/work-p6-c5-validator-s40.md`  
**Prior findings:** `plans/review-p6-c5-validator-s40-r3.md`

R4 closes the original R3 false-PASS probes in V2, V4, V6, and V7, fixes the real-prep parse block,
and makes incidental runner exceptions fail. The complete 80-case suite passes from my isolated copy
without parent Git metadata, with the real prep copied in so neither real-prep case is skipped. Live
preflight remains truthfully blocked and scoped hygiene passes.

Four groups nevertheless remain open. New adversarial probes show that V4 accepts an unresolved open
owner as execution evidence, V6 ignores an extra proposed-only operation, V7 misses committed
non-rename changes and rejects a valid allowed/protected edit, and the runner still permits an expected
exit-2 test without an explicit expected error class. C5 precondition 1 remains **BLOCKED**.

This review was read-only in the repository except for this R4 output. All generated fixtures, Git
repositories, JSON, and bytecode were confined to `/home/node/tmp/opencode/review-c5-validator-r4/`.

## 1. Reviewed identity and isolated reproduction

Reviewed hashes:

```text
973e5c0c9311523685b99e4e0b40ed43b6a8cbc5a16847abd9d82316e8279b68  validator.py
4b53e1cfdda1a3f9716dc42223afe96ec19c43eef51c0eafa0443baaa04284e6  tests/run_tests.py
cf231d43925d95e3a7b49b59a8ee82f34b6ee5ef4c5aeb559c1a6cc44dd42339  tests/build_fixtures.py
a121684f555bd3f1c9f016579907196436c5205ee1ece793d49065d79e07f0e3  tests/results-s40.json
bab382e6042495b4deaa97b2c107480d3d7c4b86dff600f6c137c6ac19fd0d97  tests/results-s40.md
57be0c395a9133bd764b44f0074eba9121d241d21b1311fe75ff46668025675a  work-p6-c5-validator-s40.md
```

The external copy included both `plans/phase6-c5-validator/` and the real
`plans/phase6-c5-prep-s23.md`. Commands and observed results:

```text
$ python3 <isolated-copy>/plans/phase6-c5-validator/tests/run_tests.py
Total: 80  Passed: 80  Failed: 0
All tests PASSED
external_tests_rc=0
parent_git_absent

$ python3 -m py_compile <isolated-copy>/validator.py \
    <isolated-copy>/tests/run_tests.py <isolated-copy>/tests/build_fixtures.py
external_py_compile_rc=0
```

The external result census is **80 passed / 0 failed, 14 CLI + 66 direct**, matching the revised report.
The real-prep cases executed rather than skipped:

```text
G2-real-prep-sec7-grammar exit 0
sec7 rows=69 row68_open=True

G2-CLI-V1-real-prep-past-sec7 exit 1
V1 FAIL: protected path missing: plans/phase5-dsp-test-inventory.md
V1 FAIL: protected path missing: plans/phase5-exception-ledger.md
V1 FAIL: protected path missing: plans/phase5-exit-criteria.md
```

## 2. R4 acceptance matrix

| R3 group | R4 result | Evidence |
|---|---|---|
| G1 mandatory V6 expected inputs | **CLOSED** | Omitted C2/C4 options exit 2; nonempty expected sets reject missing tokens; explicit empty sets are distinguishable |
| G2 real prep and malformed C1/C2 | **CLOSED** | 69 rows and open row 68 parse; real V1 reaches phase-A; malformed C1 and C2 raise defined errors |
| G3 V2 Git reconciliation | **CLOSED** | Original no-rename false PASS now fails; staged/untracked/space/Git-error cases pass in isolated suite |
| G4 independent V3/V4 approval | **NOT CLOSED** | Distinct inputs work, but unresolved `owner_open=True` execution evidence passes |
| G5 real checker/absolute gate | **STILL CLOSED** | Real checker repair passes and non-green post-state fails under R4 |
| G6 exact V6 operations | **NOT CLOSED** | Duplicate/extra settled rows fail, but an extra proposed-only row passes |
| G7 exact V7 tree/content hygiene | **NOT CLOSED** | Original probes fail correctly; committed addition passes and valid allowed/protected edit fails |
| G8 exception-strict explicit tests | **NOT CLOSED** | RuntimeError now fails, but omitted `expected_error` still implicitly accepts ValidatorError |

## 3. G1 — mandatory expected sets: CLOSED

Independent CLI probes against the valid V6 fixture:

```text
G1_OMIT_C2 rc=2
V6 ERROR: V6: expected C2 IDs are required
RESULT: FAIL  pass=0 fail=0 error=1

G1_OMIT_C4 rc=2
V6 ERROR: V6: expected C4 edits are required
RESULT: FAIL  pass=0 fail=0 error=1
```

A summary with its C2/C4 lines removed fails when nonempty authoritative sets are supplied:

```text
G1_SUMMARY_MISSING_TOKENS_WITH_EXPECTED_SETS_PASS False exit 1
```

Explicitly supplied empty sets are now distinguishable from omission and accept that same summary:

```text
G1_EXPLICIT_EMPTY_SETS rc=0
V6 PASS: summary content verified
RESULT: PASS  pass=1 fail=0 error=0
```

This satisfies the requested omitted-vs-explicit-empty behavior.

## 4. G2 — real prep grammar and fail-closed C1/C2: CLOSED

The real §7 table parses all 69 rows and preserves row 68's state:

```text
G2_REAL_PREP_ROWS 69
row68_owner C3 or C4 (assignment open)
open True
```

Malformed present C1 and C2 tables are no longer silently converted to empty sets:

```text
G2_MALFORMED_C1_FAIL_CLOSED True error sec4 line 1: bad sha256
G2_MALFORMED_C2_FAIL_CLOSED True error sec5 line 1: bad sha256
```

A real-prep V1 invocation against the live root now proceeds to current-fact phase-A failures rather
than stopping in a parser:

```text
$ python3 plans/phase6-c5-validator/validator.py --mode preflight --validators V1 \
    --prep plans/phase6-c5-prep-s23.md --root . --expected-date 2026-12-20 \
    --c2-decisions <external-c2-json>
V1 FAIL: 14 preflight stop conditions
  V1 FAIL: tracking state mismatch plans/review-d13-lazy-imports-20261212 2.md ...
  V1 FAIL: tracking state mismatch plans/review-phase2-ci-fix-20261212 2.md ...
real_prep_v1_rc=1
parse_errors_absent
```

Omitting the C2-decisions input remains a defined block:

```text
V1 ERROR: V1: C2 decisions path is required
RESULT: FAIL  pass=0 fail=0 error=1
missing_c2_rc=2
```

The owner-execution semantics of the parsed open row are a separate V4 issue in section 5.

## 5. G3 — V2 expected Git evidence: CLOSED

The R3 no-rename fixture was recreated: manifest/log claim tracked `git mv`, destinations exist, but a
new Git history contains no rename pair. R4 now rejects it:

```text
G3_RENAME_EVIDENCE []
G3_NO_RENAME_PASS False exit 1
V2 FAIL: 3 reconciliation failures
```

The implementation derives `expected_pairs` only from `tracked` + `git mv` log rows and checks both
`expected_pairs - git_pairs` and `git_pairs - expected_pairs`. It also checks destination tracking and
raises `ValidatorError` on Git command failures. The isolated suite's staged-rename, untracked-plain-
move, legal-space, and non-Git cases all passed with their exact expected exits. No further V2 change
is required by this review.

## 6. G4 — independent V3/V4 inputs work; owner resolution remains open

The CLI now has separate `--rewrite-table` and `--approved-rewrite-table`; omitting the latter exits 2.
Independent mismatch probes behave correctly:

```text
G4_MISSING_APPROVED rc=2
V4 ERROR: V4: approved rewrite rows are required (independent source)

G4_WRONG_OWNER rc=1
V4 FAIL: 1 approved rows missing
V4 FAIL: 1 unapproved rows present

G4_CLI_WRONG_KIND rc=1
G4_CLI_MISSING_ROW rc=1
G4_CLI_EXTRA_ROW rc=1
```

Thus self-approval and wrong-owner/kind/missing/extra comparison are fixed. However, `owner_open` is
only parsed; it is not used to enforce execution ownership. With an otherwise valid rewrite:

```text
G4_SETTLED_SUBMITTED_VS_OPEN_APPROVED_PASS False exit 1
G4_UNRESOLVED_OPEN_EXECUTION_PASS True exit 0
```

The first result rejects a submitted settled `C3` owner against the authoritative open `C3 or C4` row;
the second accepts a submitted execution row that is still `C3 or C4 (assignment open)`. This is the
opposite of the required execution predicate. Prep §7.1 says C3 owns only if assigned, otherwise C4,
and C5 records the resulting owner; an open assignment is not an executed owner.

**Required change:** retain open state for preflight parsing, but for post-move V4 require submitted
execution ownership to be settled to an authorized alternative (`C3` or `C4` for row 68). Treat an
authoritative open row as compatible with the selected settled owner, and reject `owner_open=True` in
submitted execution evidence. Add positive settled-C3/settled-C4 and negative unresolved/wrong-owner
CLI cases. The independent table wiring and existing mismatch checks should remain.

## 7. G5 — real checker behavior: STILL CLOSED

The real pinned-checker reports and human outputs from the controlled broken/repaired root were rerun
under R4:

```text
V5_REAL_CHECKER_REGRESSION_PASS True exit 0
V5_ABSOLUTE_GATE_REGRESSION_PASS False exit 1
```

A repaired post-state passes; reusing the non-green pre-state as post fails the absolute gate. No V5
regression was found.

## 8. G6 — settled operations fixed; extra proposed-only records still pass

The original R3 duplicate and extra settled-operation probes now fail:

```text
G6_DUPLICATE_PASS False exit 1
G6_EXTRA_PASS False exit 1
```

But appending this unapproved proposed-only record to the otherwise valid summary still passes:

```text
- proposed: plans/evil.md -> plans/archive/evil.md

G6_EXTRA_PROPOSED_PASS True exit 0
V6 PASS: summary content verified
```

The parser collects proposed pairs only to annotate a missing settled manifest row. It never rejects
proposed entries that are extra to the manifest or that coexist with all required settled rows. This
violates the explicit duplicates/extras/proposed-only rejection requirement.

**Required change:** reconcile proposed-only records as forbidden non-settled evidence, including extra
proposed pairs and proposed duplicates, not merely as annotations for missing settled rows. Add this
exact coexistence case plus proposed-only replacement, duplicate, and extra settled cases to the CLI
matrix. Keep the now-working settled-set comparison and mandatory links.

## 9. G7 — original probes fixed; complete committed/allowed hygiene is not

R4 correctly rejects the two original false-PASS cases:

```text
G7_APPROVED_MISSING_PASS False exit 1
G7_ARBITRARY_CONTENT_PASS False exit 1
```

### Committed non-rename changes remain invisible

A clean worktree was created after committing an unapproved new `evil.md`. With no approved changes and
valid protected-file evidence, V7 returned:

```text
G7_COMMITTED_ADDITION_PASS True exit 0
V7 PASS: 1 protected, 0 approved changes verified
```

The committed-history scan uses `--diff-filter=RM` but parses only records beginning with `R`; ordinary
committed additions, modifications, and deletions are ignored. The submitted committed-negative case
covers only a rename, so it does not detect this gap.

### A valid allowed/protected edit cannot pass

A README modification was listed in `protected_paths`, `allowed_c4_edits`, and `approved_changes`, and
its authoritative evidence exactly matched the new bytes. V7 nevertheless returned:

```text
G7_VALID_ALLOWED_PROTECTED_PASS False exit 1
V7 FAIL: 1 tree hygiene failures
  V7 FAIL: protected modified: README.md
```

The protected-modified loop no longer exempts an explicitly allowed path, so exact allowed-C4 content
cannot succeed when the path is also protected. This is a false rejection of the required allowed-edit
case.

**Required change:** compare all committed additions/modifications/deletions/renames against a declared
authoritative baseline/range, not only rename records, and retain both-direction approved-set checks.
For protected∩allowed paths, permit only the explicitly allowed change when its exact authoritative
content/patch matches; continue rejecting every other protected modification. Add committed-add/modify/
delete negatives and a positive content-correct protected∩allowed case.

## 10. G8 — incidental exceptions fixed; explicit class is still optional

The original R3 runner probe is fixed:

```text
G8_RUNTIME_MARKED_PASS False actual None raised RuntimeError
```

However, `TestCase.run()` still accepts a `ValidatorError` for expected exit 2 when `expected_error` is
left at its default `None`:

```text
G8_UNSPECIFIED_ERROR_CLASS_MARKED_PASS True
expected_error None
raised ValidatorError
```

Therefore the suite does not universally assert an explicit expected error class; only the dedicated
probe sets `expected_error="ValidatorError"`. The many pre-existing direct exit-2 cases still rely on
the permissive default. This does not meet the requested explicit error/predicate-class assertion.

**Required change:** make expected error/predicate class mandatory for every direct exit-2 case and fail
when it is unspecified or mismatched. Update all such cases accordingly. Do not infer a defined error
solely from an arbitrary message containing `ERROR`. Preserve the new incidental-exception behavior,
exact CLI exits, hermetic Git fixtures, and accurate 14-CLI/66-direct census.

## 11. Live blocked status, scope, and hygiene: PASS

The actual live command remains blocked with defined missing-input errors:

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

Scoped checks before this output:

```text
$ git status --short -- plans/phase6-c5-validator plans/work-p6-c5-validator-s40.md \
    plans/review-p6-c5-validator-s40-r4.md
?? plans/phase6-c5-validator/
?? plans/work-p6-c5-validator-s40.md
# R4 output absent

$ git diff --name-only HEAD -- scripts/check_relative_links.py scripts/c3_link_gate.py
checker_diff_rc=0
(empty output)

$ git diff --check
diff_check_rc=0
```

Only the declared validator directory and work report are attributable to this stream in scoped
shared-worktree evidence. No checker edit was found. This review adds only
`plans/review-p6-c5-validator-s40-r4.md`; all test/probe writes were external.

## Final decision

**CHANGES_REQUESTED.** G1, G2, G3, and G5 are closed, and the isolated 80/80 result is genuine. Fix the
four remaining items in sections 6 and 8-10: settle V4 execution ownership, reject every proposed-only
V6 operation, complete V7 committed and allowed/protected hygiene, and require explicit test error
classes. Re-run the expanded hermetic matrix with these adversarial cases included before C5
precondition 1 can be approved.
