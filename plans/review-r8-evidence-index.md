# Review R8 — plans/evidence-index.md integrity cross-check

**Verdict:** CHANGES_REQUESTED
**Reviewer:** DeepSeek V4 Pro (reviewer agent)
**Date:** 2026-12-11
**Scope:** integrity audit of `plans/evidence-index.md` — path existence + byte-size match over a full
100% pass of every artifact row, plus verification that rows for the 9 archived root artifacts
resolve to `docs/history/artifacts-2026-12-11/`. No edits made to the index (a second worker is
updating it); this file is the cross-check.

## Method

- Parsed every table row in `plans/evidence-index.md` (sections 2–9), resolved each path against its
  section's base (section 2 → repo root; sections 3–9 → `.cao-tasks/20261205-phase0-resume/`), then
  checked `os.path.exists` and `os.path.getsize` for every row. Section 9 directory byte sums were
  re-summed from disk.
- **Coverage: all 697 rows** (well beyond the ≥40-row stratified minimum). Per-section: §2=4, §3=27,
  §4=21, §5=322, §6=159, §7=138, §8=14, §9=12.
- The 9 archived root artifacts were confirmed against `docs/history/artifacts-2026-12-11/INDEX.md`
  and each file's presence/size on disk.

## Result summary

| Check | Count |
|---|---|
| Rows verified OK (path + size) | 691 |
| Broken rows (path does not exist at section base) | **3** |
| Size mismatches (stale byte snapshot) | **3** |
| Archived root artifacts with no index row at all | **4 of 9** |

## Broken rows (path does not exist where the section's base says it should)

All three are the same defect class: a repo-root-relative `docs/history/artifacts-2026-12-11/…`
path was written into a **task-directory-based** section (base `.cao-tasks/20261205-phase0-resume/`),
so the row resolves to a non-existent nested path. In each case a distinct same-named file still
exists in the task directory and has now lost its index entry.

1. **§5 line 195 — `dev-result.md`**
   - Claim: `docs/history/artifacts-2026-12-11/dev-result.md`, 14,662 B
   - Actual: resolves to `.cao-tasks/20261205-phase0-resume/docs/history/artifacts-2026-12-11/dev-result.md` → **missing**.
   - The archived root file *does* exist at repo-root-relative `docs/history/artifacts-2026-12-11/dev-result.md` (14,662 B).
   - The still-present task-dir file `.cao-tasks/20261205-phase0-resume/dev-result.md` (1,472 B,
     "Dev result — rebuild readiness checklist") lost its row.

2. **§5 line 231 — `e4-runbook-result-accuracy.md`**
   - Claim: `docs/history/artifacts-2026-12-11/e4-runbook-result-accuracy.md`, 1,775 B
   - Actual: nested task-dir path → **missing**.
   - Archived root file exists (1,775 B); still-present task-dir file (1,290 B,
     "Accuracy check — e4-wheel-rebuild-runbook-result.md") lost its row. Duplicates §2 line 47.

3. **§6 line 499 — `e3-decision-request-review.md`**
   - Claim: `docs/history/artifacts-2026-12-11/e3-decision-request-review.md`, 1,894 B
   - Actual: nested task-dir path → **missing**.
   - Archived root file exists (1,894 B, already correctly listed in §2 line 46). The still-present
     task-dir review file (3,610 B, "Review: e3-decision-request.md") lost its row. Duplicates §2 line 46.

## Size mismatches (stale snapshot, not path bugs)

- **§5 line 256 — `e6-execution-runbook.md`**: index 3,875 B → actual 9,272 B (+5,397). File mtime
  2026-12-11 18:35:18, edited after the index snapshot (index mtime 18:33:10).
- **§5 line 377 — `rebuild-readiness-checklist.md`**: index 19,767 B → actual 20,237 B (+470). Edited after snapshot.
- **§5 line 425 — `status.md`**: index 98,830 B → actual 100,036 B (+1,206). Live file.
- These are the "point-in-time snapshot" staleness the index itself disclaims in §10.3, but they are
  still stale rows worth a refresh on the next regeneration.

## Archived root artifacts with no index row (4 of 9)

Confirmed present in `docs/history/artifacts-2026-12-11/` but referenced nowhere in the index:

| Artifact | Bytes |
|---|---|
| `macos-wheel-check-proposal-review.md` | 2,752 |
| `rust-analyzer-crash.md` | 33,452 |
| `wheel-link-validation-execution-review-2.md` | 2,083 |
| `wheel-link-validation-execution-review-2-caveats.md` | 2,852 |

If the intent is that **all 9** archived root artifacts be reachable from the index, these 4 are
missing rows. If some are intentionally out of scope (e.g. the crash log), the index should say so
explicitly.

## Section 2 (archived root docs) — correct

Lines 46–49 now correctly point at `docs/history/artifacts-2026-12-11/…` and byte sizes match:
`e3-decision-request-review.md` 1,894 ✓, `e4-runbook-result-accuracy.md` 1,775 ✓,
`release-handoff-review.md` 2,186 ✓, `release-handoff-review-2.md` 2,062 ✓.

## Stale §1 summary line

- **Line 34** still reads `Repo root | 4 | 2 x e*.md, 2 x release-handoff-review*.md`. The repo
  root now holds **0** of these (all 9 archived). This line was not updated alongside §2.

## Other observations

- **Row count is 697, not 698.** 4 + 27 + 21 + 322 + 159 + 138 + 14 + 12 = 697, matching the index's
  own §10 reconciliation (693 top-level + 4 root). The task brief said "698"; that is off by one.
- The index file was observed changing **during** this review (multiple intermediate states). Findings
  above reflect the state at review completion (index mtime 18:33:10).
- Section 9 directory rows (12) all verified: existence, file counts, and re-summed byte totals all
  match the index.

## Recommended fixes (for the worker updating the index; not applied here)

1. Restore the three lost task-dir rows as bare task-relative names (§5 `dev-result.md` 1,472,
   §5 `e4-runbook-result-accuracy.md` 1,290, §6 `e3-decision-request-review.md` 3,610) and remove the
   duplicated `docs/history/…` rows from §5/§6.
2. Decide and record whether the 4 unreferenced archived files get §2 rows; if excluded, state why.
3. Re-stat `e6-execution-runbook.md`, `rebuild-readiness-checklist.md` and `status.md`, and refresh
   line 34's repo-root count to 0.

## Blockers / options for supervisor

None blocking this review. One decision is open for the supervisor: whether `rust-analyzer-crash.md`
(33 KB crash log) and the three `-review-2*.md` archived root docs belong in the evidence index at
all, or are deliberately out of scope.
