# Review — P5 C12 fix2 review check (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c12-fix2-review-check-s26.md` (145 lines / 11,176 B; SHA-256
`567c2df192b58b6cadb23801f54fdabe8e120d017fe4d40f652849101e322ef2`) against the current fix2,
both governing review requirements, live evidence inventories, and the recorded hash inputs.

## Required changes

1. **Withdraw the unqualified conclusion that both earlier-fix RCs are addressed, and add the
   omitted inventory defects.** The bottom line (`:22–29`), earlier-RC2 row (`:37`), and residual
   list (`:118–130`) miss that fix2 §§1/6 still falsely claims four direct captures and an
   exhaustive final-snapshot-only remainder. Live,
   `phase5-results/c12-raw-final-s24/versions.txt` is a fifth direct capture: **452 B**, mtime
   **2026-12-17T04:35:18.963966418Z**, SHA-256
   `ebda38929d08c46f7689df5609b2fb85a0fcca97d7266868ea3a32c39a3e8548`, recording rustc/cargo
   1.100.1 and the other floating-stable-era tools. Together with the historical root transcript
   and the three later `versions.txt` files tabulated by fix2, this makes five direct captures.
   The final snapshot contains a byte-identical copy of this omitted file. Moreover,
   `phase5-results/source-snapshot-s24/tree/phase5-results/c12-raw-versions.txt` is another live
   835-B copy (`797ff188…e73969`) outside the final-snapshot subtree. The check must report these
   facts and qualify its RC-closure conclusion rather than listing only census and wording issues.

2. **Add the false `-fix2` run-window statement as an unaddressed provenance defect.** Fix2 `:35`
   says there are “no run-window files of its own,” but both
   `phase5-results/c12-raw-final-s24-fix2/start_utc.txt` and `end_utc.txt` exist and record
   **2026-12-17T07:45:57Z** through **2026-12-17T07:46:11Z**. This was live at the check's capture
   and belongs in the earlier-RC2 assessment and residual-issue list. Keep the separate 07:45:59Z
   `versions.txt` mtime distinct from that enclosing window.

3. **Correct the reviewed fix2 mtime in both places (`:22` and `:43`).** Live metadata is
   **2026-12-17T14:06:36.878267192Z**, not 14:06:20Z. This does not change the RC analysis, but the
   report presents the value as a live measurement and should state it accurately.

## Independently verified

- `sha256sum -c phase5-results/c12-raw-final-s24-fix2/input-hashes.txt` returns **12 OK / 0 FAILED**;
  the path-scoped `git diff --name-only HEAD` is empty, and all three excluded Rust test files exist
  outside the hash list.
- The canonical loop artifact is 6,875 B / 107 lines, SHA-256 `743c2444…fe79`, with
  `C12-VERDICT=PASS` at line 107. The 1.85.0 channel pin is at `rust-toolchain.toml:18`.
- A creation-time reconstruction at 14:04:30Z gives the stated **20 reviews / 4 APPROVED /
  16 CHANGES_REQUESTED**. The fourth approval is the criterion-spanning C1/C2/C3 recheck. The later
  mtime of the rewritten fix2 review explains why an mtime-only reconstruction now yields 19; it
  does not invalidate the check's cutoff census.
- The check correctly identifies the `deny`-versus-“cargo attempt” wording issue. Its statement
  that no review of the rewrite existed at its own 14:27Z cutoff is treated as point-in-time, not
  invalidated by later reviews.

No test bodies, builds, benchmarks, network calls, source edits, or Git mutations were performed.
Only this review file was replaced.
