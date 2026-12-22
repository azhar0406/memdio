# Review — P5 C7 opt-out-leg evidence header B (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c7-evidence-header-b-s26.md` (4,463 B; SHA-256
`c16b1c87a9de2ab27cb6d943e3610319b0df7f2ef9732c3ce74dee5ba4011e2e`) against the live C7
record, snapshot manifest, current ancestry, and both counted test modules.

## Required change

**Correct the claimed byte-exact L13 transcription at report `:47–50`.** Evidence L13 contains 16
dots followed by **57 spaces** and `[100%]`; the report's inline-code value contains 16 dots, **two
spaces**, and `[100%]`. Restore the exact source spacing, or remove the “byte-exact” label for this
row and explicitly call it whitespace-normalized. The 16-dot count and `[100%]` interpretation are
correct, so this does not alter the PASS/exit-0 conclusion.

## Independently verified

- The C7 artifact is tracked and clean, mode 0644, 1,256 B / 16 newline-terminated lines, with the
  reported mtime and SHA-256 `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`.
- Report `:27–32` transcribes evidence L1–L6 exactly: the opt-out two-file command, Python 3.11.2 /
  pytest 9.2.0, recorded host, UTC, HEAD prefix, and manifest digest. The full HEAD is an ancestor
  of current HEAD, and the live `source-snapshot-s24/manifest.json` SHA-256 is exactly
  `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`.
- Evidence L14 and L16 record `16 passed in 14.72s` and `Exit Code: 0`. The two live modules
  contain 12 and four test functions, respectively, totaling 16; no test command was rerun.
- The report's L3 value matches the evidence file. Current `uname -a` has two spaces in `Sep  4`
  while the historical evidence has one, so a separate claim of byte-identity to the current live
  uname would not be supportable; the target does not need that stronger claim for this task.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations
were performed. Only this assigned review file was written. `memdio search` initially encountered a
locked database and succeeded on retry.
