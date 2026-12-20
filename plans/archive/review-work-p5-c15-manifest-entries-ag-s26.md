# REVIEW — work-p5-c15-manifest-entries-ag-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (these hold)
- The listed entry `phase5-results/c15-parity-doc-set-equality.txt` records 2,342 B / `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` and the live file matches on size and SHA-256. Exact.

## Required change
1. **Only 1 of the 2 manifest entries was verified.** `source-snapshot-final-s24/manifest.json` holds **two** `c15-parity-doc-set-equality.txt` entries: the top-level one above and the nested `phase5-results/source-snapshot-s24/tree/phase5-results/c15-parity-doc-set-equality.txt` (also 2,342 B / the same SHA-256, and it matches live too). The task asks for the entries (plural) and the report says "the entries ... were extracted", but its table shows only one. Add the nested entry and its live check.

## Why changes
The verified entry is accurate, but half the assigned entry set is silently unverified, so the report's "the entry ... matches" conclusion does not cover the full manifest record for this file.
