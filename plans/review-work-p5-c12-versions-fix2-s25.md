# Review — P5 C12 versions audit, revised fix2 (s25)

**Verdict: CHANGES_REQUESTED**

Reviewed the current 11,272-byte `plans/work-p5-c12-versions-fix2-s25.md` (139 lines, SHA-256
`b9251048ddb9895d9fca72c16cff5d690f4df7243d1300c772edc2aa895f58f1`) read-only at HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. This review concerns the revised 13:59–14:06Z document,
not the replaced 20,547-byte draft addressed by the earlier review at this path.

## Required changes

1. **Restore the complete direct-capture and snapshot inventory (`:27–36,57–77,106–113`).** The live
   `phase5-results/c12-raw-final-s24/versions.txt` is omitted even though it is the 04:35 floating-stable
   capture discussed in §§2–3. It is **452 B**, mtime **2026-12-17 04:35:18.963966418Z**, SHA-256
   **`ebda38929d08c46f7689df5609b2fb85a0fcca97d7266868ea3a32c39a3e8548`**, and records Debian 12 host
   fields plus rustc/cargo **1.100.1**, rustfmt **1.11.0-stable**, clippy **0.1.100**, machete **0.10.1**,
   and deny **0.22.3**. Add it with the same fact-versus-provenance caveats: it has no probe cwd or embedded
   UTC; its mtime and enclosing 04:35:18–04:35:31Z run window are distinct metadata. Consequently there are
   **five** direct files in this audit's scope: the historical `c12-raw-versions.txt` plus four later
   `versions.txt` files (`c12-raw-final-s24/`, `-fix/`, `-fix2/`, and `-toolchain-fix/`). Rewrite the
   confusing “four … three §1 files plus … already §1” sentence accordingly.
   
   Also withdraw “Every other copy in the tree lives under `source-snapshot-final-s24/tree/…`.” A live copy
   exists at `phase5-results/source-snapshot-s24/tree/phase5-results/c12-raw-versions.txt` (835 B, SHA-256
   `797ff188…e73969`), outside that final-snapshot subtree. The final snapshot does contain a byte-identical
   copy of the omitted 04:35 file. Enumerate both snapshot locations or explicitly define and apply an
   exclusion; do not claim an exhaustive inventory while omitting them.

2. **Correct the false `-fix2` run-window claim (`:35`).** Both
   `phase5-results/c12-raw-final-s24-fix2/start_utc.txt` and `end_utc.txt` exist and record
   **2026-12-17T07:45:57Z** through **2026-12-17T07:46:11Z**. Replace “no run-window files of its own” with
   those facts. Its `versions.txt` mtime, 07:45:59Z, may be reported separately; neither the window nor mtime
   proves each probe's exact execution instant, cwd, or selection mechanism.

3. **Repair the approval-census arithmetic and disclose the omitted match (`:121–131`).** At the stated
   14:04:30Z cutoff, the literal glob `plans/review-*c12*.md` has **20** matching reviews: **4 APPROVED /
   16 CHANGES_REQUESTED**, not 3 / 17. The omitted approval is
   `plans/review-work-p5-c123-recheck-s26.md` (mtime 13:32:25Z), which approves a **C1/C2/C3** recheck, not
   criterion 12. Either retain the stated glob and report 4 / 16 with that scope distinction, or explicitly
   exclude `c123` and report the resulting **19 files, 3 APPROVED / 16 CHANGES_REQUESTED**. Keep the conclusion
   time- and scope-bound: the corrected census still supplies no criterion-12 approval and does not erase the
   distinction between the recorded local PASS and approval.

## Independently verified

- The four hashes, sizes, mtimes, and version values that the revision does tabulate reproduce. The historical
  1.79.0 transcript, temporary floating-stable project state, later exact 1.85.0 pin, and the cautions against
  inferring historical probe cwds are otherwise correctly distinguished.
- `sha256sum -c phase5-results/c12-raw-final-s24-fix2/input-hashes.txt` currently returns **12 OK / 0 failed**;
  the path-scoped `git diff --name-only HEAD` over those 12 files is empty. The named-subset limitation and the
  omitted tests/environment/advisory-state caveats are appropriate.
- `phase5-results/c12-rust-verification-loop.txt` is **6,875 B / 107 lines**, SHA-256
  `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`, with `C12-VERDICT=PASS` at L107.
  The 04:35 artifact explicitly records the literal five-command `&&` chain exiting 0; the 07:46 ledger records
  seven sequential zero exits (07:46:04–07:46:11Z), not execution of that literal chain. The 07:47 capture is
  correctly kept separate.

No source, evidence, plan input, or Git state was modified; no test, build, toolchain probe, or benchmark was
run. This review file is the only file written.
