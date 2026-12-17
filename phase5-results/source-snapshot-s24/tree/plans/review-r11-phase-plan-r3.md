VERDICT: CHANGES_REQUESTED

# R11 - Review of plans/phase-plan-r3.md against plans/review-r9-phase-plan-r2.md (2026-12-11, session 4)

Reviewer: 0c36df37 (crowllm/claude-sonnet-5-5). Static review only. No source edit, remote host, benchmark, commit or push. Only this file was written.

## 0. Files reviewed

| File | Bytes | sha256 |
|---|---|---|
| plans/phase-plan-r3.md (342 lines, mtime 19:03:38) | 40269 | 51bb3efa677dc31dcf907698719d14901c209b166551db702e3716f5d33c6fe7 |
| plans/review-r9-phase-plan-r2.md (104 lines, mtime 19:00:02) | 6815 | b9a65ea974cf1a69b5dd413381be70db94afb29a715418a9476762931bed84f1 |

Provenance note for the supervisor: the R9 file on disk is the DeepSeek V4 Pro review (verdict CHANGES_REQUESTED, findings B1-B4). It replaced the R9 I wrote earlier (14,413 B, B1-B6). R3 fixes only the on-disk B1-B4. My overwritten findings are not lost: circularity, runbook status, Phase 1 criteria, diagram, OQ-4 and Phase 5 approximate parity. Four of them remain open in R3 (section 3).

## 1. Bottom line

R3 genuinely fixes three of the four on-disk R9 findings (B1, B2, B3) and half of B4. It adds per-phase checklists, which are mostly usable. Phases 1-6 are still labelled INFERRED and unapproved. It still has four defects, two of them new in the rewrite or in its claims: (1) Phase 0 and Phase 1 both own the E6 runs and edge 1 is circular; (2) R3 states the E6 runbook is reviewed APPROVED; (3) the diagram is not derived from the edge list, although R3 says it is; (4) OQ-4 contains a false fact. The state pointer and OQ-8 are also wrong against the live repo.

## 2. R9 B1-B4: genuinely fixed?

| R9 item | Result | Evidence |
|---|---|---|
| B1 Phase 5 "approximate" vs "never approximate" | FIXED | phase-plan-r3.md L209 (rule adopted as binding, old wording quoted as removed), L216 exit "zero divergent code paths shipped", L221 byte-identical sign-off, L225 note superseding the detail file. grep for "approximate" in r3 returns only these self-references and L338 (Appendix B). Two nits in NB1 and NB4. |
| B2 Phase 6 "19 root .md files" stale | FIXED | L231 restates against post-D-006 reality: 10 at R9 time, 11 live. Verified live: `ls -1 *.md` = 11 (memdio-issues.md is untracked, `git status` shows ?? memdio-issues.md). L239-246 checklist targets plans/ sprawl, not root. L246 marks the detail file's section 2.1 as pre-D-006 history. |
| B3 per-phase acceptance criteria | FIXED, usable with caveats | Checklists exist for Phases 0-6 (L79, L116, L142, L170, L196, L218, L239), each citing its detail file. The R7 criteria R9 named are present: Phase 2 Rust-CI non-regression and no skipped/xfail masking (Phase 2 checklist), Phase 3 link audit and per-target MEMDIO_USE_RUST=1 smoke (L170 block), Phase 4 proxy:false both sides and no-local-benchmarks (L196 block), Phase 5 full verify loop at MSRV 1.79.0 (L218 block; live `memdio-rs/rust-toolchain.toml` L13 = 1.79.0). Caveats in B1 and NB3. |
| B4 D4 topology open question | PARTLY | OQ-8 exists (L293) and is referenced at L57, L67, L77, L85. But it misstates the record, see B5. |

## 3. BLOCKING items

**B1. Phase 0 exit and Phase 1 work both own the E6 runs; edge 1 is circular (L83-84, L95, L109-110, L118-123, L257).**
- Phase 0 checklist L83 "E complete: four E6 runs executed", L84 artifacts committed. L95 defines Phase 0 exit as "E6 four runs complete and their artifacts committed".
- Phase 1 work item 1 (L109) is "E: the four E6 gate runs", item 2 (L110) is the artifact commit; Phase 1 checklist L120-123 repeats the same run and artifact checks.
- Edge 1 (L257) makes "Phase 0 (E complete + artifacts committed)" a hard prerequisite of "Phase 1 (E6 runs)". Phase 1 cannot start until E6 is done, and E6 is a Phase 1 task. The new checklists now state the contradiction twice.
- Not on R3's stated fix list, but it is in my overwritten R9 B1 and in review-r7-phase-plan.md item 4, and the checklists make it worse.
- Fix: one owner. Either Phase 0 exit = "preparation complete and E6 authorization decisions recorded" with E6 and the artifact commit only in Phase 1, or fold E6 into Phase 0 and drop it from Phase 1. Rewrite L83-84, L95, L109-110, L257 and the diagram to match.

**B2. R3 states the E6 runbook is reviewed APPROVED; later reviews say otherwise (L50, L65, and Phase 0 "HIGH" at L36/L45).**
- L50: "Preparation layer COMPLETE ... independently reviewed". L65: "runbook reviewed APPROVED" citing `e6-review-20261211.md`.
- plans/review-e6-runbook.md (17:44) is CHANGES_REQUESTED with CR-1..CR-3 blocking. `status.md` L241 records the fix as in progress and L272 as addressed. `plans/review-r10-fixes.md` (18:55, overall CHANGES_REQUESTED) re-reviews those fixes against run_bench.py. The runbook was edited after all of these: 26,340 B at 18:59:15 vs 21,339 B at 17:44 (mtime check). I did not isolate R10's part (b) verdict; it is covered by that file.
- Phase 1 entry (L113) and criteria depend on "the runbook pass criteria", so a false APPROVED claim affects an execution gate.
- Fix: say "E6 runbook revised after CHANGES_REQUESTED; re-review pending (see review-r10-fixes.md)". Take it out of the "COMPLETE" layer. Qualify the Phase 0 HIGH rating.

**B3. The ASCII diagram is not derived from the edge list, although R3 says it is (L251, L318, L327, diagram L268-278 vs edges L257-265).**
- The diagram draws a "(early-start option)" line from Phase 4 into Phase 5 (L276). The edge list has no Phase 4 -> Phase 5 edge; edge 7 (L263) is Phase 2 CI green or early-start on two targets.
- Edge 6 (L262) makes Phase 4 hard-dependent on "E6 complete + OQ-2 ruled"; the diagram hangs Phase 4 under the release cut column.
- Appendix A (L318, L327) re-asserts "diagram derived from it". This was the point of R2 item 5 and detailed B1.
- Fix: redraw from the list. Either add a justified Phase 4 -> Phase 5 edge to the list or remove the line from the diagram; hang Phase 4 off "E6 complete + OQ-2", not the release cut.

**B4. OQ-4, a user-facing decision, contains a false fact (L300).**
- "cp314-macOS exists only as a CI artifact". `macos-ci-run-result.md` L6-7 and L46-49 show macOS legs ran Python 3.13 and Ubuntu legs 3.14, giving `memdio_rs-0.1.0-cp314-cp314-manylinux_2_34_x86_64.whl`. No cp314 macOS wheel exists in that run; `dev-result.md` does not mention cp314.
- R3 contradicts itself: its own Phase 0 CI row (L55) says wheel legs exercised only macOS 3.13 + Ubuntu 3.14.
- Fix: "CI built a cp313 macOS and a cp314 manylinux wheel (artifacts, not archived)". Drop "cp314-macOS".

**B5. OQ-8 misstates the record and adds a spurious Phase 0 exit gate (L77, L85, L293, Appendix B L341).**
- HANDOFF-2026-12-11-supervisor-restart.md L41: "D4 deviation (disclosed and ACCEPTED by the user) ... User said: leave 62096dd as-is, do not reset." R3 cites L35 (the git-state block) and never says the user accepted.
- L77 puts OQ-8 under "remaining before Phase 0 can exit, blocked on user" and L85 makes it a Phase 0 exit checkbox, and L285-293 lists it as execution-blocking. Nothing in E6 depends on it.
- Fix: record it as ACCEPTED (cite HANDOFF L41), reduce OQ-8 to "confirm the user's acceptance stands" or drop it, and remove it from the Phase 0 exit checklist and the execution-blocking list. This is the fix for R9 B4, so it should be right.

**B6. The state pointer contradicts live files (L10).**
- "decisions.md ... D-001...D-005 recorded; a gate-contract entry is tracked as a still-missing ruling-register item". Live `decisions.md` (18:46, 4,629 B) has D-001 to D-008; D-007 is exactly the E6 gate-contract entry (OPEN, user ruling required). `backlog.md` is 6,196 B, not 5,221 B.
- R3 never cites D-007, although OQ-2 (L285-293) is that decision.
- Fix: drop byte counts, say "see decisions.md D-001, D-007", and cite D-007 in OQ-2 and Phase 1 step 0.

## 4. Non-blocking items

| # | Item | Where | Note |
|---|---|---|---|
| NB1 | Parity rule cite wrong | L29, L209 | Rule is `rust-ai-tooling.md` L6, not L4 (L4 is blank). |
| NB2 | `ci.yml` cites wrong | L91, L139 | Python matrix is L13 (L11 is fail-fast); the install line is L24 (L18 is not it). Inherited from R2 and not fixed. |
| NB3 | Phase 1 checklist incomplete vs harness | L116-124 | No exit code 2 / missing-report = failure, no cleanup verification (Agent37 DELETE then GET 404, Mac $WORK removed). `phase1-gate-execution.md` carries these (checked in my earlier R9; it also has tolerance 0.25). Add one line "also satisfy phase1-gate-execution.md sections on exit 2 and cleanup". |
| NB4 | Detail file still contradicts rule | `plans/phase5-parity.md` L32, L136 | "Approximate Parity Documentation" remains. R3 only footnotes it (L225). A P-task reading the detail file first sees the old design. Needs a banner in that file, supervisor's call. |
| NB5 | Phase 4 and 6 criteria are loose | L196-L202, L239-L246 | "consolidated (or explicitly indexed)" and "zero stale pins in any shipped doc" are unbounded; define the set of shipped docs. |
| NB6 | Phase 0 confidence "HIGH" | L36, L45 | Should be qualified after B2. |
| NB7 | Edge 9 vs OQ-7 | L265, L291 | Phase 6 hard-requires "Phase 1 released", but OQ-7 asks whether release is in scope at all. Add "or release scope declined". |

## 5. Phases 1-6 INFERRED / unapproved

Confirmed. L7 "Phases 1-6 remain INFERRED and unapproved"; L36 confidence policy; each phase carries a Confidence line (L103 Phase 1 MEDIUM, L132 Phase 2 MEDIUM-HIGH, L156 Phase 3 MEDIUM, L185 Phase 4 MEDIUM-LOW, L209 Phase 5 LOW, L231 Phase 6 LOW). OQ-1 (L295+) keeps the roadmap itself unconfirmed. No regression here.

## 6. Verified correct (no change needed)

- Branch row: `phase0-commit` = `phase0-ci-verify` = 62096dd, origin 6f7ba48, main c1c4848 (matches HANDOFF §3).
- OQ count is nine (5 execution-blocking + OQ-1/2b/3/4).
- Non-actions statement (L304-306): no source was changed by the revision (mtimes on r2, runbook and ledgers predate r3 except the runbook's own prior edit).
- Appendix B maps R9 B1-B4 faithfully to the edits made.

## 7. Not verified

Remote hosts, CI run contents beyond the recorded result files, R10 part (b) verdict in isolation, and whether the latest runbook (26,340 B) satisfies CR-1..CR-3 (R10 covers that).

## 8. Required to reach APPROVED

Fix B1-B6 (B1-B4 are the substantive ones), then re-review. NB items can ride along. The plan stays unapproved by the user regardless.
