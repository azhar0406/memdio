# Independent review — Phase 6 C4 Route-A validator (s39)

**Verdict: CHANGES_REQUESTED**  
**Date:** 2026-12-20  
**Reviewer scope:** Independent, read-only review of developer `3d3fc688`'s validator, fixtures,
runner, result reports, and `plans/work-p6-c4-validator-s39.md`.

No repository validator, test, fixture, result, plan, or source file was edited by this review.
Because the supplied runner writes its result reports and a dangling-symlink fixture, independent
runs used unmodified copies under auto-removed `/home/node/tmp/opencode/` directories. Hash checks
before/after those runs confirmed that the repository validator tree was unchanged.

## Required changes

### 1. P6 still accepts marker substrings, not the exact authorized §4 replacement

The requirement is the correct/exact §4 replacement or a concrete, parsed decision-ID reference
(`phase6-c4-validator-route-draft-fix-s27.md` §2, especially L73; consolidated-fix2 Gate 4 L105).
`validator.py:171-180` instead accepts any §4 text containing both `Resolved by dated supersession`
and `supersession addendum`.

An independent probe inserted the explicitly negated, non-replacement sentence below into §4 and
disabled the decision-ID alternative with `decisions_missing.md`:

```text
**Note:** Not Resolved by dated supersession; no supersession addendum has been approved.
```

The validator nevertheless returned **exit 0**, `PASS P6`, and `RESULT: PASS`. This is a false
acceptance, not merely a missing test.

**Required:** freeze and compare the exact authorized §4 amendment/replacement (including its
pending-insertion semantics), or implement the specifically authorized parsed-decision-reference
alternative. Add negated-marker and altered-replacement negative fixtures. Keep the frozen §4
fixture synchronized with the independently reviewed amendment; arbitrary marker-bearing prose
must not pass.

### 2. “Byte compare” is bypassed by universal-newline normalization

`read_doc()` uses `Path.read_text()` (`validator.py:49-54`), which normalizes CRLF to LF before P4b
and P5 compare the addendum and historical lines. Independent raw-byte probes therefore passed
when the checked bytes were not the approved bytes:

```text
crlf_addendum_raw_bytes: exit=0 fail_count=0
  RESULT: PASS

crlf_frozen_historical_raw_bytes: exit=0
PASS P4b addendum block bytes match approved block
PASS P5 frozen D5 historical lines preserved exactly
RESULT: PASS
```

This violates the whole-block and historical-line byte-preservation requirements in route-draft
§2/§4 and Gate 4.

**Required:** read/decode without newline translation (or compare raw bytes directly), and add
CRLF/mixed-line-ending negative cases for both the approved block and frozen historical lines.
Retain UTF-8 decode failures as exit 2.

### 3. P9 does not enforce the immediate approved insertion point

Checklist Step 1 requires insertion immediately after the Phase 0 table's last row and before the
`Blocked on explicit user authorization` heading. `validator.py:206-212` checks only
`table_end < start < hidx`, allowing arbitrary intervening content. Adding an extra blank line
between the table and the addendum produced:

```text
extra_blank_before_addendum: exit=0 fail_count=0
  RESULT: PASS
```

The existing misplaced-after-heading and glued-trailer cases do not cover this false acceptance.

**Required:** validate the exact approved surrounding placement/context, not merely ordering. Add
extra-blank and intervening-content cases before the addendum.

### 4. Repair fixture regeneration and the current acceptance matrix

The unmodified copied runner, executed with copies of the **current** live inputs, returned exit 1:

```text
case_count: 26
pass_count: 25
mismatch_count: 1
live_direct_pre              exit=1 expected=1 verdict=MISMATCH
ALL-CASES: FAIL
repository_validator_tree_unchanged: True
```

The direct live command confirms why: the independently amended live recheck now passes P6, while
`PRE_FAILS` still requires a P6 failure. The validator correctly remains fail-closed overall for
the absent addendum, but the test's exact expected FAIL set is stale.

Regenerating fixtures with an external copy of `build_s39.py` from current inputs made the suite
less reproducible, not more:

```text
builder_exit: 0
regenerated_suite_exit: 1
regenerated_pass_count: 22
regenerated_mismatch_count: 4
pre_addendum_sim             exit=1 expected=1 verdict=MISMATCH
live_direct_pre              exit=1 expected=1 verdict=MISMATCH
mapping_only_substring       exit=0 expected=1 verdict=MISMATCH
wrong_section_id             exit=0 expected=1 verdict=MISMATCH
ALL-CASES: FAIL
repository_validator_tree_unchanged: True
```

The builder derives all recheck fixtures from the now-amended live recheck, contaminating the
`pre`, unrelated-substring, and wrong-section baselines with the very §4 markers those cases are
supposed to exclude.

**Required:** build positive and negative fixtures from frozen/isolated baselines, update the live
expectation, and make regeneration plus the full suite pass on current inputs. Add the false-accept
cases from required changes 1–3. Also add the route-draft §2 unreadable-parent/EACCES case (a
privilege-dropped or controlled-mock fixture is acceptable); EISDIR and ENOTDIR alone do not record
that explicitly requested fixture.

### 5. Regenerate and synchronize the RC4 evidence bundle and report hashes

The stored fixture hashes are internally consistent, but the hashes recorded in the work report
for the two result artifacts do not match the artifacts:

```text
artifact                 work-p6-c4-validator-s39.md       actual SHA-256
test-results-s39.json    198927801bebd3a2…                 82c2fe9e1dfcbce20fe15b7f5dd6349ccfb494aed2d52001bad9f8969fa64e9a
test-results-s39.md      e52708f0c9ac7d6a…                 decd5dff1128c3f63135758151df831280c99cf938b6bf06a8e5ec7cf69efa2f
```

The current recheck hash is
`260e6b63a9ae564892d195d4140c75d7fa23820286442ef775e241d8775cf594`, not the prep-time
`d8cb4063…` input. Under the report's own RC4 invalidation rule, the stored all-pass result is
therefore stale even before the new required cases are added.

In addition, the JSON report has only `cases`, `inputs_sha256`, `python`, `suite`, `utc`,
`validator`, `validator_sha256`, and `validator_version_line` at top level. It lacks the
route-draft §4 branch/HEAD, working-tree/index state, UTC start/end, and complete input hash/byte
records; its `inputs_sha256` entries are exclusively fixture paths. The work report supplies some
capture metadata but does not fill all per-run RC4 fields.

**Required:** after correcting the validator and matrix, regenerate results and record the full
RC4 run bundle (root, branch, full HEAD, dirty/index/untracked state, every input's path/bytes/hash,
UTC start/end, command/cwd/version/stdout/stderr/exit, and FS error/absence evidence). Synchronize
all result hashes in the work report. Supervisor acceptance is still a separate required step.

## Case coverage matrix

“PASS” below means the case's expected exit and exact FAIL-name set matched in the independent
isolated run of the unmodified current runner. Additional probes are listed separately.

| # | Case | Expected behavior | Independent result | Status |
|---:|---|---|---|---|
| 1 | `positive_post_addendum` | exit 0 | exit 0, no FAILs | PASS |
| 2 | `positive_decision_id` | exit 0 via parsed ID | exit 0 | PASS |
| 3 | `pre_addendum_sim` | exit 1, exact pre-FAIL set | matched | PASS |
| 4 | `live_direct_pre` | exit 1, exact pre-FAIL set | exit 1, but P6 now PASSes; expected set stale | **MISMATCH** |
| 5 | `usage_missing_date_arg` | exit 2 | exit 2 | PASS |
| 6 | `usage_impossible_exec_date` | exit 2 for 2026-02-30 | exit 2 | PASS |
| 7 | `usage_unknown_flag` | exit 2 | exit 2 | PASS |
| 8 | `missing_plan_file` | exit 2 | exit 2 | PASS |
| 9 | `missing_recheck_file` | exit 2 | exit 2 | PASS |
| 10 | `missing_decisions_file` | exit 2 | exit 2 | PASS |
| 11 | `access_err_plan_is_dir` | EISDIR → exit 2 | exit 2 | PASS |
| 12 | `access_err_root_is_file` | ENOTDIR → exit 2 | exit 2 | PASS |
| 13 | `duplicates_present` | exit 1, P1/P2/P8c | matched | PASS |
| 14 | `dangling_symlink` | present, exit 1, P1/P8c | matched | PASS |
| 15 | `altered_addendum` | exit 1, P4b | matched | PASS |
| 16 | `duplicate_addendum` | exit 1, exact cascade | matched | PASS |
| 17 | `malformed_date` | exit 1, P4b/P4c/P4d | matched | PASS |
| 18 | `stale_date` | exit 1, P4d only | matched | PASS |
| 19 | `misplaced_addendum` | exit 1, P9 | matched | PASS |
| 20 | `glued_no_trailer` | exit 1, P9 | matched | PASS |
| 21 | `fifth_d5_line` | exit 1, P5 | matched | PASS |
| 22 | `copies_remain_plan` | exit 1, P7a + P7b diagnostic | matched | PASS |
| 23 | `mapping_only_substring` | exit 1, P6 | matched with stored fixture; regeneration contaminates it | PASS / REGEN FAIL |
| 24 | `wrong_section_id` | exit 1, P6 | matched with stored fixture; regeneration contaminates it | PASS / REGEN FAIL |
| 25 | `tampered_selfhash` | exit 2 | exit 2 | PASS |
| 26 | `version_flag` | exit 0 and version token | matched | PASS |

Independent additional probes:

| Probe | Required result | Actual | Status |
|---|---|---|---|
| Negated/non-replacement P6 markers in §4 | exit 1, P6 failure | **exit 0, RESULT: PASS** | **FALSE ACCEPT** |
| CRLF raw bytes in approved addendum | exit 1, P4b failure | **exit 0** | **FALSE ACCEPT** |
| CRLF raw bytes in a frozen historical line | exit 1, P5 failure | **exit 0, P5 PASS** | **FALSE ACCEPT** |
| Extra blank before addendum | exit 1, P9 failure | **exit 0** | **FALSE ACCEPT** |
| Altered frozen historical text | exit 1 | exit 1, P3 + P5 FAIL | PASS |
| Missing plan (ENOENT) | exit 2, ERROR | exit 2, ERROR | PASS |
| Plan path is a directory (EISDIR) | exit 2, ERROR | exit 2, ERROR | PASS |

## Integrity and authorization evidence that passed

Independent extraction/comparison produced:

```text
approved_addendum_lines: 14
approved_addendum_bytes: 1360
approved_addendum_sha256: d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd
addendum_exactly_matches_checklist: True
frozen_lines_exactly_match_live_55_63_75_86: True
pre_plan_exactly_matches_live_plan: True
post_plan_exact_approved_insertion: True
report_validator_hash_matches_current: True
current_validator_sha256: 3f19757f1524a08f531f358f5860033257f7e464a79f1514ba60cad3f220da7f
stored_case_count: 26
stored_all_cases_pass: True
stored_fixture_hash_entries: 19
fixture_hash_mismatches: 0
```

Thus the embedded addendum constant and current fixture bytes are intact; the blocking issues are
false-accept behavior, stale/regenerating tests, and incomplete/stale evidence—not a corrupted
approved-block hash.

Authorization/scope checks:

- `decisions.md:371` selects Route A, names developer `3d3fc688`, and authorizes
  `plans/phase6-c4-validator/validator.py` plus `plans/phase6-c4-validator/tests/`; the supplied
  work report is the requested review artifact.
- The validator package and work report are untracked at those expected paths. The tracked
  modifications to `decisions.md`, `plans/phase6-execution-plan.md`, and
  `plans/stale-claims-recheck.md` belong to the separately recorded decision/gate streams in this
  shared worktree; no unauthorized validator-stream edit was inferred from them.
- `git diff --exit-code -- plans/phase-plan.md` produced no output and returned **0**. Its SHA-256
  remains `6249014830a5dffac698d153086df0893c4d08bf65ddd16417631119f3ebee8b`.
- `git diff --check` returned **0** with no output.
- The isolated current-input and regeneration runs both reported
  `repository_validator_tree_unchanged: True`.

## Direct command evidence

```text
$ python3 plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --root .
PASS P6 recheck section 4 amended or decision ID verified in designated record
FAIL P4a exactly one addendum block  count=0
FAIL P4b addendum block bytes match approved block  no single block
FAIL P4c addendum date is a real calendar date  no single block
FAIL P4d addendum date equals captured execution date  no single block
FAIL P8a addendum names e4-auth-runbook-path-consistency-review.md
FAIL P8a addendum names e6-gate-run-checklist-draft.md
FAIL P8a addendum names manifest-pending-recheck.md
FAIL P8b absence claims qualified in block
FAIL P9 addendum placed between Phase 0 table and Blocked heading
RESULT: FAIL [the nine listed P4/P8/P9 predicates]
exit=1
```

A positive run using the approved post-plan fixture and the current live recheck/decisions returned
`RESULT: PASS`, exit 0. This confirms that the live-suite mismatch is the runner's stale exact P6
expectation, not a failure of the current independent recheck amendment.

The required changes above must be closed and independently rerun before this validator can be
approved for supervisor acceptance or C4 signoff use.
