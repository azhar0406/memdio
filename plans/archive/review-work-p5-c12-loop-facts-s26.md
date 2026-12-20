# Review — C12 verification-loop exit-code facts (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c12-loop-facts-s26.md` (SHA-256
`91c4b043ec097a8c326fee7454e7d4dc9daff306b7f006566e65fdc89ea6b41a`) read-only against the live
canonical evidence, its `results.tsv`, all five requested raw logs, the two auxiliary logs, and the
cited S25 wording at HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Verified

- The canonical file remains 107 lines / 6,875 B, tracked and clean, SHA-256
  `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`.
- All five requested cargo-step exits are recorded as **0** at L63–L67. Their step names, UTC windows,
  and codes exactly match `c12-raw-final-s24-fix2/results.tsv:1–5`: fmt, clippy, test, machete, deny.
- Raw-log claims reproduce: fmt is 0 B; clippy finishes in 2.41 s without warnings/errors; the seven
  Rust suite summaries are 29 + 72 + 5 + 8 + 1 + 0 + 0 = **115 passed, 0 failed**; machete reports no
  unused dependencies; deny ends with all four checks OK after the three cited license warnings.
- `start_utc.txt` / `end_utc.txt` are 07:45:57Z / 07:46:11Z and bracket the step windows. Maturin and
  pytest add two zero exits at L68–L69, pytest records 11 passes, and L107 is `# C12-VERDICT=PASS`.
  The report's distinction between five cargo steps and seven total result rows is correct.

## Required changes

1. **Correct the impossible capture timestamp** (`:10`). The report states capture at
   **2026-12-17T13:43:00Z**, but its live birth, mtime, and ctime are all
   **2026-12-17T13:39:51.877190660Z**—3 min 09 s earlier. A capture completed at 13:43 cannot already
   be recorded in a file created/written at 13:39:51. Replace it with the actual supportable capture
   time or window; do not retain a post-write timestamp as the observation time.

2. **Separate the header and generation-time citations** (`:13–16`). L2 records capture HEAD
   `64fae9be…` and L4 records the cargo working directory, but `Evidence generated:
   2026-12-17T07:46:29Z` is at **L104**, not in L1–L4. Cite L2/L4 for HEAD/working directory and
   L104 for generation time.

3. **Correct or unquote the S25 wording** (`:60–61`). The quoted phrase **“7 exits 0”** is not the
   cited S25 wording. `plans/work-p5-c12-status-s25.md:79` says **“7 zero exits”**, while
   `plans/review-work-p5-c12-status-s25.md:15` says **“seven zero exits.”** Remove the quotation marks
   and cite the source, or reproduce one of those phrases exactly. The underlying seven-zero-exit
   fact is confirmed.

The required corrections concern provenance/citation precision, not the five exit values. No command
was re-executed; no source, evidence, plan input, or Git state was modified; no test, build, or
benchmark was run. This review file is the only file written.
