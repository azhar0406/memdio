# Review — P5 C12 evidence header B (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c12-evidence-header-b-s26.md` (1,848 B / 31 lines; SHA-256
`b8118b3e021d797639abd2cf6425aa989d755bf5e2f3fd1dadff6805e7f69e06`) against the live canonical
`phase5-results/c12-rust-verification-loop.txt` (6,875 B / 107 lines; SHA-256
`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`) and criterion 12.

## Required changes

1. **Report the actual Rust verification commands and exit markers** instead of only saying at
   report `:18,:31` that the file uses a structural loop. Evidence `:53–58` lists exactly the five
   commands required by `plans/phase5-exit-criteria.md:16`: `cargo fmt --check`,
   `cargo clippy --all-targets -- -D warnings`, `cargo test --locked`, `cargo machete`, and
   `cargo deny check`. Evidence `:63–67` records a separate UTC window and **exit 0 for each**.
   Include those commands and all five exit markers; optionally retain the follow-on maturin and
   native-pytest commands/results at `:59–60,:68–69` as additional provenance.

2. **Correct and complete the header field extraction at report `:11,:14,:19`.** The Host/OS row
   currently quotes the scope text `local Debian 12 x86_64 run` and the branch, not the evidence's
   HOST section. Report the actual host at evidence `:49` and OS fields at `:50–51` (the scope at
   `:105` may be reported separately). Under tool versions, add the recorded rustc, cargo, rustfmt,
   clippy, cargo-machete, and cargo-deny versions from `:40–45`; the pin/components and rustup
   version already reported do not replace those tool-version fields.

## Independently verified

- Evidence `:2,:4,:104–107` contains the reported historical HEAD, Cargo working directory,
  generation UTC `2026-12-17T07:46:29Z`, local scope, and `C12-VERDICT=PASS`. The HEAD is the
  evidence's recorded revision, not the current review HEAD.
- The pin/components and rustup 1.29.3 statements match `:6–17`; exactly 12 input hashes appear at
  `:26–37`; the native-binding SHA-256 and 9,188,200-byte size at `:85–90` match the report.
- Evidence `:63–69` gives exit 0 for all five Rust-loop steps plus maturin and pytest, and `:93`
  records `11 passed in 1.38s (exit 0)`. Thus the final PASS conclusion is supported; the defect is
  the report's incomplete command/host/tool/exit transcription, not the evidence's result.
- The evidence is tracked and clean. No Cargo/test bodies, builds, benchmarks, network calls,
  source edits, evidence edits, or Git mutations were performed. Only this review file was written.

`memdio search` initially failed with a locked database and succeeded on retry.
