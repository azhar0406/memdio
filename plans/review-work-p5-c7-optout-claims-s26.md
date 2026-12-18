# Review — P5 C7 opt-out claims (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c7-optout-claims-s26.md` (4,320 B; SHA-256
`f4f577c59a1bc2ad6d44360ef19d5747fed2c0fef8eca7f71055d0722e6bb973`) against its source report,
the live artifact, test-source counts, and Git ancestry at HEAD `e1b9066`.

## Required changes

1. **Correct the command-length assertion in both occurrences.** Section 1 row 5 (`:21`) and the
   following summary (`:34`) call the command a **“107-character”** string. The exact command after
   removing the `Command: ` prefix is **137 characters/bytes**; complete artifact line 1 is 146
   characters including the nine-character prefix. Replace both `107` values with `137`. The command
   itself is byte-exact, so no evidence-result change is needed.

## Claims independently verified

- `phase5-results/c7-optout-leg-s24.txt` is tracked and clean, 1,256 B / 16 newline-terminated
  lines, mode 0644, mtime 2026-12-17T06:51:55Z, SHA-256
  `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`.
- Artifact lines 1–6 match the quoted command, Python/pytest versions, UTC, HEAD, and full snapshot
  manifest hash. Line 13 has exactly 16 dots and `[100%]`; line 14 says `16 passed in 14.72s`;
  line 16 says `Exit Code: 0`.
- `tests/test_codec_parity_matrix.py` and `tests/test_codec_determinism.py` contain 12 and 4
  `def test_` occurrences respectively. `64fae9be…` is an ancestor of HEAD and
  `git rev-list --count 64fae9be…..HEAD` returns 30.

All 15 substantive source-report claims reproduce; the erroneous character count is the only
required correction found. No test bodies, benchmarks, network calls, source edits, or Git mutations
were performed. Only this review file was written.
