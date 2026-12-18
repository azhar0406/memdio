# Review — P5 C12 evidence reverify BH (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c12-evidence-reverify-bh-s26.md` (3,168 B; SHA-256
`1d09637c0656d517d45f4c165abee241e8fae471f241f5ecabbf770276b96042`) against the live evidence, raw-run
directory, predecessor, final manifest, index, Git state, and capture-time C12 review metadata.

## Required changes

1. **Correct the SHA cell at report `:14`.** Its “Live value” begins with the **63-hex-digit** string
   `743c2444edc7f21526447a12068fba28f1c7b0f3061095113b4271c3676fe79`, which omits one `6` from the actual
   `…a120668f…` segment. The correct 64-digit value appears later in the same cell, but that does not make
   the malformed value a valid live measurement. Replace the cell's confusing live-value/correction text
   with the single actual SHA-256:
   `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`.
2. **Correct the documentary review census at report `:36–37`.**
   `plans/review-work-p5-c12-evidence-sha-check-s26.md` was created at **18:08:43Z**, before the report's
   **18:13:30Z** cutoff, and its verdict is **APPROVED**. Thus “no C12 review has landed since 18:06:00Z
   (census empty)” is false, and the evidence-sha/loop-count pair is not the complete latest-review state.
   Include the 18:08:43Z evidence-sha-check review and remove the empty-census assertion. Later reviews are
   irrelevant to this capture-scoped correction.

## Independently verified

`phase5-results/c12-rust-verification-loop.txt` is **6,875 B / 107 LF-terminated lines**, SHA-256
`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`, mode 0644, tracked, clean, and not
ignored. Its final L107 is `# C12-VERDICT=PASS`, no FAIL verdict occurs, and the final byte is LF. Its
07:46:33Z mtime follows the in-file 07:46:29Z generation stamp by four seconds at second precision. The
three earlier read timestamps and identities are corroborated by the cited prior C12 records.

The raw directory contains **13 files**, including six tracked files and seven ignored `*.log` files;
`.gitignore:66` is `*.log`, and directory porcelain status is empty. `results.tsv` has the seven named rows,
all exit zero, spanning 07:46:04Z–07:46:11Z. Every listed raw-file size matches the rawlog-facts-fix table.
The predecessor remains **23,812 B / 531 lines**, SHA-256 `d32760b87a10cf85f102f771899393cc908d37388e3a32c76106ea2f820946e0`.
The local-only/not-CI scope, stale `INDEX.md:22`, and final-manifest size/hash/mode plus incorrect historical
`origin: untracked` statements also verify.

No verification loop, test body, build, benchmark, network call, source edit, evidence edit, or Git mutation
was performed. Only this review file was written. `memdio search` succeeded.
