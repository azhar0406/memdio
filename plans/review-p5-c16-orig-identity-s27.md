# Review — P5 C16 original evidence identity re-check (s27)

**Verdict: CHANGES_REQUESTED**

Reviewed deliverable: `plans/work-p5-c16-orig-identity-s27.md` (read-only re-check of
`phase5-results/c16-divergence-review.md` for developer 68bc99bb).

## Required changes

1. **Correct the path of byte-identical copy #3** (`plans/work-p5-c16-orig-identity-s27.md:21`).
   The plan lists
   `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/c16-divergence-review.md`,
   which **does not exist**. The real path is
   `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c16-divergence-review.md`
   (verified: 15,496 B, mtime 2026-12-17 04:28:24.225946642 +0000,
   sha256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, tracked in git).
   The path is missing the `/tree/phase5-results` segment after `source-snapshot-s24/`.
   Fix the citation only; the identity finding itself is correct.

## Verified (reproduced independently)

- `phase5-results/c16-divergence-review.md`: **15,496 bytes**; **243 LF**; **244** lines when
  split on LF; **no terminating newline**; final byte is `[` (ends mid-sentence at `` `#[ ``).
- SHA-256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` — starts with
  `f8c77bdc`, ends with `c1da` as expected. Mtime 2026-12-17 04:28:24.225946642 +0000.
- All four repo-tree copies (including the corrected #3) share the same size, mtime and hash.
- Companion `plans/work-p5-c16-completion-plan-s24.md` exists: 17,730 B, 282 lines.
- `plans/review-work-p5-c16-final-approval-s26.md` exists (CHANGES_REQUESTED) and states the
  evidence reproduces hash `f8c77bdc…c1da` and ends mid-D5 at `` `#[ ``.
- Commit `b413cdf` exists and adds the completion plan checkpoint.

## Notes

- Everything except the #3 path is accurate; a one-line fix should make this approvable.
