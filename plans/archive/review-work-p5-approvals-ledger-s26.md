# Review — P5/P6 approvals ledger (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Do not equate older mtime with reviewed-byte identity** (`plans/work-p5-approvals-ledger-s26.md:27–34,59–65,119–123,159–163`). The review of `work-p5-c16-decision-options-s24.md` explicitly describes **134 lines**, while the current artifact has **206**; the truncation-audit review describes **123 lines**, while its current artifact has **141**. Both are labelled “current” by the ledger. Investigate these and other version mismatches against recorded reviewed hashes or preserved bytes; flag coverage as unknown when identity cannot be established. Rename the mtime-only condition to precisely what it measures and do not infer current approval or no intervening write from it.
2. **Substantiate or retain ambiguous seeded mappings** (`:20–26,64–65,147–157`). The seed ledger explicitly flags seven mappings as filename-only and one as predecessor-chain-only (`plans/work-p5-s24-approved-ledger-fix2-s24.md:216–225`), but this ledger promotes all eight to “fix2 + independent” and says all non-filename-only rows are content-verified without recording the independent evidence. Provide per-row review-to-artifact citations or other reproducible content comparison supporting the promotion, or carry forward the original flags. Recalculate the basis summary if labels change.
3. **Separate successor discovery from proven supersession** (`:35–37,159–171`). A higher-numbered file or s25 refresh alone shows a later candidate, not necessarily that it replaces an approved artifact. Use “later candidate” unless the successor or governing decision explicitly declares replacement; retain historical approval scope and cite the relevant evidence for confirmed supersession.
4. **Label the census as an mtime reconstruction, not a recorded historical snapshot** (`:8–9,39–60`). The calculation filters present files by present mtimes and reads present verdicts; changed/restored mtimes, rewrites and deleted files can change the reconstructed past. Describe counts and growth as reconstructions at scan time, not proof of the actual set or monotonic arrival at the historical cutoffs, unless backed by saved cutoff captures.

## Verified

The current-mtime cutoff calculation reproduces 249 review files: 77 APPROVED, 171 CHANGES_REQUESTED and 1 BLOCKED; the suffix split is 225/24. All 77 listed review/artifact paths and displayed mtimes exist and reproduce, and the mapping-basis arithmetic totals 77. No tests, builds, benchmarks, source edits or Git mutations were performed.
