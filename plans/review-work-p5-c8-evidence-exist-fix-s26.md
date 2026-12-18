# Review — P5 C8 evidence existence FIX (s26)

**Verdict: APPROVED**

Reviewed `plans/work-p5-c8-evidence-exist-fix-s26.md` (5,798 B / 162 lines; SHA-256
`5208beeaec5f3bf830d6bff774134539bb7987a8ad62ad9e41ebfd6a6c10555f`) against its prior review,
both live artifacts, and the cited C8 acceptance reviews.

**Scope interpretation:** the request's task label names `work-p5-low-phase-plan-g-s26.md`, but its
summary/details name this C8 fix. `status.md:1597` independently records developer `d88e38a5`
completing exactly this C8 report; no status entry attributes the phase-plan report to that
developer. This review therefore covers the evidenced C8 deliverable.

- Both required corrections are fully applied. All repeated sizes are **35,134 B** and **1,212 B**;
  the old values are absent and every `35K`/`1.2K` label is explicitly rounded. The result is
  repeatedly scoped to **existence/metadata only**, not a C8 certification, with C8 not certified and
  final acceptance held.
- Live metadata matches: red **35,134 B**, mtime 03:45:28Z; green **1,212 B**, mtime 03:35:21Z;
  both mode 0644, tracked, and clean. Their SHA-256 values are `c2c29cfb…697a46` and
  `49e12730…fd057f` respectively.
- The red transcript contains the required full-file invocation, `red_full_rc=1`,
  NativeExtensionRequired diagnostics, and `green_rc=0`; the green artifact ends with `81 passed in
  38.12s` and `# exit: 0`. This supports the limited observation wording without certifying C8.
- The acceptance citations are accurate: fix4 preserves the contemporaneous source/build-binary
  provenance hold and retained §5 qualifications; fix3 §1 expressly requires that provenance for
  both legs.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations were
performed. Only this review file was written. `memdio search` succeeded.
