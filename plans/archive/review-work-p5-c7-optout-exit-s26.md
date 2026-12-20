# Review — P5 C7 opt-out evidence (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. Correct the drift and native-mode claims (`plans/work-p5-c7-optout-exit-s26.md:32,50–53`). The Git diff between the cited commits changes Rust files including `memdio-rs/src/lib.rs`, `dsp.rs` and `multichannel.rs`. Moreover, `MEMDIO_USE_RUST=0` selects fallback dispatch; the suite still explicitly loads the native extension and calls `ecc_encode` (`tests/test_codec_determinism.py:30–38,205–219`). Do not assert that drift cannot affect the result without demonstrating input identity.
2. Qualify the rerun requirement (`:53–54`). G8 describes a rerun **if a fresh stamp is wanted** (`plans/work-p5-exit-table-s26.md:231–240`), not an unconditional requirement to close C7. Report the historical PASS and unresolved criterion-level approval separately from optional fresh validation.
3. Make the claimed verbatim evidence excerpt exact (`:21–25`): the command is one line in the artifact; the displayed backslash and newline were inserted by the report.

## Verified

The artifact is tracked, 1,256 bytes and 16 lines with the stated SHA-256; its command, 16-pass summary and exit-0 marker match. The two live test files contain 12 and four test functions respectively. No source or Git state was changed; no tests or benchmarks were run.
