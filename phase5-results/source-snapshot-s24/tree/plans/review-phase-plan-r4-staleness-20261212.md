CHANGES_REQUESTED

# Review — `plans/phase-plan-r4.md` staleness (R-4 REVIEW PHASE PLAN R4 STALENESS)

- **Reviewer:** Reviewer Agent (DeepSeek V4 Pro) · 2026-12-12
- **Subject:** `plans/phase-plan-r4.md` (44,073 B, sha256 `240f88bb…`, superseded on disk by `plans/phase-plan-r5.md`, which is outside this review's scope)
- **Method:** read-only review against live git/metadata state and `decisions.md`. The reviewed file was **not** modified.
- **Verdict:** **CHANGES_REQUESTED** — the document's entire "current state" framing (Phase 0 not yet exited, E6 held, release pending, runbook re-review pending) is contradicted by the live state. It is now an historical snapshot, not a live plan.

---

## 1. Live-state ground truth (verified 2026-12-12)

1. **E6 completed 4/4.** `plans/e6-verify-completion.md` L65: "ACCEPTED … The prior 4/4 E3 = B acceptance stands." All four gate runs (Mac short/long, Agent37 short/long) accepted under the E3=B two-level rule.
2. **v0.2.0 released.** Annotated tag `v0.2.0` at `b2467ac`, pushed; GitHub release published (12 assets: 3 wheels + 4 JSON + 4 MD gate reports + `provenance.md`); `origin/phase0-commit` and `origin/phase0-ci-verify` pushed `6f7ba48 -> b2467ac`; `main` untouched at `c1c4848`; no PyPI (`decisions.md` §"USER APPROVAL — RELEASE CUT" L78-85).
3. **Runbook re-review resolved.** Final re-review APPROVED 2/2 — `review-r13a-e6-runbook-final.md` (APPROVED) and `review-r13b-e6-runbook-final.md` (APPROVED).
4. **Claude docs removed.** `decisions.md` D-010 (L64-71): deleted `CLAUDE.md`, `WARP.md` (claude-mem), `CLAUDE_INTEGRATION.md`, `.claude/`; local docs-only commit `3a98779` on `phase0-ci-verify` (not pushed). Root now holds **8** `.md` files (AGENTS, backlog, decisions, GEMINI, memdio-issues, README, rust-ai-tooling, status).

Additional resolved rulings that contradict the plan:
- **D-001 CLOSED** by USER: ACCEPTED (Mac E5 run-2 GREEN) — `decisions.md` L59.
- **D-007 CLOSED** by USER: RATIFIED (E3=B two-level gate contract) — `decisions.md` L60.
- **`qolohnofwe` deletion APPROVED** and executed (instance gone) — `decisions.md` L61.
- **Phases 1–6 APPROVED by USER** as written in R4 — `decisions.md` L63.
- **E6 execution AUTHORIZED** (D-009) — `decisions.md` L73-75.

---

## 2. Statements contradicted by live state (with line numbers and correct facts)

### 2.1 E6 completed 4/4 (and D-001 / D-007 closed)

1. **L7** — "This document remains **unapproved** … **Phases 1–6 remain INFERRED and unapproved.**" → **Fact:** Phases 1–6 were **APPROVED by USER** as written in R4 (`decisions.md` L63, "Phases 1-6 remain INFERRED where marked"). The "unapproved" claim is false; "INFERRED" is retained only where the plan itself marks it.
2. **L9–10** (state pointer) — "D-007 … OPEN, user ruling required." → **Fact:** D-007 is **CLOSED (RATIFIED)**.
3. **L59** — "**Decision layer — TWO RULINGS OUTSTANDING:** D-001 (OQ-5) and the E3=B gate contract (OQ-2 / D-007)." → **Fact:** both are CLOSED (D-001 ACCEPTED, D-007 RATIFIED).
4. **L60** — "The four E6 runs and their artifact commit are Phase 1 work." → **Fact:** the four E6 runs are **done** (4/4 accepted under E3=B).
5. **L74** (E6 row) — "**NOT STARTED** (action E, HELD) … re-review is PENDING … execution waits on its re-review plus OQ-2/OQ-5." → **Fact:** E6 is **COMPLETE (4/4)**; re-review APPROVED; OQ-2 and OQ-5 both CLOSED.
6. **L84** — remains item 1 "OQ-5: D-001 ruling … user." → **Fact:** D-001 CLOSED (ACCEPTED).
7. **L85** — remains item 2 "OQ-2: E3=B … D-007 … user." → **Fact:** D-007 CLOSED (RATIFIED).
8. **L86** — remains item 3 "E6 authorization + runbook re-review." → **Fact:** E6 authorized (D-009); runbook APPROVED (2/2).
9. **L91** — checklist "[ ] OQ-5 (D-001 locale ruling) decided and recorded." → **Fact:** decided and recorded (ACCEPTED).
10. **L92** — checklist "[ ] OQ-2 / D-007 … decided and recorded." → **Fact:** decided and recorded (RATIFIED).
11. **L94** — checklist "[ ] E6 authorization granted (user go)." → **Fact:** granted (D-009).
12. **L95** — checklist "[ ] D-001/D-007 rulings propagated into the Phase 1 run parameters." → **Fact:** propagated — E6 executed under the ratified E3=B contract with `MEMDIO_ACCURACY_TOLERANCE=0.25`.
13. **L105** — "Phase 0 exits when every decision and authorization E6 depends on is ruled and recorded." → **Fact:** those rulings now exist and Phase 0 has exited (release cut completed).
14. **L113** — "Phase 1 … **INFERRED — MEDIUM** … E6 runbook (revised; re-review pending)." → **Fact:** re-review resolved; Phase 1 (E6 + release) has executed.
15. **L118** (Phase 1 step 0) — "confirm … OQ-5 … OQ-2 … re-review resolved … E6 authorization exists. Do not start otherwise." → **Fact:** all four conditions are now satisfied and E6 already ran.
16. **L119** (Phase 1 step 1) — "**E:** the four E6 gate runs on remote hosts only …" → **Fact:** completed (4/4).
17. **L128–135** (Phase 1 checklist) — all items unchecked and future-tense. → **Fact:** all done: OQ-2 ruled before first run; OQ-5 ruled before Mac run; re-review resolved before first run; four runs on remote hosts with `tolerance=0.25`; each accepted under E3=B; four artifact pairs archived with SHA256s and committed (`336714b`).
18. **L269** (edge 1) — "Phase 0 exit … → Phase 1 (E6 runs) [hard]." → **Fact:** edge traversed; Phase 0 exited and Phase 1 E6 completed.
19. **L305** — "Hard edges: E6 requires Phase 0 exit (D-001 ruled, D-007 ruled, runbook re-review resolved, E6 authorized)." → **Fact:** all prerequisites are now satisfied.
20. **L313** (OQ-5) — "… E is held on this today (`decisions.md` D-001: 'Awaiting USER ruling')." → **Fact:** D-001 CLOSED (ACCEPTED); E no longer held.
21. **L314** (OQ-2) — "Register entry: **D-007 (OPEN, user ruling required)**." → **Fact:** D-007 CLOSED (RATIFIED).
22. **L317** (runbook re-review) — "a blocking gate … must pass re-review … before the first run." → **Fact:** re-review passed (APPROVED 2/2) and the runs completed.

### 2.2 v0.2.0 released

23. **L3** — "**Status:** … Planning only. No implementation started, nothing committed, pushed, tagged, or run on any remote host." → **Fact:** E6 ran on remote hosts (D-009), and the release was committed/pushed/tagged (`336714b`, `b2467ac`, tag `v0.2.0`).
24. **L96** — checklist "[ ] No tag cut, no push, no publication at this stage; no E6 runs have started." → **Fact:** tag `v0.2.0` cut and pushed; GitHub release published; E6 runs completed.
25. **L121** (Phase 1 step 3) — "Release cut — separately authorized … No tag, push, or publish happens without explicit per-act authorization." → **Fact:** release cut authorized and executed (tag `v0.2.0`, phase0 branches pushed, GitHub release; `main` untouched; no PyPI).
26. **L134** — "Every release act … individually authorized per OQ-7 … If the user declines release scope entirely (OQ-7) …" → **Fact:** OQ-7 resolved — release authorized and performed.
27. **L316** (OQ-7) — "is release/tag/publish in scope at all, or does this engagement stop at verified artifacts?" → **Fact:** resolved — release in scope and executed (v0.2.0).
28. **L330** — "No code, config, workflow, runbook or ledger was modified … No benchmarks, builds, remote-host access … Exactly one file was written." → **Fact:** (scoped to producing R4, but the engagement has since) run E6 benchmarks on remote hosts, committed `336714b`/`b2467ac`/`3a98779`, and cut tag `v0.2.0`.

### 2.3 Runbook re-review resolved

29. **L27** — "**runbook revised after CHANGES_REQUESTED, re-review pending**." → **Fact:** final re-review APPROVED 2/2 (r13a, r13b).
30. **L36** — "the revised runbook's re-review is **pending** (`review-r10-fixes.md`, overall CHANGES_REQUESTED) — pending-review caveat." → **Fact:** resolved — APPROVED; the caveat is moot.
31. **L54** — "Confidence: HIGH for preparation, **with the runbook-review caveat above**." → **Fact:** caveat resolved.
32. **L58** — "with one caveat: the E6 runbook is revised-after-CHANGES_REQUESTED, re-review pending (R11 B2)." → **Fact:** re-review APPROVED.
33. **L93** — checklist "[ ] E6 runbook re-review … resolved — runbook APPROVED or explicitly waived." → **Fact:** resolved — APPROVED (r13a/r13b).
34. **L350** (Appendix B, B2) — "the revised runbook's re-review PENDING (`review-r10-fixes.md`, overall CHANGES_REQUESTED)." → **Fact:** superseded by r13a/r13b, both APPROVED.

### 2.4 Claude docs removed

35. **L242** (Phase 6) — "The repo root now holds only the binding/config set — **10 `.md` files at R9 verification time; 11 live at R3 authoring time** (`memdio-issues.md` was added since; untracked)." → **Fact:** Claude attribution docs/agent stubs were removed per D-010 (commit `3a98779`: `CLAUDE_INTEGRATION.md`, plus untracked `CLAUDE.md`, `WARP.md`, `.claude/`). Root now holds **8** `.md` files (AGENTS, backlog, decisions, GEMINI, memdio-issues, README, rust-ai-tooling, status). The "11 live" figure is stale and the composition changed.

---

## 3. Kept INFERRED caveats that are now wrong

1. **L7** "Phases 1–6 remain INFERRED and **unapproved**" — the "unapproved" half is wrong (Phases 1–6 APPROVED by USER). The "INFERRED" label is retained only where the plan itself marks it (`decisions.md` L63).
2. **L36 / L54 / L58** runbook "pending-review caveat" — wrong; re-review APPROVED 2/2.
3. **L113** Phase 1 "**INFERRED — MEDIUM** … re-review pending" — wrong; Phase 1 (E6 + release cut) is now executed and independently verified, not inferred.
4. **L309–317** "Open questions … Execution-blocking:" header and the OQ-5 / OQ-2 / OQ-6 / OQ-7 / runbook-re-review entries presented as outstanding blockers — none block execution any more; all are closed (OQ-5 ACCEPTED, OQ-2 RATIFIED, OQ-6 deletion APPROVED+executed, OQ-7 release authorized+cut, runbook APPROVED).
5. **L324** (OQ-4 wheel-matrix scope, "proposed, to confirm") — effectively resolved for this release by the v0.2.0 cut, which shipped the 3 validated wheels (cp311-manylinux, cp312-macosx, pure py3); the remaining cp312/cp313 Linux targets stay open for a later phase.

---

## 4. Verdict

**CHANGES_REQUESTED.** Required changes (numbered):

1. **Retire the "current-state" framing.** L3, L7, L9–10, L59, L74, L80–87, L91–96, L105, L313–317 must be re-framed as historical (pre-release) snapshot, or the document re-labeled as superseded — it no longer describes live state.
2. **Correct D-001 / D-007 status.** L9–10, L59, L84–85, L91–92, L313–314: D-001 = CLOSED (ACCEPTED); D-007 = CLOSED (RATIFIED, E3=B two-level rule).
3. **Correct E6 status.** L60, L74, L119, L128–135: E6 is COMPLETE 4/4 (accepted under E3=B), not "NOT STARTED / HELD".
4. **Correct runbook re-review status.** L27, L36, L54, L58, L86, L93, L113, L118, L130, L317, L350: re-review APPROVED 2/2 (r13a + r13b), not PENDING.
5. **Correct release status.** L3, L96, L121, L134, L316, L330: v0.2.0 cut/pushed/released (3 wheels + 8 evidence reports + provenance; `main` untouched; no PyPI).
6. **Correct Phase-6 root-`.md` figure.** L242: root now 8 `.md` files after Claude docs removal (D-010 / commit `3a98779`); the "11 live" and "binding/config set" description is stale.
7. **Fix the approval claim.** L7: Phases 1–6 are APPROVED by USER (not "unapproved").
8. **Re-resolve the "execution-blocking open questions."** L309–317: none of OQ-5/OQ-2/OQ-6/OQ-7/runbook-re-review still blocks execution.

*Note:* `plans/phase-plan-r5.md` (44,073 B, 2026-12-12 13:31) exists as a successor revision; this review did not assess R5. If R4 is retained at all, it should point to R5 or be explicitly frozen as pre-release history.
