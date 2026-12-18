# WORK — Review files mentioning criterion 5, names recorded (s26)

**Task:** list review files mentioning criterion 5 and record their names.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Discovery used `find`,
`grep`, `ls` and in-memory Python. No source, test, evidence, plan, decision or review file was
edited; no Git-mutating command; no benchmark or test run.

**Capture:** 2026-12-17T14:48:58Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Only tracked change is the pre-existing
` M status.md`.

**Search scope:** `plans/review-*.md` (493 files). "Criterion 5" is Phase 5 criterion 5 — the local
determinism pytest command (`phase5-exit-criteria.md:9`). Three definitions were used because the
phrase can be read different ways; all are recorded below so nothing is hidden.

## 1. Review files explicitly containing "criterion 5" in text (5 files)

`grep -rilE 'criterion[- ]?5' plans/review-*.md`:

| File | Match line(s) | Verdict (`:3`) |
|---|---|---|
| `plans/review-p5-c5-evidence-s24.md` | `:3` "required local-only Criterion 5 command"; `:7` "defines Criterion 5 as the determinism pytest command" | APPROVED |
| `plans/review-work-p5-c5-determinism-s25.md` | `:1` "P5 Criterion 5 determinism rerun"; `:5`, `:15` cite criterion 5 | CHANGES_REQUESTED |
| `plans/review-work-p5-citations-noncn-fix-s24.md` | `:9` "criterion 5 resolve" | (see note) |
| `plans/review-phase5-exit-criteria.md` | `:35` "criterion 5 says 'fresh-process hashes'" | (historical review) |
| `plans/review-phase5-rust-parity-plan-20261212.md` | `:90` "Criterion 5: Runnable exit criteria" | (historical review) |

All five names recorded; matches verified line-by-line with the citations above.

## 2. Review files with `c5` in the filename (13 files)

`find plans -maxdepth 1 -name 'review-*c5*.md'`:

| File | Verdict (`:3`) |
|---|---|
| `plans/review-p5-c5-evidence-s24.md` | APPROVED |
| `plans/review-work-p5-c5-determinism-s25.md` | CHANGES_REQUESTED |
| `plans/review-p6-c5-contingency-final-note-s24.md` | APPROVED |
| `plans/review-phase6-c5-contingency-audit-fix2-s24.md` | APPROVED |
| `plans/review-phase6-c5-contingency-audit-s24.md` | CHANGES_REQUESTED |
| `plans/review-phase6-c5-execution-checklist-fix-s24.md` | CHANGES_REQUESTED |
| `plans/review-phase6-c5-execution-checklist-fix2-s24.md` | CHANGES_REQUESTED |
| `plans/review-phase6-c5-execution-checklist-fix3-s24.md` | APPROVED |
| `plans/review-phase6-c5-execution-checklist-s24-findings.md` | CHANGES_REQUESTED |
| `plans/review-phase6-c5-prep-fix-s24.md` | CHANGES_REQUESTED |
| `plans/review-phase6-c5-prep-s23.md` | CHANGES_REQUESTED |
| `plans/review-work-p6-c5-audit-trail-prep-s24.md` | CHANGES_REQUESTED |
| `plans/review-work-p6-c5-final-s26.md` | CHANGES_REQUESTED |

Note: only the first two are **Phase 5** criterion-5 reviews. The other eleven are **Phase 6**
criterion-5 (a different "C5" — the move/contingency audit criterion), which shares the numeric
label but is not Phase 5 determinism.

## 3. Review files mentioning "determinism" (broader; 53 files)

`grep -ril 'determinism' plans/review-*.md` returns 53 files — too broad to be the criterion-5 set
(the word appears in many index/mapping/citation reviews). Examples include `review-p5-c1-snapshot-
evidence-s24.md`, `review-p5-index-audit-s24.md`, `review-p5-rerun-checklist-s23.md`, and the two P5
criterion-5 reviews from §1/§2. This definition is recorded for completeness but is **not** the
precise "mentions criterion 5" set.

## 4. Verdict

Recorded the names of review files mentioning criterion 5 under three explicit definitions: **5**
files with the literal phrase "criterion 5" in text (§1), **13** files with `c5` in the filename of
which **2** are Phase 5 and 11 are Phase 6 (§2), and **53** files mentioning "determinism" (§3). The
Phase 5 criterion-5 review set proper is `review-p5-c5-evidence-s24.md` and
`review-work-p5-c5-determinism-s25.md` (plus the citation/plan reviews in §1 that reference it).
This was a read-only listing task — no review file was created or changed beyond this report.

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p5-c5-review-names-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
