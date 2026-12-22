# Review — Phase 5 C1–C2 rerun fix, session 24

**Verdict: CHANGES_REQUESTED.** The submitted report ends after §2 and does not provide the promised rerun instructions or close the prior evidence blockers.

## Required changes

1. Complete the report: its lines 5 and 14–15 refer to §§3–5 and exact capture commands, but the file ends at line 42 with only §§1–2. Provide the actual correction, commands and local-vs-CI distinction, with timestamped current evidence status. The original S23 report still contains the wrong date, summary, and macOS characterization, and `c2-byte_parity-ubuntu.txt` still has the misleading UBUNTU heading and elided output; label and correct or explicitly supersede them without rewriting historical outputs as if new.
2. Close the original C1/C2 acceptance blocker, not merely plan it: select the authorized final input/toolchain state, preserve recoverable tracked and relevant untracked bytes, rerun both criteria against the same frozen inputs, capture exact commands, before/after verification, host/interpreter/tool versions, complete verbatim output and actual exit codes. Record source identity and any remaining drift; hold broader C1–C3 acceptance until a matching rebuilt native C3 run. The report itself says those reruns were not performed and the 04:34 snapshot cannot retroactively identify the 03:23/03:27 runs.
3. Reconcile the newer `phase5-results/c2-byte-parity-s24.txt` rather than asserting all evidence remains S23. It records a 06:51 full-output live-worktree run with a snapshot reference, but the run's live working directory is not the snapshot `tree/`, and the live lockfile, toolchain, build script and byte-parity test currently differ from snapshot bytes. Establish the actual run-time input identity with contemporaneous proof or treat it as historical and rerun on the chosen verified state; do not infer snapshot attribution from a manifest reference alone. Keep local C2 distinct from hosted macOS CI evidence.

## Verified

The snapshot verifier reports 691/691 entries and its stated manifest hash, but reports 11 live input/document differences. The later C2 record contains all 72 test results and exit 0; C1 remains the earlier historical run. No source edits, Git mutations, tests, or benchmarks were performed in this review.
