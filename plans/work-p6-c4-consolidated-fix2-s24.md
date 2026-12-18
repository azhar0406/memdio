# Phase 6 C4 — consolidated recommended execution checklist, fix 2 (s24)

**Purpose:** consolidate the initial checklist, its fix, the rewrite-fix, and their available reviews into one recommended execution order. This is a read-only planning note, not an authorization, execution order, or claim that C4 is complete. No source/planning input was edited and no Git mutation was performed.

**Task (fix 2):** resolve the two CHANGES_REQUESTED items in `plans/review-p6-c4-consolidated-fix-s24.md` against `plans/work-p6-c4-consolidated-fix-s24.md` (170 lines, 20,228 B, sha256 `666c9cf1f7252fa7fe2934db4e78c0cc9fb5254a604513935289e93feeff7c89`), keeping every verified fact. It supersedes that note where they differ.
**Capture:** 2026-12-17T11:42Z · branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; this file is the only write.

**Corrections applied against the review:** (1) the intermediate fix's input row now records its APPROVED review and limited scope, and the rewrite-fix review plus the fix-2/fix-3 status are explicit in the input table and precedence paragraph; (2) Gate 4 now carries one consistent validator path — the corrected, separately authorized and reviewed validator is the sole acceptance route, the "correct or independently supplement" wording is gone, and the signoff language is reconciled with it.

## 1. Inputs, review disposition, and controlling references

| Input | Relevant status and use |
|---|---|
| `plans/phase6-c4-execution-checklist-s24.md` | Initial checklist. Its exact addendum was verified verbatim, but its review requested changes: stale strict-link baseline, P7 scoped only to the addendum, and missing pre-edit re-grep (`plans/review-phase6-c4-execution-checklist-s24.md:3–5,24–40`). |
| `plans/phase6-c4-execution-checklist-fix-s24.md` | Implements the initial-review corrections: preflight re-grep (§2 Step 0, lines 56–77), complete prep P4/P7 predicates, item-5/12 checks, and current-at-capture link data. It states DRAFT/gate closed at lines 3–12, 49–50. **Review status: APPROVED** — `plans/review-phase6-c4-execution-checklist-fix-s24.md:3–6` (its title says "fix 2", but its content re-checks this file: the 08:24:06Z link capture, Step 0, P7 scope and the three validator self-tests). Limited scope: it closes the eight RC items of the initial review only and does not approve the later rewrite chain, this consolidated note, or an execution order. |
| `plans/phase6-c4-execution-checklist-rewrite-fix-s24.md` | Corrects the later rewrite review: authorization/plan prerequisites, non-circular E3 assignment, validator caveats, full C4 scope, and strict signoff requirements. It retains DRAFT/gate closed (lines 1–12). |
| `plans/review-phase6-c4-execution-checklist-rewrite-s24.md` | **CHANGES_REQUESTED**. Requires safe E1–E4 order, D5-specific authorization evidence, accurate P1–P8 guarantees and edge-case tests, full ACTIVE/kept-live scope plus a passing link gate, and corrected D5 evidence/counts (`:3–10`). |
| `plans/review-phase6-c4-execution-checklist-rewrite-fix-s24.md` | **CHANGES_REQUESTED**. Requires link-remediation ownership without a C4/C6 cycle and a consistent, owned validator preparation/acceptance path (`:3–8`). Both are carried into Gates 4–5 below; this review does **not** approve the rewrite-fix, this note or an execution order. |
| `plans/phase6-c4-execution-checklist-rewrite-fix2-s24.md`, `plans/phase6-c4-execution-checklist-rewrite-fix3-s24.md` | Later checklist revisions: fix 2 supersedes the fix and fix 3 supersedes fix 2 where they differ. `plans/review-phase6-c4-execution-checklist-rewrite-fix2-s24.md` is **CHANGES_REQUESTED**; **no review of the fix-3 checklist itself was found** among `plans/review-*` at capture. Fix 3 records C4 as **BLOCKED** with link-gate semantics unresolved. None of these revisions is an approved executable checklist. |

**Recommended precedence — not an approval.** Take the controlling readiness, ownership and complete-delivery rules from the latest rewrite revision, `plans/phase6-c4-execution-checklist-rewrite-fix3-s24.md` (fix 3 supersedes fix 2, which supersedes the fix); the body below was assembled against `-rewrite-fix-s24.md` and its `rewrite-fix:NN` citations, so re-read fix 3 before executing and treat any fix-3 text as controlling where it differs. Retain the initial fix's five-command preflight and explicit no-op evidence; its link discussion is evidence capture only, never a waiver of the stronger signoff condition. The original checklist is superseded, not an alternate execution path. **No input is an approved executable checklist:** the intermediate fix's APPROVED review is limited to its own eight RC items; the rewrite review, the rewrite-fix review and the rewrite-fix2 review are CHANGES_REQUESTED; no review of fix 3 was found; and this consolidated note remains subject to its own review and authorization.

## 2. Current decision: do not execute C4 yet

The execution gate remains closed. The existing `user-only` classification says who may authorize a destructive action, not that authorization was given. The prep has no D5-specific authorization entry; D-006 is a move-not-delete precedent, and `status.md:159` is a supervisor's historical state record, not the missing authorization event (`rewrite-fix:14–35`).

Before any E1 edit, the supervisor/decision owner must record a D5-specific authorization decision or an explicit resolution of the missing-record question; approve the dated-addendum mechanism instead of the row-9 rewrite; approve the widened boundary; approve exact language that accurately describes the historic authorization gap; and record where the decision is evidenced. The current verbatim addendum's “user's authorisation is the deletion authority” line and the validator's mapping-decision alternative do not themselves establish that record (`rewrite-fix:23–35`; exact block in `phase6-c4-prep-s23.md:68–82`). If the decision changes the addendum, approve the revised exact text before insertion. Do not infer approval from the checklist, a `user-only` label, D-006, or status.md.

## 3. Recommended ordered execution plan

### Gate 0 — decision and ownership prerequisites (before C4 starts)

Record and approve all of the following in the designated decision record and execution plan:

1. D5-specific authorization evidence or explicit disposition of its absence, plus the exact approved treatment in the addendum.
2. Dated supersession addendum in place of the row-9 rewrite; approved widened boundary “D5 row + adjacent dated addendum block.”
3. Explicit independent owner for the `plans/stale-claims-recheck.md` §4 amendment. Do not default this to C5: C5 depends on C4, so C4 completion cannot depend on a downstream C5 task (`phase6-execution-plan.md:167–177`; `rewrite-fix:45–49`).
4. Execution-plan amendments **before E1**: row 9 to dated-addendum resolution; §3 check 2 to “resolved by dated supersession addendum or archived”; row-10 owner `C4/C3` → `C3` (`rewrite-fix:46`).
5. Supervisor confirmation that row 10 is a BUMP/no-op, and C3's owner/path disposition (`checklist-fix:40–50`; `rewrite-fix:46,50`).

If any item is absent or contradictory, stop; no insertion is authorized.

### Gate 1 — dependencies and immediate preflight

Confirm C1, C2 and C3 are complete. C4 depends on all three; C4 may modify `plans/phase-plan.md` and stale kept-live claims only, never `README.md` (C2-owned) or archived files (`phase6-execution-plan.md:167–171`; `rewrite-fix:98–102`). C3 owns its archive/row-10 file operations.

Run immediately before editing, from repository root. The first three expected results and drift rules are from `checklist-fix:56–77`:

```bash
grep -n 'READY, NOT DELETED' plans/phase-plan.md
grep -nw 'D5' plans/phase-plan.md
grep -n 'D5 Deletion Status' plans/stale-claims-recheck.md
```

Expected on the captured pre-insertion layout: READY assertion only at L55; whole-word D5 lines `{55,63,75,86}`; recheck section title present (its line may drift). Do not use plain `grep D5` for the count: it also matches `MD5` at L64/L87 (`checklist-fix:76–77`; `rewrite-fix:56–59`). If anchors differ, relocate by exact text, update the live map/insertion position, and rerun preflight; do not act on stale line numbers.

Check the three root duplicates, historical task directory and unavailable pointer path explicitly. The prior checklist's `os.path.lexists` command is useful as an inventory but cannot by itself distinguish an inaccessible parent from absence (`checklist-fix:67`; `rewrite-fix:81,88`). Use an error-distinguishing check; expected result is five `ABSENT` lines, with any permission/other error treated as STOP:

```bash
python3 - <<'PY'
import os
paths = (
    'e4-auth-runbook-path-consistency-review.md',
    'e6-gate-run-checklist-draft.md',
    'manifest-pending-recheck.md',
    '.cao-tasks/20261205-phase0-resume',
    'd5-deletion-readiness-20261211.md',
)
failed = False
for path in paths:
    try:
        os.lstat(path)
    except FileNotFoundError:
        print('ABSENT', path)
    except OSError as exc:
        failed = True
        print('ERROR', path, repr(exc))
    else:
        failed = True
        print('PRESENT', path)
raise SystemExit(1 if failed else 0)
PY
```

The literal five paths and original `lexists` capture are recorded in `work-p6-c4-d5-line-recheck-fix2-s24.md:109–123`. Recheck and record the exact addendum-marker state using `grep -n 'D5 supersession' plans/phase-plan.md`; exit 1 only establishes that this exact string is absent, not that every possible supersession wording is absent (`rewrite-fix:62–68`). Record `git status --short` as a shared-worktree baseline; do not require it to be empty (`checklist-fix:67–74`). Capture current hashes and working tree state for the approved files; line matches alone do not prove unchanged bytes since prep (`rewrite-fix:59–68`).

### Gate 2 — E1 approved addendum (C4)

Only after Gates 0–1 pass, insert the approved block verbatim after the Phase 0 table's last row (pre-insertion L57) and before `## Blocked on explicit user authorization` (pre-insertion L59), with no edits to the historical D5 lines. Canonical text is `phase6-c4-prep-s23.md:68–82`, repeated in `checklist-fix:87–102`. The checklist verified the 14-line/1,360-byte block against the prep and addendum draft, SHA-256 `d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd` (`checklist-fix:104–115`; `rewrite-fix:27–29`). Verify the actual approved block against the currently authorized text, not merely the old hash if the authorization decision requires revised wording.

The D5 fix2 simulated post-insertion whole-word matches are `[55,58,59,60,77,89,100]`; historical non-quoted lines are `[55,77,89,100]`; quoted addendum lines are `[58,59,60]` (`work-p6-c4-d5-line-recheck-fix2-s24.md:127–142,195–215`; `rewrite-fix:53–68`). These are expected simulation coordinates, not immutable live coordinates. Recalculate after any drift; the approved addendum's quote filter must not be misrepresented as total D5 matches.

### Gate 3 — E3 independent recheck amendment; E2 no-op record

- E3 is owned by the independent plan owner assigned at Gate 0, never C4 as verifier of its own verification source. Amend `plans/stale-claims-recheck.md` §4 using the approved resolution; the current stale “copies remain” clause is at prep-time L86. C4 records the independent amendment and its disposition (`checklist-fix:124–131`; `rewrite-fix:49`).
- E2/row 10 is a no-op: C4 records the exact BUMP verification output against the C3-confirmed live/archive path; do not edit `plans/review-phase-plan-r4-staleness-20261212.md`. The corrected eight-file count and “11 live” stale caveat were already present (`checklist-fix:117–122`; `rewrite-fix:50`).

### Gate 4 — validation and complete stale-claim review

The initial validator is embedded in `checklist-fix:161–231`; do not claim a nonexistent standalone script. Its stated codes are 0 all predicates pass, 1 predicate failure, 2 read IO/usage error (`:148–177,229–230`). **The corrected validator is the sole acceptance path.** The embedded text is not accepted for C4 in any form — modified or unmodified — until preparation, independent review, fixture testing and acceptance authorization are recorded as specified below; any manual or supplementary check is diagnostic only and can neither replace the corrected validator nor let an uncorrected or partially tested validator be used for signoff. The correction must address each known limit (`rewrite-fix:70–94`):

- P1/P2 `lexists` is not a reliable access-error/absence discriminator; only `ENOENT` means absent, other path errors must fail as ERROR.
- P3 checks a READY fragment count, not whole-line/byte preservation. P5 checks four fragments and excludes every quoted line, not the complete frozen historical lines.
- P4's digit-shaped date regex permits impossible or stale dates and token matching does not verify the entire approved block. Require a valid calendar date equal to actual execution date and byte-compare the whole approved block.
- P6's recheck text test is broad substring presence; its `mapping-decision` alternative accepts a substring without checking an actual approved decision record. The verbatim addendum has no mapping marker. Verify the correct §4 replacement or a concrete decision ID and designated record reference.
- P7 checks only the literal `copies remain` phrase (whole-file per the fix), not every unqualified claim; P8 checks filename strings, not filesystem absence or claim qualification.
- Require and preserve positive, negative, missing-path and access-error fixtures, plus malformed/stale date, altered/duplicate/misplaced addendum, wrong section/decision ID and unrelated-substring cases. Record script/version, inputs, stdout, stderr and exit codes. Independently compare exact historical lines and approved addendum even if a validator returns 0.

**Validator ownership, authorization, and acceptance (mandatory precondition):** the proposed
accountable-role assignment is (1) **preparation and fixture testing:** an independent plan
maintainer appointed by the C4 supervisor/plan owner, not the C4 executor and not downstream
C5/C6; (2) **independent review:** a separate verifier who did not prepare the validator; and
(3) **acceptance:** the C4 supervisor/decision owner. Before preparation starts, the C4
supervisor/plan owner must record the actual role-holder names and authorize this assignment in
the designated authorization record; this read-only note does not itself grant write authority. This corrected-validator route is the only accepted route: the rejected alternative of retaining the embedded validator with independent side checks is not available for C4 signoff.
The authorization must explicitly permit creating/editing only
`plans/phase6-c4-validator/validator.py` and
`plans/phase6-c4-validator/tests/` (including fixture files and a test-results report), and must
state whether any additional paths are allowed. No edits or directory creation are authorized
until that record is approved. The maintainer must cover every case above, including positive,
negative, missing-path, access-error, date, exact-byte, duplicate/misplaced-block, section/decision,
and unrelated-substring cases; capture command, version/hash, fixtures, stdout, stderr, and exit
status. The separate reviewer must attest that each required case is present and fails closed
where applicable. Only the named C4 acceptance authority may then approve the validator for use,
after independent exact-line/addendum comparison and passing tests. Missing assignment, path
authorization, review, fixture, or acceptance record means **validator gate BLOCKED**; do not use
an unmodified or partially tested validator result to sign off C4.

After validation, re-run all applicable ACTIVE stale-claim checks in kept-live documents, and record each outcome or reasoned assignment/deferment (`rewrite-fix:96–116`). Explicit dispositions beyond D5:

| ACTIVE item(s) | Required C4 disposition |
|---|---|
| 1 Branch State SHA | Verify after C3; no edit if historical. |
| 2 E5 status | Check kept-live documents only; archive-resident text is historical. |
| 3 E6 partial; 8 E2 matrix caveat | Track/defer to C7. |
| 5 D4 commit status | Verify kept-live D4 row in `phase-plan.md` against evidence; report stale claim to owner, no unilateral edit. |
| 6 local test pass rate; 7 Python CI red | Track/defer to C6/CI. |
| 9 fleet status; 11 Agent37 deletion | Defer to ops/host-state owner; not resolved by document edits. |
| 12 E5 runbook path | Verify only if still kept live; otherwise record historical/archive disposition. |
| 14–19 packet/audit claims | Historical unless kept-live and asserted current; inspect live instances and record exemptions. |

These item groupings and owners are in `rewrite-fix:104–116` and prep §6.2 (`phase6-c4-prep-s23.md:345–358`). The D5 addendum does not resolve them.

### Gate 5 — narrative, link check, and final disposition

Run and retain the execution-plan duplicate-narrative check:

```bash
git grep -n "Phase [0-9]" README.md status.md backlog.md decisions.md plans/phase-plan.md
```

The plan labels this informational absent a stricter execution-plan requirement; it does not replace stale-claim review or link verification (`phase6-c4-prep-s23.md:360–366`; `rewrite-fix:147–149`). Freeze a baseline and report actual output; shared-worktree file/link counts can move.

Run the strict link check contemporaneously:

```bash
python3 scripts/check_relative_links.py --root . --strict
```

Record UTC time, stdout, exit and counts. The initial checklist's `FAIL=86` was stale; the fix captured `OK=531 WARN=0 FAIL=359`, exit 2 at 2026-12-17T08:24:06Z (`checklist-fix:255–281`). The later rewrite review captured `OK=528 WARN=0 FAIL=344`, exit 2 (`review-phase6-c4-execution-checklist-rewrite-s24.md:12–14`; `rewrite-fix:135–142`). Neither is a current expected count. The governing delivery condition is **zero broken relative links and no warnings**; merely recording RED is not passing. The cited remediation assignment to “link-fix plan/C6” is not executable under the current DAG: C6 is read-only and downstream of C4/C5. Therefore link remediation ownership is **unresolved and the strict-link gate remains BLOCKED**. Before relying on this delivery gate or starting C4, the execution-plan/authorization owner must obtain and record an approved ownership resolution that either (a) assigns an independent pre-C4 owner, with exact remediation scope, permitted paths, authorization, and review/verification duties, or (b) approves a specific execution-plan dependency/ownership amendment that removes the cycle and grants the correct owner authority. C6 must not be treated as an implementation owner under the current plan. After the approved remediation is complete, run the exact strict command and require a passing result; alternatively, only a separately authorized waiver that explicitly changes the acceptance condition may replace that pass. Until the ownership resolution and the resulting gate are satisfied, C4/phase signoff remains blocked (`rewrite-fix:135–145`). This supersedes the weaker initial-fix wording that asked only to record the current link-check result (`checklist-fix:273–290`).

Final C4 signoff requires all of the following: (a) dependencies/authority/plan amendments and independent E3 owner complete; (b) only the approved scope changed, historic lines byte-preserved and row-10 BUMP logged with C3 ownership; (c) validator maintainer/reviewer/acceptance authority, paths, and authorization recorded before validator preparation; the corrected validator — the sole acceptance path, not an unmodified or supplemented embedded script — and its independent checks pass and are accepted; every applicable ACTIVE item has a recorded disposition; (d) narrative/evidence commands, cwd, UTC time, hashes, stdout/stderr and exits are retained; (e) the link-remediation ownership resolution is approved before remediation, and the strict link gate passes or a separately approved waiver is documented. A validator exit 0, a no-op, or a recorded red link run alone is not C4 completion (`rewrite-fix:118–149`).

## 4. Open review points / stop conditions

1. **Authorization record remains unresolved.** The core blocker is not resolved by either checklist review. Obtain an actual D5-specific record and approve the exact addendum treatment before E1 (`rewrite-fix:14–35`).
2. **Review history:** the intermediate checklist fix (`plans/phase6-c4-execution-checklist-fix-s24.md`) was reviewed **APPROVED** in `plans/review-phase6-c4-execution-checklist-fix-s24.md:3–6`; its title says "fix 2" but its content re-checks that file. That approval is limited to the eight RC items of the initial review. The later chain is not approved: `review-phase6-c4-execution-checklist-rewrite-s24.md`, `review-phase6-c4-execution-checklist-rewrite-fix-s24.md` and `review-phase6-c4-execution-checklist-rewrite-fix2-s24.md` are all **CHANGES_REQUESTED**, and **no review of `phase6-c4-execution-checklist-rewrite-fix3-s24.md` was found**. Neither those reviews nor this consolidated note (reviewed **CHANGES_REQUESTED** in `plans/review-p6-c4-consolidated-fix-s24.md`; its two items are addressed by this fix 2) approve the later rewrite chain, this note or an execution order. C4 remains BLOCKED.
3. **Validator preparation/testing/acceptance is still a prerequisite and is now explicitly unassigned pending authorization.** The intermediate fix's self-test proves unapplied-tree failure, one simulated pass and a fifth-D5-line failure, but does not cover identified access errors, exact bytes, real date, actual mapping authority or all quoted-line cases (`checklist-fix:233–242`; `rewrite-fix:79–94`). The owner roles, exact allowed paths, authorization record, separate review, fixture evidence, and acceptance authority specified in Gate 4 must all be recorded before the validator can be prepared or used; fix 3 retains these requirements unchanged, and the corrected validator remains unassigned pending that authorization record.
4. **C1/C2/C3 completion, E3 non-C5 owner, plan amendments and row-10 C3 path confirmation must be evidenced.** Do not turn planned assignments into completed gates.
5. **Strict link gate and its remediation ownership remain blocked.** C6 is read-only/downstream; do not attribute remediation to it. Obtain the approved independent pre-C4 owner/scope or approved dependency/ownership amendment described in Gate 5, then require a passing strict run or a separately authorized waiver. No signoff based on a fresh-but-red run.
6. **Recapture all transient facts at execution time.** D5 fix2 was captured 2026-12-17T08:18–08:22Z and supports digest equality at its captures, not continuous byte invariance since prep (`rewrite-fix:53–68`; `work-p6-c4-d5-line-recheck-fix2-s24.md:1–15`). Re-run commands and use actual UTC timestamps/current hashes.

## 5. Evidence and command record checklist

For each gate preserve: owner; exact command or approved text; repository root/cwd; actual UTC timestamp; relevant input/output hashes; stdout and stderr; exit code; and whether the check is pass, fail, or a documented deferment. For the preflight, preserve the three grep outputs, five path classifications, and `git status --short`; for D5, distinguish total/raw matches from historical filtered lines; for the validator, preserve fixtures and failure diagnostics; for the link checker, preserve contemporaneous output/exit. Do not substitute the cited historical captures for execution-time evidence.

**Read-only consolidation fix 2 complete. No execution, authorization, source edit, plan-input edit, or Git mutation was performed; the corrected-validator path is the sole validator acceptance route and remains unassigned pending authorization.**
