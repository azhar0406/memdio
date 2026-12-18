# WORK — P6-C2 Q2 path count fix (s27)

**Task:** fix `plans/work-p6-c2-q2-path-count-s26.md` per
`plans/review-work-p6-c2-q2-path-count-s26.md` (CHANGES_REQUESTED), items 1–3.
**Mode:** READ-ONLY planning. Only this file was written; no source/doc/plan edit;
no git mutation; no benchmark; no network access.
**Capture:** 2026-12-18T08:47:54Z UTC · repo `/home/node/work/memdio` · HEAD
`e1b9066` (2026-12-17 10:41:26Z). The tree is under concurrent authoring, so
every size below is instant-dependent and stated with this cutoff.

## 1. Item 1 — the Gemini-name search claim (`s26:56`)

The s26 report said the only `*gemini*` hits were `plans/*q1-gemini*` and
`plans/phase6-c2-gemini-ref-audit-s23.md`. That is **incomplete**. A live
search (`find . -path ./.git -prune -o -path ./phase5-results -prune -o
-iname "*gemini*" -print | sort`, 08:47Z) returns **six** files:

- `plans/phase6-c2-gemini-ref-audit-s23.md`
- `plans/phase6-c2-q1-gemini-options-fix-s24.md`
- `plans/phase6-c2-q1-gemini-options-s24.md`
- `plans/review-phase6-c2-q1-gemini-options-s24.md`
- `plans/work-p6-c2-gemini-audit-check-r-s26.md` (119 lines)
- `plans/review-work-p6-c2-gemini-audit-check-r-s26.md`

The gemini-audit-check report and its review were written after the s26 capture,
so the s26 list was correct only at its own capture time; it is now superseded.
The review of the audit-check is itself CHANGES_REQUESTED (row-sum 72 vs 61;
anchor tally inconsistency), but those defects do not affect this path count.
**Independently re-verified: root `GEMINI.md` is absent** (`test -e GEMINI.md`
fails; no case-insensitive file at root). Corrected wording for `:56`:
"only `*gemini*` hits are six plan documents under `plans/` (q1-options pair +
its review, the gemini-ref audit, the audit-check and its review); no
`GEMINI.md` file exists at root or anywhere in the tree."

## 2. Item 2 — the docs/history count claim (`s26:55`)

The s26 report said "`docs/history/` exists with 5 other archived plans". Live
listing at 08:47Z shows **four** files:

| File | Size |
|---|---|
| `IMPLEMENTATION_PLAN.md` | 2,080 |
| `MVP_PLAN.md` | 2,051 |
| `memdio-complete-plan.md` | 37,284 |
| `progress-checklist.md` | 2,798 |

Git history supports four, not five: `577fde4 docs: reconcile
CLAUDE_INTEGRATION with README, archive stale plans` added exactly these four
paths (`git log --all --name-status -- docs/history` → 4 `A` entries; only
`ad91c42` later modified `memdio-complete-plan.md`). **No commit ever added a
fifth file**, and no `docs/history/memdio-issues.md` exists in any commit. The
"5" is ungrounded and is withdrawn; the correct statement is "`docs/history/`
exists with 4 archived plans (unchanged since `577fde4`)". This is
time-scoped: it is what the directory holds at 08:47Z on 2026-12-18.

## 3. Item 3 — the verdict (`s26:74–77`)

Re-checked live, the existence checks do reproduce for most paths, but the
sizes have drifted and the verdict as written is too strong:

- The 22 named present paths all exist (directories `docs/history/` and
  `/home/node/work/memdio`; file `/tmp/opencode/c2q2_linkcheck.out` 106,238 B;
  `.venv/bin/python` 6,809,944 via `stat -L`). Most recorded sizes still match
  exactly (e.g. `plans/phase6-ops-docs.md` 32,963; `README.md` 13,663;
  `scripts/check_relative_links.py` 9,593; `plans/phase6-execution-plan.md`
  22,875).
- Drifted: `status.md` 1,165,983 B / 3,651 lines (s26: 318,083 B / 1,387);
  `memdio-issues.md` 680 B, modified, sha256 `d6534d59…` (s26: 376 B, clean,
  `dacc93c8…`); `decisions.md` 35,536 (s26: 30,585). All three are append/edit
  ledgers under concurrent authorship.
- `decisions.md` `grep -c -E 'Q1|Q2|Q5'` = **0** reproduces.
- Both absent entries remain absent: `docs/history/memdio-issues.md` and
  `GEMINI.md`.

**Qualified verdict:** the path *existence* set reproduces (22 present, 2
absent), but the inventory is **not** fully correct: `GEMINI.md` is named as an
editable C2 target by the Q2 plan and is never annotated absent, and
`work-p6-c2-q2-files-fix-s26.md:94–95` ("Absent and correctly marked absent |
2 … Absent but not marked absent | 0") contradicts its own §4. The size columns
are capture-scoped and now partly stale for the three ledgers. The s26 verdict
"reproduces" is therefore downgraded to "existence reproduces; inventory
defective on the GEMINI.md annotation; sizes time-scoped".

## 4. Summary of corrections to `work-p6-c2-q2-path-count-s26.md`

| Line | Old | Corrected |
|---|---|---|
| 55 | "5 other archived plans" | "4 archived plans (since `577fde4`); no fifth ever existed" |
| 56 | "only `*gemini*` hits are …" (2 docs) | six `plans/` documents incl. the gemini-audit-check report and its review |
| 74–77 | "inventory reproduces" | existence reproduces; GEMINI.md annotation defect stands; sizes capture-scoped |

No other file was created or changed; no Git state changed.
