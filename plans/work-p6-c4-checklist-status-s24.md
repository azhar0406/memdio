# P6 C4 checklist versions — current status synthesis (s24)

**Task:** compile the current status of every C4 checklist version with per-file verdicts and open
required changes.
**Mode:** READ-ONLY. No source edit, no git-mutating command, no benchmark. This file is the only write.
**Capture:** 2026-12-17T09:38Z · branch `phase5-parity` · HEAD `c53a224`.

**Verdicts are read from each review's content at capture; mtimes are filesystem times and the
tree is moving, so every row is stamped with its mtime.** No C4 checklist version is currently
approved-and-current.

---

## 1. Version table

| Version (artifact) | Artifact UTC | Review | Review UTC | Verdict | Status |
|---|---|---|---|---|---|
| `plans/phase6-c4-execution-checklist-s24.md` | 07:00:24 | `plans/review-phase6-c4-execution-checklist-s24.md` | 08:18:45 | **CHANGES_REQUESTED** | superseded by rewrite |
| `plans/phase6-c4-execution-checklist-rewrite-s24.md` | 08:14:05 | `plans/review-phase6-c4-execution-checklist-rewrite-s24.md` | 08:19:23 | **CHANGES_REQUESTED** | superseded by rewrite-fix |
| `plans/phase6-c4-execution-checklist-rewrite-fix-s24.md` | 08:23:17 | `plans/review-phase6-c4-execution-checklist-rewrite-fix-s24.md` | 08:52:33 | **CHANGES_REQUESTED** | 2 RCs open (§2.1) |
| `plans/phase6-c4-execution-checklist-rewrite-fix2-s24.md` | 08:58:53 | `plans/review-phase6-c4-execution-checklist-rewrite-fix2-s24.md` | 09:27:31 | **CHANGES_REQUESTED** | 1 RC open (§2.2) |
| `plans/phase6-c4-execution-checklist-fix-s24.md` (fix of the original) | 08:25:31 | `plans/review-phase6-c4-execution-checklist-fix-s24.md` | 08:30:46 | **APPROVED** | approved, but the rewrite line superseded its content |
| rewrite-fix3 | — | — | — | — | **queued, not on disk** (no file exists at capture) |
| `plans/work-p6-c4-consolidated-s24.md` (consolidated note) | 08:28:41 | `plans/review-p6-c4-consolidated-s24.md` | 09:03:19 | **CHANGES_REQUESTED** | superseded by consolidated-fix |
| `plans/work-p6-c4-consolidated-fix-s24.md` (consolidated fix2) | 09:17:05 | `plans/review-p6-c4-consolidated-fix-s24.md` | 09:31:37 | **CHANGES_REQUESTED** | 2 RCs open (§2.3) |

## 2. Open required changes

### 2.1 rewrite-fix (review 08:52:33) — 2 RCs
1. **Resolve link-remediation ownership without a C4/C6 cycle** (`rewrite-fix:135–142`): C4 signoff is
   blocked on a link fix owned elsewhere; the cycle must be broken with one owner.
2. **Make validator preparation and acceptance consistent and owned** (`:45–51,80–94,126–130`):
   §3 says modify the validator while the final gate requires a *corrected* one; the owner and the
   acceptance path must be one.

### 2.2 rewrite-fix2 (review 09:27:31) — 1 RC
1. **Do not treat the L1 non-strict run as satisfying the C4 link criterion**: the non-strict
   `FAIL=0, WARN=100` result needs an explicit acceptance-owner decision before it counts. (The
   review notes the dependency-cycle and validator-ownership findings are substantially resolved
   in this version as a planning document.)

### 2.3 consolidated-fix (review 09:31:37) — 2 RCs
1. **Correct review history throughout** (`consolidated-fix:10–14,160`): the input table still says
   no standalone review of the intermediate fix existed, while §4 now cites one.
2. **Choose one consistent validator acceptance path** (`:93,102–120,155`): Gate 4 still offers
   "correct or independently supplement" while `:120` and the final gate require a corrected
   validator.

---

## 3. Adjacent C4 chain (not checklist versions, but they gate C4)

| Artifact | UTC | Review | Review UTC | Verdict |
|---|---|---|---|---|
| `plans/work-p6-c4-addendum-verify-s24.md` | 08:54:57 | `plans/review-p6-c4-addendum-verify-s24.md` | 09:23:58 | **CHANGES_REQUESTED** |
| `plans/work-p6-c4-addendum-verify-fix-s24.md` | 09:18:23 | `plans/review-work-p6-c4-addendum-verify-fix-s24.md` | 09:35:50 | **CHANGES_REQUESTED** |
| `plans/work-p6-c4-addendum-verify-fix2-s24.md` | 09:34:36 | (none at capture) | — | unreviewed |
| `plans/work-p6-c4-addendum-verify-fix3-s24.md` | 09:37:41 | (none at capture) | — | unreviewed, newest |
| `plans/work-p6-c4-rewrite-followup-note-s24.md` | 08:28:45 | `plans/review-p6-c4-rewrite-followup-note-s24.md` | 09:02:13 | **APPROVED** |

The addendum-verify chain moved three times during this capture (fix3 written 09:37:41, one minute
before the HEAD stamp), so its rows are the least stable.

---

## 4. Summary

- 8 C4 checklist/consolidated artifacts reviewed; **7 verdicts CHANGES_REQUESTED, 1 APPROVED**
  (`phase6-c4-execution-checklist-fix-s24.md`, whose content the rewrite line replaced).
- **5 open RCs** across the two current lines: rewrite-fix2 (1) and consolidated-fix (2), plus the
  rewrite-fix pair (2) which rewrite-fix2 partly addressed.
- rewrite-fix3 is **queued but absent**; the consolidated fix2 is the 09:17 version reviewed at
  09:31.
- C4 execution remains **blocked**: the gate items of the checklist (D1–D7-style approvals, row 9/10
  amendments) are still open, and the link-gate acceptance decision is an RC.

*Read-only; no source edit, no git mutation, no benchmark.*
