# Review — P5 C2 evidence re-verification (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. Correct `plans/work-p5-c2-evidence-reverify-bh-s26.md:36–38,50–51`: the stale pair is asserted in `work-p5-c2-hash-s26.md:59,112`, not in `work-p5-c2-evidence-command-y-s26.md`, which gives 7,551 bytes and mentions 7,521 as wrong. The review requested corrections; it did not edit the report. Remove the unsupported assertion that the smaller numbers represent an earlier capture.
2. Qualify `:11,13–17`: matching current counts, hashes and mtime across observations does not establish continuous immutability since capture, and newline termination alone does not prove absence of truncation. State the measured observations and recorded footer instead.
3. Scope the CI claim at `:52` to an identified evidence capture rather than presenting a historical observation as an independently checked current branch state.

## Verified

The 7,551 bytes, 148 newline-terminated lines, SHA-256, four quoted result lines, three-file total and stated commit ancestry match. No source or Git state was changed; no tests or benchmarks were run. Memdio search worked, but both note-saving attempts failed because its database was locked.
