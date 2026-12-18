# Review — P5 C11 exit facts (s26)

**Verdict: APPROVED**

## Verified

- Evidence file `phase5-results/c11-no-conditional-ecc-grep.txt` is 399 B, 9 lines, SHA-256 `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`, tracked and clean. Line 7 is `Exit code: 0 (expected: inverted grep found no matches)`; lines 8–9 are `Output:` / `    (no output — empty match set)` — all verbatim.
- The cited source report `plans/work-p5-c11-header-verify-s26.md` is 1,274 B with SHA-256 `b304a4710b329539cef61f5c13fb13e4de2243fff434cb6090bea6d0d6ab4689`, matching the report's claim.
- Live re-run: raw `grep -n 'except ImportError' memdio/core/encoder.py` exits 1 with empty output (no matches); the inverted `! grep` exits 0 with empty output. Both confirm the evidence file's recorded exit code.
- The report's central correction is verified: the "incorrectly labeled" remark in the header-verify report is itself wrong. For the negated command, no match yields grep exit 1, which the shell inverts to exit 0 — so `Exit code: 0 (expected: inverted grep found no matches)` is correctly labeled. The report demonstrates this both ways.
- The report accurately confirms that the header-verify report's factual claims (marker present, records exit 0, header fields present) are correct, while correctly rejecting only the skeptical aside about the label.

No required changes. Only this review file was written.
