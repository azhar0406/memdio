# Review - Phase 6 C2 Q2 memdio-issues options (s24)

**Verdict: CHANGES_REQUESTED**
**Reviewed:** `plans/phase6-c2-q2-memdio-issues-options-s24.md` (6 lines, 647 B). Read-only; no source edits, no git mutations.

## Factual errors

1. **Reference count is wrong and unreproducible.** The document claims "75 total references across the project" but the only source for the 75 figure is the execution plan's grep-derived count (`phase6-execution-plan.md:72`), which is itself stale (the s23 ref-audit found 15 files / 35 lines; a live scoped grep now finds 64 files / 264 line matches excluding .git/.venv/phase5-results). The s23 ref-audit (`phase6-c2-mem-dio-issues-ref-audit-s23.md`) reports 15 unique files and 35 total lines, not 75. Pick one reproducible method and state its scope.

2. **CRC item handling is dismissed as "not explicitly mentioned".** The CRC mismatch in `memdio-issues.md` (L3) is an open follow-up flagged "for a future store-integrity check." The disposition analysis (`phase6-c2-disposition-analysis-s23.md:106,125,130` and its s24 fix) explicitly addresses CRC: keep-root because the CRC item is open, and "reviewer must confirm the CRC item is genuinely closed before archiving." The options document should cite this, not say CRC handling is absent from the audit.

3. **Decision rationale is too thin.** "Minimal immediate disruption" ignores the content analysis: the file has one entry (376 B), is a live tracker with an open CRC follow-up, and both the s23/s24 disposition analyses recommend keep-root (Option A) precisely because the CRC item must stay discoverable. The decision should reference the governing analysis, not assert "pending further review of CRC handling" when the CRC analysis already exists.

## Verified

- `memdio-issues.md` exists at root (376 B, untracked). Contains one dated entry about a `memdio decode 35087515` CRC mismatch, flagged as non-blocking / future store-integrity check.
- The s23 ref-audit and both disposition analyses (s23 + s24 fix) cover CRC handling explicitly and recommend keep-root (Option A).

## Required changes

1. Correct the reference count to a reproducible figure with stated scope (the s23 audit's 15 files / 35 lines, or a fresh grep with documented exclusions), not the stale "75".
2. Cite the existing CRC analysis from `phase6-c2-disposition-analysis-s23.md` / its s24 fix, instead of saying CRC handling is not present.
3. Ground the keep-root decision in the content analysis (open CRC follow-up, live tracker, 376 B single entry), not "minimal disruption."
