# memdio — Phase 0–6 Plan, Revision 5 (R5)

> ## R5 changelog (status corrections only)
> R5 copies R4 verbatim except for the stale status claims below, each verified during R5 authoring against `decisions.md` (USER RULINGS, D-009, RELEASE CUT approval), `status.md` §12–18, the cited review files, and live local git refs:
> 1. **E6: "NOT STARTED / HELD" → COMPLETE, 4/4 runs independently ACCEPTED under the ratified E3=B contract (D-007).** Corrected: the Phase 0 E6 row, the "no E6 runs have started" exit clause, the execution-layer bullet, and Phase 1's execution status (runs at HEAD `62096dd` under the runbook HEAD-pin waiver; evidence commit `336714b`). Raw harness results stay exit 1 / `gate.passed == false`; acceptance is the separate two-level E3=B verdict — nothing exit-1'd is labelled PASS.
> 2. **Phase 1 release cut: pending → DONE and PUSHED (`v0.2.0`).** Corrected: the branch-state row (`phase0-commit` = `origin/phase0-commit` = `origin/phase0-ci-verify` = `b2467ac`; local `phase0-ci-verify` one ahead at `3a98779` — D-010 docs-only, unpushed; `main` = `c1c4848` untouched), the "no tag cut, no push, no publication" status clauses, Phase 1 step 3 / checklist status, and OQ-7 (authorized by the recorded 2026-12-11 "go": annotated tag pushed, GitHub Release published with 12 assets, no PyPI). The per-act authorization rule itself is kept intact.
> 3. **Phase 0 exit: incomplete → COMPLETE.** Corrected: "TWO RULINGS OUTSTANDING" (D-001 CLOSED by USER: ACCEPTED; D-007 CLOSED by USER: RATIFIED), the remains-table and exit checklist (all items resolved, including D-009 E6 authorization and OQ-6), the E3/E5 rows' "awaiting ruling" clauses, the state pointer ("D-007 OPEN"; register now D-001…D-010), and the hard-edge clause "pending the D-001 validity ruling".
> 4. **Runbook re-review: PENDING → RESOLVED (APPROVED 2/2).** Corrected everywhere "re-review pending" appeared (source table, confidence policy, Phase 0 header/completion layer, E6 row, exit checklist, Phase 1 confidence/step 0/checklist, open-question entry): `review-r13a-e6-runbook-final.md` and `review-r13b-e6-runbook-final.md` both APPROVED (2026-12-11).
> Revision mechanics also updated: title/Status/Supersedes/Revises-against lines, "Explicit non-actions" (exactly one file written: `plans/phase-plan-r5.md`), and a history note above Appendix A. **Everything else is R4 verbatim** — all INFERRED confidence tags, the unapproved-document caveat, per-action authorization rules, Phases 2–6, the edge list/diagram, and Appendices A–B (kept as the historical R4 record).

**Status:** R5 status-correction revision of R4. Planning only. Nothing was committed, pushed, tagged, or run on any remote host in producing this revision; the E6 runs, evidence commits and `v0.2.0` release cut it records were executed earlier under separate explicit user authorization (D-009; the release-cut "go" in `decisions.md`).
**Supersedes:** `plans/phase-plan-r4.md` (kept untouched; R5 corrects only its stale status claims — see the R5 changelog above). `plans/phase-plan-r3.md` (R11 confirmed R3 fixed the on-disk R9 B1–B3 and half of B4 — see Appendix A), `plans/phase-plan-r2.md` and `plans/phase-plan.md` (R1) remain frozen, superseded history (R1 = pre-action snapshot).
**Revises against:** `plans/review-r11-phase-plan-r3.md` (CHANGES_REQUESTED, 6 blocking findings B1–B6, 7 non-blocking NB1–NB7). Every blocking finding is fixed in R4; the non-blocking items are fixed where cheap and explicitly listed where deferred. Mapping in Appendix B. R5 revises against live state only (no new review): the `decisions.md` USER RULINGS / D-009 / RELEASE CUT blocks, `status.md` §12–18, `plans/review-r13a-e6-runbook-final.md`, `plans/review-r13b-e6-runbook-final.md`, and live git refs.
**Supervisor ruling carried (from R9 B3):** per-phase acceptance criteria are inlined as **short checklists** (one per phase) **and** each phase cites its detail file, which carries the full criteria. No long prose is duplicated.
**Reviewed by:** the two R2 reviews, the P1 evidence audit, R7, R9, R11. The plan was **APPROVED by the USER on 2026-12-11** — `decisions.md:63` (USER RULINGS, session 4): "Phases 1-6 — APPROVED by USER as written in `plans/phase-plan-r4.md`"; R5 copies R4 verbatim except the status corrections in its changelog above, so that approval covers this revision's phase content as well; the former "remains unapproved" status line was stale and was reconciled 2026-12-21 (task s44, status wording only). **Phases 1–6 remain INFERRED where marked; approved as written.**

> ### State pointer (updated for R4; resolves R11 B6)
> The state files keep moving: `decisions.md` now records **D-001 through D-010** plus the USER RULINGS and RELEASE CUT approval blocks — **D-007 is the E6 gate-contract decision** (E3=B rescope vs frozen harness; **CLOSED by USER: RATIFIED** — the two-level acceptance rule; this is the register entry for OQ-2 below), **D-001 is CLOSED by USER: ACCEPTED**, D-008 records session-4 worker recycling, **D-009 records the USER authorization of E6 execution**, and D-010 the Claude-docs removal. `backlog.md` is current at repo root (size churns; do not trust a byte count quoted in any plan). Read this plan together with the session-4 blocks of `status.md`, `decisions.md` (D-001, D-007) and `backlog.md` — not with any stale size or D-number claims in earlier revisions.

---

## How this document was built, and how much to trust it

Sources read (all in-repo):

| Source | Used for |
|---|---|
| `.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md` §3–§8 | post-action branch/ground truth; **L41: D4 deviation "disclosed and ACCEPTED by the user … leave `62096dd` as-is, do not reset"**; hard authorization rules |
| `.cao-tasks/20261205-phase0-resume/gate-ledger-recheck-20261211.md` | E1–E6 per-gate truth, stale-claim count |
| `status.md` (session-3/4 sections), `decisions.md` (D-001…D-008, **D-007**), `backlog.md` | current state, D-001, D-003, D-007, what is held |
| `.cao-tasks/20261205-phase0-resume/e3-decision-request.md`, `rebuild-readiness-checklist.md`, `final-release-state-audit.md` | E3 = B semantics |
| `.cao-tasks/20261205-phase0-resume/e4-execution-result.md`, `dev-result.md` | wheel evidence (cp311 Linux and cp312 macOS validated; cp312/cp313 Linux unverified) |
| `.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md` (L6–7, L46–49), `ci-status-20261211.md`, `local-test-gate-20261211.md` | CI job-level truth: **macOS legs ran 3.13, Ubuntu legs 3.14 (`cp314-manylinux` wheel built); no cp314 macOS wheel exists**; pytest subset size, collection errors |
| `.cao-tasks/20261205-phase0-resume/e5-preflight-runbook.md`, `postfix-preflight-mac.txt` | E5 HEAD-pin drift, GREEN 18/18 with locale disclosure |
| `.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md`, `e6-gate-run-checklist-draft.md`, `e6-review-20261211.md`, `plans/review-e6-runbook.md` (CHANGES_REQUESTED), `plans/review-r10-fixes.md` (CHANGES_REQUESTED), `plans/review-r13a-e6-runbook-final.md` / `plans/review-r13b-e6-runbook-final.md` (both APPROVED) | E6 prerequisites, artifacts, pass criteria; **runbook revised after CHANGES_REQUESTED; final re-review RESOLVED — r13a/r13b both APPROVED (R5)** |
| `pyproject.toml`, `.github/workflows/ci.yml` (matrix L13; install `.[search,dev]` L24), `.github/workflows/rust.yml`, `memdio-rs/bench/run_bench.py`, `memdio/mcp/server.py`, `memdio_rs/_loader.py` | root-cause facts behind Phases 2–4 (read-only) |
| `rust-ai-tooling.md` (**L6**, parity rule) | Phase 5 grounding — **"ports are parity-verified (byte-identical where the Python defines the format), never approximate"** — adopted as binding (R9 B1) |
| `decisions.md` D-006 + live `ls -1 *.md` | post-archival root-`.md` state for Phase 6 motivation (R9 B2) |
| `docs/history/memdio-complete-plan.md`, `docs/history/progress-checklist.md` | **disambiguation only — see warning below** |
| Phase detail files: `phase0-risk-register.md`, `phase1-gate-execution.md`, `phase2-python-ci.md`, `phase3-wheel-matrix.md`, `phase4-bench-parity.md`, `phase5-parity.md`, `phase6-ops-docs.md` | per-phase expansion **and the authoritative home of the full acceptance criteria** |
| `plans/review-r9-phase-plan-r2.md`, `plans/review-r11-phase-plan-r3.md` | the R4 fixes |

**Confidence policy (Phase 0 HIGH, qualified per R11 B2/NB6).**
Phase 0's *preparation* is HIGH confidence: written down, audited, independently reviewed, verified against live git metadata. **Qualification (resolved in R5):** the E6 runbook was revised after CHANGES_REQUESTED (`review-e6-runbook.md`, CR-1..CR-3 blocking; `review-r10-fixes.md`, overall CHANGES_REQUESTED); the final re-review has since **passed — `review-r13a-e6-runbook-final.md` and `review-r13b-e6-runbook-final.md` both APPROVED (2026-12-11)** — so the former pending-review caveat is lifted and runbook-dependent claims rest on the APPROVED re-review. Phases 1–6 are **INFERRED** and **unapproved**: no authoritative Phase 1–6 specification for this engagement exists in the repository. Each inferred phase carries its own confidence tag and motivating evidence. Nothing marked INFERRED is scope until the user confirms it — and every phase that touches remote hosts, deletion, commits, tags, or publication additionally requires per-action user authorization regardless of plan approval.

> ### ⚠ Disambiguation warning (kept verbatim from R1)
> `docs/history/memdio-complete-plan.md` has its own "Phase 1 / 2 / 3" headings — *Core Engine with Hardware Adaptation (Weeks 1-4)*, *Delta Updates & Versioned Indexing (Weeks 5-6)*, *Production Features (Weeks 7-8)*. That is a different, historical product roadmap, and `docs/history/progress-checklist.md` has a third numbering (MVP / Enhanced / Production Ready). **Neither is the Phase 0–6 plan for this engagement.** They were deliberately not merged in, because doing so would silently change scope. All Phase 1–6 content here is derived from open seams in the Phase 0 evidence, not from those documents.

---

## Phase ownership (restructured to kill the R11 B1 circularity — read this first)

**E6 belongs to exactly one phase: Phase 1.** R3 had Phase 0's exit criteria own the E6 runs while Phase 1 also owned them, and edge 1 made Phase 1 wait on E6 — circular. In R4:

- **Phase 0 = preparation and decision-completeness.** Its exit requires that every decision E6 depends on is ruled and recorded (OQ-5, OQ-2/D-007) and that the authorization to run E6 exists — **not** that E6 has run.
- **Phase 1 = execution of E6 and the separately authorized release cut.** The four runs, the artifact commit, and the release acts all live here.

---

# Phase 0 — Release-readiness preparation

**Confidence: HIGH for preparation; the former runbook-review caveat is resolved (final re-review APPROVED — see above).**

**Completion (two layers; R1's "~95%" figure is retired):**

- **Preparation layer — COMPLETE** for the fixes, freezes, reviews and hashes; **the former caveat is resolved (R5):** the E6 runbook was revised-after-CHANGES_REQUESTED and its final re-review is now APPROVED (`review-r13a/b`) — see the E6 row.
- **Decision layer — COMPLETE (R5): both rulings recorded.** D-001 (OQ-5) CLOSED by USER: ACCEPTED; the E3=B gate contract (OQ-2 / D-007) CLOSED by USER: RATIFIED (two-level acceptance rule). Phase 0 exit required these ruled and recorded, not E6 executed — **Phase 0 exit is now complete.**
- **Execution layer — moved out of Phase 0.** The four E6 runs and their artifact commit are Phase 1 work (see Phase ownership above). **Executed and complete (R5) — see Phase 1.**

## What is actually done (post-action reality; verified during R2/R9/R11 review; status rows updated for R5)

| Item | State | Evidence |
|---|---|---|
| Branch state (R5) | `phase0-commit` = **`b2467ac`** = `origin/phase0-commit`; `origin/phase0-ci-verify` = **`b2467ac`** (both pushed `6f7ba48 → b2467ac` under the release-cut authorization); local `phase0-ci-verify` = `3a98779` (one ahead — D-010 docs-only commit, **not pushed**); `main` = `c1c4848` (untouched). At R4 authoring the tips were `62096dd` with `origin` one commit behind. The D4 branch-topology deviation was **disclosed and ACCEPTED by the user**: "leave `62096dd` as-is, do not reset" (HANDOFF §3 L41, cited verbatim; resolves R11 B5) | HANDOFF §3, L38–41; `decisions.md` RELEASE CUT block; live git checks (R5) |
| Rust CI | **12/12 jobs green at `6f7ba48`**, but the job-level record shows the wheel legs exercised only **macOS 3.13 + Ubuntu 3.14** — producing a cp313 macOS wheel and a **cp314-cp314-manylinux** wheel; **no cp314 macOS wheel exists** (R11 B4). So "cargo test 3.11–3.14 + wheel matrix ubuntu/macos × 3.11–3.14" is **NOT** demonstrated (see E2 row) | `macos-ci-run-result.md` L6–7, L46–49 (run 48561980378) |
| Local tests | pytest **45/45 — a two-file subset** (`test_multichannel.py`, `test_reedsolo_dependency.py` of 31 test files; full suite cannot even collect in CI: 8 collection errors). Cargo **43/43**, with the disclosure that the first run failed to compile for an unverified cause and the retry passed | `local-test-gate-20261211.md` L3, L5; `ci-status-20261211.md` L18–21 |
| Gate E1 | SATISFIED | `cargo-portability-fix-review-3.md` APPROVED + live CI corroboration |
| Gate E2 | SATISFIED (with matrix caveat above) | `cargo-workflow-feedback-review.md` APPROVED |
| Gate E3 | **RECORDED = B** — the ≥1.3× semantic speedup gate is deferred out of Phase 0 and is **not a blocking gate for this release** (user-quoted wording). The bench harness still hard-codes `REQUIRED_SPEEDUP = 1.3` and will FAIL below it — the reconciliation fork was OQ-2 / **decisions.md D-007** — **resolved (R5): D-007 CLOSED by USER, RATIFIED** (E3=B two-level rule: raw harness contract preserved; acceptance only on exit 1 with a written report, all correctness checks true, `semantic.python.proxy == false`, failures limited to the two deferred Rust-semantic items) | `e3-decision-request.md` L33; `run_bench.py` L76/L798–804; D-007 ruling (`decisions.md` USER RULINGS) |
| Gate E4 | COMPLETE — 3 wheels rebuilt and re-hashed byte-exact (cp311-manylinux, cp312-macosx, pure py3), SHA256s in `postfix-SOURCE_HASHES.txt`; whether that ledger was updated after action C is **not evidenced** (tracked as an open verification item) | `e4-execution-result.md` L13–17 |
| Gate E5 | **DONE** — action D executed it: GREEN 18/18 on both hosts (Mac run 2 authoritative). **Caveats:** (a) run 1 failed BOX 3.1(c) on a macOS locale `sort` collation deviation; run 2 used `LC_ALL=C sort` in that one pipeline — this is decision **D-001 — CLOSED by USER: ACCEPTED (OQ-5 resolved, R5)**; run 2 is an acceptable GREEN and E5 stands GREEN 18/18 both hosts; (b) the E5 runbook pins HEAD `6f7ba48` while live HEAD is `62096dd`; D4 touched only `.gitignore` (verified `git show --stat 62096dd`), so the frozen-path MD5s are unaffected, but any re-run hits the HEAD fail-condition as written and needs a re-freeze or explicit user waiver | `postfix-preflight-mac.txt` header; D-001; `e5-preflight-runbook.md` L124, L191 |
| Gate E6 | **COMPLETE — 4/4 runs executed and independently ACCEPTED (R5).** All four runs (`{mac,a37} × {short,long}`) executed on the remote hosts under D-009 authorization at HEAD `62096dd` (HEAD-pin waiver applied per runbook). Raw harness verdicts preserved (exit 1, `gate.passed == false`, failures limited to the two deferred Rust-semantic items) and **accepted under the ratified E3=B two-level rule (D-007)** — nothing exit-1'd labelled PASS. Staging integrity 18/18 gated-path MD5 + 3/3 wheel SHA256 MATCH; 12 archive files verified; Mac artifacts recovered via re-run with disclosure (`status.md` §15–16). Reviewer A APPROVED both legs (`e6-verify-mac.md`, `e6-verify-a37.md`); independent record audit final addendum **ACCEPTED — the 4/4 E3=B acceptance stands** (`e6-verify-completion.md`; `status.md` §17). Artifacts + provenance committed as `336714b`. **Runbook re-review RESOLVED: `review-r13a-e6-runbook-final.md` / `review-r13b-e6-runbook-final.md` both APPROVED** — the R11 B2 withdrawal of the earlier false "reviewed APPROVED" claim stands as history; the runbook is now genuinely APPROVED | `e6-execution-result.md`; `plans/e6-verify-mac.md`, `plans/e6-verify-a37.md`, `plans/e6-verify-completion.md` (final addendum); `plans/e6-staging-integrity.md`; `review-r13a/b`; `status.md` §12–17; `decisions.md` D-007/D-009 |
| D5 duplicates | **DONE** — 3 byte-identical root files deleted under authorization; task-dir copies retained | HANDOFF §4 L44; `status.md` |
| D4 `.gitignore` | **DONE** — committed as `62096dd` (`.gitignore` only, 22 insertions); the branch-topology deviation is **user-ACCEPTED** (HANDOFF L41, quoted above — not an open exit gate) | HANDOFF §4 L45; §3 L41 |
| C build-tree MD5 | **DONE** — `e4-a37-buildtree-md5.md` captured, 14/14, rust.yml MD5 match | HANDOFF §4 L46 |
| Auth packet | updated draft written + reviewed APPROVED | `auth-packet-update-draft-20261211.md` |

## Phase 0 exit — COMPLETE (R5 status correction; decision-completeness only — E6 execution is Phase 1)

Nothing remains: every former blocker is resolved and recorded. The table is kept as the resolution record.

| # | Item | Resolution (R5) |
|---|---|---|
| 1 | **OQ-5: D-001 ruling** — Mac E5 run-2 validity | **CLOSED by USER: ACCEPTED** — run 2 is an acceptable GREEN; E5 stands GREEN 18/18 both hosts (`decisions.md` USER RULINGS, 2026-12-11) |
| 2 | **OQ-2: E3=B vs `run_bench.py` gate contract (D-007)** — the acceptance rule for E6 | **CLOSED by USER: RATIFIED** — E3=B two-level rule (raw harness contract preserved; acceptance only on exit 1 with a written report, all correctness checks true, `semantic.python.proxy == false`, failures limited to the two deferred Rust-semantic items) |
| 3 | **E6 authorization + runbook re-review** — the go/no-go decision and the re-review | **D-009: E6 execution AUTHORIZED by USER** ("ok go", 2026-12-11); re-review **APPROVED 2/2** (`review-r13a-e6-runbook-final.md`, `review-r13b-e6-runbook-final.md`; `status.md` §12) |
| 4 | The `qolohnofwe` deletion ruling (OQ-6) and the unpushed-commit/publication-scope questions (OQ-7) — Phase 1 inputs | **OQ-6: APPROVED by USER** — executed check found the instance already gone (GET 404, list empty; nothing deleted by us). **OQ-7: resolved by the release-cut "go"** — push/tag/release authorized exactly as recommended and executed (see Phase 1). The per-act authorization rule remains standing |

**Acceptance criteria (Phase 0 exit checklist — decisions and readiness only; all met, R5):**

- [x] OQ-5 (D-001 locale ruling) decided and recorded in `decisions.md` — CLOSED: ACCEPTED.
- [x] OQ-2 / **D-007** (E3=B vs `run_bench.py` gate contract) decided and recorded in `decisions.md` — CLOSED: RATIFIED.
- [x] E6 runbook re-review resolved — runbook APPROVED (`review-r13a/b`, closing the `review-r10-fixes.md` findings).
- [x] E6 authorization granted (user go) — D-009.
- [x] D-001/D-007 rulings propagated into the Phase 1 run parameters (tolerance, acceptance rule) before the first run — runbook CR-1 two-level rule; `MEMDIO_ACCURACY_TOLERANCE=0.25` explicit every run (`e6-execution-result.md`; `e6-verify-completion.md`).
- [x] Phase 0 itself performed no tag cut, push, publication or E6 runs — those are Phase 1 work, executed later under separate authorization (now done: `v0.2.0`; see Phase 1). The Phase 0 scope rule stands.
- Full prerequisite detail (P1–P8, env rules, artifact names): `phase1-gate-execution.md`; risk detail: `phase0-risk-register.md`.

## Known red that is NOT a gate failure (kept from R1, cause corrected per B2)

Python CI (pytest) is red at tip on both phase0 branches and on `main` — pre-existing. **Root cause, corrected:** the `openai` / `python-dotenv` declarations **exist** in `pyproject.toml` (`llm` and `benchmark` extras, L38/L51–52); CI installs only `.[search,dev]` (`ci.yml` **L24**), so the modules are missing **from the CI environment**, and the failing imports live in benchmark scripts pulled in by tests. Separately, `Server.list_tools` raises AttributeError (decorator exists at `memdio/mcp/server.py` L46 — smells like mcp-version API drift). This must not be conflated with the green Rust workflow. It is Phase 2 material (OQ-3 asks whether to pull it forward).

## Phase 0 exit criteria (decision-completeness; no E6 circularity)

Phase 0 exits when **every decision and authorization E6 depends on is ruled and recorded** (OQ-5, OQ-2/D-007, E6 authorization, runbook re-review resolved) and the preparation artifacts stand as verified above. **Phase 0 exit does NOT include running E6 or committing its artifacts** — that is Phase 1, by construction (R11 B1). No tag cut, no push, no publication belongs to Phase 0 (the hard rule requires explicit authorization for tag/push/release regardless). **Status (R5): MET — Phase 0 exit is complete** (rulings recorded, re-review APPROVED, D-009 authorization). The tag/push/publication acts happened in Phase 1 under their own recorded authorization, not in Phase 0.

**Hard edges carried from R1, still true:** E6 (in Phase 1) requires E5 GREEN (met; the D-001 validity ruling is CLOSED: ACCEPTED) plus its own authorization (granted — D-009). Destructive and remote actions are user-authorized only — never inferred.

---

# Phase 1 — Gate execution (E6) and the separately authorized release cut

**Status (R5): COMPLETE.** E6 4/4 executed and independently ACCEPTED under the ratified E3=B contract (D-007); artifacts + provenance committed (`336714b`); release cut executed under the 2026-12-11 USER "go" (`decisions.md` RELEASE CUT block; `status.md` §18): plans commit `b2467ac`, both phase0 branches pushed `6f7ba48 → b2467ac`, annotated tag **`v0.2.0`** at `b2467ac` pushed, GitHub Release published (12 assets: 3 wheels + 4 JSON + 4 MD gate reports + provenance), **no PyPI**, no `main` promotion (`c1c4848` untouched), Python CI red disclosed.

**Confidence: INFERRED — MEDIUM.** Motivated by the executed five-action chain, the E6 runbook (revised; final re-review APPROVED — `review-r13a/b`), `release-handoff-review*.md`, and the R11 finding that Phase 0/Phase 1 must not both own E6.

**Single-owner E6 (R11 B1):** the four E6 gate runs and their artifact commit live **only** in this phase. Phase 0's exit gates the *decisions* (OQ-5, OQ-2/D-007) and the *authorization*; Phase 1 gates the *execution*.

**Work:**
0. **Pre-run gate check:** confirm OQ-5 (D-001) and OQ-2 (**D-007**) rulings are recorded; confirm the E6 runbook re-review (`review-r10-fixes.md` findings) is resolved; confirm E6 authorization exists. Do not start otherwise. **Done (R5):** rulings recorded; re-review APPROVED (`review-r13a/b`); D-009 authorization exists.
1. **E:** the four E6 gate runs on remote hosts only, per `phase1-gate-execution.md` (prerequisites P1–P8; four artifact pairs; pass = exit 0 **and** `gate.passed == true`, with `MEMDIO_ACCURACY_TOLERANCE=0.25` set explicitly for every run; apply the acceptance rule as ruled by OQ-2). **Done (R5):** four runs executed remotely; judged under the ratified OQ-2/D-007 two-level rule — raw exit 1 preserved, 4/4 ACCEPTED (see the Phase 0 E6 row).
2. **Artifact commit:** commit the four artifact pairs with SHA256s. **Done (R5):** committed as `336714b` with SHA256s.
3. **Release cut — separately authorized, and split into individually gated public acts:** tag, wheel publication with recorded SHA256/size, release notes stating exactly what was measured and what was not. No tag, push, or publish happens without explicit per-act authorization (HANDOFF §8). OQ-7 is resolved (R5): the release scope was authorized by the recorded "go" and executed — tag `v0.2.0` pushed, GitHub Release published, no PyPI. The per-act authorization rule remains standing for any future public act.

**Entry:** Phase 0 exit conditions met (OQ-5 ruled; OQ-2/D-007 ruled; runbook re-review resolved; E6 authorized). **Met (R5).**
**Exit:** all four gate artifacts present; each judged by the runbook pass criteria **as amended by the OQ-2 ruling**; artifacts committed with SHA256s; nothing labelled PASS that exit-1'd; any release acts performed were individually authorized. **Met (R5):** artifacts judged under the ratified D-007 two-level contract; nothing exit-1'd labelled PASS; every release act covered by the recorded per-act "go".

**Acceptance criteria (Phase 1 checklist):**

- [x] OQ-2 / D-007 ruling recorded **before** the first E6 run (gate contract amended, or strict-A plan approved, or FAIL-as-evidence accepted in writing). **R5:** RATIFIED two-level rule — FAIL-as-evidence acceptance in writing (the option-(iii) path).
- [x] OQ-5 (D-001) ruling recorded before the Mac run. **R5:** CLOSED — ACCEPTED.
- [x] E6 runbook re-review resolved before the first run (not just revised). **R5:** `review-r13a/b` both APPROVED (`status.md` §12 precedes the §13–14 execution).
- [x] Four runs on remote hosts only; clean shell; `MEMDIO_ACCURACY_TOLERANCE=0.25` set explicitly every run. **R5:** verified — `tolerance_explicit == true` in every JSON (`e6-verify-completion.md`); proxy unsets attested in the host notes.
- [x] Each run: exit code 0 **and** `gate.passed == true` — under the contract as ruled by OQ-2 (FAIL artifacts accepted as evidence only if OQ-2 option (iii) was chosen). Also satisfy the `phase1-gate-execution.md` sections on **exit code 2 / missing-report = failure** and on **post-run cleanup verification** (Agent37 instance DELETE-then-GET-404; Mac `$WORK` removed). **R5 resolution:** the ratified contract took the FAIL-as-evidence path — all four runs exit 1 / `gate.passed == false` with failures limited to the two deferred Rust-semantic items, separately ACCEPTED under E3=B; no PASS relabel. No exit-2/missing-report cases. Cleanup verified: Agent37 `nmog4egvst` DELETE-then-GET-404, list empty; Mac `/tmp/e6mac` + `/tmp/e6inbox` removed (`status.md` §14).
- [x] Four `postfix-gate-{mac,a37}-{short,long}.{json,md}` pairs archived with distinct out-dirs, committed with SHA256s. **R5:** 12 archive files verified (SHA256/bytes); Mac artifacts recovered via re-run with disclosure (`status.md` §15–16); committed `336714b`.
- [x] Every release act (tag / publish / notes) individually authorized per OQ-7; nothing published otherwise. If the user declines release scope entirely (OQ-7), Phase 1 ends at step 2 and edge 9 resolves as "release scope declined". **R5:** the recorded release-cut "go" authorized exactly the executed acts (evidence commit, both pushes, annotated tag, GitHub Release, no PyPI, no `main` promotion); the decline branch was not taken.
- Full procedure (env rules, credentials via env-server, out-dir collision analysis): `phase1-gate-execution.md`; release sequencing: `release-cut-workflow.md`.

**Risks:** E6 is benchmark execution on remote machines (never local). The four single-run gate results remain **runbook-valid as descriptive evidence** and Phase 4 must not retroactively invalidate them; timing *conclusions* need the Phase 4 repeat protocol (≥5 alternating repeats, median+IQR — a sound standard, but note it originates as the plan author's methodology, not a runbook requirement).

---

# Phase 2 — Restore Python CI to green

**Confidence: INFERRED — MEDIUM-HIGH.** Motivated by an explicitly documented, reproduced red build.

**Goal:** the pure-Python path is the product's default install, yet its own CI is red while the Rust workflow is green.

**Work (cause framing corrected per B2 / review item 5):** the fix is **not** "add missing dependency declarations" — the declarations exist in `pyproject.toml` extras. The real decision is **CI-environment extras vs test-import guarding**: either install the `llm`/`benchmark` extras in the CI test env, or stop importing benchmark scripts from tests. Then fix the `Server.list_tools` API break (decorator exists at `memdio/mcp/server.py` L46; the AttributeError smells like mcp-version drift — one investigation task before estimates are meaningful). Add a regression guard so this drift is caught before release.

**Entry:** Phase 1 artifacts as baseline, or user pulls this forward (OQ-3) — the fix shape is likely one CI-extras change plus one API investigation, so pulling forward is cheap; give the user that estimate shape.
**Exit (corrected per A6/B2):** **full pytest suite green in the CI matrix (3.11–3.13, per `ci.yml` L13)** — not "45/45", which is a two-file subset figure, not the suite size. Any fix requiring commits to `main` or cross-branch pushes is **authorization-gated** per the standing rule.
**Unknown:** whether `Server.list_tools` is upstream API drift or a local bug.

**Acceptance criteria (Phase 2 checklist):**

- [ ] The CI-env-extras-vs-import-guarding decision is recorded and implemented (install line is `ci.yml` L24, `.[search,dev]`).
- [ ] **Full** pytest suite collects with **zero collection errors** (the 8 current errors are gone) and passes in the CI matrix 3.11–3.13 (`ci.yml` L13).
- [ ] No skipped/xfail markers mask the former collection errors — a green run must exercise the previously-uncollectable files.
- [ ] **Non-regression:** the Rust workflow stays fully green (12/12 at `6f7ba48` is the baseline; no job may go red or be removed to make things pass).
- [ ] `Server.list_tools` root cause investigated and fixed (upstream drift vs local bug, documented).
- [ ] Any commit to `main` or cross-branch push individually authorized.
- Detail (root-cause commands, fix approaches, guard design): `phase2-python-ci.md`.

---

# Phase 3 — Wheel/target matrix

**Confidence: INFERRED — MEDIUM.** Motivated by the E2 matrix caveat and `dev-result.md`; **target list is proposed, to confirm via OQ-4**.

**Corrected starting facts:**
- **Already built and validated (E4):** cp311-manylinux Linux (SHA256 `1becd96c…`, readelf PASS) and cp312-macosx macOS. These are **not** "UNVERIFIED" as R1 claimed — R1's limitation citation predates the E4 rebuild, and `dev-result.md` itself records the cp311 reproducibility blocker as resolved.
- **Genuinely unverified:** cp312/cp313 Linux wheels, and CI matrix coverage (only macOS-3.13 and Ubuntu-3.14 cells actually built).

**Work, split by kind:**
(a) **CI matrix expression bug-fix** — `rust.yml` already *declares* ubuntu/macos × 3.11–3.14; setup-python delivered one interpreter per OS. Fix the interpreter selection, name jobs by OS+minor, fail before building on version mismatch. This is a CI bug-fix task, not matrix expansion.
(b) **Build/verify genuinely missing targets** (proposed, pending OQ-4): cp312/cp313 Linux; decide abi3 (recommend retaining per-minor wheels; PyO3 0.26 declares no `abi3` feature — an `abi3-py311` trial is optional and must be validated if chosen).
(c) **Re-verify co-install/fallback per target** in both install orders, keeping `memdio_rs_native` a separate top-level package.

**Entry:** Phase 1 artifacts as the baseline.
**Exit:** user-approved target/ABI policy recorded; all eight CI cells evidenced at the candidate SHA; every claimed target built from frozen source with SHA256 recorded; install matrix green in both orders; graceful fallback on uninstall re-verified per target.

**Acceptance criteria (Phase 3 checklist):**

- [ ] OQ-4 answered: the release target set and ABI policy are user-approved and recorded.
- [ ] CI interpreter bug fixed: jobs named by OS+minor, observed interpreter checked against the assigned cell **before** building, exact executable passed to maturin.
- [ ] All eight wheel cells (ubuntu/macos × 3.11–3.14) evidenced at one candidate SHA with distinct artifact keys — no duplicated-interpreter cells.
- [ ] Every release wheel: built from frozen source; filename + internal `WHEEL` tags match the cell; link audit passes (readelf on Linux, nm/otool on macOS — or an auditwheel/dylib-equivalent audit) showing no libpython dependency.
- [ ] Per-target `MEMDIO_USE_RUST=1` import smoke check passes on each claimed runtime target.
- [ ] Install-order matrix (pure→native, native→pure) green on every release target; uninstall fallback re-verified; `backend()`/`using_rust()`/`fallback_reason()` assertions recorded per probe.
- [ ] SHA256SUMS manifest published alongside evidence; bytes verified after download, before install tests, before any authorized upload.
- Full procedure (SHA recording, receipt format, ECC-observation handling): `phase3-wheel-matrix.md`.

---

# Phase 4 — Benchmark and parity program (beyond the gate)

**Confidence: INFERRED — MEDIUM-LOW.** Motivated by the E6 runbook's optional artifacts and the standing no-local-benchmarks rule.

**Split into two components with different owners:**
- **Product decision (user):** does the semantic ≥1.3× claim return after E3=B, when, and measured how. The definition belongs to the OQ-2/D-007 ruling, not to this phase. If OQ-2 resolves by amending the gate contract, Phase 4's "timing/parity decoupled from gate pass/fail" becomes the description of that amended contract.
- **Measurement program (engineering):** ≥5 alternating repeats per host/workload with median+IQR; `postfix-parity-{host}.json`; reproducible from committed scripts.

**Explicit constraint:** the E6 four single runs (Phase 1) stay valid as descriptive gate evidence; the repeat protocol applies to claims made *after* the gate, not retroactively. A documented, stable definition of any speedup claim is an output of the user's OQ-2 ruling plus this program — never asserted by this plan alone.

**Entry:** E6 complete (in Phase 1) and OQ-2/D-007 ruled.
**Exit:** reports reproducible from committed scripts; no single-run timing conclusions anywhere in release notes.

**Acceptance criteria (Phase 4 checklist):**

- [ ] OQ-2/D-007 ruled: ownership of the ≥1.3× definition settled (user decision, not this phase's).
- [ ] ≥5 alternating repeats per host × workload; median + IQR reported; no single-run number presented as a timing conclusion.
- [ ] Remote hosts only — **no local benchmarks** (standing rule), and environment hygiene per the runbook (inherited proxy variables unset; network path verified `proxy:false` on both sides of any transfer).
- [ ] `postfix-parity-{host}.json` artifacts produced from committed, re-runnable scripts.
- [ ] Phase 1 gate single-run artifacts remain untouched and valid as descriptive evidence.
- Detail (harness changes, host × workload matrix, statistics): `phase4-bench-parity.md`.

---

# Phase 5 — Rust/Python parity hardening

**Confidence: INFERRED — LOW.** Motivated by the project's parity rule, adopted as binding (R9 B1): `rust-ai-tooling.md` **L6** — *"ports are parity-verified (byte-identical where the Python defines the format), **never approximate**"*. There is no "approximate parity" category in this plan: a port either matches the Python reference's outputs byte-for-byte where Python defines the format, or it is a defect to fix — and any *intentional*, justified deviation can exist only as a **recorded, user-approved exception** (a decision-register entry), never as documented approximation.

Loader symbols exist (`memdio_rs/_loader.py` L24/L110/L115); the ECC invariant is real (`tests/test_rust_extension.py` L88–94 asserts `len(ecc_encode(300 bytes)) == 364`).

**Work:** parity test harness usable by CI; coverage sweep over codecs/formats (`encode`/`decode` round-trips, ECC invariants); loader contract tests (`MEMDIO_USE_RUST=1`, `backend()`, `fallback_reason()`); fix every divergence the sweep finds; route any unavoidable deviation to the user for a recorded exception decision.

**Entry:** Phase 2 CI green on the default matrix, or — as a sequencing option the user may prefer — the harness may start earlier against the two already-validated targets (cp311 Linux, cp312 macOS) without waiting for the full wheel matrix. Flagged as a sequencing choice, not a defect.
**Exit:** parity suite green in CI on all claimed targets; **zero divergent code paths shipped**; every deviation either fixed or covered by a recorded user-approved exception.

**Acceptance criteria (Phase 5 checklist):**

- [ ] Parity suite green in CI on all claimed targets.
- [ ] **Byte-identical sign-off:** every Rust port reproduces the Python reference's outputs byte-for-byte where Python defines the format; no "approximate parity" exists anywhere in the document or the code — deviations are either fixed or individually approved by the user and recorded in the decision register.
- [ ] Full Rust verification loop green at the pinned toolchain (MSRV 1.79.0 per `rust-toolchain.toml`): `cargo check`, `cargo fmt --check`, `cargo clippy`, `cargo test`, `cargo machete`, `cargo deny`.
- [ ] Loader contract tests green (`MEMDIO_USE_RUST=1` opt-in, default fallback, `backend()`, `using_rust()`, `fallback_reason()`).
- [ ] Codec round-trip matrix and ECC invariants (e.g., `ecc_encode(300) == 364`) asserted in CI.
- Detail (harness design, ECC suite, CI integration strategy, current coverage gaps): `phase5-parity.md` — its "Approximate Parity Documentation" design item (its L32, L136) is **superseded by the never-approximate rule**; a banner should be added to that file (supervisor's call, R11 NB4).

---

# Phase 6 — Operational release and documentation consolidation

**Confidence: INFERRED — LOW.** Motivated by the 11 consolidated stale statements the gate ledger had to correct and by the planning-artifact sprawl that remains after the D-006 cleanup: D-006 already moved 9 superseded root artifacts to `docs/history/artifacts-2026-12-11/` (with `INDEX.md`). The repo root now holds only the binding/config set — **10 `.md` files at R9 verification time**; **11 live at R3 authoring time** (`memdio-issues.md` was added since; untracked). The R2 "root-level scatter" framing is obsolete as a Phase 6 driver: the remaining consolidation targets are the `plans/` review/handoff file set and the task-archive evidence, not root-`.md` cleanup.

**Work:** one authoritative release/runbook set consolidating the `plans/` review/handoff sprawl and the task-archive evidence; automated stale-claim sweep (hash/pin drift vs HEAD — with R1 itself as the first live drift instance, fixed by the R2–R4 revision chain); archived evidence index; final release state audit.
**Remote-host lifecycle automation, constrained (resolves B6 from R2):** automation may **prepare and verify only** (instance creation checks, credential-free environment verification via the env-server pattern). **Auto-deletion is prohibited** — deleting instances such as `qolohnofwe` stays a user-authorized per-action decision, consistent with this plan's own hard-edges rule. This phase does not modify that rule.

**Entry (matching edge 9):** Phase 1 ends at the release cut **or the release scope is explicitly declined** (OQ-7) — **and** Phase 5 complete.
**Exit:** a single runbook path reproduces a release from a clean checkout; no stale pins or hashes in any shipped doc.

**Acceptance criteria (Phase 6 checklist):**

- [ ] One authoritative release/runbook set exists; a single runbook path reproduces a release from a clean checkout.
- [ ] **Shipped-doc set defined before the sweep runs** (R11 NB5): the "shipped docs" are the authoritative release/runbook set plus the release notes and the `SHA256SUMS` manifest — enumerated at Phase 6 start, so "zero stale pins or hashes in any shipped doc" is checkable against a closed list, not open-ended.
- [ ] The `plans/` review/handoff sprawl is consolidated (or explicitly indexed) — no orphaned or contradictory plan-of-record references (`backlog.md` and `status.md` point at this file).
- [ ] Automated doc-drift sweep in place (hash/pin drift vs HEAD) covering the shipped-doc set; zero stale pins or hashes in it.
- [ ] Archived evidence index complete and path-accurate (includes `docs/history/artifacts-2026-12-11/INDEX.md`).
- [ ] Remote-lifecycle automation is prepare/verify-only; zero auto-delete paths; every instance deletion user-authorized per action.
- [ ] Final release-state audit written and reviewed.
- Detail (target layout, lifecycle rules, sweep mechanism, ops automation design): `phase6-ops-docs.md` — read its root-sprawl inventory (§2.1, "19 root `.md` files") as pre-D-006 history.

---

## Sequencing — authoritative edge list (single source of truth)

Edges (hard = blocking; pref = preferred order, not a gate). The diagram below is **mechanically derived** from this list — one arrow per edge, nothing more (R11 B3):

| # | From | To | Type | Justification |
|---|---|---|---|---|
| 1 | Phase 0 exit (decisions + authorization complete: OQ-5, OQ-2/D-007, runbook re-review, E6 go) | Phase 1 (E6 runs) | **hard** | Phase 0 gates decisions; Phase 1 executes — no circularity (R11 B1) |
| 2 | D-001 ruling + D-007 ruling | Phase 0 exit | **hard** | the two rulings Phase 0 must contain |
| 3 | Phase 1 (artifacts committed) | Phase 1 (release cut) | **hard** | per-act authorization rule |
| 4 | Phase 1 (tag cut) *or* user reprioritization | Phase 2 | pref | pull-forward explicitly admitted (OQ-3) |
| 5 | Phase 1 artifacts | Phase 3 | pref | baseline wheels |
| 6 | E6 complete + OQ-2/D-007 ruled | Phase 4 | **hard** | repeat protocol needs the fork resolved |
| 7 | Phase 2 CI green **or** early-start decision on 2 validated targets (cp311 Linux, cp312 macOS) | Phase 5 | pref | early-start belongs to Phase 2→5 only |
| 8 | Phase 3 targets verified | Phase 5 full sweep | pref | parity claims per target |
| 9 | Phase 1 ended at release cut **or release scope declined** (OQ-7) **and** Phase 5 complete | Phase 6 | **hard** | release-in-scope alternative per NB7 |

**No Phase 4 → Phase 5 edge exists.** The early-start option (edge 7) is the Phase 2 → Phase 5 edge only; Phase 4's relationship to Phase 5 is that both consume Phase 1's descriptive artifacts, not that one feeds the other. Phase 4 hangs off edge 6, not off the release cut.

```
   D-001 + D-007 (OQ-5/OQ-2)          [user rulings]
              │  (edge 2, hard)
              ▼
        Phase 0 exit ────(edge 1, hard: decisions + authorization complete)───► Phase 1 (E6 runs)
                                                                                  │
                                            ┌─────────────────────────────────────┤
                                            │ (edge 3, hard)                      │ (edge 6, hard:
                                            ▼                                     │  E6 + OQ-2 ruled)
                                    Phase 1 (release cut, per-act auth)           ▼
                                            │                               Phase 4 (bench program)
                          (edge 4, pref:    │
                           tag cut OR user  ├──────────► Phase 2 (Py CI)
                           reprioritization)│                  │ (edge 7, pref: CI green
                                            │                  │  OR early-start on 2 targets)
                  (edge 5, pref)            ▼                  ▼
                                    Phase 3 (matrix) ──► Phase 5 (parity)
                                          (edge 8, pref)      │
                                                              │ (edge 9, hard: release cut
                                                              │  OR scope declined + Phase 5)
                                                              ▼
                                                       Phase 6 (ops/docs)
```

Hard edges: E6 requires Phase 0 exit (D-001 ruled, D-007 ruled, runbook re-review resolved, E6 authorized). C/D-type remote and destructive actions are user-authorized only — never inferred. Tag/push/publish are individually gated.

---

## Open questions for the user (nine total — the five execution-blocking items are RESOLVED in R5; the roadmap-shaping items remain open)

**Execution-blocking:**

- **OQ-5: D-001 ruling — RESOLVED (R5): CLOSED by USER, ACCEPTED.** The question was: accept the Mac E5 run-2 GREEN (valid despite the `LC_ALL=C sort` locale change on the BOX 3.1(c) pipeline), or require re-verification without the locale change (e.g., compare sorted sets rather than raw strings)? E was held on this at R4 authoring; the USER ruling accepts run 2 as an acceptable GREEN — E5 stands GREEN 18/18 both hosts (`decisions.md` USER RULINGS).
- **OQ-2: E3=B vs the executable gate — `decisions.md` D-007** — the recorded product decision defers the ≥1.3× semantic gate out of Phase 0, but `run_bench.py` hard-fails below 1.3 and has no rescope flag, and `e3-decision-request.md` L53 says no real Rust semantic path exists. Which: (i) strict-A (build the semantic path first — unscoped), (ii) authorized gate amendment implementing B, or (iii) run E6 as-is and accept FAIL artifacts as evidence? This determines whether Phase 1 has an exit at all. **RESOLVED (R5):** register entry **D-007 — CLOSED by USER: RATIFIED**; the ruling took the option-(iii)-style path — the E3=B two-level rule preserves the raw harness contract and accepts the FAIL artifacts as evidence under the stated conditions. Phase 1 executed and exited under it (4/4 ACCEPTED).
- **OQ-6: delete the running Agent37 instance `qolohnofwe`? — RESOLVED (R5): APPROVED by USER.** The executed check found the instance already gone (`a37.py get qolohnofwe` → 404; list empty) — nothing was deleted by us; no other instances running. It was a live cost/safety item (HANDOFF §5.2/§6.2; `decisions.md`); Phase 6's lifecycle automation deliberately does not own this decision.
- **OQ-7: release-cut authorization granularity — RESOLVED (R5): release/tag/publish in scope, authorized and executed.** The USER release-cut "go" (2026-12-11) authorized exactly the executed acts — evidence commit, both branch pushes, annotated tag `v0.2.0`, GitHub Release with wheels + reports + provenance, no `main` promotion, no PyPI — executed and verified (`status.md` §18). The question was: Phase 1 step 3 bundles tag, wheel publication and release notes, and the standing rule requires explicit authorization per destructive/public act — which of tag / publish / notes do you pre-authorize, and which stay individually gated; is release/tag/publish in scope at all, or does this engagement stop at verified artifacts + recorded SHA256s? The per-act authorization rule remains standing for any future public act.
- **E6 runbook re-review — RESOLVED (R5): APPROVED 2/2.** Not a user question per se, but it was a blocking gate on the execution path: the revised runbook had to pass re-review before the first run. The final re-review passed — `review-r13a-e6-runbook-final.md` and `review-r13b-e6-runbook-final.md` both APPROVED (2026-12-11), closing the `review-r10-fixes.md` findings (`status.md` §12). Listed here so the blocking set is complete.

**Roadmap-shaping (the earlier questions, kept and sharpened):**

- **OQ-1: Is the Phase 1–6 ordering above the intended roadmap?** No authoritative Phase 1–6 spec exists in-repo (verified again during review). If the real numbering differs, this file must be corrected before any P-task plans against it.
- **OQ-2b: Is Phase 1 (execute gates + release cut) part of "Phase 0 done" or Phase 1 proper?** Answered by construction in R4: E6 and its artifacts are Phase 1 work; Phase 0 exits on decisions + authorization. Confirm this split or correct it.
- **OQ-3: pull Python CI forward?** The fix is likely one CI-extras/imports decision plus one `Server.list_tools` API investigation — cheap relative to the release cut. Pull it ahead of the release, or keep it in Phase 2?
- **OQ-4: wheel matrix scope (corrected per R11 B4).** The archived, validated release wheel set is **cp312-macOS + cp311-Linux + pure py3**. The CI run's artifacts were a **cp313 macOS wheel and a cp314-cp314-manylinux Linux wheel** (not archived; there is no cp314 macOS wheel — the macOS legs ran Python 3.13 and the Ubuntu legs 3.14, per `macos-ci-run-result.md` L6–7/L46–49). Options: (a) ship exactly the validated set for this release and defer the rest to Phase 3, (b) add the genuinely missing cp312/cp313 Linux targets first, or (c) pursue the full ubuntu/macos × 3.11–3.14 matrix (primarily a CI bug-fix plus per-target verification). Are the proposed targets actually required?

---

## Explicit non-actions in producing this revision

No code, config, workflow, runbook or ledger was modified in producing R5. `plans/phase-plan-r4.md`, `plans/phase-plan-r3.md`, `plans/phase-plan-r2.md` and `plans/phase-plan.md` were left untouched. No benchmarks, builds, remote-host access, or credential use; git was read-only (local refs). Exactly one file was written: `plans/phase-plan-r5.md`.

---

## Appendix A — Inherited resolution status (R2/R9 items, per R11 §2)

*Appendices A–B are the historical R4 fix record, kept verbatim. Status descriptions inside them (e.g. "re-review PENDING", "D-007 OPEN") were true at R4 authoring and are superseded by the R5 changelog.*

| Item | Status carried into R4 |
|---|---|
| R2 #1 items 1–7 (tag placement, ~95%, CI caveat, edge list, Phase 0 tables, Phase 1 split, OQs) | Resolved in R2; verified by R9 and R11; preserved in R4 with the B1 ownership restructure |
| R2 #2 items A2–B6 | Resolved in R2; verified by R9 and R11; preserved in R4 |
| R9 B1 (Phase 5 "approximate") | Fixed in R3, verified by R11; preserved (parity cite corrected to `rust-ai-tooling.md` **L6** per R11 NB1) |
| R9 B2 (Phase 6 "19 root .md") | Fixed in R3, verified by R11; preserved |
| R9 B3 (per-phase acceptance criteria) | Fixed in R3, verified by R11 "usable with caveats"; caveats addressed by R11 B1/B3/NB3/NB5 fixes in R4 |
| R9 B4 (D4 topology as OQ) | Partly fixed in R3; **correctly fixed in R4** (user-ACCEPTED per HANDOFF L41; demoted from exit gate — R11 B5) |

## Appendix B — R11 findings → R4 fixes (new in this revision)

| R11 finding | Fix in R4 |
|---|---|
| **B1** — Phase 0 exit and Phase 1 work both own E6; edge 1 circular | **Single owner: Phase 1.** New "Phase ownership" section up top states E6 lives in exactly one phase. Phase 0 exit redefined as decision-completeness (OQ-5, OQ-2/D-007, runbook re-review, E6 authorization) — the E6 runs and artifact commit removed from Phase 0's checklist and exit criteria (old L83–84, L95). Edge 1 rewritten: "Phase 0 exit (decisions + authorization complete) → Phase 1 (E6 runs)" — no longer "E complete → E6". Phase 1 checklist unchanged as the sole owner, plus a pre-run gate check (step 0). |
| **B2** — false "runbook reviewed APPROVED" claim | Withdrawn everywhere (E6 row, Phase 0 completion layer). Now: "E6 runbook revised after CHANGES_REQUESTED (`review-e6-runbook.md`, CR-1..CR-3); revised runbook's re-review PENDING (`review-r10-fixes.md`, overall CHANGES_REQUESTED)". Taken out of the "COMPLETE" layer as its own caveat; runbook re-review added as a Phase 0 exit checklist item, a Phase 1 pre-run gate item, and a blocking open-question list entry. |
| **B3** — diagram not derived from edge list (phantom Phase 4→5 line; Phase 4 hung off release cut) | Edge list restated as the single source of truth with the explicit statement "one arrow per edge, nothing more". The Phase 4→Phase 5 "(early-start option)" line removed from the diagram (no such edge exists; edge 7 is Phase 2→5 with the early-start option). Phase 4 now hangs off edge 6 (E6 complete + OQ-2/D-007 ruled) in the diagram, not off the release-cut column. A bolded note states "No Phase 4 → Phase 5 edge exists". Appendix A no longer re-asserts derivation loosely; this appendix replaces those lines. |
| **B4** — OQ-4 false fact ("cp314-macOS exists only as a CI artifact") | Corrected to the verified facts: CI built a **cp313 macOS wheel and a cp314-cp314-manylinux Linux wheel** (artifacts, not archived); **no cp314 macOS wheel exists** (`macos-ci-run-result.md` L6–7/L46–49: macOS legs 3.13, Ubuntu legs 3.14). Now consistent with the Phase 0 Rust-CI row. |
| **B5** — OQ-8 misstates the record; spurious Phase 0 exit gate | HANDOFF **L41** verified and cited verbatim: "D4 deviation (disclosed and ACCEPTED by the user) … **User said: leave `62096dd` as-is, do not reset.**" The branch-state row and D4 row now record user acceptance (R3 had cited only L35 and never mentioned acceptance). OQ-8 **removed from the open-question list, the Phase 0 remains-table, and the Phase 0 exit checklist** — an accepted deviation is not a gate. (Replaces R9 B4's fix; R9's intent — surface the disclosure — is satisfied by the recorded acceptance citation.) |
| **B6** — state pointer contradicts live files | Rewritten: no byte counts; `decisions.md` = D-001…**D-008**, with **D-007 = the E6 gate-contract decision (OPEN)** explicitly named; OQ-2 and Phase 1 step 0 now cite D-007 by name; `backlog.md` described as current with an explicit "do not trust a byte count quoted in any plan" rule. Live-verified at authoring: D-007 heading confirmed at `decisions.md` L50; backlog 6,516 B at authoring time (size not quoted in the plan body). |
| **NB1** — parity rule cite (L4 → L6) | Fixed: all citations now say `rust-ai-tooling.md` **L6** (verified: L6 carries the "Parity rule" block; L4 is blank). |
| **NB2** — `ci.yml` cites (L11/L18 → L13/L24) | Fixed: Python matrix = `ci.yml` **L13**; install line = **L24** (both verified live). |
| **NB3** — Phase 1 checklist incomplete vs harness | Added: exit code 2 / missing-report = failure, and post-run cleanup verification (Agent37 DELETE-then-GET-404, Mac `$WORK` removed), with the pointer to `phase1-gate-execution.md`. |
| **NB4** — `phase5-parity.md` still carries "Approximate Parity Documentation" | Still a supervisor-call file edit (outside this task's write scope); R4's Phase 5 detail line now cites the exact superseded locations (its L32, L136) so a P-task reading the detail file first sees the override. |
| **NB5** — Phase 4/6 criteria unbounded | Phase 6 checklist now requires the **shipped-doc set to be enumerated at Phase 6 start** before the sweep runs, making "zero stale pins" checkable against a closed list. Phase 4's criteria were already bounded (artifact names, repeat count); no further change needed. |
| **NB6** — Phase 0 "HIGH" unqualified | Qualified in the confidence policy and the Phase 0 header: HIGH for preparation, with the runbook-review caveat stated inline. |
| **NB7** — edge 9 vs OQ-7 | Fixed: edge 9 now reads "Phase 1 ended at release cut **or release scope declined** (OQ-7) and Phase 5 complete"; Phase 6 entry and the Phase 1 checklist mirror it. |
