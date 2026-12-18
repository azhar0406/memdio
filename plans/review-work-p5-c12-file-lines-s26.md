# Review — P5 C12 file lines and bytes (s26)

**Verdict: CHANGES_REQUESTED**

## Required change

1. **Correct the stated scope/self-reference inconsistency.** The report header says the line-27 self-consistency detail “was not re-verified because that byte-line was not requested” (lines 3–5), but the report later claims the self-reference was cross-checked (lines 39 and 56–57). Also, line 27 is a Cargo.lock hash, while the self-size/line/hash record is elsewhere in the artifact. Remove the contradictory scope statement or identify the actual self-reference line and consistently state whether it was checked. This is a report-integrity correction; the numeric file-size and line-count results themselves are accurate.

## Verified

- `phase5-results/c12-rust-verification-loop.txt` is 6,875 bytes with 107 newline characters / 107 `splitlines()` entries, ends in a newline, has no blank lines, and ends with `# C12-VERDICT=PASS` plus newline.
- SHA-256 is `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`; it is tracked and clean. `stat`, byte count, newline scan, splitlines and `wc -lc` values agree.
- The final-snapshot manifest entry reports the same size/hash and the snapshot tree copy is byte-identical. The prior `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` is 23,812 bytes / 531 lines, SHA-256 `d32760b87a10cf85f102f771899393cc908d37388e3a32c76106ea2f820946e0`, tracked and manifest-consistent.
- The actual self-reference is on line 27 of the evidence file (the SHA-256 for `memdio-rs/Cargo.lock`); the previous-canonical pointer is line 101. Thus the target report's “line 27” description does not identify a self-size/line/hash record even though its recorded size/line/hash match the live file.
- No source, plan, decision, or evidence file was changed; no Git mutation, test, build, benchmark, or network call was run. Only this review file was written.
