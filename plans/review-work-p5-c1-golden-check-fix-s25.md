# Review — P5 C1 golden check fix (s25)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the check-mode write claim** (`plans/work-p5-c1-golden-check-fix-s25.md:23–25,44,68`). `check()` calls `rustfmt_text()` (`memdio-rs/tests/gen_parity_goldens.py:578–582`), which when rustfmt is available writes a temporary `.rs` file, invokes rustfmt on it, reads it and unlinks it (`:352–374`). It does not write the three committed golden outputs, but it is not entirely in memory and does not “call no writer” or perform no write. The unchanged hashes establish unchanged final golden bytes, not absence of all writes. Correct the inherited statement even though the prior review accepted it.
2. **Bound comparison and determinism claims** (`:34,48–51`). `stable_document()` also retains the three metadata keys `generator`, `signal_sidecar` and `signals_sha256`; only host-dependent metadata is excluded. JSON is compared in that projection and Rust as normalized tokens, so an exit-0 result is not a byte-exact equality claim for every checked-in artifact. Two matching runs establish those two observed results, not general or cross-host determinism. State those limits while retaining the recorded C1 local PASS.

## Verified

The corrected 03:23:47–03:23:59Z evidence window matches the prior review's required change and the evidence header. All three golden sizes and SHA-256 values, the two 21-byte scratch outputs, historical evidence details and scoped clean Git status reproduce. This review did not rerun the generator or execute tests or benchmarks; no source or Git state was changed.
