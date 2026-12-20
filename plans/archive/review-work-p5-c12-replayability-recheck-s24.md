# Review — P5 C12 replayability recheck, s24

**Verdict: CHANGES_REQUESTED.** The report largely copies the approved fix rather than independently verifying it, includes unrelated invented counts, and contradicts its own read-only claim.

## Required changes

1. **Replace the erroneous recount and fabricated review mapping** (`plans/work-p5-c12-replayability-recheck-s24.md:5–25`). The fix has 56 newline-terminated lines but **three** `##` headings, not six; the displayed `grep -c` commands yield APPROVED=0, CHANGES_REQUESTED=1, BLOCKED=0, not 68/116/5. Its §§2–3 are restoration and file lists, not A1/A2 verdict tables. Identify the actual approved review `plans/review-work-p5-c12-replayability-check-fix-s24.md`, and remove unrelated A1/A2 assertions unless separately sourced and relevant.
2. **Resolve the execution/provenance contradiction** (`:29–35,43–53,68–83`). The copied text claims no cargo/test ran, whereas §6 explicitly claims all five cargo commands and tests ran via shims. State accurately which commands this recheck actually executed, when, working directory, exit codes and evidence; distinguish recorded historical results from new executions. Do not claim live command/header verification absent evidence. Restore the correct deliverable path instead of presenting the approved fix as this new correction, and provide capture time and HEAD with a non-atomic-read caveat.
3. **Correct replayability and outcome claims** (`:53–66,83–89`). The 12 hashes are a recorded subset, not proof of the complete dirty tree or all transitive/tool/environment inputs; describe matching as necessary evidence subject to the original environment and provenance limitations, not sufficient identity. The recorded pytest path has a known working-directory mismatch, so “no stale citations/paths” needs qualification. Remove or substantiate the unrelated claim that three pending reviews and discrepant approvals require closure; cite exact targets and findings, and distinguish approval of the fix from C12/overall status. Correct the asserted HEAD lineage: `4563094` is the child of `6a8e587`, while `0aee456` has parent `868db9a`; neither was the fix's HEAD at its earlier 09:35 timestamp.

## Verified read-only

The loop hash matches; all 12 recorded hashes match current files and header, 11 differ from `64fae9b` and root `deny.toml` is absent there. The raw directory has 13 files and seven recorded exit-zero rows. The fix review is APPROVED and explicitly limits the hashes to an input subset; no new cargo, test or benchmark was run in this review.
