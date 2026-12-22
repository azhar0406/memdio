# Review R9 — `plans/phase-plan-r2.md` vs its four source reviews

**Verdict:** CHANGES_REQUESTED
**Reviewer:** DeepSeek V4 Pro (reviewer agent) · 2026-12-11
**Subject:** `plans/phase-plan-r2.md` (254 lines) checked against
`plans/review-phase-plan-r2.md` (R2 #1, 7 items),
`plans/review-phase-plan-r2-detailed.md` (R2 #2, 11 items),
`plans/phase-plan-evidence-audit.md` (P1, 7 items = R2 #1 mirror), and
`plans/review-r7-phase-plan.md` (R7, 7 NEW items).
Question: are the requested changes actually resolved, and are there blocking gaps.

## Result at a glance

| Source review | Items | Resolved in R2? |
|---|---|---|
| `review-phase-plan-r2.md` (R2 #1) | 7 | ✅ all 7 (Appendix A + body) |
| `review-phase-plan-r2-detailed.md` (R2 #2) | 11 | ✅ all 11 (Appendix A + body) |
| `phase-plan-evidence-audit.md` (P1) | 7 (mirror of R2 #1) | ✅ all 7 |
| `review-r7-phase-plan.md` (R7) | 7 NEW | ⚠️ 4 resolved, **3 not fully** |

The R2 revision fully discharges the two R2 reviews and the P1 evidence audit. It does **not**
fully discharge the R7 review, because R7 was written at 18:42 — **after** `phase-plan-r2.md`
(18:33) — and found new issues in R1 that the R2 reviews had missed. R2's own header is honest
about this scope ("Revises against" only the two R2 reviews), but the R7 findings still apply.

---

## What is genuinely resolved (verified)

- **R2 #1 items 1–7** — tag moved out of Phase 0 exit (`:81`); `~95%` dropped and completion
  split into prep/execution layers (`:43–47`); 12/12 CI vs E2 wheel-leg caveat reconciled (`:54`);
  authoritative edge list replaces the contradictory diagram (`:174–189`); Phase 0 "done" table
  is post-action (`:49–65`); Phase 1 split into execute vs separately-authorized release cut
  (`:91–97`); Phase 3 targets marked "proposed, to confirm via OQ-4" (`:122`); OQ-5/6/7 added.
- **R2 #2 items A2–B6** — E3=B vs executable-gate fork surfaced in the E3 row, Phase 1 step 0 and
  OQ-2 (`:58`, `:94`, `:213`); Phase 1 no longer re-requests D5/D4/C/D (`:91–97`); D-001 and
  `qolohnofwe` added (`:71–73`, OQ-5/OQ-6); E5 HEAD-pin drift recorded (`:60`); test-number
  overstatement qualified (`:55`, `:115`); Phase 2 root cause corrected to CI-env extras (`:77`,
  `:112`); Phase 3 facts corrected (cp311-Linux / cp312-macOS built+validated) (`:125`); Phase 4
  split product-decision vs measurement-program (`:141–145`); Phase 5 entry made concrete (`:157`);
  Phase 6 automation constrained to prepare/verify only (`:167`).
- **R7 #1, #2, #3, #6** are resolved in substance: the E3=B/`gate.passed==true`/`semantic>=1.3`
  contradiction is gone (Phase 1 step 1 pass = `exit 0` **and** `gate.passed == true`, `:95`), with
  `MEMDIO_ACCURACY_TOLERANCE=0.25` and exit-`2`/exit-`0` handling carried in the referenced
  `phase1-gate-execution.md` (`:75`, `:116–128`, `:232/238`); `qolohnofwe` teardown is OQ-6; the
  Phase 0→Phase 1 deadlock and "four vs 5 / 1–5" numbering collision are gone (restructured
  Phase 0/1 + edge list); wheel/interpreter sets are reconciled (`:125–131`, OQ-4 `:222`).

---

## Unresolved items (blocking / to fix)

### B1. Phase 5 still contradicts `rust-ai-tooling.md` "never approximate" (R7 #5 — Major)
`phase-plan-r2.md:153` grounds Phase 5 in the parity rule
("ports are parity-verified … **never approximate**", `rust-ai-tooling.md:6`), yet `:155` still
prescribes **"document every place parity is approximate, if any exist"**. The same
citation-vs-work contradiction R7 flagged in R1 (`phase-plan.md:133` vs `:137`) survives verbatim
into R2. This is a live internal contradiction in the revised document, not a stale-claim artifact.

### B2. Phase 6 "19 root `.md` files" is stale (R7 #7 — Minor)
`phase-plan-r2.md:164` motivates Phase 6 with "root-level review/handoff sprawl (**19 root `.md`
files**, counted)". D-006 (`decisions.md` D-006) already moved 9 root artifacts to
`docs/history/artifacts-2026-12-11/`; the root now holds **10** `.md` files (verified:
`AGENTS.md`, `README.md`, `status.md`, `backlog.md`, `decisions.md`, `rust-ai-tooling.md`,
`CLAUDE.md`, `CLAUDE_INTEGRATION.md`, `GEMINI.md`, `WARP.md`). The `:166` "root-level scatter"
scope is likewise partially obsolete.

### B3. Per-phase acceptance criteria only partially incorporated (R7 #4 — Major)
R2's per-phase "Exit" lines are summary-level and explicitly defer to the detail files
(`phase1-gate-execution.md`, `phase3-wheel-matrix.md`, `phase4-bench-parity.md`,
`phase5-parity.md`, `phase6-ops-docs.md`). Several R7 §2 criteria are not reflected in the R2
body, e.g. Phase 5's full verify loop (cargo check/fmt/clippy/test/machete/deny, MSRV 1.79.0),
Phase 5's byte-identical-vs-approximate sign-off (same root as B1), Phase 2's "Rust CI stays 12/12
non-regression" and "no skipped/xfailed masking the 8 collection errors", Phase 3's
auditwheel/dylib audit and per-target `MEMDIO_USE_RUST=1` smoke check, Phase 4's proxy-rejection
(`proxy:false` both sides) and no-local-benchmarks compliance. Acceptable **if** the detail files
carry them, but the R2 document does not state that these criteria live there.

### B4. D4 branch-topology deviation open-question not surfaced (R2 #1 item 21, second half — Minor)
R2 #1 asked (item 21) whether the two open disclosures must close before Phase 0 exit — the D-001
locale ruling **and** the D4 branch-topology deviation (HANDOFF §3 L35). R2 covers D-001 (OQ-5,
`:212`) and `qolohnofwe` (OQ-6), but the D4 deviation disclosure is only implicit in the
branch-state row ("one commit behind — see R2 risk", `:53`) and is not an explicit open question.

---

## Bottom line

`phase-plan-r2.md` is a strong revision and **fully resolves the two R2 reviews and the P1
evidence audit**. It is **not approvable as final** because (a) it was authored before the R7
review and does not resolve R7 #5 (Phase 5 "approximate" contradiction — the only genuine internal
logic defect remaining) and R7 #7 (Phase 6 "19 root files" stale count), and (b) the R7 #4
per-phase acceptance criteria are only partly reflected in the R2 body. Items B1 and B3 are the
substantive blockers; B2/B4 are correctness/consistency fixes that can ride along.

## Blockers / decisions for the supervisor

1. Apply an R3 (or patch R2) to (i) remove/qualify the Phase 5 "approximate" wording against the
   "never approximate" parity rule, and (ii) restate Phase 6's root-sprawl motivation against the
   post-D-006 10-file root.
2. Decide whether per-phase acceptance criteria must be inlined into the R2 body or may stay in
   the five `phase*-*.md` detail files; if the latter, R2 should say so explicitly.
3. (Non-blocking) Surface the D4 branch-topology deviation as a named open disclosure, and
   confirm `phase-plan.md` (R1) is correctly treated as a frozen pre-action snapshot.
