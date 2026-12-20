# Independent review — Phase 6 C5 precondition 1 validator suite (s40)

**Verdict: CHANGES_REQUESTED**  
**Date:** 2026-12-20  
**Developer reviewed:** `98422d76`  
**Artifacts reviewed:**

- `plans/phase6-c5-validator/validator.py`
- `plans/phase6-c5-validator/tests/` (builder, fixtures, runner, results)
- `plans/work-p6-c5-validator-s40.md`

The suite is executable and its 32 tests reproduce as green, but it is not a fail-closed V1–V7
implementation of the governing contracts. A full CLI invocation with no frozen table, execution log,
repository root, rewrite table, pre/post JSON, or protected list returned **overall PASS, exit 0**.
The real prep's frozen table parses as zero rows. V2/V4/V5/V6/V7 omit required predicates, and the
fixture matrix lacks many conditions expressly required by contingency-audit §1.

This review was read-only except for this output file. It did not edit the validator, fixtures,
governing plans, live sources, checker, or work report. External probe inputs were written under
`/home/node/tmp/opencode/review-c5-validator-probes/`, outside the repository.

## Required changes

### 1. Make every required input mandatory in the selected mode; remove all PASS-by-skip paths

The CLI defaults all inputs to `None`. The implementation then explicitly returns success without
performing the selected check:

| Location | Current false-success behavior |
|---|---|
| `validator.py:286-309` | Missing/nonexistent frozen table degrades V1 to manifest-only PASS. |
| `validator.py:341-364` | Missing execution log degrades V2 to manifest-only PASS. |
| `validator.py:406-408` | No `--root` makes V3 PASS without checking content. |
| `validator.py:497-499` | No `--root` makes V4 PASS; an empty rewrite table also passes. |
| `validator.py:571-573` | No pre/post JSON makes V5 PASS without comparison. |
| `validator.py:685-691` | No root or protected list makes V7 PASS without tree/LIVE checks. |

Independent full-suite reproduction:

```text
$ python3 plans/phase6-c5-validator/validator.py \
    --manifest plans/phase6-c5-validator/tests/fixtures/clean/manifest.txt \
    --summary plans/phase6-c5-validator/tests/fixtures/clean/summary.md
V1 PASS (manifest-only): 2 rows parsed, grammar valid, no duplicates
V2 PASS (manifest-only, no exec log): 2 moves in manifest
V3 PASS (no repo_root): skipped filesystem hash check
V4 PASS (no repo_root): 0 rows approved, skipped live check
V5 PASS (no pre/post JSON): skipped identity comparison
V6 PASS: summary content verified
V7 PASS (no repo_root): skipped tree hygiene check
RESULT: PASS  pass=7 fail=0 error=0
incomplete_matching_summary_rc=0
```

This violates prep §10 (“all validators exit non-zero on any deviation”), audit §1/§6.1, and the
report's own fail-closed claim. A missing required input is not a successful predicate.

**Required:** define explicit preflight and post-move modes and their mandatory inputs. Reject absent,
empty, malformed, or inaccessible required inputs before running validators. No selected V1–V7 check
may report PASS by skipping its predicate. If a manifest-free preflight is supported, it must directly
parse the approved prep and current Git/filesystem state as audit §1 phase A requires; it must not
silently turn into a manifest-only parse. Add CLI-level negative tests for every omitted input.

### 2. Implement the actual prep grammar and complete V1 fail-closed checks

The real prep §2 rows have the form:

```text
| 1 | `plans/action-items.md` → `plans/archive/action-items.md` | `analysis` | yes | — | 101 | `<sha>` |
```

The fixture instead uses a different four-column table without IDs, backticks, tracking, or C2 fields.
Against the actual governing file:

```text
real_prep_frozen_rows_parsed: 0
real_prep_rewrite_rows_parsed: 69
```

`parse_frozen_table()` also silently skips malformed pipe rows and silently keeps only the first
duplicate (`validator.py:149-176`). It does not validate contiguous/unique IDs, unique sources and
destinations, current bytes/hash/line count, tracking state, destination collisions, protected paths,
or C2 decision status required by audit §1 phase A.

Additional V1 defects independently reproduced:

```text
V1_wrong_single_date_ok: True
  date changed from 2026-12-20 to 1999-01-01; still matches frozen and passes

V1_legal_space_filename_ok: False
  legal `src/my plan.md -> archive/my plan.md` rejected as bad grammar

V1_duplicate_frozen_rows_parsed: 2
  duplicate frozen row silently discarded

V1_missing_frozen_table_ok: True
  nonexistent frozen path degrades to manifest-only PASS
```

The manifest regex uses `\S+` for paths (`validator.py:53-59`), so it cannot implement the legal
space-containing basename grammar in prep §8. `BASENAME_RE` is defined but never applied. Only a
single date value is checked; it is not compared with the recorded execution day. Duplicate detection
uses only `(src,dst)`, not exact duplicate rows/IDs across all required fields.

**Required:** parse the real §2/§5/§7 tables with a strict Markdown-table parser, including C1/C2/C3
scope and all frozen metadata. Reject malformed, duplicate, noncontiguous, wildcard, collision, and
wrong-field rows in both directions. Support legal spaces exactly as §8 specifies. Validate the actual
execution date, current preflight hashes/lines/tracking, and all phase-A stop conditions. Use fixtures
derived from the real grammar, not a simplified incompatible schema.

### 3. Implement V2's five-source, per-row state reconciliation and duplicate rejection

V2 currently compares only the manifest, a two-column execution-log set, and source-absent/
destination-present filesystem state. It does not consume or validate:

1. staged and unstaged `git status --porcelain=v2 -z` rename pairs;
2. cached and unstaged `git diff --name-status -M` results;
3. committed rename records from `git log --diff-filter=R ...`;
4. per-row pre-move tracking and expected operation/state transitions;
5. the exact execution-log schema (source, destination, tracking, operation, timestamp, resulting
   state) required by audit §1 phase B;
6. archive Markdown destinations outside the approved destination/summary set.

The execution-log parser accepts variable whitespace/columns, ignores malformed lines, and converts
records to a set. Duplicate operations disappear:

```text
V2_duplicate_exec_operation_ok: True
V2_missing_exec_log_ok: True
```

This does not implement the audit's “missing/extra/duplicate operation” failure rule or prep §10 V2's
five independent sources. The report's claim that it “defines expected state per row” is unsupported
by the code.

**Required:** implement strict, schema-valid execution-log parsing and all five evidence sources.
Reconcile each source in both directions according to tracked/untracked state, without equating unlike
Git and filesystem datasets. Reject duplicates, extra moves, both-present, missing source/destination,
collisions, changed tracking, and unapproved archive files. Add tracked, untracked, committed, staged,
and unstaged fixtures.

### 4. Complete V3/V4 rewrite validation and add every rewrite class/kind

V3 has useful exact-hash and inverse-rewrite fixtures, but it accepts a pre-move source when the
destination is absent (`validator.py:421-427`), despite being a post-move content check. It does not
validate manifest line counts, rewrite identity/kind, or the claimed `difflib` no-other-change check;
`difflib` is not imported or used. Exact frozen-hash comparison does constrain arbitrary extra edits
in the simple fixture, but that is not a substitute for the specified operation sequencing and exact
rewrite-row validation.

V4 compares only line/target and resolution. It ignores the approved `kind`, owner set, row number,
and class-specific target semantics. Its aggregate loop scans only files named by supplied rewrite
rows, not the moved tree, so an old target in another moved file is invisible. Empty or duplicate
approved rows pass:

```text
V4_empty_rewrite_set_ok: True
V4_wrong_kind_ok: True
V4_duplicate_rows_ok: True
```

Every V3/V4 rewrite fixture is an **R1 link**. There are no R2, R3, or R4 cases, no image or
definition cases, no R4 correct-label/old-target distinction, no missing/extra rewrite, no wrong-line,
no wrong-owner, and no old target elsewhere in the moved tree. This fails audit §1's explicit “each
rewrite class including R4” requirement and prep §10 V4's exact 69-row identity and per-class zero
occurrence checks.

**Required:** validate the exact approved 69-row set, including source/line/kind/old/new/class/owner;
scan the entire moved tree for remaining old targets by class; reject empty, duplicate, missing,
extra, wrong-kind, wrong-owner, unresolved, and out-of-scope rewrites. Add R1/R2/R3/R4 and
link/image/definition positive and negative fixtures, including R4 label retention.

### 5. Use complete checker identities and fail closed on malformed/incomplete V5 reports

Audit §1.1 V5 requires source, line, kind, target, **and resolved path/status**. The implementation
uses only `(path,line,target)` (`validator.py:581-582`) and ignores warnings and report completeness.
Independent probe:

```text
V5_kind_and_resolved_drift_ok: True
  pre:  a.md:1 link  x.md resolved=/old/status
  post: a.md:1 image x.md resolved=/new/status
  result: PASS, 0 new identities
```

Malformed JSON returns a predicate-style exit 1 even though the documented convention assigns
IO/malformed errors to exit 2:

```text
V5_malformed_json_CLI_rc: 1
V5 ERROR: cannot parse JSON: Expecting property name enclosed in double quotes ...
```

Missing `broken` arrays default to empty, and counters/root/resolved fields are not validated. The
suite has no malformed/wrong-typed JSON, missing report, counter/array mismatch, human↔JSON mismatch,
warning, resolved-status drift, or evidence-write failure cases required by checklist §1.

**Required:** validate complete checker JSON schemas and counters, compare full identities including
kind and resolved path/status, handle warnings according to the absolute gate, and map malformed or
missing evidence to the documented error exit. Add the checklist §1.3 failure matrix and CLI tests.

### 6. Implement V6's required content, actual-operation rows, dates, and links

V6 currently checks only nonempty text, the substring `CONSOLIDATION-SUMMARY`, two README strings,
any date-shaped string, and at least one of source/destination per manifest row. It does not check C2
decision IDs, the C4 edit list, actual dates, one actual operation row per manifest line, or a
meaningful pointer to the preserved flat draft. The clean fixture itself contains none of those C2/C4
or flat-draft details and passes:

```text
V6_without_C2_C4_or_flat_pointer_ok: True
V6_token_only_summary_ok: True
  content: CONSOLIDATION-SUMMARY docs/README.md plans/README.md 1999-01-01
```

A missing summary produces an incidental internal `AttributeError`, not a defined missing-input
validation error:

```text
V6_missing_summary_CLI_rc: 2
V6 INTERNAL ERROR: AttributeError: 'NoneType' object has no attribute 'read_text'
```

**Required:** validate the actual summary schema and operation records, exact C2 IDs/C4 edits/dates,
flat-draft preservation pointer, and all relative links using checker semantics. Reject token-only
and proposed-rather-than-executed summaries. Add missing/wrong/duplicate/extra operation, wrong date,
missing decision/edit/pointer, and broken-link fixtures.

### 7. Implement full V7 tree hygiene, not only protected-path presence/status

V7 does not enforce prep §10's allowed overall status set or reject unapproved files. It checks only
that non-allowed protected paths exist and do not appear with selected Git statuses. Against the
current shared repository:

```text
V7_current_repo_with_unrelated_changes_ok: True
V7 PASS: 1 protected paths checked, no violations
current_git_status_lines: 44
```

It also skips allowed protected paths entirely, uses non-NUL Git output unsuitable for arbitrary legal
paths, and has no unexpected-status, unapproved creation, deletion, rename, allowed-C4-edit, or
archive-destination fixtures.

**Required:** compare the complete NUL-safe Git/filesystem change set with the exact approved moves,
C4 edits, indexes, manifest, summary, and evidence outputs; reject everything else. Validate both
protected and allowed-edit paths without skipping required C4 validation. Add unexpected change,
untracked extra, deletion, rename, legal-space path, and allowed/disallowed LIVE fixtures.

### 8. Expand the test matrix and make its exit evidence real

Reproduction of the submitted command succeeded:

```text
$ python3 plans/phase6-c5-validator/tests/run_tests.py
Total: 32  Passed: 32  Failed: 0
exit_code=0
stdout_lines=33 stderr_lines=0
```

However, `run_tests.py:31-46` calls functions directly and synthesizes exit 0/1 from their Boolean;
it does not execute the CLI. Therefore the recorded “exit” values do not test argument validation,
exception mapping, or overall exit conventions. Thirteen cases expect PASS, including the fail-open
manifest-only/no-JSON/no-protected cases.

Coverage against audit §1 required conditions:

| Required condition | Current coverage |
|---|---|
| Clean paths | Partial — simplified two-row fixture |
| Expected tracked/untracked moves | **Missing** |
| Missing source / missing destination | **Missing** (unused fixture files do not constitute executed cases) |
| Both source and destination present | **Missing** |
| Destination collision | **Missing** |
| Changed hash / line count | Hash only; line-count case absent |
| Changed tracking state | **Missing** |
| Duplicate/malformed rows | Manifest only; frozen/log/rewrite duplicates absent |
| Filenames containing spaces | **Missing; implementation rejects legal case** |
| Changed/absent execution log | Set mismatch only; absent log incorrectly PASS |
| Missing C2 decision | **Missing** |
| Extra move | Log extra partially; filesystem/Git extra absent |
| Every rewrite class including R4 | **Missing; R1 links only** |
| Full pre/post identity and warning cases | Partial triple only; kind/resolved/warnings absent |
| Access/missing-input fail-closed | Missing file only; absent optional inputs incorrectly PASS |
| CLI exit-code conventions | **Missing; direct function calls only** |

**Required:** add all missing conditions as executed tests, invoke the CLI for exit-code evidence,
and make incomplete/access/malformed cases expect nonzero for the correct reason—not merely any
nonzero or an incidental exception. Record environment and actual command results after correction.

## Live preflight and stream-scope evidence

The current live preflight reproduces the report's blocked result:

```text
$ python3 plans/phase6-c5-validator/validator.py --validators V1 V2 V3 V4 V5 V6 V7 --root .
V1 INTERNAL ERROR: AttributeError: 'NoneType' object has no attribute 'read_text'
V2 INTERNAL ERROR: AttributeError: 'NoneType' object has no attribute 'read_text'
V3 INTERNAL ERROR: AttributeError: 'NoneType' object has no attribute 'read_text'
V4 PASS: 0 rewrites verified, 0 remaining old-target occurrences
V5 PASS (no pre/post JSON): skipped identity comparison
V6 INTERNAL ERROR: AttributeError: 'NoneType' object has no attribute 'read_text'
V7 PASS (no protected paths): skipped LIVE protection check
RESULT: FAIL  pass=3 fail=0 error=4
live_preflight_rc=2
```

`plans/reference-manifest.txt` and both checked execution-log locations are absent. Thus C5 is indeed
blocked, and the work report truthfully says so. But three PASS labels are unsupported skips and the
other failures rely on incidental internal exceptions; this is not adequate fail-closed validation.

Final reviewed source/report hashes:

```text
26684475ee328c6a3e088bc525acee5d54dc730e52d86aaca939027bc706042d  validator.py
cd34c8b5157dc0cae2e0a608ed2c53ee6f80cb928f7185e6e9f4518cb8a23cee  tests/run_tests.py
7e59f118d44709a716422b8f2941898a5b6bd71156a67bc39213cfc93b6b1cb5  tests/build_fixtures.py
b87e884dab182f2e97e9ca73151c29ca650e6ad748c28a4013c0f220a653bc01  work-p6-c5-validator-s40.md
```

```text
$ python3 -m py_compile plans/phase6-c5-validator/validator.py \
    plans/phase6-c5-validator/tests/run_tests.py \
    plans/phase6-c5-validator/tests/build_fixtures.py
py_compile_rc=0

$ git status --short -- plans/phase6-c5-validator plans/work-p6-c5-validator-s40.md
?? plans/phase6-c5-validator/
?? plans/work-p6-c5-validator-s40.md

$ git diff --check
diff_check_rc=0
```

Within shared-worktree evidence, the declared stream footprint is the validator directory and work
report. Pre-existing modifications to `plans/phase6-c5-prep-s23.md` and
`plans/phase6-execution-plan.md` belong to the separate governing-plan amendment stream; this review
found no evidence attributing them to the validator developer. No live plan/source edit was made by
this review.

## Acceptance matrix

| Requirement | Result |
|---|---|
| Executable validator and reproducible tests | PASS — compile and 32/32 runner exit 0 |
| Full selected V1–V7 fails closed without inputs | **FAIL — reproduced overall PASS exit 0** |
| Real frozen-prep grammar and phase-A preflight | **FAIL — zero real rows parsed; metadata absent** |
| V1 exact fields/date/duplicates/legal paths | **FAIL** |
| V2 five-source/per-row state equality | **FAIL** |
| V3 exact post-move content/rewrite allowance | **FAIL — incomplete sequencing/line/rewrite checks** |
| V4 exact identity/kind/classes/tree-wide zero occurrences | **FAIL** |
| V5 full identity/resolved status/malformed evidence | **FAIL** |
| V6 summary operations/decisions/dates/draft/links | **FAIL** |
| V7 complete tree hygiene/LIVE protection | **FAIL** |
| Audit §1 fixture condition matrix | **FAIL — substantial omissions** |
| Actual CLI exit/access/missing-input tests | **FAIL** |
| Live preflight truthfully blocked | PASS as status; implementation uses skips/internal errors |
| Scoped validator/report outputs; no attributed live edits | PASS within shared-worktree evidence |
| `git diff --check` | PASS — exit 0 |

The eight required correction groups above must be closed and independently retested before this
validator suite can satisfy C5 precondition 1. C5 remains **BLOCKED**.
