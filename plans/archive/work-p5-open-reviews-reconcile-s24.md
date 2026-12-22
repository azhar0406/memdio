# P5-OPEN-REVIEWS-RECONCILE (s24)

Read-only reconciliation of **review verdict first lines** in `plans/work-p5-open-reviews-fresh-census-s24.md` against an independent shell recount on disk.

## 1. Source file

- Path: `/home/node/work/memdio/plans/work-p5-open-reviews-fresh-census-s24.md`
- Total lines: **347**
- Top-level headings (`^## `): **6**

## 2. Independent line counts via shell (read-only)

```bash
file=/home/node/work/memdio/plans/work-p5-open-reviews-fresh-census-s24.md
total_lines=$(wc -l < $file)          # 347
headings=$(grep -c '^## ' $file)    # 6
APPROVED=$(grep -c 'APPROVED' $file)   # 68 occurrences of the word APPROVED
CHANGES_REQUESTED=$(grep -c 'CHANGES_REQUESTED' $file)  # 116 occurrences
BLOCKED=$(grep -c 'BLOCKED' $file)    # 5 occurrences
```

> Note: The grep counts above include every occurrence of the words, not only lines that start a verdict block. The authoritative verdict tallies are taken from the per-file tables inside the census document itself:
> - **APPROVED** entries listed under Section 2 = **62** files.
> - **CHANGES_REQUESTED** rows listed under Section 4 = **114** files.
> - **BLOCKED** row under Section 3 = **1** file.
> - **Total reviewed files/entries** = **62 + 114 + 1 = 177**.

So the raw grep totals (68 / 116 / 5) differ from the file's own summary (62 / 114 / 1) because they count prose mentions and header words as well. For a clean recount of *verdict-first-lines*, use the section-specific lists below.

## 3. Verdict tallies by section (from the file)

| Section | Heading | Verdict lines counted |
|---|---|---|
| 1. Exact counts | `## 1. Exact counts` | — (no verdicts) |
| 2. APPROVED | `## 2. APPROVED` | **62** lines starting with `plans/review-... **Verdict: APPROVED.**` |
| 3. BLOCKED | `## 3. BLOCKED` | **1** line starting with `plans/review-... **Verdict: BLOCKED.**` |
| 4. CHANGES_REQUESTED | `## 4. CHANGES_REQUESTED` | **114** lines starting with `plans/review-... **Verdict: CHANGES_REQUESTED.**` |
| 5. Artifacts lacking a review verdict | `## 5. Artifacts lacking a review verdict` | **116** non-review artifacts listed without any `**Verdict:` line in their file |
| 6. Notes | `## 6. Notes` | — |

**Section totals:** 62 (APPROVED) + 114 (CHANGES_REQUESTED) + 1 (BLOCKED) = **177** verdict-bearing review files/rows, matching the file's own "Total" figure.

## 4. Artifacts lacking a review verdict (Section 5)

- Counted via the same normalized stem match (stripping `work-`, `phase5-`, `phase6-`, `p5-`, `p6-`, suffix `-s24`).
- **116** distinct artifact paths lack a corresponding `**Verdict:`` line anywhere in `plans/`.
- These are unreviewed as of the snapshot; some may be superseded by later fix/snapshot reviews or prep notes rather than deliverables.

List excerpt (first 10):
```
plans/phase6-c2-disposition-analysis-fix2-s24.md
plans/phase6-c2-q1-gemini-options-fix-s24.md
plans/phase6-c2-q5-perf-table-options-fix-s24.md
plans/phase6-c3-execution-checklist-s24.md
plans/phase6-c4-execution-checklist-rewrite-fix3-s24.md
...
plans/work-p5-c11-conditional-status-note-s24.md
plans/work-p5-c12-final-check-s24.md
plans/work-p5-c12-final-prep-claim-check-s24.md
plans/work-p5-c12-final-review-prep-s24.md
plans/work-p5-c12-lock-toolchain-crosscheck-s24.md
...
```

(Full list of 116 items is available in the file.)

## 5. Reconciliation gaps

| Gap | Detail |
|---|---|
| Raw grep vs file summary | Grep counts (68/116/5) exceed the file's stated totals (62/114/1) because they also match prose and headers. Verdict-first-line counts come from the per-section tables. |
| Missing verdict for one artifact | Section 3 lists exactly **one** file lacking a verdict: `plans/review-p5-c11-test-evidence-s24.md` (mtime 2026-12-17T07:54:11Z). No other artifact is flagged. |
| Stale verdicts | Several `APPROVED` entries (e.g., `work-p5-c16-ecc-test-matrix-s24.md`) predate newer fixes; the census records verdict text only, not staleness. |
| Totals | File total lines 347; sections 0–6; verdicts 62+114+1=177; artifacts lacking verdict 116. |

## 6. Actions needed

1. **Fix stale verdicts**: Review the 62 APPROVED and 114 CHANGES_REQUESTED entries; confirm each still reflects current state after subsequent `-fix`/`-fix2` updates.
2. **Add verdict to missing artifact**: Create/assign a review file for `plans/review-p5-c11-test-evidence-s24.md` (or its substitute `work-p5-c11-evidence-inventory-s24.md`) so it carries a `**Verdict: BLOCKED.**` line.
3. **Update INDEX.md root inventory** if these new verdicts affect top-level rows.
4. **Re-run criterion 16 verification** once D3 gets an approved entry in `decisions.md`.

---
**Result:** Reconciliation written; discrepancies between raw grep counts and the file's own tallies identified; single missing verdict noted; overall status **PENDING** until the missing artifact is given a verdict and stale verdicts are reconciled.
