# WORK — P6 C4 rewrite follow-up note (session 24)

**Task:** list the remaining items the reviewer must check and the open ordering/validator/gate gaps, from `plans/review-phase6-c4-execution-checklist-rewrite-s24.md` (CHANGES_REQUESTED) and `plans/phase6-c4-execution-checklist-rewrite-fix-s24.md`.
**Mode:** READ-ONLY. No source or plan was edited; no Git-mutating command was run.
**Date:** 2026-12-17 · **Branch:** `phase5-parity` @ `64fae9b`.

## 0. Status

The fix document addresses all four review items at the level of specification, but none of it is executable yet: the D5 authorization record does not exist, the validator is unchanged, and the strict link gate is red. The checklist rewrite is **not approved for execution**.

## 1. Remaining items the reviewer must check

| # | Item | Reviewer must verify |
|---|---|---|
| R1 | **D5-specific authorization record** | An actual authorization record (decision ID or equivalent) exists in `decisions.md` or an approved location. `user-only` at `plans/phase-plan.md:63`, D-006, and `status.md:159` must not be accepted as proof. |
| R2 | **Mechanism/scope approvals** | Dated-addendum mechanism (instead of row-9 rewrite) approved, and the widened boundary "D5 row + adjacent dated addendum block" approved. |
| R3 | **Execution-plan amendments** | Row 9 changed to dated-addendum resolution, §3 check 2 reworded, row 10 owner set to C3 — all reviewed and approved *before* C4 work. |
| R4 | **Independent E3 owner** | An explicitly assigned non-C5 owner for the `stale-claims-recheck.md` §4 amendment (C5 would create a cycle). |
| R5 | **Validator corrections** | P1–P8 fixed or independently supplemented as in §2.1 below, with positive/negative/access-error fixtures and recorded stdout/stderr/exit codes. |
| R6 | **Full C4 stale-claim scope** | Every remaining ACTIVE entry in `stale-claims-recheck.md` has a recorded result, owner or reasoned deferment (§2.3). |
| R7 | **Strict link gate** | A contemporaneous `--strict` run reaching exit 0 with `FAIL=0 WARN=0`, or a separately authorized waiver. A red baseline recorded is not a pass. |
| R8 | **D5 evidence precision** | Post-insertion simulation reproduces raw `[55,58,59,60,77,89,100]`, historic `[55,77,89,100]`, addendum `[58,59,60]`; absence claim limited to the exact `D5 supersession` marker; no continuous-byte claim from coordinates alone. |

## 2. Open gaps

### 2.1 Validator (P1–P8)

| Predicate | Gap | Required fix |
|---|---|---|
| P1/P2 | `lexists` cannot distinguish absent from inaccessible; only two document reads catch `OSError` | Classify `ENOENT` as absent, permission/IO as ERROR; add unreadable-parent fixtures; keep separate checks for the three root files and the task dir |
| P3 | Checks one fragment (`**READY, NOT DELETED**`), not the full historical line | Compare complete historical lines/bytes against an approved baseline |
| P4 | Regex `\d{4}-\d{2}-\d{2}` accepts impossible or stale dates; substring checks do not verify the block | Real calendar date equal to the capture date; full byte comparison of the approved addendum; malformed/duplicate/misplaced tests |
| P5 | Excludes *every* quoted line, not only the addendum; checks four fragments once | Filter only the approved addendum block; compare the four full historic lines; recalculate the raw/historic/addendum sets |
| P6 | Accepts `supersession addendum` text presence or a bare `mapping-decision` substring; verbatim addendum has no marker | Verify the exact §4 entry replacement, or parse a real decision ID that exists in the decision record; test both routes and their failures |
| P7 | Rejects one literal phrase only | Enumerate the unqualified claims and review context; not a semantic detector |
| P8 | Only checks that filenames occur in the text | Keep filesystem absence checks in P1; verify each filename's context/qualification against approved text |
| Exit/error | Uncaught errors may produce a traceback outside the 0/1/2 contract | Wrap every filesystem operation; document exact exit behavior; exercise all fixtures |

### 2.2 Ordering

- Step 0 (authorization/mechanism/scope/owner decisions) must precede step 1 (plan amendments), which must precede E1. The current rewrite order is correct in the fix but not yet approved.
- E3 must not default to C5 (C5 depends on C4).
- E2 is a no-op record by C4; `review-phase-plan-r4-staleness-20261212.md` belongs to C3.
- Row 10 in the execution plan still names `C4/C3`; it must become `C3` before C4 execution.

### 2.3 Full-scope stale-claim dispositions still to be recorded

| ACTIVE item(s) | Treatment |
|---|---|
| 1 Branch State SHA | C4 verifies after C3 |
| 2 E5 status | C4 checks kept-live docs only |
| 3 E6 partial; 8 E2 matrix caveat | Defer to C7 |
| 5 D4 commit status | C4 verifies the kept-live D4 row |
| 6 local test pass rate; 7 Python CI red | Defer to C6 / CI |
| 9 fleet status; 11 Agent37 deletion | Defer to ops/host-state owner |
| 12 E5 runbook path | C4 if kept live; else historical |
| 14–19 packet/audit claims | Inspect kept-live instances; record historical exemptions |

### 2.4 Gate state (measured this session)

- Strict link checker: exit 2, `OK=528 WARN=0 FAIL=344` (86 in the live tree) — see `plans/work-p6-link-baseline-live2-s24.md`.
- `grep -n "D5 supersession" plans/phase-plan.md` → exit 1 (exact marker absent).
- Whole-word D5 lines in `plans/phase-plan.md`: 55, 63, 75, 86 (plain grep also finds MD5 at 64/87).
- No D5 authorization entry in `decisions.md`.

## 3. Files

| Path | Status |
|---|---|
| `plans/work-p6-c4-rewrite-followup-note-s24.md` | This note (new) |
| `plans/review-phase6-c4-execution-checklist-rewrite-s24.md`, `plans/phase6-c4-execution-checklist-rewrite-fix-s24.md` | Read only |

Read-only. No edit, no Git mutation.
