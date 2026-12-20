# Review — P5 C2 parity facts (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c2-parity-facts-s26.md` (8,142 B; SHA-256
`b3633934dc5b3bbb9dea1552284ad410168da5e77302f65ee746434e2f8451ec`) against the source report,
its APPROVED review, the Rust test inventory, final C2 evidence, C12 hash records, and `status.md`.
This replaces the prior same-path review after independent verification.

## Required changes

1. **Correct the independent-review and final-evidence citations.** The report repeatedly points to
   headings or unrelated lines rather than the evidence it quotes:
   - At check `:32`, `:33`, and `:34`, change `rev :7` to **`rev :9`**; line 7 is only the section
     heading, while line 9 contains the command rerun, exit 0, and 72/0 summary.
   - At `:36`, change `rev :7–9` to **`rev :10`** for the `--list` count of 72.
   - At `:39`, change `rev :13` to **`rev :14`** for the concurrency recheck; line 13 is HEAD/branch.
   - In §2 at `:63–64`, change “line 7” to **line 9** and “line 8” to **line 10**.
   - At `:33`, do not cite `fin :142` as the explicit exit-code record. Line 142 is the test summary;
     use **`fin :60`** (`exit code: 0`) or **`:147`** (`run 1: exit code 0`). Line 142 remains the
     correct citation for the 72/0 summary at `:34` and `:66–70`.

2. **Repair the C12 `Cargo.lock` evidence citation at `:37`.** `c12-rust-verification-loop.txt:96–100`
   contains the source note and raw-log pointers, not the claimed 12-entry verified input-hash list.
   `Cargo.lock` is recorded at loop **`:23`** and **`:27`**, within the 12 hashes at **`:25–37`**;
     it is also line **2** of `phase5-results/c12-raw-final-s24-fix2/input-hashes.txt`. Cite the
   actual hash block/file. The underlying consistency claim is sound: the live lockfile is clean and
   its SHA-256 is `d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95`.

3. **Narrow the mtime/digest provenance wording at `:38` and `:81–82`.** `status.md:1287` is a
   session digest saying “done results -> reviewer tasks” and includes `p5-c2-byte-parity` in that
   routing list; it is not a direct execution record with command output or run time. Likewise, the
   report's 11:42:17Z mtime establishes file modification time, not that Cargo ran then. Quote the
   digest's actual scope and state that these are weak circumstantial provenance only. The later
   independent execution is specifically review **line 9**, not the digest or mtime.

4. **Correct the per-suite delta wording in §4 (`:89–92`).** Against 26 live entries in each macro
   list, the review's `s1_header_* (29)` is an overcount of **3**, while `s8_framed_* (27)` is an
   overcount of **1**. Replace the blanket statement that trusting “the review's per-suite numbers”
   would be “off by three” with those two separate deltas. The review's overall 72-test total and
   `--list` result remain correct.

## Independently verified

- `memdio-rs/tests/byte_parity.rs` is 716 lines / 22,600 B, SHA-256
  `9bfab8061eddb8202b2840ecd20026b7888ed1880781e272c0259a0d5d9f739e`. It has 22 raw `#[test]`
  attributes, two inside macro definitions, hence 20 concrete tests; `s1_tests!` at `:468` and
  `s8_tests!` at `:616` each list the same 26 C0–C6 vectors. The static total is exactly 72, and all
  named suite families/functions exist.
- The criterion-2 command matches. The APPROVED review (mtime 13:04:23Z) records exit 0 and 72/0 at
  line 9 and `--list` = 72 at line 10. The final evidence is 7,551 B / 148 lines, SHA-256
  `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`; lines 60, 142, 147, and 148
  provide the distinct exit, summary, verification, and PASS records described above.
- The source report is 1,119 B / 30 lines and lacks a UTC window, host/toolchain header, and captured
  output. No root-level s25 C2 evidence artifact exists; the three named root artifacts are the s24,
  final-s24, and Ubuntu files. The provenance gap and unverifiable-after-the-fact concurrency caveat
  are therefore real.
- HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` and branch `phase5-parity` match. The original
  run-time HEAD remains the source report's own statement, as the target appropriately caveats.

No Cargo/Rustc invocation, test body, build, benchmark, network call, source edit, evidence edit, or
Git mutation was performed. Only this review file was written.
