# Review — P5 C3 native shim D (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c3-native-shim-d-s26.md` (2,740 B / 54 lines; SHA-256
`eb3e80409e76e98d35ef600c57ce69be1dcf551811dfb7dd050f6aa4c1c50c00`) against the live helper,
Git identity, and every cited report/evidence line.

## Required change

**Correct the `work-p5-c8-ready-check-fix-s23.md` citations at report `:30,:32`.** That source has 62
lines and was last modified at 04:04:03Z, long before this report. Its hash and blob references are
at **`:30` and `:31`**, respectively. The additionally cited **`:62`** does not contain the SHA-256,
and **`:65` is outside the file**. Change `:30,62` to `:30` for the hash and `:31,65` to `:31` for
the blob, or cite other lines that actually contain the claimed values.

## Independently verified

- `tests/_parity_native.py` is **12,626 B / 313 newline-terminated lines**, SHA-256
  `01aacb2c3cc8596551402c3bcb8bc41c4eac11df913722d5801af5fe5bc9baaa`, tracked and clean, mode
  0644, with blob `1915606819a1f60c6d08483b72f55a939eff37f7` and last commit `dfdef82`.
- All other cited lines pass: C1/C2/C3 recheck review/work, C8 rerun, C5 determinism, commit-staging plan, C4
  audit, C15 review, C7 status fix, C8 evidence L22, and C3 evidence L47. The report's substantive
  identity and cross-report consistency conclusions therefore remain supported.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations
were performed. Only this review file was written. `memdio search` initially found a locked database
and succeeded on retry.
