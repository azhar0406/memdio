# Independent re-review — Phase 6 C5 precondition 5 records (s40, round 2)

**Verdict: APPROVED**  
**Date:** 2026-12-20  
**Developer reviewed:** `c01f0e2f`  
**Artifacts reviewed:**

- `plans/work-p6-c5-preconditions-s40.md`
- `plans/work-p6-c5-c2-reconcile-s40.md`
- prior findings: `plans/review-p6-c5-preconditions-s40.md`

All three R1 CHANGES_REQUESTED items are closed. The records now contain an exact dated Q1 mention
census, distinguish tracked-only `git grep` from untracked-inclusive `rg`, declare **precondition 5
FULLY MET** for the correct audit §6 item-5 reasons, move other blockers out of item 5, and refresh the
Q6/Q7 citations and time-sensitive checker counts.

Independent evidence supports that verdict: Q1 needs no source edit, Q2 and Q5 are implemented, Q6's
selected lean archive is on disk, and Q7 is implemented as a separately gated deferral. Overall C5
remains **BLOCKED** by other preconditions. This approval covers the precondition-5 records only; it
does not approve C5 execution or acceptance.

This review was read-only except for this new R2 output file.

## R1 item 1 — exact Q1 mention/link enumeration: CLOSED

The refreshed reconciliation now states at lines 7–10 that ordinary `git grep` searches tracked files
only. Its dated census at lines 48–68 records the R1-verified figures and their exact scope:

```text
2026-12-20 historical capture, excluding phase5-results/ and .git/:
mention_rc=0
mention_lines=705  mention_files=156
tracked_files=154  untracked_files=2
tracked_lines=674  untracked_lines=31
consolidation_plan_mention_lines=12

git_grep_rc=0  tracked_lines=675  tracked_files=155
untracked_files_covered=0
```

The one-file/one-line difference between tracked all-file `git grep` and tracked Markdown `rg` is
`.gitignore:200`. The record now correctly says 12 is only the consolidation plan's line count, not a
repository-wide census, and explicitly withdraws the former approximate “~100” enumeration.

### Dated census versus current self-referential records

The 705/156 figure is correctly labelled as a dated capture, not a permanently fixed count. The R1
review and expanded reconciliation themselves add GEMINI mentions. An independent rerun at
2026-12-20T11:36:07Z, using the same scope, therefore returned a larger but fully explained census:

```text
current_mention_lines=713
current_mention_files=157
tracked_files=154  untracked_files=3
current untracked mention files:
  plans/work-p6-c5-preconditions-s40.md
  plans/work-p6-c5-c2-reconcile-s40.md
  plans/review-p6-c5-preconditions-s40.md
consolidation_plan_mention_lines=12

git_grep_rc=0  tracked_lines=675  tracked_files=155  untracked_covered=0
```

This does not contradict or invalidate the dated 705/156 correction.

### Actual targets independently rechecked

The current raw inline regex returns one match: the fenced command comment at
`plans/work-p6-c5-c2-reconcile-s40.md:72` containing the illustrative text `[x](GEMINI.md)`. It is
inside a code fence and is not a live Markdown link. The R2 review did not treat that documentation
example as a broken target or rely on the report's abbreviated reference-pattern label. Correct
independent target probes over the same current Markdown scope returned:

```text
raw inline matches=1 — fenced command example only, not a live link
reference-definition pattern: rg exit 1, 0 matches
HTML href/src pattern:        rg exit 1, 0 matches
```

A fresh checker JSON run independently confirms that no actual GEMINI or issue-tracker link is broken:

```text
$ python3 scripts/check_relative_links.py --root . --json <external-json>
utc=2026-12-20T11:37:09Z
exit_code=2  stderr_lines=0
Scanned 7751 Markdown files, 1003 relative link(s).
OK=601  WARN=0  FAIL=402
broken_len=402
gemini_broken_identities=0
memdio-issues_broken_identities=0
```

Live Q1 state also remains correct:

```text
$ test ! -e GEMINI.md
gemini_absent_rc=0

$ git check-ignore -v GEMINI.md
.gitignore:200:GEMINI.md  GEMINI.md
gemini_ignore_rc=0
```

Thus the unsupported “16 refs” claim is reconciled, there are no live GEMINI targets or checker
identities, and **no source edit is required**. Historical planning/review mentions need not be
rewritten.

## R1 item 2 — correctly scoped precondition-5 conclusion: CLOSED

The refreshed reconciliation lines 172–212 now explicitly supersede the earlier PARTIALLY/NOT-MET
conclusion and apply the governing predicate at
`plans/work-phase6-c5-contingency-audit-fix2-s24.md:214`:

- validators are assigned to item 1, not item 5;
- checker baseline/remediation route and absolute gate are assigned to item 4;
- the C3 execution log is identified as a C5 sequencing/V2 dependency at
  `plans/phase6-c5-prep-s23.md:722`, not a C2 reference gap;
- Q1/Q2/Q5 are identified as C2's three contingent dispositions under prep §5, while Q6 affects C3
  and Q7 affects C7.

The current verdict at lines 210–212 is unambiguous: **precondition 5 is fully met; overall C5 stays
BLOCKED by other preconditions.** The main preconditions record lines 197–203 now renders the same
item-5 conclusion, so the two records are consistent at their decision point.

Independent decision and implementation evidence:

| Decision | Binding record | Verified on-disk state | Result |
|---|---|---|---|
| Q1 A | `decisions.md:246-254`, `v1797614925`, 4×A | Absent and ignored; zero actual targets/checker identities | MET, no source edit |
| Q2 A | `decisions.md:256-265`, `v1797614938`, 5×A | Root `memdio-issues.md`, 1537 B, unmodified; `plans/README.md:40` target resolves; zero broken identities | MET |
| Q5 B | `decisions.md:267-276`, `v1797614940`, 5×B | `README.md:20` UNVERIFIED banner; table/footnote retained; no `1.3x` | MET |
| Q6 A | `decisions.md:278-287`, `v1797614946`, 5×A | Lean index at `plans/README.md:5-19`; 3030 tracked archive files; no `archive/phase0/` | MET; C3 log separate |
| Q7 A | `decisions.md:289-298`, `v1797614947`, 5×A | `plans/phase6-ops-docs.md`, 32963 B, unmodified; C7 gated at execution-plan 187–193 and excluded at line 224 | MET as deferred |

The substantive item-5 predicate is therefore satisfied. Other sections describing validators,
inventory, path amendments, and the strict gate remain separate overall-C5 concerns and are not
re-approved by this R2 review.

## R1 item 3 — Q6/Q7 citations and drift evidence: CLOSED

The refreshed record now cites:

- `plans/README.md:5-19` for the implemented lean archive;
- `plans/phase6-c5-prep-s23.md:722` for the C3 execution-log dependency (the former L724 citation is
  corrected);
- `plans/phase6-execution-plan.md:187-193` and line 224 for Q7's separate C7 gate/exclusion;
- `plans/phase6-execution-plan.md:204-205` for Q6→C3 and Q7→C7 ownership.

Live acceptance commands reproduced the relevant state:

```text
$ stat -c '%s bytes %n' memdio-issues.md plans/phase6-ops-docs.md plans/README.md
1537 bytes memdio-issues.md
32963 bytes plans/phase6-ops-docs.md
4890 bytes plans/README.md

$ rg -n '1[.]3x' README.md
readme_1_3x_rg_rc=1

$ git ls-files -z plans/archive/ | <NUL-safe count>
tracked_archive_files=3030
tracked_archive_non_phase0=3030

$ test -d plans/archive/phase0
archive_phase0_dir_rc=1

$ ls plans/phase6-c3-execution-log*
ls: cannot access 'plans/phase6-c3-execution-log*': No such file or directory
c3_log_glob_rc=2
```

The missing C3 log remains accurately described as a separate C5/V2 dependency; it does not negate the
implemented Q6 lean archive or item 5.

The records also replace “baseline unchanged” with dated drift: historical 392, R1 capture 395, and
their then-current 404 are distinguished. The independent R2 checker run later returned 402, again
demonstrating why dated counts are necessary. All observed runs remain RED with exit 2; none is called
a clean gate. The acceptance requirement remains a fresh strict run with **exit 0, FAIL=0, WARN=0**.

## Scope, source integrity, and artifact identity

Refreshed artifact hashes at 2026-12-20T11:34:51Z:

```text
8319a3946917f18303a3f1f2d1bb5906193258d52cbd2c1b8903b81decb0b575  plans/work-p6-c5-preconditions-s40.md
af8ff61b66409c5226e7c490e9871d12b6d3598acf844fe72882759068fb4465  plans/work-p6-c5-c2-reconcile-s40.md
f4e6eda2b9603d715fd7588489332853eca44a638abc87426656dede848e8283  plans/review-p6-c5-preconditions-s40.md
818ee2eb1f17acfb53f2a77aea695c920632a2a789aaaf6e38fdf02769cc44b6  decisions.md
```

The R1 review hash is unchanged. Scoped status and source/hygiene checks:

```text
$ git status --short -- plans/work-p6-c5-preconditions-s40.md plans/work-p6-c5-c2-reconcile-s40.md
?? plans/work-p6-c5-c2-reconcile-s40.md
?? plans/work-p6-c5-preconditions-s40.md

$ git status --short -- README.md memdio-issues.md plans/phase6-ops-docs.md
live_files_status_rc=0
(empty output)

$ git diff --name-only -- README.md memdio-issues.md \
    scripts/check_relative_links.py scripts/c3_link_gate.py
source_script_diff_rc=0
(empty output)

$ git diff --check
diff_check_rc=0
```

The scoped status shows exactly the two declared developer records. No live source or checker-script
edit was found. Other shared-worktree changes belong to separate streams and are not attributed to
this correction. This R2 review adds only `plans/review-p6-c5-preconditions-s40-r2.md`; its checker
JSON was written under `/home/node/tmp/opencode/`, outside the repository.

## Acceptance matrix

| R2 requirement | Result |
|---|---|
| Exact dated Q1 census and 12-line consolidation-plan scope | PASS |
| `git grep` tracked-only limitation corrected | PASS |
| Actual live GEMINI targets/checker identities | PASS — zero; no source edit required |
| Precondition 5 changed to FULLY MET for correct reasons | PASS |
| Other blockers moved out of item 5; overall C5 remains BLOCKED | PASS |
| Q6 lean implementation and separate C3-log dependency | PASS |
| Q7 deferred/gated state and exact citations | PASS |
| Dated checker drift; no clean-gate claim | PASS |
| Q1/Q2/Q5/Q6/Q7 decisions and on-disk evidence | PASS |
| No live source/checker edits | PASS |
| English, reproducible evidence, `git diff --check` | PASS — exit 0 |

All three R1 findings are closed. **No further changes are required for the precondition-5 records.**
