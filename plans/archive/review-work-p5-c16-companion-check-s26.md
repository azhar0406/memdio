# Review — P5 C16 companion check (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c16-companion-check-s26.md` (4,488 B; SHA-256
`d310baf499709b1a3240c1069ae6862974f2bcd1ac52a3eaff304902eb531a5b`) against the complete source
report, all four live companion files, the criterion/plan citations, file census, and Git state.

## Required change

1. **Correct the Git census and provenance caveat in check §3 (`:47–50`).** The statement that the
   fix, fix-report, **and review** files are untracked is false. The actual states at HEAD
   `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` are:
   - tracked and clean: `phase5-c16-truncation-companion-draft-s24.md` (blob `c881f14a…3652`) and
     `review-phase5-c16-truncation-companion-draft-s24.md` (blob `adc9bd74…c9a5`);
   - untracked: `phase5-c16-truncation-companion-draft-fix-s24.md` and
     `phase5-c16-truncation-companion-draft-fix-s24-report.md`.
   The review's HEAD blob is `adc9bd74b93b159650818600727375788353cac9`; its last commit is
   `e97064c` at 10:39:43Z, before the check cutoff. Limit the content-not-provenance caveat to the
   two untracked fix documents rather than incorrectly applying it to the tracked review.

## Independently verified

- The source is 6,609 B / 181 lines with mtime 14:15:11Z. Its first matching review was created at
  17:17:21Z, after the 14:38–14:39Z check cutoff, so “unreviewed at cutoff” is correct.
- `phase5-exit-criteria.md:20` and `phase5-ci-evidence-plan.md:39` contain the cited C16 text and
  local-only/manual-review mapping. Exactly four `plans/` filenames contain
  `c16-truncation-companion-draft`; the adjacent preflight file is the fifth companion-named file.
  The 1-original / 2-fix / 1-review split is correct.
- All four full SHA-256 values match exactly. Live sizes are **2,966**, **45,572**, **37,000**, and
  **2,198 B**, versus source claims of **2,918**, **45,056**, **37,888**, and **2,048 B**. The deltas
  are therefore **+48, +516, −888, +150 B**, exactly as the check reports. All mtimes precede the
  source report and all modes are 0644. The conclusion that the four exact-size “VERIFIED” claims
  and unqualified final PASS need correction is justified.
- The check's qualified size-distribution discussion is sound: two files remain below 5K and two in
  the approximate 35K–45K bucket, while 45,572 B exceeds an upper bound interpreted as decimal 45K.

The required Git correction does not alter the valid primary finding: all hashes reproduce while all
four exact byte-size claims are wrong. No test bodies, builds, benchmarks, network calls, source
edits, evidence edits, or Git mutations were performed. Only this review file was written.
