# Review — P5 C2 evidence command Y (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c2-evidence-command-y-s26.md` (5,023 B / 85 lines; SHA-256
`6a4e1d9ae78182f1959f742b236354c930abc27b9275fda73bf251884da1d7ce`) against the live evidence,
snapshot manifest, criterion, Git metadata, and cited reports. The requested quotation is exact; two
supporting claims need correction.

## Required changes

1. **Correct the byte-format explanation at report `:25`.** The entire evidence file has exactly three
   non-ASCII bytes: `e2 80 94`, the **single em dash on L1**. There is no non-ASCII character on L5 and
   no second em dash anywhere in the file. Replace “the em dashes in L1 and L5” with “the em dash in
   L1”; retain the correct count of three bytes.

2. **Correct the old-size attribution and citation at report `:67`.** No `review-c2-hash-s26.md` exists.
   The actual `plans/review-work-p5-c2-hash-s26.md:17` says the live file **is 7,551 B, not 7,521 B**;
   it does not claim 7,521 B. The stale figure belonged to `plans/work-p5-c2-hash-s26.md`, as the
   review's required-change entry `:16–20` explains. Cite that work report for the old claim and/or the
   correctly named review for its correction.

## Independently verified

The source is tracked and clean, **7,551 B / 148 LF-terminated lines**, SHA-256
`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`, blob
`bf78e7d409387e350768268e9ac3d8dbc4a811c3`, mode 0644, last-touch commit `dfdef82`, and the stated
mtime. It has zero CR bytes and zero tabs. All twelve displayed lines reproduce L1–L12 exactly after
removing display prefixes; every per-line byte count and the **738 B** sum are correct.

The command substring matches criterion 2 at `plans/phase5-exit-criteria.md:6`. The snapshot ID,
manifest SHA-256, companion checksum, and identity digest all match the final-s24 manifest. The other
size/hash/header citations at `:60–62` and the pinned-toolchain explanation verify.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations were
performed. Only this review file was written. `memdio search` succeeded.
