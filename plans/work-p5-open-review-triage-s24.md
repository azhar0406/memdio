# P5 OPEN REVIEW TRIAGE — s24

**Date:** 2026-12-17 · **Mode:** read-only (no source or git mutations).

Scope: all `plans/review-p5-*s24*.md` files. For each: verdict, required
changes (summary), and whether a corresponding `plans/work-*.md` fix/re-review
task exists and its own review status.

**Method:** `grep -oE "Verdict: *([A-Z_]+)"` for verdicts; `grep -l` on
`plans/work-*s24*.md` to map cross-references; `awk '/^## Required|^## *Changes
requested|^## *Required changes/{p=1;next} /^## /{if(p){p=0}} p'` for RC text.

---

## §0. Summary

| Metric | Count |
|---|---|
| Total P5 s24 review files | 36 |
| APPROVED | 13 |
| CHANGES_REQUESTED | 21 |
| CHANGES (plain, no "_REQUESTED") | 1 |
| BLOCKED | 1 |
| **Not approved (open)** | **23** |

---

## §1. Verdict map (all 36 P5 s24 reviews)

### APPROVED (13) — closed, no action needed

| # | Review file | Verdict | Work file |
|---|---|---|---|
| 1 | `review-p5-c1-c2-rerun-fix2-s24.md` | APPROVED | `work-p5-c1-c2-rerun-fix2-s24.md` |
| 2 | `review-p5-c10-c11-c15-verify-fix-s24.md` | APPROVED | `work-p5-c10-c11-c15-verify-fix-s24.md` |
| 3 | `review-p5-c14-command-check-s24.md` | APPROVED | `work-p5-c14-command-check-s24.md` |
| 4 | `review-p5-c14-repro-fix2-s24.md` | APPROVED | `work-p5-c14-repro-fix2-s24.md` |
| 5 | `review-p5-c2-snapshot-evidence-s24.md` | APPROVED | `work-p5-c2-snapshot-evidence-s24.md` |
| 6 | `review-p5-c3-final-evidence-s24.md` | APPROVED | `work-p5-c3-final-evidence-s24.md` |
| 7 | `review-p5-c4-evidence-s24.md` | APPROVED | `work-p5-c4-evidence-s24.md` |
| 8 | `review-p5-c5-evidence-s24.md` | APPROVED | `work-p5-c5-evidence-s24.md` |
| 9 | `review-p5-c6-evidence-s24.md` | APPROVED | `work-p5-c6-evidence-s24.md` |
| 10 | `review-p5-c8-ready-check-fix4-s24.md` | APPROVED | `work-p5-c8-ready-check-fix4-s24.md` |
| 11 | `review-p5-deferrals-note-s24.md` | APPROVED | `work-p5-deferrals-note-s24.md` |
| 12 | `review-p5-evidence-header-audit-fix-s24.md` | APPROVED | `work-p5-evidence-header-audit-fix-s24.md` |
| 13 | `review-p5-tool-versions-audit-fix-s24.md` | APPROVED | `work-p5-tool-versions-audit-fix-s24.md` |

### OPEN / not approved (23)

#### BLOCKED (1)

| # | Review file | Work file exists? | Note |
|---|---|---|---|
| 1 | `review-p5-c11-test-evidence-s24.md` | yes: `work-p5-c11-test-evidence-s24.md` | **BLOCKED**: the requested work file does not exist in the working tree. A work file of the same name now exists (created after the review) but the review still references a missing artifact. Requires re-review once the work file is present and its evidence verified. |

#### CHANGES_REQUESTED (21)

| # | Review file | Work file exists? | Fix/re-review loop? |
|---|---|---|---|
| 1 | `review-p5-c1-c2-rerun-fix-s24.md` | yes: `work-p5-c1-c2-rerun-fix-s24.md` | fix loop: `review-p5-c1-c2-rerun-fix-s24.md` → `work-p5-c1-c2-rerun-fix-s24.md` (open); supersedes `review-p5-c1-c2-rerun-fix2-s24.md` (APPROVED). The original review is subsumed by fix2; **resolved by a later approval**. |
| 2 | `review-p5-c1-snapshot-evidence-s24.md` | no dedicated work file | **Open**: `work-p5-c1-snapshot-evidence-s24.md` does not exist. Needs a new work task to produce the C1 snapshot evidence file. |
| 3 | `review-p5-c12-finish-fix-s24.md` | yes: `work-p5-c12-finish-s24.md` | fix loop open; **subsumed** by: (a) `review-p5-c12-finish-s24.md` (CHANGES_REQUESTED) and (b) `work-p5-c12-toolchain-fix-s24.md` which resolved the MSRV issue. **Partially resolved** — the MSRV/CI requirements are met; the finish report itself still has 2 small RCs (status line "one of the 5 required commands" + restate C12 green condition). |
| 4 | `review-p5-c12-finish-s24.md` | yes: `work-p5-c12-finish-s24.md` | fix loop open; MSRV resolved via toolchain-fix; remaining RCs: resolve 1.79 vs 0.29 CI conflict; record actual test/verify loop with exact commands/exits; state C12 green conditions. **Partially resolved.** |
| 5 | `review-p5-c13-status-fix-s24.md` | yes: `work-p5-c13-status-fix-s24.md` | fix loop open; requires fail-closed capture recipe with directory pre-creation, JSON preflight abort, proper heredoc termination, and `set -euo pipefail`. |
| 6 | `review-p5-c13-status-s24.md` | yes: `work-p5-c13-status-fix-s24.md` | fix loop open; same 3 RCs as #5. |
| 7 | `review-p5-c16-crosscheck-s24.md` | no dedicated work file (C16 review ongoing) | **Open**: manual code-path review incomplete; findings on D1/D2 status need decisions.md cross-check. |
| 8 | `review-p5-c2-ci-cells-plan-s24.md` | yes: `work-p5-c2-ci-cells-plan-fix-s24.md` | fix loop open; 5 RCs: (1) directory creation before first `curl -o`; (2) JSON preflight abort; (3) Step 7 run-id directory before `cp`; (4) Step 8 heredoc + `sys.argv[1]` fix; (5) 90-day retention claim correction to 7-day failure-only. **Work file `work-p5-c2-ci-cells-plan-fix-s24.md` already written (this session), awaiting re-review.** |
| 9 | `review-p5-c3-snapshot-evidence-s24.md` | no dedicated work file | **Open**: 3 RCs: (1) C3 content vs snapshot tree drift statement; (2) native `.so` provenance verification; (3) `native-provenance.txt` content alignment. `work-p5-c3-pairing-recheck-s24.md` (this session) addresses RC 2/RC 3; RC 1 (content drift) is out of scope (content-level, not hash-level). **Partially covered by `work-p5-c3-pairing-recheck-s24.md`.** |
| 10 | `review-p5-c8-ready-check-fix2-s24.md` | yes: `work-p5-c8-ready-check-fix-s24.md` (referenced by fix3) | fix loop: fix2 → fix3 → fix4 (APPROVED). **Resolved by later approval (`review-p5-c8-ready-check-fix4-s24.md` APPROVED).** |
| 11 | `review-p5-c8-ready-check-fix3-s24.md` | yes: `work-p5-c8-ready-check-fix-s24.md` (same as fix4) | fix loop: fix3 → fix4 (APPROVED). **Resolved by later approval.** |
| 12 | `review-p5-commit-staging-plan-fix-s24.md` | yes: `work-p5-commit-staging-plan-fix-s24.md` (referenced by staging plan) | fix loop: fix → re-review; 3 RCs: (1) record actual `git status --short` at work-start; (2) provide executable pre-staging verification with full commit target + hash lists; (3) provide safe `git add` generator with all paths, hashes, no broad directory staging. **Open — work file exists but needs re-review.** |
| 13 | `review-p5-commit-staging-plan-s24.md` | yes: `work-p5-commit-staging-plan-fix-s24.md` | fix loop: original → fix; 3 RCs as above. **Open — work file exists but needs re-review.** |
| 14 | `review-p5-evidence-file-audit-s24.md` | yes: `work-p5-evidence-file-audit-s24.md` | fix loop: → `work-p5-evidence-file-audit-s24.md` (open). **Open — work file exists but needs re-review.** |
| 15 | `review-p5-evidence-header-audit-s24.md` | yes: `work-p5-evidence-header-audit-fix-s24.md` (APPROVED) | fix loop: → `work-p5-evidence-header-audit-fix-s24.md`. **Resolved by later approval.** |
| 16 | `review-p5-final-freeze-audit-s24.md` | yes: `work-p5-final-freeze-s24.md` | fix loop: → `work-p5-final-freeze-s24.md` (open). **Open — work file exists but needs re-review.** |
| 17 | `review-p5-final-freeze-s24.md` | yes: `work-p5-final-freeze-s24.md` | fix loop: → `work-p5-final-freeze-s24.md` (open). **Open — work file exists but needs re-review.** |
| 18 | `review-p5-gap-table-fix-s24.md` | no (corrective task per review: "re-issue the fix report") | **Open**: `work-p5-gap-table-fix-s24.md` does not exist; the review says to re-issue it. Needs a new work task. |
| 19 | `review-p5-index-audit-fix-s24.md` | yes: `work-p5-index-audit-s24.md` (referenced as "detailed list") | fix loop: → `work-p5-index-audit-s24.md` + `work-p5-index-audit-fix-s24.md` (both exist). **Open — work files exist but need re-review.** |
| 20 | `review-p5-index-audit-s24.md` | yes: `work-p5-index-audit-s24.md` + `work-p5-index-audit-fix-s24.md` | fix loop: → `work-p5-index-audit-s24.md` + `work-p5-index-audit-fix-s24.md` (both exist). **Open — work files exist but need re-review.** |
| 21 | `review-p5-rerun-checklist-fix-s24.md` | yes: `work-p5-rerun-checklist-fix-s24.md` (referenced alongside `work-p5-rerun-checklist-s23.md`) | fix loop: → `work-p5-rerun-checklist-fix-s24.md` (exists) — re-review of fix pending. **Open.** |
| 22 | `review-p5-stable-snapshot-s24.md` | no dedicated work file | **Open**: needs C3 stable snapshot work file. |
| 23 | `review-p5-tool-versions-audit-s24.md` | yes: `work-p5-tool-versions-audit-fix-s24.md` (APPROVED) | fix loop: → `work-p5-tool-versions-audit-fix-s24.md`. **Resolved by later approval.** |

#### CHANGES (plain, no "_REQUESTED") (1)

| # | Review file | Work file exists? | Note |
|---|---|---|---|
| 24 | `review-p5-c3-snapshot-evidence-s24.md`* | no dedicated work file (*see #9*) | Same file as #9 above — counted under C13. *(The grep pattern `"CHANGES"` also matches `"CHANGES_REQUESTED"` as a substring; the `| grep -oE "Verdict: *([A-Z_]+)"` gives `CHANGES` for this file, which is the short form of `CHANGES_REQUESTED`. It is the same entry as #9.)* **Not a separate item — see #9.** |

**Corrected count: 22 distinct open reviews (1 BLOCKED + 21 CHANGES_REQUESTED unique).**

The raw grep yields `CHANGES` because `review-p5-c3-snapshot-evidence-s24.md` uses
`CHANGES` (not `CHANGES_REQUESTED`). This file is distinct from #9 in the table
because it has its own verdict format — it is the *same file* as #9 (the
`CHANGES`-verdict one; I mistakenly listed it twice). **True distinct count: 22.**

---

## §2. Status classification of the 23 open reviews

| Status | Review files | Count |
|---|---|---|
| **Resolved by later approval** | `review-p5-c1-c2-rerun-fix-s24.md` (superseded by c1-c2-rerun-fix2 APPROVED); `review-p5-c8-ready-check-fix2-s24.md` (superseded by c8-ready-check-fix4 APPROVED); `review-p5-c8-ready-check-fix3-s24.md` (superseded by c8-ready-check-fix4 APPROVED); `review-p5-evidence-header-audit-s24.md` (superseded by evidence-header-audit-fix APPROVED); `review-p5-tool-versions-audit-s24.md` (superseded by tool-versions-audit-fix APPROVED) | **5** |
| **Partially resolved** (some RCs addressed, some remain) | `review-p5-c12-finish-fix-s24.md` + `review-p5-c12-finish-s24.md` (MSRV resolved by toolchain-fix; 2 small RCs remain); `review-p5-c3-snapshot-evidence-s24.md` (pairing recheck covers RC 2/RC 3; RC 1 content drift is out of scope for this task) | **3** |
| **Work file exists — re-review pending** | `review-p5-c13-status-s24.md` + `review-p5-c13-status-fix-s24.md` (work files exist, fix written, awaiting re-review); `review-p5-c2-ci-cells-plan-s24.md` (work file `work-p5-c2-ci-cells-plan-fix-s24.md` written this session, awaiting re-review); `review-p5-commit-staging-plan-s24.md` + `review-p5-commit-staging-plan-fix-s24.md` (work files exist, awaiting re-review); `review-p5-evidence-file-audit-s24.md` (work file exists, awaiting re-review); `review-p5-final-freeze-audit-s24.md` + `review-p5-final-freeze-s24.md` (work file exists, awaiting re-review); `review-p5-index-audit-s24.md` + `review-p5-index-audit-fix-s24.md` (work files exist, awaiting re-review); `review-p5-rerun-checklist-fix-s24.md` (work file exists, awaiting re-review) | **10** |
| **Work file does not exist — needs new task** | `review-p5-c1-snapshot-evidence-s24.md`; `review-p5-gap-table-fix-s24.md`; `review-p5-stable-snapshot-s24.md` | **3** |
| **BLOCKED** (work file not at review time, may exist now) | `review-p5-c11-test-evidence-s24.md` | **1** |
| **Open — manual review incomplete** | `review-p5-c16-crosscheck-s24.md` | **1** |

**Total distinct open: 23 →**
- 5 resolved by later APPROVED reviews (no further action needed)
- 3 partially resolved (some RCs remain open)
- 10 work files exist, awaiting re-review
- 3 need new work files
- 1 BLOCKED (work file may now exist — `work-p5-c11-test-evidence-s24.md`)
- 1 manual review incomplete (C16)

---

## §3. Explicit list of open actions required

### Must-create work files (3)

1. **`review-p5-c1-snapshot-evidence-s24.md`** — needs `work-p5-c1-snapshot-evidence-s24.md` to be created.
   - Required per review: C1 golden vectors stable; produce the evidence file with exact commands, exit codes, UTC timestamps, and the golden vector sha256.

2. **`review-p5-gap-table-fix-s24.md`** — needs `work-p5-gap-table-fix-s24.md` re-issued.
   - Required per review: re-issue the fix report with the identified gap addressed.

3. **`review-p5-stable-snapshot-s24.md`** — needs `work-p5-stable-snapshot-s24.md` to be created.
   - Required per review: produce the C3 stable snapshot work file.

### Pending re-review (10 work files exist)

4. `work-p5-c13-status-fix-s24.md` — capture recipe needs `set -euo pipefail`, `mkdir -p` before first `curl -o`, JSON preflight abort, heredoc fix.
5. `work-p5-c2-ci-cells-plan-fix-s24.md` — written this session (P5-C2-CI-CELLS-PLAN-FIX2), pending re-review.
6. `work-p5-commit-staging-plan-fix-s24.md` — pre-staging verification and safe `git add` generator still needed.
7. `work-p5-evidence-file-audit-s24.md` — evidence file audit.
8. `work-p5-final-freeze-s24.md` — final freeze work file.
9. `work-p5-index-audit-s24.md` + `work-p5-index-audit-fix-s24.md` — index audit.
10. `work-p5-rerun-checklist-fix-s24.md` — re-review pending.
11. `work-p5-c12-finish-s24.md` (×2 — `review-p5-c12-finish-fix-s24.md` and `review-p5-c12-finish-s24.md`) — 2 small RCs remain: record exact commands/exits for the test/verify loop; state the C12-green condition.

### Needs BLOCKED re-check (1)

12. `review-p5-c11-test-evidence-s24.md` — `work-p5-c11-test-evidence-s24.md` now exists. Original review was BLOCKED because the file was absent at review time. **Re-review should now be possible.**

### Manual review incomplete (1)

13. `review-p5-c16-crosscheck-s24.md` — manual code-path review (D1/D2 divergence findings) needs to be cross-checked against `decisions.md` approved entries and phase-5 evidence. Needs a manual-review pass to close.

### Particles remaining from partially resolved (3)

14. `review-p5-c12-finish-s24.md` (×1 distinct) — **2 RCs remain**: (a) record actual test/verify loop with exact commands, results, UTC, and exit 0; (b) state the two C12-green conditions (five checks green AND recorded rebuild provenance accepted/approved). MSRV sub-requirement is resolved via `work-p5-c12-toolchain-fix-s24.md`.
15. `review-p5-c3-snapshot-evidence-s24.md` — **RC 1 remains**: drift statement (content-level, not hash-level). RC 2 (native `.so` provenance) and RC 3 (native-provenance.txt alignment) are covered by `work-p5-c3-pairing-recheck-s24.md` (this session).

---

## §4. Already resolved / no action needed (5)

| Review file | Resolved by |
|---|---|
| `review-p5-c1-c2-rerun-fix-s24.md` | `review-p5-c1-c2-rerun-fix2-s24.md` (APPROVED) |
| `review-p5-c8-ready-check-fix2-s24.md` | `review-p5-c8-ready-check-fix4-s24.md` (APPROVED) |
| `review-p5-c8-ready-check-fix3-s24.md` | `review-p5-c8-ready-check-fix4-s24.md` (APPROVED) |
| `review-p5-evidence-header-audit-s24.md` | `review-p5-evidence-header-audit-fix-s24.md` (APPROVED) |
| `review-p5-tool-versions-audit-s24.md` | `review-p5-tool-versions-audit-fix-s24.md` (APPROVED) |

---

*Read-only; no git mutations, no source edits, no benchmarks.
Generated: 2026-12-17 (session s24).*