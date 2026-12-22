# Independent re-review — Phase 6 C4 Route-A validator (s39, round 2)

**Verdict: APPROVED**  
**Date:** 2026-12-20  
**Scope:** Read-only verification that all five required changes in
`plans/review-p6-c4-validator-s39.md` are closed in developer `3d3fc688`'s rev-2 validator,
fixtures, builder, test runner, RC4 reports, and work record.

No repository validator, test, fixture, result, plan, or source file was edited by this review.
Because the supplied builder and runner write generated artifacts, independent regeneration and
testing used unmodified copies under auto-removed `/home/node/tmp/opencode/` directories. The
repository package's before/after hashes were identical.

## Verdict and remaining changes

All five prior findings are closed. The independently regenerated suite passed **35/35**, all
independently constructed former false-accept probes now fail closed with the required predicate
sets, all recorded input hashes match current bytes, and the protected live phase plan is
untouched. **No remaining validator changes are required.**

This is independent-verifier approval for the next step, supervisor acceptance. It is not itself
C4 execution authorization or C4 signoff.

## Closure of the five required changes

### 1. Exact P6 §4 replacement / decision-ID alternative — closed

`validator.py:204-218` now extracts the §4 region and compares it exactly with the frozen,
hash-checked `FROZEN_SECTION_4`; the alternative still parses IDs from the addendum and verifies
them in the designated decisions input. The embedded region is the independently reviewed
pending-insertion amendment, not arbitrary marker prose.

The builder reconstructs the amended recheck solely as frozen pre-amendment bytes plus the exact
reviewed §4 region and asserts equality with the live recheck (`build_s39.py:41-61`). Its frozen
§4 SHA-256 is `d62256d54fac77ce5c452ad5cdc75e73ef50f7e7ed7f7864159896322446a6ed`.

Independent negated-marker probe:

```text
independent_negated_p6: exit=1 fails=['P6 recheck section 4 exact approved amendment or verified decision reference']
```

The supplied altered-replacement, wrong-section, and unrelated-substring cases also passed their
negative expectations in the 35-case run.

### 2. Raw-byte comparison without newline normalization — closed

`read_doc()` now uses `read_bytes()` followed by strict UTF-8 decoding (`validator.py:82-92`), so
CRLF cannot be silently normalized to LF before comparison. Decode errors produce exit 2.
Independent raw-byte mutations produced:

```text
independent_crlf_addendum: exit=1 fails=['P4b addendum block bytes match approved block']
independent_crlf_historical: exit=1 fails=['P5 frozen D5 historical lines preserved exactly']
independent_mixed_endings: exit=1 fails=['P4b addendum block bytes match approved block', 'P5 frozen D5 historical lines preserved exactly']
```

These are independently constructed mutations, not merely reruns of the maintainer's fixtures.

### 3. Exact immediate P9 placement — closed

`validator.py:237-246` now requires the addendum to start immediately after the Phase 0 table, have
one blank trailer line, and be followed immediately by the `Blocked on explicit user
authorization` heading. Independent placement mutations produced:

```text
independent_extra_blank: exit=1 fails=['P9 addendum at approved insertion point with approved context']
independent_intervening: exit=1 fails=['P9 addendum at approved insertion point with approved context']
```

The retained after-heading and glued/no-trailer cases also passed their P9-only negative checks.

### 4. Frozen regeneration, live expectation, and EACCES — closed

An external copy of the unmodified builder successfully regenerated the validator and fixtures
from the frozen baselines while verifying current live inputs:

```text
builder_exit: 0
builder_ok: OK validator rev2 written: 13643 bytes; 33 fixture entries; frozen baselines + live sync verified
regenerated_validator_and_fixture_files: 28
regenerated_hash_mismatches: 0
```

The stale live expectation is fixed: P6 now passes on the amended live recheck, leaving the exact
nine-name P4/P8/P9 failure set while the addendum remains absent. The direct live run independently
confirmed this (below).

EACCES was tested both by the suite's `mock_eacces.py` case and by an independently written wrapper
that patched `os.lstat` to raise `PermissionError` on a checked duplicate:

```text
access_eacces_mock              exit=2 expected=2 verdict=PASS
independent_eacces_mock: exit=2 fails=[]
  ERROR cannot stat '…/fs_clean/e4-auth-runbook-path-consistency-review.md': [Errno 13] independent mock EACCES (absence is ENOENT only)
```

Thus ENOENT remains the only absence result; EACCES is an error, not absence.

### 5. RC4 evidence bundle and synchronized hashes — closed

The regenerated JSON now contains root, branch, full HEAD, porcelain/staged/unstaged/untracked
state, UTC start/end, Python/validator versions, 36 path/byte/SHA-256 input records, eight lstat
filesystem records, and 35 per-case records with command, cwd, UTC start/end, stdout, stderr,
expected/actual exit, and exact FAIL sets.

Independent metadata/hash checks:

```text
recorded_inputs: 36
current_input_mismatches: 0
all_35_exact_exit_and_fail_sets: True
exit_distribution: {0: 3, 1: 21, 2: 11}
root_branch_head_match_current: True
required_rc4_fields_present: True
all_case_capture_fields_present: True
fs_states: ['ENOENT(absent)']
```

All artifact hashes printed below occur verbatim in `plans/work-p6-c4-validator-s39.md` and match
the actual files:

```text
validator.py             431cd7199a8815d204baffb4b63612e4eac8725766b65bdbcd3be5d4c364f592  listed_in_work=True
build_s39.py             10dbc2651bce5a0e088a4453eeb002b61730275a26965f77dbb2bb2d8f4440a2  listed_in_work=True
run_tests.py             ee5e5c47672e84f37ae972c427c37819d50b9e1e4a59e146c78b7f23d373fbce  listed_in_work=True
mock_eacces.py           997c9545ebcb96db87d05939d4cf150d97da5411ee4e700a440d0e8a2c3fbc93  listed_in_work=True
validator_template.py.tmpl ca80101c98b9e65e1679e2a0ae124eaf4a9efa38c763b5c64e5acab003ca4938  listed_in_work=True
test-results-s39.json    ae5fad0dc1e23d3d79f3f0200b7b7a1294fa6a397b51480053226a3672211f9a  listed_in_work=True
test-results-s39.md      1138216ede3a0c09a39d7febb13d88171f512c4c150ffb2b39da58fb296dbf99  listed_in_work=True
```

## Independent full-suite and regeneration run

To honor the read-only constraint, the complete package plus the four live inputs were copied to
an external temporary root. The unmodified `build_s39.py` was run there, then the unmodified
`run_tests.py` was loaded with only its external tamper-output directory redirected. This exercised
the copied code and fixtures without writing repository results or the repository dangling-symlink
fixture.

```text
suite_exit: 0
case_count: 35
pass_count: 35
mismatch_count: 0
live_direct_pre              exit=1 expected=1 verdict=PASS
access_eacces_mock           exit=2 expected=2 verdict=PASS
p9_extra_blank_before        exit=1 expected=1 verdict=PASS
p9_intervening_content       exit=1 expected=1 verdict=PASS
p6_negated_markers           exit=1 expected=1 verdict=PASS
p6_altered_replacement       exit=1 expected=1 verdict=PASS
bytes_crlf_addendum          exit=1 expected=1 verdict=PASS
bytes_crlf_historical        exit=1 expected=1 verdict=PASS
bytes_mixed_endings          exit=1 expected=1 verdict=PASS
ALL-CASES: PASS
repository_validator_tree_unchanged: True
repository_source_file_count: 34
```

The runner checks both exact exit codes and exact FAIL-name sets; no case was accepted merely
because it returned a generic nonzero status.

## Case coverage summary

| Required behavior | Cases independently rerun | Result |
|---|---|---|
| Positive exact §4 and parsed decision-ID routes | `positive_post_addendum`, `positive_decision_id` | PASS, exit 0 |
| Pre-addendum and current live fail-closed state | `pre_addendum_sim`, `live_direct_pre` | PASS, exit 1 with exact 10/9-name sets |
| Usage/calendar/missing-path errors | missing/impossible date, unknown flag, missing plan/recheck/decisions | PASS, exit 2 |
| Encoding/access errors | invalid UTF-8, EISDIR, ENOTDIR, independent and supplied EACCES | PASS, exit 2 |
| Filesystem presence | duplicates, copy directory, dangling symlink | PASS, exit 1 with exact P1/P2/P8c sets |
| Addendum/date integrity | altered, duplicate, malformed date, stale date | PASS with exact P4 sets |
| Placement | after heading, glued, extra blank, intervening content | PASS, P9-only failures |
| Historical lines and whole-file P7 | fifth D5 line, CRLF historical, `copies remain` + diagnostic | PASS with exact P5/P7 sets |
| P6 negative authority checks | unrelated substring, wrong section, negation, altered replacement | PASS, P6-only failures |
| Self-integrity/version | tampered hash, `--version` | PASS, exits 2/0 |

## Direct live command

```text
$ python3 plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --root .
exit_code: 1
fail_count: 9
PASS P6 recheck section 4 exact approved amendment or verified decision reference
RESULT: FAIL ['P4a exactly one addendum block', 'P4b addendum block bytes match approved block', 'P4c addendum date is a real calendar date', 'P4d addendum date equals captured execution date', 'P8a addendum names e4-auth-runbook-path-consistency-review.md', 'P8a addendum names e6-gate-run-checklist-draft.md', 'P8a addendum names manifest-pending-recheck.md', 'P8b absence claims qualified in block', 'P9 addendum at approved insertion point with approved context']
```

This is the expected pre-execution state: the live phase plan has no addendum, while the independent
§4 amendment is present and exact.

## Scope and protected-file checks

```text
$ git diff --check
(no output)
rc=0

$ git diff --exit-code -- plans/phase-plan.md
(no output)
rc=0

$ sha256sum plans/phase-plan.md
6249014830a5dffac698d153086df0893c4d08bf65ddd16417631119f3ebee8b  plans/phase-plan.md
```

`plans/phase6-c4-validator/` and `plans/work-p6-c4-validator-s39.md` are the validator stream's
expected untracked artifacts. The separately recorded decision/gate streams still have tracked
modifications to `decisions.md`, `plans/phase6-execution-plan.md`, and
`plans/stale-claims-recheck.md` in the shared worktree; no additional validator-stream write was
found or attributed to those paths. The only file written by this review is this report.

All five prior CHANGES_REQUESTED items are independently verified closed.
