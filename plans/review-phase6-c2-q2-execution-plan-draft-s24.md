# Review — P6 C2 Q2 execution-plan draft (s24)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Resolve the active-instruction and ownership gap** (`plans/phase6-c2-q2-execution-plan-draft-s24.md:24–36,50–57`). Keeping the file preserves its path but does not resolve operative keep-or-move instructions: `plans/phase6-execution-plan.md:51,86` and other active planning documents still present Q2 as open. The separate C2 disposition analysis identifies an outside-C2 decision record and active-text supersession as blocking even under A (`plans/phase6-c2-disposition-analysis-fix3-s24.md:275,492–498`); its review is itself CHANGES_REQUESTED, so identify this as an unresolved governance conflict rather than treating either planning note as authorization. Require a named authorized owner and reviewed disposition/supersession of active instructions, distinguish these from historical records, and do not call the governing-plan update merely optional. State that the full C2 chunk also awaits Q1 and Q5 rulings (`plans/phase6-chunk-precheck.md:30,43`).

2. **Correct the link verification gate** (`:41–48`). The live checker prints `OK/WARN/FAIL`, not `missing=0`, and currently exits 2 with `OK=531 WARN=0 FAIL=359`; keeping this one path unchanged does not make the repository-wide gate pass. Require capturing command, root, UTC, complete output and actual exit, report the existing global gate as blocked unless the governing acceptance condition is satisfied or an authorized change is recorded, and separately verify Q2-specific impact. Do not present a red global check as a success or assume no other link can break.

3. **Correct and qualify baseline and inbound claims** (`:10–18,26`). The 38 lines/15 files and 20 active lines/5 files are historical captures from 08:20–08:21Z in the options note, not a live 10:3xZ census; current tracked-path `git grep` returned 1,134 lines in 249 files at review. Reproduce fresh counts with exact scope/time or label the historical measurements accurately. A grep for the single spelling `](memdio-issues.md)` cannot establish zero inbound Markdown links: qualify the result to the examined syntax and scopes or perform a broader, edge-tested audit. The prior prep review and correction document explicitly identify query, percent-encoded, root-relative, image and wiki-path/alias false negatives (`plans/review-work-p6-c2-q2-fix3-prep-s24.md:7`; `plans/work-p6-c2-q2-fix3-prep-fix-s24.md:31–50`).

4. **Correct the proposed status write and verification** (`:33–34,46–47`). C2's permitted edit set excludes `status.md` (`plans/phase6-execution-plan.md:155–158`); assign any status append only to its separately authorized owner, not “C2 / supervisor”. “Existing 5 lines” describes five historical matching log lines at an old capture, not the entire file (now over 1,200 lines). Preserve the complete pre-append content, capture a shared-worktree baseline, and compare only the authorized append without assuming the entire pre-existing `git diff` contains a single line.

## Verified

- `memdio-issues.md` is tracked, clean, 376 bytes, SHA-256 `dacc93c80d54e85ad667a11f4ffb3b4f727799974f94c025cb21f37b474e6b0f`; its only dated entry records a CRC mismatch and future integrity follow-up. `docs/history/memdio-issues.md` is absent.
- Q2 is a user decision; the approved options review covers a recommendation, not a keep/move authorization. A decision record is outside C2 and must precede execution. These facts and all live measurements remain subject to recapture.

No source, evidence or Git state was modified; no benchmark was run.
