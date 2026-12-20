# Review — P5 C7 evidence lines F (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c7-evidence-lines-f-s26.md` (2,718 B / 54 lines; SHA-256
`e6ebb88a7539085354de6f94ed3ed94925a4405a794d69d82fb74415f5e02024`) against the live artifact,
Git identity, and every consistency citation. The assigned measurements are correct; two citation
claims must be fixed.

## Required changes

1. **Narrow the all-three-values citation at report `:29–31`.**
   `plans/work-p5-c4567-recheck-fix-s26.md:25` records **1,256 B, the SHA-256, `16 passed`, and exit
   0**; it does not record **16 lines** (and contains no `16 lines` statement elsewhere). Remove that
   citation from the size/lines/hash bullet or state explicitly that it corroborates only size/hash
   and the separate 16-pass result.

2. **Correct and separate the citations at report `:32–33`.**
   `plans/work-p5-evidence-hash-inventory-s26.md:11` is blank; the actual C7 size/hash row is **`:57`**.
   `plans/review-work-p5-index-refresh-s25.md:14` corroborates **1,256 B / 16 lines**, not the hash.
   Replace the current combined “same size/hash” wording with precise mappings: inventory `:57` for
   size + SHA-256, and index-refresh `:14` for size + line count.

## Independently verified

- `phase5-results/c7-optout-leg-s24.txt` is **1,256 B / 16 newline-terminated lines**, SHA-256
  `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`, tracked and clean, mode 0644,
  with blob `55287bf8dd8214417537a61932ecf391abeb00d3`, last commit `dfdef82`, and the reported mtime.
- The other cited lines at C7-files review `:9`, optout-exit review `:13`, status-fix review `:13`,
  approval-status `:28,:61,:139`, and index-refresh `:14` support their respective claims. The older
  1,312 B defect is accurately described. All cited sources predate this report.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations were
performed. Only this review file was written. `memdio search` succeeded.
