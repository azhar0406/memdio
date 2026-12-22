# Review - P5 evidence-header audit fix (s24)

**Verdict: APPROVED**
**Reviewed:** `plans/work-p5-evidence-header-audit-fix-s24.md` (869 lines) against the two required changes in `plans/review-p5-evidence-header-audit-s24.md`. Read-only; no evidence or source files edited; no tests or benchmarks run.

## Required change 1 - per-path snapshot accounting

- Appendix A lists 697 rows. I extracted every `| N | \`path\` | \`sha256\` |` row and compared against `find phase5-results/source-snapshot-s24 -type f`: exact set equality, 697/697, no duplicates.
- Re-hashed all 697 files: 0 mismatches against the recorded SHA-256.
- The 22 copied `tree/phase5-results/` files each carry individual Cmd/Ver/Host/UTC/Exit marks (not the all-N/A tree classification).
- Snapshot `c12-rust-verification-loop.txt` is assessed from its own bytes (recorded earlier FAIL run); it is explicitly not assigned the live file's status. Confirmed the snapshot copy (sha 656002ca...) differs from the live file (d32760b8...), as is `INDEX.md` (a33bee32... vs d4801f33...).

## Required change 2 - header presence vs policy exemption

- The earlier categorical "raw logs need no S3 header" claim is explicitly withdrawn in the revision notice.
- Table 2 now reports actual missing fields per raw log, and any waiver is stated to require separate authoritative authorization (none cited). Confirmed against files, e.g. `c12-raw-clippy.txt` has command + footer `[exit code: 1]` but no version/host/UTC; `c12-raw-versions.txt` has versions but no command/host/UTC.
- Exit codes found only in footers / sibling `results.tsv` are identified as such and not counted as completing the four-field leading header; the old combined "15 complete" claim is now qualified (15/18 carry all four leading-header fields).
- `c8-native-green-run.txt` correctly reported missing Ver+Host (it has UTC and CMD lines only).

## Minor observation (not blocking)

- §1 says 50 non-snapshot files at capture; the live tree now holds 51 because five `c12-raw-final-s24-fix/*` logs appeared after the 06:56:24Z capture. This is a post-capture drift, not an audit defect (capture-time enumeration was consistent with the snapshot manifest).

## Conclusion

Both required changes are fully addressed and independently verifiable from the preserved bytes. Approved.
