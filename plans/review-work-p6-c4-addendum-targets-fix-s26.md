# Review — P6 C4 addendum targets fix (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Narrow the marker and pre-execution conclusions** (`plans/work-p6-c4-addendum-targets-fix-s26.md:43–47,64–70,80–88`). The literal case-sensitive grep proves only that `D5 supersession` is absent from the target, not that every differently worded D5-specific supersession marker or addendum is absent. Say “the exact prescribed marker is absent,” distinguish the existing whole-file banner, and do not make marker absence alone validate the s25 report's broad “fully compliant” or “approved C4 execution sequence” conclusion. The draft checklist explicitly keeps execution gated on recorded decisions, boundary and ownership approvals, plan amendments and confirmation (`plans/phase6-c4-execution-checklist-fix-s24.md:33–43`). Retain the no-authorization conclusion.
2. **Make count methodology reproducible and fail-closed, or omit unsupported totals** (`:50–61,72–78`). The recursive `grep | wc` commands report `wc`'s status even if grep encounters a read error; capture and check grep's status (0 or 1 only) before trusting the count. The separate claim of 82 worktree Markdown lines supplies no command or precise inclusion/exclusion rules, so provide an exact scoped, error-checked command and capture time or remove that figure. Keep recursive results explicitly time-scoped and acknowledge that the report itself contains matching marker lines and can affect subsequent counts.

## Verified

Both target-file SHA-256 values, sizes/line counts, cited policy and target lines, four whole-word D5 occurrences, six substring-containing lines, and the exact target-marker absence (grep exit 1) reproduce. The pre-existing whole-file banner and cited example references exist. Recursive totals have changed since capture: at review, 85 matching lines in 35 `plans/` files. No source or Git state was changed; no test or benchmark was run.
