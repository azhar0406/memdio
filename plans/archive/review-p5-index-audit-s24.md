# Review — P5 index audit (s24)

**Verdict: CHANGES_REQUESTED.** The three-bucket comparison is directionally right and claim 1 is
defensible, but the report is a 6-line stub whose "detailed list" self-references the report
itself, and two of the three buckets are mis-stated or under-delivered against the live
`phase5-results/INDEX.md` + disk state (and against the audit's own `audit_index.py` output).

## Verified against live INDEX.md and disk

- **Claim 1 (Listed-Missing: none) — defensible.** Every INDEX row marked PRESENT has its file on
  disk (c1, c2-ubuntu, c3, c4×2, c8, c9, c10, c11, c12, c14, c15, c16 all confirmed present). The
  genuinely absent names (c13-parity-ci-run.json, c2-byte_parity-macos.txt, the c5/c6/c7 16-cell
  matrix names) are exactly the rows INDEX already labels CI-ONLY / PENDING / MACOS-ONLY, so
  "no unexpected missing" holds. (The audit's own script reports 9 "missing", but those are
  brace-pattern/cross-reference artifacts plus a glob bug — see below.)
- **Claim 2 (Present-Unlisted) — wrong location.** The report attributes the unlisted set to
  `phase5-results/source-snapshot-s24/tree/plans/` (329 files there), but INDEX.md never references
  `tree/` at all; the meaningful unlisted set is the **25 top-level `phase5-results/` entries** the
  script lists: the s24 evidence files (`c1-goldens-check-s24.txt`, `c2-byte-parity-s24.txt`,
  `c3-native-python-byte-parity-s24.txt`, `c5-codec-determinism-s24.txt`,
  `c6-loader-pipeline-parity-s24.txt`, `c7-optout-leg-s24.txt`, `c8-native-green-run.txt`,
  `c12-rust-verification-loop-pre-toolchain-fix-s24.txt`, the `*-final-s24.txt` files), the
  snapshot directories, the provenance amendment files, and `audit_index.py` itself. None of these
  appear in INDEX.md (grep = 0 hits for `c8-native-green`, `source-snapshot`, `audit_index`).
- **Claim 3 (Stale statuses: "not verifiable") — under-delivered; they are verifiable and stale.**
  The script lists 6 stale-marked files still present (the `c12-raw-*.txt` six — all confirmed on
  disk). More importantly, several INDEX rows are stale against refreshed evidence:
  - **c12:** INDEX says "clippy/machete/deny BLOCKED (tools not installed)" but the refreshed
    `c12-rust-verification-loop.txt` records all five steps and `# C12-VERDICT=PASS` (clippy
    0.1.85 present).
  - **c9/c10/c11/c15:** INDEX's "Missing headers" list contradicts the files — all four now carry
    Tool version / Host OS / command headers (verified in their first lines); c9's command now has
    the inverted `!` INDEX calls "wrong".
  - **c16:** INDEX row says PENDING/manual-review, but a 243-line `c16-divergence-review.md`
    exists with D1–D5 analysis and verdicts (recorded at HEAD `c1ec536`, itself older than current
    `64fae9b` — a staleness the audit should have flagged).
  - **c5/c6/c7:** INDEX expects 16/16/8-cell matrix names (PENDING) while single-file s24 evidence
    (`c5-codec-determinism-s24.txt` etc.) exists on disk — a naming/status mismatch unremarked.

## Required changes

1. **Embed the actual discrepancy list** in the report (or a sibling file it names), instead of
   "see detailed list in plans/work-p5-index-audit-s24.md" pointing at itself. The script output
   (9 missing / 25 unlisted / 6 stale-still-present) is the natural content; reconcile the script's
   brace-pattern and `c12-raw-*.txt` glob artifacts (those six files exist) before quoting counts.
2. **Re-attribute Present-Unlisted** to the top-level `phase5-results/` entries (25 files: s24
   evidence, snapshot dirs, provenance amendments, `audit_index.py`), and state explicitly that
   INDEX.md does not index the snapshot `tree/` contents at all — that is the real finding, not
   "several markdown files … in tree/plans".
3. **Make the stale-statuses bucket concrete:** list the stale INDEX rows found (c12 BLOCKED vs
   C12-VERDICT=PASS; c9/c10/c11/c15 header claims; c16 PENDING vs the existing 243-line review at
   an older HEAD; c5/c6/c7 matrix-name mismatch) rather than declaring them "not verifiable".

## Notes (non-blocking)

- The audit's "No edits were made to INDEX.md per instruction" is accurate (INDEX.md mtime 04:36Z
  predates the audit file 07:15Z; git status shows INDEX.md unmodified).
- `audit_index.py` is a reasonable helper but has two artifacts to fix before its counts are quoted:
  the `c12-raw-*.txt` entry reports missing although all six files exist, and brace-pattern/cross-
  reference strings are treated as expected files.

*Read-only review; no edits, no Git mutations, no benchmarks.*
