# WORK — P6-C4 D5 authorization record search (s26)

**Task:** search `decisions.md` and `plans/` for a D5 authorization record and record exact findings.

**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision or evidence file
was edited; no Git-mutating command; no benchmark, test or build.

**Capture:** 2026-12-17T13:27:59Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Scope / disambiguation:** "D5" here means the Phase 6 C4 work item — the deletion of three
byte-identical root duplicates (`e4-auth-runbook-path-consistency-review.md`,
`e6-gate-run-checklist-draft.md`, `manifest-pending-recheck.md`) recorded at
`plans/phase-plan.md:55,63,75,86`. Two similarly named things are **not** this item:
`decisions.md:41` **D-005** = "Worker recycling (OPEN, user approval needed)", and
`phase5-results/c16-divergence-review.md:242` **D5** = a Phase 5 C16 PyO3-export
"UNDOCUMENTED-DEVIATION". Neither authorizes the C4 deletion.

## Finding (bottom line)

**No D5-specific authorization record exists in `decisions.md` or anywhere in `plans/`.** This
matches the standing s24/s26 findings in `plans/work-p6-c4-open-s26.md:27,169`,
`plans/work-p6-rulings-check-s26.md:18`, `plans/work-p6-readiness-gate-table-s24.md:38,158`,
`plans/work-p6-c4-addendum-verify-fix3-s24.md:25,59` and
`plans/phase6-c4-execution-checklist-rewrite-fix3-s24.md:201`. C4 remains blocked on G0.

## 1. Searches performed (exact, read-only)

```bash
cd /home/node/work/memdio
grep -nw D5 decisions.md                    # -> no output, exit 1
grep -ni d5 decisions.md                    # -> only commit-hash substrings (ceced5f etc.), no D5 record
grep -n 'D5' decisions.md                   # -> no output
grep -rniE 'D5.{0,140}(authoriz|approv|user)|(authoriz|approv|user).{0,140}D5' plans --include='*.md'
grep -rni 'authoriz\|user\|approv\|delet\|duplicate' decisions.md
```

`decisions.md` is 206 lines / 30,585 B; its register runs D-001…D-016 plus USER RULINGS, a vote log
and a C12 MSRV exception. No entry names D5, C4's addendum, or any of the three duplicate filenames.

## 2. Every candidate "authorization" checked — exact results

| Candidate | Live text (exact) | Why it is not the record |
|---|---|---|
| `decisions.md` whole-word `D5` | `grep -nw D5 decisions.md` → exit 1, 0 matches | No decision entry names D5 at all |
| `decisions.md` D-006 (`:44–47`) | `:47` "9 superseded root artifacts **moved (not deleted)** to `docs/history/artifacts-2026-12-11/` with INDEX.md" | Move-not-delete policy — the **opposite** of D5; no D5 ID and no deletion sign-off |
| `decisions.md` USER RULINGS (`:58–72`) | Approves deleting Agent37 `qolohnofwe` (`:61`), E6 runs (`:73`), release cut (`:78`), pushes/merges (`:87–105`) | None mentions D5 or the three root duplicates; "Push / tag / release — NOT AUTHORIZED" (`:62`) |
| `plans/phase-plan.md:63` | "…destructive, local \| none \| task-dir copies stay; irreversible → **user-only**" | States **who may** authorize, not that authorization was given |
| `plans/phase-plan.md:55` | "**READY, NOT DELETED** — 3 root files byte-identical and unreferenced; `rm` commands prepared; review APPROVED \| `d5-deletion-readiness-20261211.md`" | The approved *review* is of deletion readiness, not a user authorization to delete; the cited readiness file is itself absent |
| `plans/phase-plan.md:86` | "1. D5 deletion (user-authorized) and D4 commit." | An assertion in the work-order text, not an approval event or decision ID |
| `status.md:159` | "**D5** … ✅ DONE — supervisor-verified: all 3 root files absent (`e4-…`, `e6-…`, `manifest-…`); all 3 task-dir copies intact (2197/2047/768 B)" | A supervisor's historical **state/completion** record; not a user authorization, and it post-dates the action it describes |
| Draft addendum text | asserts "the user's authorisation is the deletion authority" (`work-p6-c4-open-s26.md:178`) | An assertion **inside the text being validated** — the circularity the gate analysis flags |
| `plans/phase6-user-gated-items.md:17` (U9) | "Deletion of legacy docs / gate artifacts / `.cao-tasks/*` … deletion `git rm <path>` only after explicit user approval" | Generic policy; no D5-specific approval or record ID |

Whole-word `D5` in `plans/phase-plan.md` = **4** (`:55,63,75,86`); `grep -n 'D5 supersession'
plans/phase-plan.md` → exit 1 (no supersession marker inserted). `phase6-ops-docs.md:101` requires
"Historical docs are never rewritten… append dated addenda or supersession banners" and `:126`
says the phase-plan "needs a dated supersession addendum, not a rewrite"; rewriting the D5 lines is
therefore not an available remedy.

## 3. Live state of the five D5 paths

All five are **ABSENT** from this checkout (as recorded in `plans/work-p6-c4-open-s26.md:93–96`):

- `e4-auth-runbook-path-consistency-review.md` — absent; not tracked by Git
- `e6-gate-run-checklist-draft.md` — absent; not tracked by Git
- `manifest-pending-recheck.md` — absent; not tracked by Git
- `.cao-tasks/20261205-phase0-resume` — absent
- `d5-deletion-readiness-20261211.md` — absent

A tree-wide `find . -name` for the three duplicate filenames returned **no copies anywhere in the
checkout**, including hidden directories. This is an exact observation; `status.md:159` claims
"all 3 task-dir copies intact (2197/2047/768 B)", but no file with those names was found here (the
copies may be stored under different names — this search was by filename). `git diff --name-only`
shows only the pre-existing `M status.md`, so no deletion is a working-tree change from this task.

## 4. Conclusion

Nothing in `decisions.md` or `plans/` records a user/decision-owner authorization for the D5
deletion or for superseding the D5 lines. The three root duplicates and the readiness pointer are
already absent, but state records (`status.md`, `phase-plan-r4/r5`) are not approval events. Per
`plans/work-p6-c4-open-s26.md:195`, unblocking G0 requires recording the actual user authorization
(or an explicit decision resolving what evidence constitutes it), then approving the exact addendum
wording, then the plan amendments. This task performed only the search and wrote this report.

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p6-c4-d5-auth-s26.md` | created (this report) |

No scratch file inside the repo was created; no Git state changed (the only tracked modification
observed is the pre-existing `M status.md`).
