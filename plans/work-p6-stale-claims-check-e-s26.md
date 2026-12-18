# P6 stale-claims inventory — verification of `phase6-stale-claims-20261212.md` (s26, part E)

**Task:** verify claims in `plans/phase6-stale-claims-20261212.md` against live files.
**Mode:** READ-ONLY; only this report written; no source/plan/decision/review edit, no Git
mutation, no benchmark, no network.
**Cutoff:** 2026-12-17 **15:15:22–15:17:52Z** · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Point-in-time; `status.md` grows by the minute.

## 0. Target identity and review position

`plans/phase6-stale-claims-20261212.md` — **8,315 B, 85 lines, mtime 2026-12-16 12:27:45Z**,
**tracked and clean vs HEAD**, **UNREVIEWED** (no `review-*stale-claims-20261212*` file exists).
Self-labels: ":3 D-10b (takeover), read-only sweep … for statements now false after 2026-12-12",
`:5` scope rule (dated-session entries listed because they contradict the same file's current-state
section), and "**17 entries** (1–17)" — the entry count is **VERIFIED**: `grep -c '^### [0-9]'` =
**17**, numbered 1…17 with no gaps ✓.

## 1. Entries whose quoted stale text is still live exactly as recorded (4)

| Entry | Cited line | Live at cutoff |
|---|---|---|
| 7 | `status.md:38` "**E6 NOT RUN** — held for two USER decisions: D-001 …" | `status.md:38` = `- **Phase 0 gates:** E1–E4 done. E5 GREEN 18/18 both hosts. **E6 NOT RUN** — held for two USER decisions: D-001` ✓ **exact, still stale** |
| 8 | `status.md:197` "**E is HELD** per user: not started until explicit go…" | `:197` matches verbatim ✓ still stale |
| 9 | `status.md:318` "1. **D-001** Mac locale ruling — blocks E6." | `:318` matches verbatim ✓ still stale |
| 15 | `plans/phase6-docs-consolidation-plan.md:101` "Eliminates confusion when multiple agent pointers exist (`CLAUDE.md`, `GEMINI.md`, `WARP.md`)" | `:101` matches verbatim ✓ still stale; that file still mentions CLAUDE ×4 / WARP ×3 |

## 2. Entries already resolved by later edits (7) — the "Corrected" state is now reality

| Entry | Cited line | Live state |
|---|---|---|
| 1 | `decisions.md:6` "(OPEN, user ruling required)" | `:6` = `## D-001 — … **(CLOSED by USER — ACCEPTED; see USER RULINGS)**` ✓ fixed; and the entry's "closure recorded at line 59" ✓ `:59` = `- **D-001 — CLOSED by USER: ACCEPTED.**` exact |
| 2 | `decisions.md:50` D-007 OPEN | `:50` = `(CLOSED by USER — RATIFIED; see USER RULINGS)` ✓; closure at `:60` ✓ exact |
| 10 | `plans/phase-plan.md:1–4` banner naming r2 + "E6 NOT RUN" | `:1` = `> **SUPERSEDED (frozen history, R1).** Current revision: `plans/phase-plan-r5.md`` ✓ banner now points at r5, exactly the entry's correction |
| 11 | `plans/phase-plan-r4.md:1–10` presents itself as live | `:1` = `> **SUPERSEDED (frozen history, R4).** Current revision: plans/phase-plan-r5.md, which…` ✓ resolved; `plans/phase-plan-r5.md` exists ✓ |
| 12 | `plans/phase6-ops-docs.md:45` CLAUDE/GEMINI/WARP pointer sizes | `:45` = "Agent pointers remaining after D-010 (2026-12-12) are `GEMINI.md`, a squad pointer, and `AGENTS.md`…" ✓ corrected; whole file now has **CLAUDE ×0, WARP ×0** |
| 13 | `plans/phase6-ops-docs.md:105` dedup "optional, low priority" | `:105` = "6. **Agent pointer dedup — DONE:** D-010 resolved the redundant agent pointers on 2026-12-12…" ✓ corrected |
| 14 | `plans/phase6-ops-docs.md:236` read-log claims reading `CLAUDE.md`/`GEMINI.md`/`WARP.md` (full) | `:236` = the read-log line, and the file contains **0** `CLAUDE`/`WARP` mentions → the offending claim is gone ✓ annotated/removed as instructed |

Supporting cites verified exactly: commit **`3a98779` = "chore(docs): remove Claude-specific docs
and agent stubs"** exists in this repo (`git cat-file -t` → commit) ✓; `decisions.md:64–68` **D-010**
records deleting `CLAUDE.md`/`WARP.md`/`CLAUDE_INTEGRATION.md`/`.claude/`, "removed the
`WARP.md`/`CLAUDE.md` ignore lines; local docs-only commit `3a98779` on `phase0-ci-verify` (not
pushed)" ✓; `.gitignore` now has **no** `WARP.md`/`CLAUDE.md` rules, and `AGENTS.md` (`:199`) +
`GEMINI.md` (`:200`) remain as the entry-16 correction says ✓; the entry-14 backup dir
`.cao-tasks/20261212-claude-cleanup/backup/` is **absent** (task dir pruned) → that half is
unverifiable rather than false.

## 3. Entries whose anchors have drifted off target (4) — quoted text no longer at the cite

`backlog.md` (entries 3, 4, 5, 6) has been rewritten since (48 lines at the doc's capture → **118
lines** now). Live: `:4` **blank**, `:13` = "- All four review items closed: …", `:60` = "| ID |
Task | Owner | Output | State |", `:83` blank, `:84` = "Pushed to `origin/phase2-python-ci`
(`ceced5f`) …". A direct content search finds **none** of the five quoted strings anywhere in
`backlog.md` (`Phase 0 HIGH confidence`, `Do not start E until the user says go`, `E — E6 four gate
runs`, `D-001 Mac locale ruling.`, `D-007 E6 gate contract (E3=B ratification)`). Entry 6's
cross-reference `backlog.md:102` "which already records *D-001 CLOSED, D-007 CLOSED*" is a **broken
cite**: `:102` = "1. Whether to merge `phase2-python-ci` into a release line / `main`." and the
phrase `D-001 CLOSED, D-007 CLOSED` occurs nowhere in the file.
Entry 16 (`plans/untracked-inventory.md:4`) — `:4` is now the "Source of truth:
`git status --porcelain` …" line; the gitignored-set sentence moved (file still contains 1 CLAUDE +
1 WARP mention). Its substantive claim still holds: `.claude/` is gone; ignore rules for
`WARP.md`/`CLAUDE.md` removed ✓ — with one nuance: `.gitignore:152` **still carries `.claude/`**, so
"the ignore rules were removed" is true only for the two file stubs.
Entry 17 (`plans/phase-plan-r3.md:231`) — `:231` = "**Confidence: INFERRED — LOW.** Motivated by
the 11 consolidated stale statements …", not the "10 `.md` files at R9 verification time" text →
anchor drift (r3 is frozen history; its numbers are historical).

## 4. Defects in the inventory itself

1. **`:85` count row is wrong on its own terms.** It says "**17 entries** (1–17) across **7
   files**" and then lists **nine** file buckets: decisions (2), backlog (3), status (3),
   phase-plan (1), phase-plan-r4 (1), phase6-ops-docs (3), docs-consolidation-plan (1),
   untracked-inventory (1), phase-plan-r3 (1) — that list is 9 files and sums to **16**, not 17.
   Recomputed from the entries: decisions 2, **backlog 4** (entries 3–6), status 3, phase-plan 1,
   r4 1, ops-docs 3, consolidation 1, untracked-inventory 1, r3 1 = **17 entries across 9 files**.
   So "7 files" is a miscount and the backlog bucket is under-counted by one (which is what breaks
   the sum).
2. **`backlog.md:102` cross-reference is broken** (§3 above).
3. **`:5` and entry 17's "root now holds 8 `.md` files (AGENTS, backlog, decisions, GEMINI,
   memdio-issues, README, rust-ai-tooling, status)"** — the count 8 is coincidentally still right
   but the **membership is wrong**: live root = `PARITY.md`, `README.md`, `backlog.md`,
   `decisions.md`, `memdio-issues.md`, `phase5-report.md`, `rust-ai-tooling.md`, `status.md` —
   `AGENTS.md` and `GEMINI.md` are gone (Q1-era deletions), `PARITY.md` and `phase5-report.md` are
   new. An inventory of stale claims should not itself carry a now-false file list.
4. Out-of-scope observations `:79` (`.cao-tasks/**` files: `root-md-integrity-scan.md`,
   `dead-reference-check.md`, `commit-decision-brief.md`) are now **unverifiable** —
   `.cao-tasks/` is pruned/ignored (`.gitignore:174`); `:81`'s observation is **VERIFIED exactly**
   (`decisions.md:41` = "## D-005 — Worker recycling (OPEN, user approval needed)";
   `:54` = "## D-005 status update").

## 5. Bottom line

**The inventory's core is sound: entry count 17/17 exact, 4 quoted stale claims still live verbatim
(status.md :38/:197/:318, docs-consolidation-plan :101), 7 already corrected in place (decisions
D-001/D-007 headers closed, phase-plan and phase-plan-r4 supersession banners now pointing at
r5, ops-docs :45/:105/:236 de-agent-pointer-ised), and every external cite checked out (commit
`3a98779`, D-010 body, `.gitignore` stub rules, `status.md:7`).** Its own summary row is the weak
point — "7 files"/buckets summing to 16 (should be **9 files, 17 entries, backlog = 4**), one
broken `backlog.md:102` cite, 4 drifted anchors in files that were rewritten afterwards, and a
root-file list that is right in count but wrong in membership. The doc predates this cycle
(mtime 2026-12-16) and is **unreviewed**.

## 6. Read-only compliance

Commands: `date`, `stat`, `wc`, `sed`, `awk`, `grep`, `ls`, `git
rev-parse/ls-files/diff/cat-file/log/show`. Only this file written; no edits elsewhere; no Git
mutation; no benchmark; no network.
