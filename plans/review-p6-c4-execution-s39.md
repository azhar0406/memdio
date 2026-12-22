# Independent review — Phase 6 C4 execution (s39)

**Verdict: CHANGES_REQUESTED**  
**Date:** 2026-12-20  
**Developer reviewed:** `c01f0e2f`  
**Execution detail reviewed:** `plans/work-p6-c4-execution-s39.md`

The D5 supersession insertion itself is correct: it is the only change in the execution-scoped
`plans/phase-plan.md` diff, comprises exactly 14 insertions and zero deletions, is byte-identical to
the approved block, preserves the historical lines, and passes the accepted validator. Step 0,
row-10 no-op BUMP, §4, and ACTIVE items 5/12 also have the required evidence.

Approval is blocked by the separately authorized link criterion. The required `c3_link_gate`
archive-warn run reports **386 live failures**, not `live_fail=0`, and the execution detail wrongly
says those archive-warn failures are all snapshot copies. The global relative-link baseline and the
zero-new-failure result for `plans/phase-plan.md` do pass, but they do not satisfy the missing
archive-warn condition.

This review was read-only except for this output file. No plan, validator, test, fixture, script, or
other repository file was edited.

## Required changes

### 1. Supply link evidence that satisfies the actual C4 waiver

`decisions.md:362-372` authorizes a named, C4-scoped non-strict waiver requiring contemporaneous
archive-warn evidence with **FAIL=0 on live docs**, with pre-existing scratch failures excluded.
The independent archive-warn run instead produced:

```text
exit_code: 2
OK=595  WARN=6  FAIL=386
live_fail=386 live_warn=0 archive_downgraded_warn=6 archive_native_warn=0
```

Therefore the authorized criterion is not met. Provide a conforming archive-warn run with
`live_fail=0` using the authorized archive classification/exclusions, or obtain and record an
explicit supervisor decision amending the waiver to cover the actual nonzero live-failure state.
Do not treat `plans/phase-plan.md` having zero diagnostics as equivalent to the required global
live-document result. C4 signoff cannot be approved on the current link evidence.

This finding does not request unrelated link remediation inside C4's approved one-file edit
boundary. It requires valid waiver evidence or a new explicit authorization before acceptance.

### 2. Correct the execution record's archive-warn failure classification

`plans/work-p6-c4-execution-s39.md:154-156` says archive-warn's failures are all under
`phase5-results/source-snapshot-*`. The independent output disproves that statement: the 386 entries
classified as live comprise **96 under `plans/`**, **32 under `.pytest-tmp/`**, and **258 under
`phase5-results/`** (including source snapshots), across 59 source files.

Correct §7 to record the actual summary and classification. Retain the true statements that the
changed file has zero diagnostics and that the non-strict checker still reports the established
`OK=595 WARN=0 FAIL=392` baseline. Do not describe the link gate as green or the current
archive-warn result as satisfying the recorded waiver unless required change 1 is also resolved.

No correction is required to the approved addendum, its placement, the historical D5 lines, the
accepted validator, or the no-op dispositions.

## Authorization and scope

The tail of `decisions.md` independently establishes:

- `decisions.md:342-350`: the user opened the C4 gate; mechanism, widened boundary, independent §4
  ownership, execution-plan amendment, and row-10 no-op BUMP were approved.
- `decisions.md:359`: Route A was selected for a standalone validator prepared independently,
  reviewed separately, and accepted by the supervisor.
- `decisions.md:369-372`: the named non-strict link waiver requires live-document FAIL=0 in
  archive-warn mode, is scoped to C4, and expires at C4 signoff.
- `decisions.md:373-375`: the validator and gate amendments were accepted, and execution was
  assigned to developer `c01f0e2f` with `plans/phase-plan.md` as the only execution edit target.

The approved validator review is explicitly `APPROVED` and records an isolated **35/35** suite pass.
The approved gate-amendment review is also explicitly `APPROVED` and records the exact §4 amendment
and execution-plan changes. These approvals support execution; neither waives the separate
live-document link requirement.

The shared worktree contains other modified and untracked files. A global `git diff --name-only`
therefore includes unrelated streams and is not an attribution record for this executor. The
execution-scoped patch itself is exactly limited to `plans/phase-plan.md`; the row-10 target is
unchanged, and the execution-plan/recheck modifications are the separately reviewed gate stream.

## Step 0 — pre-execution re-grep evidence: PASS

The execution detail records all five required checks at **2026-12-20T08:29:11Z**, immediately
before the edit, including their expected/live results and exit codes. It records no anchor drift,
four absent paths, and a noisy 36-entry shared-worktree baseline rather than pretending the tree
was clean.

Because the live phase plan now contains the insertion, I independently replayed the textual
checks against `HEAD:plans/phase-plan.md`, which is the exact pre-insertion preimage:

```text
preimage_READY_NOT_DELETED_lines: [55]
preimage_whole_word_D5_lines: [55, 63, 75, 86]
preimage_Step0_text_anchors_match: True
```

The title and filesystem checks were also independently rerun against current inputs:

```text
$ rg -n -m 5 --max-columns 200 'D5 Deletion Status' plans/stale-claims-recheck.md
76:### 4. D5 Deletion Status — ACTIVE
recheck_title_rg_rc=0

e4-auth-runbook-path-consistency-review.md False
e6-gate-run-checklist-draft.md False
manifest-pending-recheck.md False
.cao-tasks/20261205-phase0-resume False
```

These `False` values are `os.path.lexists` results, not failed-command guesses. The historical
36-entry status count is contemporaneous report evidence; it cannot be reconstructed from the
mutable shared worktree after later streams ran. No Step 0 correction is required.

## Step 1 — exact patch, block bytes, and placement: PASS

Commands and observed results:

```text
$ git diff --numstat -- plans/phase-plan.md
14	0	plans/phase-plan.md

$ git diff --stat -- plans/phase-plan.md
 plans/phase-plan.md | 14 ++++++++++++++
 1 file changed, 14 insertions(+)

$ git diff --check -- plans/phase-plan.md
(no output)
diff_check_rc=0
```

`git diff -- plans/phase-plan.md` contains only the 14 approved `>` lines between the existing
`Auth packet` row and the existing blank line before the `Blocked` heading. Independent byte
extraction and reconstruction produced:

```text
inserted_lines: 14
inserted_bytes: 1360
inserted_sha256: d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd
validator_constant_equal: True
checklist_block_equal: True
one_approved_block: True
exact_14_line_insertion_from_HEAD: True
preimage_sha256: 6249014830a5dffac698d153086df0893c4d08bf65ddd16417631119f3ebee8b
current_sha256: 21fe8781239caa241ecb81afa646509ee1174c865765708516fea376065bdfbb
anchor_pre_line57: True
```

The reconstruction compared the complete current file with the Git preimage plus exactly the
approved bytes after preimage line 57; it was not merely a substring or token check. The resulting
line layout is:

```text
55: historical D5 READY row (unchanged)
57: | Auth packet | ... |
58-71: fourteen approved addendum lines
72: original blank line
73: ## Blocked on explicit user authorization (do not start)
```

Historical-line verification against preimage L55/L63/L75/L86 returned:

```text
historical_pre_lines_preserved: True
ready_not_deleted_historical_count: 1
nonquoted_D5_word_lines: [55, 77, 89, 100]
```

The four current nonquoted D5-word lines are the original four statements shifted by 14 lines;
the quoted addendum references are not misclassified as rewrites.

## Step 2 — row-10 no-op BUMP: PASS

The target already contains both the corrected count and the stale-label disposition:

```text
plans/review-phase-plan-r4-staleness-20261212.md L75:
  Root now holds **8** `.md` files ... The "11 live" figure is stale ...
plans/review-phase-plan-r4-staleness-20261212.md L98:
  root now 8 `.md` files ... the "11 live" ... description is stale.

corrected_8_count_present: True
11_live_flagged_stale: True
```

The file was not edited:

```text
$ git diff --exit-code HEAD -- plans/review-phase-plan-r4-staleness-20261212.md
(no output)
row10_unchanged_from_HEAD_rc=0
```

Together with `decisions.md:349` and the execution record's Step 2 log, this establishes the
required no-op BUMP. No target edit was due.

## Step 3 — independent §4 amendment: PASS

The execution correctly made no C4 edit to `plans/stale-claims-recheck.md`. Independent region
extraction from `### 4` through immediately before `### 5` produced:

```text
section4_sha256: d62256d54fac77ce5c452ad5cdc75e73ef50f7e7ed7f7864159896322446a6ed
section4_exact_frozen_amendment: True
resolved_marker: True
pending_insertion_wording: True
conditional_once_inserts_wording: True
historical_copies_remain_preserved: True
```

The amendment names the dated-supersession route and preserves the historical `copies remain`
clause. Its pending/conditional wording is the exact independently reviewed pre-execution
amendment; the execution record leaves any post-execution follow-through to the independent/C3
owner rather than exceeding C4's boundary. Validator P6 independently passes.

## ACTIVE items 5 and 12: PASS

### Item 5 — D4 commit status

The stale phase-plan D4 wording remains unedited, as required. Independent evidence confirms the
commit and clean current `.gitignore` status:

```text
$ git log -1 --format='%H %s' 62096dd
62096dd0d60a3b132ad777492445878c83c8939d chore(gitignore): correct pattern set (D4)

$ git show --stat --oneline --no-renames 62096dd -- .gitignore
62096dd chore(gitignore): correct pattern set (D4)
 .gitignore | 22 ++++++++++++++++++++++
 1 file changed, 22 insertions(+)

$ git status --short -- .gitignore
(no output)
```

The execution record correctly reports the `uncommitted` wording as an unqualified stale claim to
the plan owner and does not silently rewrite it outside the approved D5 boundary.

### Item 12 — E5 runbook path match

`rg --files --hidden -g 'e5-refreeze-apply-20261211.md' .` returned no path (rc 1). Explicit
`os.path.lexists` checks for root, `plans/`, and the historical `.cao-tasks` candidate all returned
`False`. The named document is therefore not present as a kept-live document requiring a C4 path
correction; the recorded no-action disposition is consistent with checklist §2.4 and prep §6.2.

## Accepted standalone validator: PASS

Independent command, with complete stdout and its actual exit code:

```text
$ python3 plans/phase6-c4-validator/validator.py --execution-date 2026-12-17 --root .
c4-validator 1.1.0-s39r2 exec_date=2026-12-17 root=.
PASS P1 absent: e4-auth-runbook-path-consistency-review.md
PASS P1 absent: e6-gate-run-checklist-draft.md
PASS P1 absent: manifest-pending-recheck.md
PASS P2 .cao-tasks/20261205-phase0-resume absent
PASS P3 historical READY row preserved exactly once
PASS P4a exactly one addendum block
PASS P4b addendum block bytes match approved block
PASS P4c addendum date is a real calendar date
PASS P4d addendum date equals captured execution date
PASS P5 frozen D5 historical lines preserved exactly
PASS P6 recheck section 4 exact approved amendment or verified decision reference
PASS P7a no unqualified 'copies remain' in phase plan (whole file)
DIAG P7b note: 'copies remain' present in recheck (owned by the frozen amendment)
PASS P8a addendum names e4-auth-runbook-path-consistency-review.md
PASS P8a addendum names e6-gate-run-checklist-draft.md
PASS P8a addendum names manifest-pending-recheck.md
PASS P8b absence claims qualified in block
PASS P8c filesystem state matches block absence claims
PASS P9 addendum at approved insertion point with approved context
RESULT: PASS
exit_code=0
```

This confirms P1/P2 absence, P3/P5 historical preservation, exact P4 bytes/date, exact P6 §4
amendment, whole-file P7a, P8 qualification/filesystem agreement, and exact P9 placement.

## Link checks — mixed result; waiver condition fails

### Archive-warn gate: FAIL against the recorded waiver

Independent command at **2026-12-20T08:35:52Z**:

```text
$ python3 scripts/c3_link_gate.py --mode archive-warn --manifest plans/c3-archive-manifest.json --root .
exit_code: 2
stdout_lines: 397
Scanned 7687 Markdown files, 987 relative link(s).
OK=595  WARN=6  FAIL=386
live_fail=386 live_warn=0 archive_downgraded_warn=6 archive_native_warn=0
phase_plan_diagnostic_lines: 0
live_fail_section_present: True
```

The 386 entry lines under `LIVE FAIL:` were counted and classified without printing the full log:

```text
live_fail_entries: 386
live_fail_top_level_distribution: {'plans': 96, '.pytest-tmp': 32, 'phase5-results': 258}
unique_live_fail_source_files: 59
phase5_source_snapshot_live_fail_entries: 258
plans_live_fail_entries: 96
pytest_tmp_live_fail_entries: 32
```

For example, the output identifies live failures in `plans/e6-verify-completion.md` targeting the
absent `.cao-tasks/20261205-phase0-resume/` tree. This directly contradicts a snapshot-only
classification. It may well be pre-existing and outside the document-correction scope, but
pre-existing status alone is not the authorized `live_fail=0` result.

### Repository relative-link checker: baseline PASS, global gate remains red

Independent command at **2026-12-20T08:35:52Z**:

```text
$ python3 scripts/check_relative_links.py --root .
exit_code: 2
stdout_lines: 395
Scanned 7687 Markdown files, 987 relative link(s).
OK=595  WARN=0  FAIL=392
phase_plan_diagnostic_lines: 0
```

The required baseline is exact. The changed file has zero diagnostics in both checkers. The
inserted block also has zero `](` relative-link patterns and zero `[http` patterns, so the 14-line
insertion introduced no link target. The prior approved gate-amendment review recorded the same
`OK=595 WARN=0 FAIL=392` baseline. Accordingly, **no new FAIL from the changed file** is supported,
but the global gate remains red and the separate archive-warn live-failure requirement still fails.

## Acceptance matrix

| Requirement | Result |
|---|---|
| Step 0 five-check evidence and drift handling | PASS |
| Execution diff only `plans/phase-plan.md`, +14/0 | PASS |
| Approved 1,360-byte block, SHA-256 `d31c9dae…d562dd` | PASS |
| Immediate post-table/pre-heading placement | PASS |
| Four historical D5 lines preserved | PASS |
| Step 2 row-10 no-op BUMP and unchanged target | PASS |
| Step 3 exact independently owned §4 amendment | PASS |
| ACTIVE item 5 D4 verification/reporting | PASS |
| ACTIVE item 12 no-action disposition | PASS |
| Accepted validator exit 0, `RESULT: PASS` | PASS |
| Relative-link baseline `OK=595 WARN=0 FAIL=392` | PASS |
| No new FAIL from `plans/phase-plan.md` | PASS |
| Archive-warn live-document FAIL=0 | **FAIL: live_fail=386, exit 2** |
| Execution report accurately classifies archive-warn failures | **FAIL: 96 plans + 32 pytest + 258 phase5-results, not snapshots only** |

## Review tooling note

The required pre-task `memdio search` completed. Decoding one located execution-memory record
failed with a CRC mismatch; review continued using the repository sources and independent command
reruns above. No memory record was treated as acceptance evidence.

The two required changes are confined to link-waiver acceptance evidence/authorization and the
execution report's factual link classification. The actual D5 addendum execution needs no rework.
