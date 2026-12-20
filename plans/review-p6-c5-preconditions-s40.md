# Independent review — Phase 6 C5 precondition 5 records (s40)

**Verdict: CHANGES_REQUESTED**  
**Date:** 2026-12-20  
**Developer reviewed:** `c01f0e2f`  
**Artifacts reviewed:**

- `plans/work-p6-c5-preconditions-s40.md`
- `plans/work-p6-c5-c2-reconcile-s40.md`

The substantive C2 decisions and on-disk dispositions are supported, but the reconciliation record does
not satisfy the requested enumeration and final-status requirements. It says `git grep` covers
untracked files (it does not), substitutes 12 lines in one planning document for a repository-wide
mention census, and declares precondition 5 unmet for reasons that belong to preconditions 1 and 4.

**Independent substantive conclusion:** audit §6 item 5 is **fully met** by the recorded decisions and
reconciled references. Q1 needs no source edit, Q2 and Q5 are implemented, Q6's selected lean archive
is implemented, and Q7 is implemented as a separately gated deferral. Overall C5 remains **BLOCKED**
by other preconditions; this review does not approve C5 execution or acceptance.

This review was read-only except for this output file.

## Required changes

### 1. Replace the Q1 enumeration with an exact, scoped mention-versus-link census

`plans/work-p6-c5-c2-reconcile-s40.md:7` states that `git grep` covers tracked and untracked files.
That is false: ordinary `git grep` searches tracked files only. The two new untracked s40 records are
not covered by the submitted `git grep` commands.

The same report at lines 40–42 and 75–77 correctly finds **12 lines** in
`plans/phase6-docs-consolidation-plan.md`, but that is not a count of all files mentioning GEMINI.
Its “remaining ~100 files” wording at line 56 is not an independent enumeration. The execution plan's
“16 files” claim is not reproduced by the cited evidence, and “actual 12” must be described only as
the consolidation plan's line count—not as the repository-wide actual mention count.

Independent current-tree census, excluding the historical `phase5-results/` snapshot subtree and
`.git/`, including untracked non-ignored Markdown and Markdown containing NUL bytes:

```text
$ rg -a --hidden -n 'GEMINI[.]md' . \
    -g '*.md' -g '!phase5-results/**' -g '!.git/**'
mention_rc=0
mention_lines=705
mention_files=156
tracked_files=154  untracked_files=2
tracked_lines=674  untracked_lines=31
untracked_mention_files:
  plans/work-p6-c5-preconditions-s40.md
  plans/work-p6-c5-c2-reconcile-s40.md
consolidation_plan_mention_lines=12
```

The corresponding tracked-only command returned 675 lines in 155 files of all types; the one-file /
one-line difference from the tracked Markdown census is `.gitignore:200`. It covered zero untracked
files:

```text
$ git grep -n 'GEMINI[.]md' -- . ':(exclude)phase5-results/**'
git_grep_rc=0
tracked_lines=675  tracked_files=155  untracked_files_covered=0
```

Actual target syntax was enumerated separately over the same current Markdown scope:

```text
inline target:             rg exit 1, 0 matches
reference-definition target: rg exit 1, 0 matches
HTML href/src target:      rg exit 1, 0 matches
```

Here `rg` exit 1 means no match and is the expected negative result. A fresh checker JSON run
independently confirmed zero broken GEMINI identities:

```text
$ python3 scripts/check_relative_links.py --root . --json <external-json>
exit_code=2  stderr_lines=0
Scanned 7730 Markdown files, 991 relative link(s).
OK=596  WARN=0  FAIL=395
broken_count=395
gemini_broken_identities=0
memdio-issues_broken_identities=0
```

**Required correction:** record the exact dated scope, actual mention count, and actual live-link
count separately. Correct the `git grep` coverage claim. Preserve the supported conclusion that the
“16” figure is not reproduced and that **no GEMINI source edit is needed**: `GEMINI.md` is absent,
untracked, ignored, and no actual Markdown target or checker failure points to it. Do not imply that
historical decision/plan/review mentions must all be rewritten.

### 2. Correct the precondition-5 verdict and remove unrelated blockers

`plans/work-p6-c5-c2-reconcile-s40.md:153-156` says precondition 5 is not fully met because of:

1. executable validators;
2. the C3 execution log for Q6; and
3. the fresh strict-link gate.

Those are not the audit §6 item-5 predicate. The governing requirement at
`plans/work-phase6-c5-contingency-audit-fix2-s24.md:214` is:

```text
Recorded C2 user decisions and reconciled references for every contingent action.
```

Validators belong to audit §6 item 1 (lines 205–206), and the checker baseline/remediation route and
absolute gate belong to item 4 (lines 211–213). The C3 execution-log requirement is a C5 sequencing /
V2 dependency at `plans/phase6-c5-prep-s23.md:722`, not a C2 reference-reconciliation gap. Prep §5
also expressly limits C2's contingent dispositions to Q1/Q2/Q5 (`plans/phase6-c5-prep-s23.md:397-406`);
Q6 affects C3 and Q7 affects C7 (`plans/phase6-execution-plan.md:204-205`).

The evidence instead supports item 5 as fully met:

| Decision | Binding record | On-disk / reconciled state | Item-5 result |
|---|---|---|---|
| Q1 A | `decisions.md:246-254`, `v1797614925`, 4×A | GEMINI absent/ignored; zero actual targets and zero checker identities; no source edit required | MET |
| Q2 A | `decisions.md:256-265`, `v1797614938`, 5×A | `memdio-issues.md` remains at root, 1537 B, unmodified; `plans/README.md:40` links `../memdio-issues.md`; zero broken checker identities | MET |
| Q5 B | `decisions.md:267-276`, `v1797614940`, 5×B | `README.md:20` has the UNVERIFIED banner; table and footnote remain at lines 22–30; no `1.3x` claim | MET |
| Q6 A | `decisions.md:278-287`, `v1797614946`, 5×A | Lean index and filename-preserving archive implemented; `plans/README.md:5-19`; 3030 tracked archive files, no `archive/phase0/` | MET; C3 log is a separate sequencing dependency |
| Q7 A | `decisions.md:289-298`, `v1797614947`, 5×A | `plans/phase6-ops-docs.md` remains present, 32963 B and unmodified; C7 is separately gated at `plans/phase6-execution-plan.md:187-193,224` | MET as deferred |

The first report's “PARTIALLY MET” conclusion at
`plans/work-p6-c5-preconditions-s40.md:195-197` and the second report's “NOT fully met” conclusion
are not a consistent final rendering of these facts.

**Required correction:** provide one unambiguous current conclusion: **precondition 5 is fully met;
overall C5 remains blocked by separately identified preconditions.** Move validators, the strict gate,
and any C3-log dependency to an overall-C5 blocker section with their correct precondition/sequencing
labels. Explicitly supersede the earlier partial/not-met item-5 conclusion rather than leaving two
contradictory current verdicts.

### 3. Refresh the required file:line and time-sensitive evidence

The Q6 log citation at `plans/work-p6-c5-c2-reconcile-s40.md:120-121` points to prep L724, but the
quoted requirement is now at **`plans/phase6-c5-prep-s23.md:722`**. Add the on-disk implementation
citations above (`plans/README.md:5-19` and `plans/phase6-execution-plan.md:187-193,224`) directly to
the Q6/Q7 status entries.

The same report at lines 150 and 171 calls `OK=595 WARN=0 FAIL=392` a fresh unchanged baseline. The
independent rerun at 2026-12-20T11:19:58Z returned `OK=596 WARN=0 FAIL=395`, exit 2. The original
392-finding baseline can remain historical evidence, but current drift must not be described as
“baseline unchanged.” This does not alter item 5; it must be corrected if that command/output remains
in the record as current verification.

**Required correction:** use the current line numbers, attach file:line evidence to Q6/Q7, and label
checker counts as dated historical or current drift. Keep the overall strict gate RED; do not convert
either count into a clean-gate claim.

## Verified evidence that does not require correction

### Decision transcription and C2 implementation

All five decision records are present and unanimous, and the first report's option/vote table at
lines 21–25 matches `decisions.md`. The prior independent C2 review is APPROVED at
`plans/review-phase6-c2-root-docs-s31.md:10`; its summary at lines 98–109 verifies the README banner,
unchanged table/footnote, no `1.3x`, GEMINI absence, and root `memdio-issues.md` disposition.

Live checks reproduced:

```text
$ ls -l GEMINI.md
ls: cannot access 'GEMINI.md': No such file or directory
ls_gemini_rc=2

$ git ls-files --error-unmatch GEMINI.md
error: pathspec 'GEMINI.md' did not match any file(s) known to git
ls_files_gemini_rc=1

$ git check-ignore -v GEMINI.md
.gitignore:200:GEMINI.md  GEMINI.md
check_ignore_rc=0

$ git log --all --oneline -- GEMINI.md | wc -l
0
git_log_pipeline_rc=0,0

$ rg -n '1[.]3x' README.md
readme_1_3x_rg_rc=1

$ git status --short -- README.md memdio-issues.md plans/phase6-ops-docs.md
live_files_status_rc=0
(empty output)
```

README lines 20–30 contain the selected banner, all five original values, and the original single-run
provenance footnote. Q2's root file and Q7's deferred plan are present and unmodified.

### Q6/Q7 state

```text
$ git ls-files -z plans/archive/ | <NUL-safe count>
tracked_archive_files=3030
tracked_archive_non_phase0=3030

$ test -d plans/archive/phase0
archive_phase0_dir_rc=1

$ stat -c '%s bytes %n' plans/README.md plans/phase6-ops-docs.md memdio-issues.md
4890 bytes plans/README.md
32963 bytes plans/phase6-ops-docs.md
1537 bytes memdio-issues.md

$ ls plans/phase6-c3-execution-log*
ls: cannot access 'plans/phase6-c3-execution-log*': No such file or directory
c3_log_glob_rc=2
```

`plans/README.md:7-19` records 3029 executed moves plus the preserved summary, and
`plans/review-p6-c3-remainder-s38.md:10-22` independently approved the exact move set and cumulative
log reconciliation. Thus the selected Q6 lean implementation is real even though the particular C5
execution-log pathname above is absent. Q7 is intentionally excluded from the executable window by
`plans/phase6-execution-plan.md:224`; deferral is the selected implementation, not an unresolved C2
reference.

## Scope, reproducibility, and artifact identity

Reviewed artifact hashes at 2026-12-20T11:21:34Z:

```text
175ac807a60a94e72c30daf81802d24be10ece46ee970306f0973a0238fcfb16  plans/work-p6-c5-preconditions-s40.md
358e547effdc54b37d03a116aba932c4e4a1168e9518fe74a7ede3ed99108919  plans/work-p6-c5-c2-reconcile-s40.md
572c8b52201974b0fe6a2b9892b3a80316a5df0f97793423029fe6483745de3b  plans/phase6-execution-plan.md
b44c6545fa22b7436b92be5303e468a24d47660a538e78c4b7062499a35d9b48  plans/phase6-c5-prep-s23.md
818ee2eb1f17acfb53f2a77aea695c920632a2a789aaaf6e38fdf02769cc44b6  decisions.md
```

Scoped status and hygiene:

```text
$ git status --short -- plans/work-p6-c5-preconditions-s40.md plans/work-p6-c5-c2-reconcile-s40.md
?? plans/work-p6-c5-c2-reconcile-s40.md
?? plans/work-p6-c5-preconditions-s40.md

$ git diff --name-only -- README.md memdio-issues.md \
    scripts/check_relative_links.py scripts/c3_link_gate.py
source_script_diff_rc=0
(empty output)

$ git diff --check
diff_check_rc=0
```

The scoped status shows exactly the two declared developer records. Other shared-worktree changes,
including governing-plan and decision-ledger amendments, belong to separate streams and are not
attributed to this developer without evidence. No source or checker-script edit was found in the
unambiguous live-file diff above. This review added only
`plans/review-p6-c5-preconditions-s40.md`; its external checker JSON was written under
`/home/node/tmp/opencode/`, not in the repository.

## Acceptance matrix

| Requested check | Result |
|---|---|
| (a) Q1/Q2/Q5/Q6/Q7 recorded and options/votes rendered consistently | PASS |
| (b) Q1/Q2/Q5 implementation and reconciled references on disk | PASS independently; submitted Q1 census needs correction |
| Q1 actual mentions independently enumerated | **FAIL in submission — exact current census is 705 lines / 156 Markdown files, not “~100” or global “12”** |
| Q1 actual live links and no-source-edit conclusion | PASS — zero target syntax and zero checker identities |
| (c) Q6/Q7 implemented/gated state | PASS substantively; citations/current status need correction |
| (d) Explicit fully-met-or-remaining-actions statement | **FAIL in submission — unrelated preconditions are used to deny item 5** |
| Independent item-5 conclusion | **FULLY MET** |
| Overall C5 status | **BLOCKED by other preconditions; not approved here** |
| (e) Scoped records, English, reproducible commands | PASS except stated coverage/count/current-output corrections |
| Source/checker-script diff | PASS — empty, exit 0 |
| `git diff --check` | PASS — exit 0 |

The three required corrections above must be made before these precondition-5 records can be approved.
