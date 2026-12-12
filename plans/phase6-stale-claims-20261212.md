# Phase 6 — Stale Claims Inventory (2026-12-12)

**Task:** D-10b (takeover). Read-only sweep of root docs and `plans/` for statements now false after 2026-12-12.
**Ground truth used:** `CLAUDE.md` / `WARP.md` / `CLAUDE_INTEGRATION.md` / `.claude/` are **removed** (verified with `ls`; `decisions.md` D-010); E6 is **complete, 4/4 runs ACCEPTED**; `v0.2.0` is **released** (tag pushed, GitHub Release published, 12 assets); **D-001 and D-007 are CLOSED**; `plans/phase-plan-r5.md` **supersedes r4** (r5 header + `plans/review-phase-plan-r4-staleness-20261212.md`).
**Scope note:** entries in dated "session N" history sections of `status.md`/`decisions.md` are annotated with the section they live in; they are listed because they now contradict the current-state sections of the same file, not because point-in-time history is forbidden. Root now holds 8 `.md` files (AGENTS, backlog, decisions, GEMINI, memdio-issues, README, rust-ai-tooling, status).

## Entries

### 1. decisions.md:6
- **Stale:** `## D-001 — Mac BOX 3.1(c) locale deviation in E5 preflight (OPEN, user ruling required)`
- **Corrected:** header should read `… (CLOSED by USER 2026-12-11: ACCEPTED)` — the closure is already recorded in the same file at line 59 ("D-001 — CLOSED by USER: ACCEPTED"), so the header contradicts the register itself.

### 2. decisions.md:50
- **Stale:** `## D-007 — E6 gate contract: E3=B rescope vs frozen harness (OPEN, user ruling required)`
- **Corrected:** `… (CLOSED by USER 2026-12-11: RATIFIED)` — closure recorded at line 60.

### 3. backlog.md:4
- **Stale:** `Plan: plans/phase-plan.md (Phase 0 HIGH confidence; Phases 1–6 INFERRED, unapproved).`
- **Corrected:** `Plan: plans/phase-plan-r5.md (supersedes phase-plan.md → r2 → r3 → r4; Phase 0 exit COMPLETE, Phases 1–6 approved per backlog.md:102 and session-5 status).`

### 4. backlog.md:13
- **Stale:** `… deviation (see decisions.md D-001). Do not start E until the user says go.`
- **Corrected:** `… deviation (decisions.md D-001 CLOSED by USER: ACCEPTED 2026-12-11). E (E6) was run 2026-12-11 and is COMPLETE — 4/4 gate runs independently ACCEPTED under the ratified E3=B contract (D-007).`

### 5. backlog.md:60
- **Stale:** `1. **E — E6 four gate runs** {mac,a37} × {short,long}: blocked on D-001 ruling + explicit go.`
- **Corrected:** `1. **E — E6 four gate runs** {mac,a37} × {short,long}: DONE 2026-12-11 at HEAD 62096dd; 4/4 ACCEPTED (evidence commit 336714b); released as part of v0.2.0.`

### 6. backlog.md:83–84
- **Stale:** blocked-on-user list items `1. D-001 Mac locale ruling.` and `2. D-007 E6 gate contract (E3=B ratification).`
- **Corrected:** both items closed — D-001 ACCEPTED and D-007 RATIFIED by the user on 2026-12-11 (see `decisions.md` L59/L60 and `backlog.md:102`, which already records "D-001 CLOSED, D-007 CLOSED").

### 7. status.md:38 (session-3 section)
- **Stale:** `**E6 NOT RUN** — held for two USER decisions: D-001 (Mac locale) and the E3=B gate-contract choice.`
- **Corrected:** `E6 COMPLETE — 4/4 runs independently ACCEPTED under the ratified E3=B contract (D-007); D-001 CLOSED (ACCEPTED).` The session-5 "Continue point" (status.md:10) already states Phase 0/1 complete and released, so this line now contradicts the same file's current section.

### 8. status.md:197 (session-2 section)
- **Stale:** `**E is HELD** per user: not started until explicit go. Blocker is the user's ruling on the Mac BOX 3.1(c) locale deviation (decisions.md D-001).`
- **Corrected:** historical now — E was unblocked by D-009 (E6 execution AUTHORIZED by USER, 2026-12-11), executed, and accepted 4/4.

### 9. status.md:318 (open-question list)
- **Stale:** `1. **D-001** Mac locale ruling — blocks E6.`
- **Corrected:** `1. **D-001** Mac locale ruling — CLOSED (ACCEPTED 2026-12-11); does not block anything (E6 complete).`

### 10. plans/phase-plan.md:1–4 (supersession banner)
- **Stale:** banner says "`plans/phase-plan-r2.md` is the revised plan; … E6 NOT RUN." 
- **Corrected:** banner should point to `plans/phase-plan-r5.md` as the current revision (chain r1 → r2 → r3 → r4 → r5) and should not repeat the "E6 NOT RUN" claim — E6 is complete 4/4 and v0.2.0 is released.

### 11. plans/phase-plan-r4.md:1–10 (Status / State pointer)
- **Stale:** r4 presents itself as the live revision (`Status: revised reconstruction…`, state pointer says D-007 is "OPEN, user ruling required"; register D-001…D-008).
- **Corrected:** r4 is superseded by `plans/phase-plan-r5.md` (R5 corrects only r4's stale status claims: E6 4/4 ACCEPTED, Phase 1 release cut DONE, Phase 0 exit COMPLETE, runbook re-review APPROVED 2/2, D-001/D-007 CLOSED, register D-001…D-010). Add a supersession banner like the one on `plans/phase-plan.md`.

### 12. plans/phase6-ops-docs.md:45
- **Stale:** `Agent pointers: CLAUDE.md (132 B) and GEMINI.md (132 B) are byte-identical squad pointers; WARP.md (217 B) is an empty claude-mem placeholder; AGENTS.md (453 B) points at squad + rust-ai-tooling.md; CLAUDE_INTEGRATION.md (1,892 B).`
- **Corrected:** as of 2026-12-12, `CLAUDE.md`, `WARP.md`, `CLAUDE_INTEGRATION.md` and `.claude/` are deleted (D-010, commit `3a98779` on `phase0-ci-verify`). The only agent pointers remaining are `AGENTS.md` and `GEMINI.md`.

### 13. plans/phase6-ops-docs.md:105
- **Stale:** `**Agent pointer dedup (optional, low priority):** CLAUDE.md/GEMINI.md are identical 132 B squad pointers; WARP.md is an empty placeholder. Keep as-is unless the user wants a single pointer convention — cosmetic, not a release blocker.`
- **Corrected:** dedup was resolved on 2026-12-12 by deleting `CLAUDE.md` and `WARP.md` (D-010). Only `GEMINI.md` and `AGENTS.md` remain as pointers; this recommendation can be marked DONE.

### 14. plans/phase6-ops-docs.md:236
- **Stale:** read-log line claims this session read "`CLAUDE.md`/`GEMINI.md`/`WARP.md` (full)".
- **Corrected:** those files no longer exist (D-010, 2026-12-12); backups live in gitignored `.cao-tasks/20261212-claude-cleanup/backup/`. Annotate as historical (files read at their 2026-12-11 point in time).

### 15. plans/phase6-docs-consolidation-plan.md:101
- **Stale:** `Eliminates confusion when multiple agent pointers exist (CLAUDE.md, GEMINI.md, WARP.md)`
- **Corrected:** after D-010 only `AGENTS.md` and `GEMINI.md` exist; the multi-pointer-confusion rationale is already (partially) satisfied by the cleanup. (Lines 11–14 of the same file are correct — they describe what *was* removed.)

### 16. plans/untracked-inventory.md:4
- **Stale:** "the gitignored set is … `.claude/`, … and the per-tool agent stubs `AGENTS.md`/`CLAUDE.md`/`GEMINI.md`/`WARP.md`."
- **Corrected:** `.claude/` no longer exists, and the `WARP.md`/`CLAUDE.md` ignore rules were removed from `.gitignore` on 2026-12-12 (D-010, status.md:7). The remaining stub rules cover `AGENTS.md`/`GEMINI.md`.

### 17. plans/phase-plan-r3.md:231
- **Stale:** "the repo root now holds only the binding/config set — **10 `.md` files at R9 verification time** (… `CLAUDE.md`, `CLAUDE_INTEGRATION.md`, `GEMINI.md`, `WARP.md`); **11 live at R3 authoring time**"
- **Corrected:** post-D-010 (2026-12-12) the root holds **8** `.md` files: AGENTS, backlog, decisions, GEMINI, memdio-issues, README, rust-ai-tooling, status.

## Out-of-scope observations (recorded, not counted as entries)

- `.cao-tasks/**` files mentioning CLAUDE.md/WARP.md etc. (root-md-integrity-scan.md, dead-reference-check.md, commit-decision-brief.md, …) — task scope was root docs + `plans/`; `.cao-tasks/` evidence files are point-in-time records.
- `plans/review-*.md` and `docs/history/**` mention removed files in historical context; kept out of the entry list.
- `decisions.md` D-005 header (L41) still says "OPEN, user approval needed" while a "D-005 status update" section exists at L54 — outside this task's five ground-truth facts; flagged for the supervisor to verify separately.

## Count

**17 entries** (1–17) across 7 files: `decisions.md` (2), `backlog.md` (3), `status.md` (3), `plans/phase-plan.md` (1), `plans/phase-plan-r4.md` (1), `plans/phase6-ops-docs.md` (3), `plans/phase6-docs-consolidation-plan.md` (1), `plans/untracked-inventory.md` (1), `plans/phase-plan-r3.md` (1). No edits made to any file other than this report.
