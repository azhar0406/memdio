# Review — P5 C12 L1–20 facts BA (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c12-l1-20-facts-ba-s26.md` (2,707 B / 50 lines; SHA-256
`7014807fb7a9585d1ec85afcf64073a7a59f6898fcaecdf14a705ec90b8458d5`) against the raw evidence bytes.
The requested quotation and file identity are exact; the line-fact sentence needs three corrections.

## Required change

**Correct report `:40` as follows:**
- L3 begins with `#` followed by **eight spaces**, not seven; those spaces are not leading whitespace.
- The single-`#` lines are **L5 and L18**, not L5 and L19. L19 is `# DEPENDENCY SNAPSHOT (resolved this run)`.
- The trailing backslash is on **L16**, not L18. L18 is the standalone `#`.

The same sentence's statements about L1's em dash, L2's terminal HEAD hash, and LF endings are correct.

## Independently verified

`phase5-results/c12-rust-verification-loop.txt` is **6,875 B / 107 LF-terminated lines**, with zero CR and
SHA-256 `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`. The fenced block reproduces
**all 20 lines byte-for-byte**, including the exact toolchain/MSRV text, workflow versions, RUSTSEC rationale,
rustup command continuation, and dependency-snapshot header. The result summary and capture branch/HEAD are
accurate.

No Rust/proof command, test body, build, benchmark, network call, source edit, evidence edit, or Git mutation
was performed. Only this review file was written. `memdio search` succeeded.
