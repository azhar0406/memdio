# Review — P5 C9 evidence lines F (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the non-ASCII byte count at L21.** The report says there is 1 non-ASCII byte, identifying the em dash at line 13. In the UTF-8 file, that em dash is encoded as three non-ASCII bytes (`E2 80 94`); a byte scan finds three bytes with values ≥128, at offsets 699–701. The report's own SHA-256 and size are consistent with the live file, but the stated byte count is incorrect. Change it to 3 bytes (or describe it as one non-ASCII character/code point, not one byte).

## Verified

- The evidence file is 720 bytes / 13 LF-terminated lines, has the stated SHA-256 and MD5, Git blob `b191395581c1384684454a8bb4db1d6709346e85`, and is tracked and clean. Its mtime, mode, and birth time match the report.
- The 13-line map matches. The command at L2 is character-identical to criterion 9 at `plans/phase5-exit-criteria.md:13`; a read-only rerun returned exit 0 with zero stdout/stderr bytes.
- All three named snapshot copies exist and are byte-identical. The cited stale INDEX claims at lines 5, 19, 40, 51, and 66 are present as reported.

Only this review file was written. `memdio search` succeeded.
