# Review — P5 C7 status check (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c7-status-check-s26.md` (11,931 B; SHA-256
`a9f59b3ac27499d98a1a87cbeaf5825d6fae03b42ec0634dfe322c2fae3e04a8`) against the capture-bound
source, live evidence, later reviews, cited plan rows, and independent read-only Git queries.

## Required changes

1. **Reclassify D1 as later-state context, not a required correction to the historical source.** The
   source explicitly captures **13:53:02Z** and was written at 13:53:16Z. The two reviews cited by
   D1 were created at **14:03:04Z** and **14:07:36Z**, so source `:43` was true at its capture. The
   check itself acknowledges this at `:23`, `:32–33`, `:75`, and `:99`, yet §5 demands that the old
   report be refreshed. Later reviews do not retroactively make a point-in-time verification
   defective. Change D1/§5 to a **non-blocking current-state addendum** (or recommend a separate
   newer status report), while preserving the useful live update: exact-name artifact review now
   exists, no `e1b9066` rerun artifact exists, and neither later review approves criterion 7 itself.

2. **Path-limit the `dfdef82` statistic at check `:60`.** The unqualified statement that
   `git show --stat` yields `1 file changed, 1 deletion(-)` is false for the whole commit:
   `dfdef82` changes **2,698 files** with **504,302 insertions and 416 deletions**. The one-file /
   one-deletion result is correct only for:
   `git show --stat --format= dfdef82 -- tests/test_codec_determinism.py`.
   Add that path restriction. The underlying source claim remains correct: the path-limited diff
   removes only `-import hashlib` from `tests/test_codec_determinism.py`.

## Independently verified

- The artifact is **1,256 B / 16 lines**, SHA-256
  `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`, tracked and clean, mtime
  06:51:55Z, last committed by `dfdef82`. Its command, timestamp, HEAD, 16 dots, `16 passed in
  14.72s`, and `Exit Code: 0` all match the check.
- `64fae9b` is an ancestor of HEAD and exactly **30 commits** behind. The full name-status diff has
  **3,047 entries**, including `M` for all five named source files.
- The criterion, mapping, narrow-review, exit-table, and pending-rerun quotations at the cited lines
  reproduce. The corroboration files and the check's stated sizes/mtimes also match.
- `review-work-p5-c7-status-fix2-s25.md` and `review-work-p5-c7-files-s26.md` are APPROVED and contain
  the exact-name artifact/carry-forward facts attributed to them. Their post-capture creation is the
  only basis for D1; it is not evidence that the original source was wrong when written.
- The top-level C7 search returns one file; recursive matches occur only when frozen snapshots and
  plan documents are included. Thus D2 is a reasonable optional qualification, and the truncated
  memdio ID in D3 is reasonably treated as non-load-bearing.

No test bodies, builds, benchmarks, probes, network calls, source edits, evidence edits, or Git
mutations were performed. Only this review file was written.
