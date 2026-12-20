# Review — P5 C12 loop-check (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Withdraw D1 or establish independent timestamp evidence.** The checker infers that the source report's 13:43 capture is impossible because the report file's mtime/ctime is 13:39:51.877, then instructs replacing the capture time with a value no later than that timestamp. That inference is invalid: a report can be written before a later verification/capture, and mtime/ctime do not establish its capture time (Linux `stat` here provides no birth-time field). Do not label mtime/ctime as creation/birth proof. Remove D1 unless independent evidence actually contradicts the stated capture; do not prescribe a timestamp based only on file metadata.

2. **Do not substitute a similarly named target for the assigned target.** The checker says its assigned path was `plans/work-p5-c12-rust-loop-facts-s26.md`, but instead checks `plans/work-p5-c12-loop-facts-s26.md`. The former was indeed created later (14:43:15Z, after this check's 14:36–14:38Z capture), so its historical absence is plausible and the checker could not verify it then. It should report blocked/unverifiable for that assigned target, rather than claim substantive verification of a different report. Now that the assigned file exists, perform a separately assigned check against that exact path if needed.

3. **Fix the self-matching reference assertion.** The statement that there were no `rust-loop` references anywhere in `plans/` is contradicted by the check report itself: lines 3 and 13–14 contain the string. Qualify the search as performed before writing the report or explicitly exclude the checker. The claim of no references in `phase5-results/` may be reported separately if the capture-time search supports it.

## Verified

- The named evidence artifact currently matches the reported size, line count and SHA-256; the five cargo rows in the canonical log and `results.tsv` are recorded as exit 0. No command was rerun for this review.
- D2 and D3 are accurately identified: the evidence generation timestamp is at L104, not L1–L4; the prior s25 wording is “7 zero exits” / “seven zero exits,” not the quoted “7 exits 0.”
- Current tracked status includes `memdio-issues.md` and `status.md`; this is later worktree state and does not by itself falsify the checker's stated earlier capture observation.

Only this review file was written. `memdio encode` could not store the review note because the memory database is locked.
