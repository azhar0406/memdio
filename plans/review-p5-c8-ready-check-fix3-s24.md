# Review — P5 C8 ready-check fix3, session 24

**Verdict: CHANGES_REQUESTED.** The three CI/historical test-set distinctions are now explicit and the unsafe recipe remains removed, but the new snapshot identity claim is not supported.

## Required changes

1. Correct `plans/work-p5-c8-ready-check-fix3-s24.md:29`: snapshot `07a76158` identifies the preserved 04:34 snapshot, not “the current tree.” The live verifier reports drift in Rust inputs and the native extension, among other paths; the 06:51 C3 evidence ran in the live worktree and cites the snapshot without proving that its source bytes matched it. Describe the manifest and `.so` hash as snapshot/historical identities only; do not claim they identify the current tree or establish the C3 execution inputs. Preserve the existing final-acceptance hold and require contemporaneous source and build/binary provenance for both legs.
2. Separate the historical evidence invocation from the current helper script in §1 row B. The recorded historical C8 run used `/tmp/opencode/p5-c8-rerun-venv` and an isolated copied repo with both a single-test red leg and the full-file red leg; `scripts/phase5_verify.sh:127–154` is a different current implementation, using `.venv-scratch-crit8`. Cite the historical full-file command as the observed run, and discuss the script independently. Both full-file invocations include the native 1 MiB case; do not imply the historical transcript was produced by that script without evidence.

## Verified

The CI red leg selects only `test_zlib_stream_c0_c5`; the separate four-file CI parity step selects both 1 MiB IDs. An independent pytest collection-only check confirmed both. The snapshot verifier passes for its archived 691 entries and reports live drift. No tests were executed, no source edits or Git mutations were made, and no benchmarks were run.
