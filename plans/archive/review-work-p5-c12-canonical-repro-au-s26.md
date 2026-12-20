# Review — P5 C12 canonical evidence repro (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. Correct `plans/work-p5-c12-canonical-repro-au-s26.md:73`: the recorded run was at HEAD `64fae9b` with a dirty worktree (canonical evidence lines 2–3), not at `e1b9066`, which is the later inspection HEAD.
2. Do not call the manifest's `untracked` origins wrong solely because the files are tracked at the later HEAD (`:52–53,71`). Establish their tracking status at snapshot capture, or qualify this as a time-dependent difference.
3. Correct the pre-toolchain characterization (`:54–56,71–72`): the 10,917-byte copy records Rust 1.79 and predates the toolchain fix. The existence of a distinct 23,812-byte pre-toolchain artifact does not make the earlier copy post-fix. Avoid presenting its label as a defect without contrary evidence.
4. Bound the sweeping claims at `:23–27,71–72` to the actually checked sources and historical recorded results; a recorded PASS and documentary fixes alone do not establish that all remaining C12 work is documentary. The developer handoff also describes a different C13 report; identify the assigned C12 report and its findings in the handoff.

## Verified

Canonical size, line count, SHA-256, final PASS marker, four copy hashes and seven recorded zero exit codes match. No source or Git state was changed; no tests or benchmarks were run. Memdio search worked, but saving the review note failed twice because its database was locked.
