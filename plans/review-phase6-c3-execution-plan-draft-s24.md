# Review — Phase 6 C3 execution-plan draft (s24)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Restore full-inventory, checked-in approval requirements** (`plans/phase6-c3-execution-plan-draft-s24.md:22–29,79–95,156–168`). The approved prep requires a durable, versioned candidate/approval artifact containing the **full current inventory and per-file classifications**, including historical rows and later additions, approved at an exact revision (`plans/phase6-c3-prep-fix-s24.md:475–480`); its approving review specifies checked-in, versioned and hash/revision-signed (`plans/review-phase6-c3-prep-fix-s24.md:8–11,31–33`). The draft's “proposed paths” and unsigned-location “durable ... hash/revision” allow a partial candidate-only artifact or an unversioned scratch file. Require the full census/inventory classification and the approved checked-in revision, with explicit separate authorization for any Git mutation; retain all individual holds and exact move-list sign-off.

2. **Specify a reproducible occurrence-aware comparison** (`:181–192,204–216`). Preserve the approved prep's identity rule: map **only approved moved-source paths**, then match by mapped source, occurrence, kind and target, including duplicate occurrences; classify every before record as unchanged/repaired/introduced/changed or explicitly disposed (`plans/phase6-c3-prep-fix-s24.md:506–525`). The current draft requests an inventory and diff but omits the mapping and occurrence/matching rule, so moved files or duplicate links can be mispaired and broken links masked. Also distinguish the checker's normalized `Finding.target` from original raw spelling (`scripts/check_relative_links.py:143–162`); do not imply both are recoverable from `Finding` without separately capturing the raw text. Specify scoped targeted inbound checks and their limitations.

3. **Correct the claimed governing authority and gate status** (`:8–12,209–213`). Fix3 is an unapproved recheck proposal, not the governing source; the approved prep and its review govern unless an authorized decision changes them. The approved prep states the absolute strict acceptance remains blocked pending failure classification and settlement of the Phase 6 acceptance criterion (`plans/phase6-c3-prep-fix-s24.md:500–504`), while the execution plan's cited zero-broken-links command is non-strict (`plans/phase6-execution-plan.md:134–136`). Attribute the stricter `FAIL=0/WARN=0` formulation to the later fix3 proposal, explicitly surface the authority/criterion conflict, and require a recorded authorized resolution rather than presenting the proposal alone as controlling. Preserve the conservative block and no-regression check.

4. **Clarify census provenance and run scope** (`:114–120,158–161`). The cited fix3 `git_top` reads recursive `git ls-files` output but deliberately filters it to immediate children before classification (`plans/work-p6-c3-prep-final-recheck-fix3-s24.md:210–222`); describe that distinction. Its embedded script hardcodes `/home/node/work/memdio` (`:181–186`), so a future operator must verify the repository/worktree identity or use a reviewed root-parameterized version before relying on its output.

## Verified

- The fix3 historical 09:55:21Z census records 756 Markdown files, scopes 744/748, 132 exact pairs, 186/158 orphans and zero collisions; these are time-bound. A fresh independent census reproduces the logic, not those historical counts.
- All nine named leads exist and currently have no archive basename collision; `plans/archive/` contains `CONSOLIDATION-SUMMARY.md`. They are historical leads, not approved moves. The old checklist does contain an actionable 375-line generated list, which must not confer authority.
- Control-file replacement and executed reference-plan prerequisites, collision stop, C7 hold, D-003 hold, individual sign-off and separate content-edit authorization are correctly retained. No execution is authorized by this review.

No source, evidence or Git state was modified; no benchmark was run.
