# memdio — Phase 0–6 Plan, Revision 2 (R2)

**Status:** revised reconstruction. Planning only. No implementation started, nothing committed, pushed, tagged, or run on any remote host in producing this revision.
**Supersedes:** `plans/phase-plan.md` (kept untouched as the R1 record; it is a **pre-action snapshot** and its Phase 0 tables describe the world before the five-action chain ran).
**Revises against:** `plans/review-phase-plan-r2.md` (CHANGES_REQUESTED, 7 items) and `plans/review-phase-plan-r2-detailed.md` (CHANGES_REQUESTED, 11 items). Every CHANGES_REQUESTED item from both reviews is resolved in this revision; the mapping is listed in Appendix A.
**Reviewed by:** the two R2 reviews above. This document remains **unapproved** until the user accepts it.

> ### State pointer (session-3 correction, resolves review items A7 / #1 scope)
> Fleet, `status.md`, `decisions.md` and `backlog.md` all changed after R1 was authored: `decisions.md` (1,842 B) and `backlog.md` (3,277 B) now exist, and 4 reviewers are deployed (`status.md` session-3 section). Read this plan together with the session-3 `status.md` and `decisions.md`, not with the older handoff claims that they are absent.

---

## How this document was built, and how much to trust it

Sources read (all in-repo):

| Source | Used for |
|---|---|
| `.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md` §3–§8 | post-action branch/ground truth, D-001, hard authorization rules |
| `.cao-tasks/20261205-phase0-resume/gate-ledger-recheck-20261211.md` | E1–E6 per-gate truth, stale-claim count |
| `.cao-tasks/20261205-phase0-resume/status.md` (session-3 section), `decisions.md`, `backlog.md` | current state, D-001, D-003, what is held |
| `.cao-tasks/20261205-phase0-resume/e3-decision-request.md`, `rebuild-readiness-checklist.md`, `final-release-state-audit.md` | E3 = B semantics |
| `.cao-tasks/20261205-phase0-resume/e4-execution-result.md`, `dev-result.md` | wheel evidence (cp311 Linux and cp312 macOS validated; cp312/cp313 Linux unverified) |
| `.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md`, `ci-status-20261211.md`, `local-test-gate-20261211.md` | CI job-level truth, pytest subset size, collection errors |
| `.cao-tasks/20261205-phase0-resume/e5-preflight-runbook.md`, `postfix-preflight-mac.txt` | E5 HEAD-pin drift, GREEN 18/18 with locale disclosure |
| `.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md`, `e6-gate-run-checklist-draft.md`, `e6-review-20261211.md` | E6 prerequisites, artifacts, pass criteria |
| `pyproject.toml`, `.github/workflows/ci.yml`, `.github/workflows/rust.yml`, `memdio-rs/bench/run_bench.py`, `memdio/mcp/server.py`, `memdio_rs/_loader.py` | root-cause facts behind Phases 2–4 (read-only) |
| `docs/history/memdio-complete-plan.md`, `docs/history/progress-checklist.md` | **disambiguation only — see warning below** |
| Phase detail files: `phase0-risk-register.md`, `phase1-gate-execution.md`, `phase2-python-ci.md`, `phase3-wheel-matrix.md`, `phase4-bench-parity.md`, `phase5-parity.md`, `phase6-ops-docs.md` | per-phase expansion (each carries its own planning-only caveat) |

**Confidence policy (unchanged in intent, sharpened in wording).**
Phase 0 is **HIGH** confidence: its state is written down, audited, independently reviewed, and verified against live git metadata during the R2 reviews. Phases 1–6 are **INFERRED** and **unapproved**: no authoritative Phase 1–6 specification for this engagement exists in the repository. Each inferred phase below carries its own confidence tag and the evidence that motivated it. Nothing marked INFERRED is scope until the user confirms it — and every phase that touches remote hosts, deletion, commits, tags, or publication additionally requires per-action user authorization regardless of plan approval.

> ### ⚠ Disambiguation warning (kept verbatim from R1)
> `docs/history/memdio-complete-plan.md` has its own "Phase 1 / 2 / 3" headings — *Core Engine with Hardware Adaptation (Weeks 1-4)*, *Delta Updates & Versioned Indexing (Weeks 5-6)*, *Production Features (Weeks 7-8)*. That is a different, historical product roadmap, and `docs/history/progress-checklist.md` has a third numbering (MVP / Enhanced / Production Ready). **Neither is the Phase 0–6 plan for this engagement.** They were deliberately not merged in, because doing so would silently change scope. All Phase 1–6 content here is derived from open seams in the Phase 0 evidence, not from those documents.

---

# Phase 0 — Release-readiness preparation

**Confidence: HIGH.**

**Completion, stated without the R1 "~95%" figure (resolves review item 3 / A1):**
Phase 0 has two distinguishable layers, and R1 conflated them:

- **Preparation layer — COMPLETE.** All preparation work (fixes, freezes, runbooks, reviews, hashes) is done and independently reviewed.
- **Execution layer — one action remains.** Of the five user-authorized actions (D5, D4, C, D, E), **four are DONE** (D5, D4, C, D) and **E (the four E6 gate runs) is HELD** on D-001 plus a separate E6 authorization. Phase 0 exit criteria are therefore **not met today** — specifically because E6 has not run, the resulting artifacts are not committed, and no tag exists (see corrected exit criteria below).

## What is actually done (post-action reality; verified during R2 review)

| Item | State | Evidence |
|---|---|---|
| Branch state | `phase0-commit` = `phase0-ci-verify` = **`62096dd`**; `origin` = `6f7ba48` (one commit behind — see R2 risk); `main` = `c1c4848` | HANDOFF §3; live `git log` checks in R2 review |
| Rust CI | **12/12 jobs green at `6f7ba48`**, but the job-level record shows the wheel legs exercised only **macOS 3.13 + Ubuntu 3.14**; the other wheel cells were duplicated-interpreter builds, not matrix coverage. So "cargo test 3.11–3.14 + wheel matrix ubuntu/macos × 3.11–3.14" is **NOT** demonstrated (see E2 row) | `macos-ci-run-result.md` L38–66 (run 48561980378); reconciles R1 items 40 vs 44 |
| Local tests | pytest **45/45 — a two-file subset** (`test_multichannel.py`, `test_reedsolo_dependency.py` of 31 test files; full suite cannot even collect in CI: 8 collection errors). Cargo **43/43**, with the disclosure that the first run failed to compile for an unverified cause and the retry passed | `local-test-gate-20261211.md` L3, L5; `ci-status-20261211.md` L18–21 (resolves A6) |
| Gate E1 | SATISFIED | `cargo-portability-fix-review-3.md` APPROVED + live CI corroboration |
| Gate E2 | SATISFIED (with matrix caveat above) | `cargo-workflow-feedback-review.md` APPROVED |
| Gate E3 | **RECORDED = B** — the ≥1.3× semantic speedup gate is deferred out of Phase 0 and is **not a blocking gate for this release** (user-quoted wording). The bench harness still hard-codes `REQUIRED_SPEEDUP = 1.3` and will FAIL below it — see the reconciliation fork under Phase 1 | `e3-decision-request.md` L33; `rebuild-readiness-checklist.md` L28; `run_bench.py` L76/L798–804 |
| Gate E4 | COMPLETE — 3 wheels rebuilt and re-hashed byte-exact (cp311-manylinux, cp312-macosx, pure py3), SHA256s in `postfix-SOURCE_HASHES.txt`; whether that ledger was updated after action C is **not evidenced** (tracked as an open verification item) | `e4-execution-result.md` L13–17 |
| Gate E5 | **DONE** — action D executed it: GREEN 18/18 on both hosts (Mac run 2 authoritative). **Caveats:** (a) run 1 failed BOX 3.1(c) on a macOS locale `sort` collation deviation; run 2 used `LC_ALL=C sort` in that one pipeline — this is decision **D-001, awaiting the user ruling**; (b) the E5 runbook pins HEAD `6f7ba48` while live HEAD is `62096dd`. D4 touched only `.gitignore` (verified `git show --stat 62096dd`), so the frozen-path MD5s are unaffected, but any re-run hits the HEAD fail-condition as written and needs a re-freeze or explicit user waiver | `postfix-preflight-mac.txt` header; `decisions.md` L6–18; `e5-preflight-runbook.md` L124, L191 (resolves A5) |
| Gate E6 | **NOT STARTED** (action E, HELD); runbook reviewed APPROVED | `e6-review-20261211.md`; backlog L12–13 |
| D5 duplicates | **DONE** — 3 byte-identical root files deleted under authorization; task-dir copies retained | HANDOFF §4 L44; `status.md` L132 |
| D4 `.gitignore` | **DONE** — committed as `62096dd` (`.gitignore` only, 22 insertions) | HANDOFF §4 L45; live git check |
| C build-tree MD5 | **DONE** — `e4-a37-buildtree-md5.md` captured, 14/14, rust.yml MD5 match | HANDOFF §4 L46 |
| Auth packet | updated draft written + reviewed APPROVED | `auth-packet-update-draft-20261211.md` |

## What remains before Phase 0 can exit

| # | Item | Blocked on |
|---|---|---|
| 1 | **E** — E6 four gate runs `{mac,a37} × {short,long}`; artifacts `postfix-gate-{mac,a37}-{short,long}.{json,md}` | **D-001 ruling** + separate E6 authorization (decisions D-001/D-003) + the E3-B/gate-contract fork being resolved first (Phase 1 step 0) |
| 2 | Commit the E6 artifacts with SHA256s | E complete |
| 3 | R2 (unpushed release commit `62096dd`) and the `qolohnofwe` instance deletion ruling — see risks and open questions | user |

## Known red that is NOT a gate failure (kept from R1, cause corrected per B2)

Python CI (pytest) is red at tip on both phase0 branches and on `main` — pre-existing. **Root cause, corrected:** the `openai` / `python-dotenv` declarations **exist** in `pyproject.toml` (`llm` and `benchmark` extras, L38/L51–52); CI installs only `.[search,dev]` (`ci.yml` L18), so the modules are missing **from the CI environment**, and the failing imports live in benchmark scripts pulled in by tests. Separately, `Server.list_tools` raises AttributeError (decorator exists at `memdio/mcp/server.py` L46 — smells like mcp-version API drift). This must not be conflated with the green Rust workflow. It is Phase 2 material (open question Q3 asks whether to pull it forward).

## Phase 0 exit criteria (corrected; resolves review items 1–2 / A2 placement)

E6 four runs complete and their artifacts committed **with SHA256s recorded**. **The tag cut is NOT a Phase 0 exit condition** — it lives in Phase 1's separately authorized release step (a tag cannot be both a Phase 0 exit and a Phase 1 deliverable, and the hard rule requires explicit authorization for tag/push/release regardless). Phase 0 exit therefore requires no tag, no push, no publication.

**Hard edges carried from R1, still true:** E6 requires E5 GREEN (met, pending the D-001 validity ruling) plus its own authorization. Destructive and remote actions are user-authorized only — never inferred.

---

# Phase 1 — Gate execution (E6) and the separately authorized release cut

**Confidence: INFERRED — MEDIUM.** Motivated by the executed five-action chain, the E6 runbook, `release-handoff-review*.md`, and the review finding that the R1 Phase 1 largely duplicated done work (A3).

**Corrected shape (resolves A3 / review items 5–6):** R1 Phase 1 listed D5, D4, C, D as work — all four are DONE and independently verified; their authorizations are settled and are **not re-requested**. Phase 1 shrinks to:

**Work:**
0. **Reconcile the E3=B rescope with the executable gate contract** (pre-E6, user decision — see Open Question OQ-2). The harness (`run_bench.py`) will fail without a real Rust semantic path, which `e3-decision-request.md` L53 says does not exist. One of: (i) strict-A measurement plan (build the semantic path first — unscoped), (ii) user-authorized gate amendment implementing B, or (iii) run E6 as-is and accept FAIL artifacts as evidence. Phase 1 is unexecutable-as-specified until this fork is resolved. **Do not fold any `postfix-SOURCE_HASHES.txt` edit into the already-completed action C** — whether that ledger was updated is unevidenced and is a separate, checkable task.
1. **E:** the four E6 gate runs on remote hosts only, per `phase1-gate-execution.md` (prerequisites P1–P8; four artifact pairs; pass = exit 0 **and** `gate.passed == true`).
2. **Artifact commit:** commit the four artifact pairs with SHA256s.
3. **Release cut — separately authorized, and split into individually gated public acts** (resolves review item 6 / A3): tag, wheel publication with recorded SHA256/size, release notes stating exactly what was measured and what was not. No tag, push, or publish happens without explicit per-act authorization (HANDOFF §8). Whether any of this is in scope at all is Open Question OQ-5.

**Entry:** D-001 ruled; E3/gate fork resolved; E6 separately authorized.
**Exit:** all four gate artifacts present; each judged by the runbook pass criteria; artifacts committed with SHA256s; nothing labelled PASS that exit-1'd; any release acts performed were individually authorized.

**Risks:** E6 is benchmark execution on remote machines (never local). The four single-run gate results remain **runbook-valid as descriptive evidence** and Phase 4 must not retroactively invalidate them (B4); timing *conclusions* need the Phase 4 repeat protocol (≥5 alternating repeats, median+IQR — a sound standard, but note it originates as the plan author's methodology, not a runbook requirement).

---

# Phase 2 — Restore Python CI to green

**Confidence: INFERRED — MEDIUM-HIGH.** Motivated by an explicitly documented, reproduced red build.

**Goal:** the pure-Python path is the product's default install, yet its own CI is red while the Rust workflow is green.

**Work (cause framing corrected per B2 / review item 5):** the fix is **not** "add missing dependency declarations" — the declarations exist in `pyproject.toml` extras. The real decision is **CI-environment extras vs test-import guarding**: either install the `llm`/`benchmark` extras in the CI test env, or stop importing benchmark scripts from tests. Then fix the `Server.list_tools` API break (decorator exists at `memdio/mcp/server.py` L46; the AttributeError smells like mcp-version drift — one investigation task before estimates are meaningful). Add a regression guard so this drift is caught before release.

**Entry:** Phase 1 artifacts as baseline, or user pulls this forward (Q3) — the fix shape is likely one CI-extras change plus one API investigation, so pulling forward is cheap; give the user that estimate shape.
**Exit (corrected per A6/B2):** **full pytest suite green in the CI matrix (3.11–3.13, per `ci.yml` L11)** — not "45/45", which is a two-file subset figure, not the suite size. Any fix requiring commits to `main` or cross-branch pushes is **authorization-gated** per the standing rule.
**Unknown:** whether `Server.list_tools` is upstream API drift or a local bug.

---

# Phase 3 — Wheel/target matrix

**Confidence: INFERRED — MEDIUM.** Motivated by the E2 matrix caveat and `dev-result.md`; **target list is proposed, to confirm via OQ-4** (resolves review item 15).

**Corrected starting facts (resolves B3):**
- **Already built and validated (E4):** cp311-manylinux Linux (SHA256 `1becd96c…`, readelf PASS) and cp312-macosx macOS. These are **not** "UNVERIFIED" as R1 claimed — R1's limitation citation predates the E4 rebuild, and `dev-result.md` itself records the cp311 reproducibility blocker as resolved.
- **Genuinely unverified:** cp312/cp313 Linux wheels, and CI matrix coverage (only macOS-3.13 and Ubuntu-3.14 cells actually built).

**Work, split by kind:**
(a) **CI matrix expression bug-fix** — `rust.yml` already *declares* ubuntu/macos × 3.11–3.14; setup-python delivered one interpreter per OS. Fix the interpreter selection, name jobs by OS+minor, fail before building on version mismatch. This is a CI bug-fix task, not matrix expansion.
(b) **Build/verify genuinely missing targets** (proposed, pending OQ-4): cp312/cp313 Linux; decide abi3 (recommend retaining per-minor wheels; PyO3 0.26 declares no `abi3` feature — an `abi3-py311` trial is optional and must be validated if chosen).
(c) **Re-verify co-install/fallback per target** in both install orders, keeping `memdio_rs_native` a separate top-level package.

**Entry:** Phase 1 artifacts as the baseline. **Exit:** user-approved target/ABI policy recorded; all eight CI cells evidenced at the candidate SHA; every claimed target built from frozen source with SHA256 recorded; install matrix green in both orders; graceful fallback on uninstall re-verified per target. Full detail in `phase3-wheel-matrix.md`.

---

# Phase 4 — Benchmark and parity program (beyond the gate)

**Confidence: INFERRED — MEDIUM-LOW.** Motivated by the E6 runbook's optional artifacts and the standing no-local-benchmarks rule.

**Split into two components with different owners (resolves B4 / review item on circularity):**
- **Product decision (user):** does the semantic ≥1.3× claim return after E3=B, when, and measured how. R1 was circular here — the phase proposed to define the very threshold its gate depends on; the definition belongs to the OQ-2 ruling, not to this phase. If OQ-2 resolves by amending the gate contract, Phase 4's "timing/parity decoupled from gate pass/fail" becomes the description of that amended contract.
- **Measurement program (engineering):** ≥5 alternating repeats per host/workload with median+IQR; `postfix-parity-{host}.json`; reproducible from committed scripts.

**Explicit constraint:** the E6 four single runs (Phase 1) stay valid as descriptive gate evidence; the repeat protocol applies to claims made *after* the gate, not retroactively. A documented, stable definition of any speedup claim is an output of the user's OQ-2 ruling plus this program — never asserted by this plan alone.

**Entry:** E6 complete and OQ-2 ruled. **Exit:** reports reproducible from committed scripts; no single-run timing conclusions anywhere in release notes.

---

# Phase 5 — Rust/Python parity hardening

**Confidence: INFERRED — LOW.** Motivated by the project's parity rule (`rust-ai-tooling.md`: ports are parity-verified, byte-identical where Python defines the format). Loader symbols exist (`memdio_rs/_loader.py` L24/L110/L115); the ECC invariant is real (`tests/test_rust_extension.py` L88–94 asserts `len(ecc_encode(300 bytes)) == 364`).

**Work:** parity test harness usable by CI; coverage sweep over codecs/formats (`encode`/`decode` round-trips, ECC invariants); loader contract tests (`MEMDIO_USE_RUST=1`, `backend()`, `fallback_reason()`); document every place parity is approximate, if any exist.

**Entry, made concrete (resolves B5):** Phase 2 CI green on the default matrix, or — as a sequencing option the user may prefer — the harness may start earlier against the two already-validated targets (cp311 Linux, cp312 macOS) without waiting for the full wheel matrix. Flagged as a sequencing choice, not a defect.
**Exit:** parity suite green in CI on all claimed targets; no silent divergence paths.

---

# Phase 6 — Operational release and documentation consolidation

**Confidence: INFERRED — LOW.** Motivated by the 11 consolidated stale statements the gate ledger had to correct and by root-level review/handoff sprawl (19 root `.md` files, counted).

**Work:** one authoritative release/runbook set replacing the root-level scatter; automated stale-claim sweep (hash/pin drift vs HEAD — with R1 itself as the first live drift instance, now fixed by this revision); archived evidence index; final release state audit.
**Remote-host lifecycle automation, constrained (resolves B6):** automation may **prepare and verify only** (instance creation checks, credential-free environment verification via the env-server pattern). **Auto-deletion is prohibited** — deleting instances such as `qolohnofwe` stays a user-authorized per-action decision, consistent with this plan's own hard-edges rule. This phase does not modify that rule.

**Entry (corrected to match the edge list, resolves review items 4–5 / B1):** Phases 1 released **and** Phase 5 complete (see edge list below; R1's diagram showed Phase 6 hanging off Phase 5 only, contradicting its own "Phase 1 released" entry).
**Exit:** a single runbook path reproduces a release from a clean checkout; no stale pins or hashes in any shipped doc.

---

## Sequencing — authoritative edge list (single source of truth; ASCII diagram derived from it)

Edges (hard = blocking; pref = preferred order, not a gate):

| # | From | To | Type | Justification |
|---|---|---|---|---|
| 1 | Phase 0 (E complete + artifacts committed) | Phase 1 (E6 runs) | **hard** | runbook prerequisite P6/P7 |
| 2 | D-001 ruling + OQ-2 resolution | Phase 1 step 1 (E6) | **hard** | decisions.md; executable-gate fork |
| 3 | Phase 1 (artifacts) | Phase 1 (release cut) | **hard** | per-act authorization rule |
| 4 | Phase 1 (tag cut) *or* user reprioritization | Phase 2 | pref | pull-forward explicitly admitted (Q3) |
| 5 | Phase 1 artifacts | Phase 3 | pref | baseline wheels |
| 6 | E6 complete + OQ-2 ruled | Phase 4 | **hard** | repeat protocol needs the fork resolved |
| 7 | Phase 2 CI green (or early-start option on 2 validated targets) | Phase 5 | pref | concrete entry (B5) |
| 8 | Phase 3 targets verified | Phase 5 full sweep | pref | parity claims per target |
| 9 | Phase 1 released **and** Phase 5 complete | Phase 6 | **hard** | corrected entry (B1) |

```
Phase 0 (E + artifacts) ──D-001/OQ-2──► Phase 1 (E6) ──► Phase 1 (release cut, per-act auth)
                                              │                 │
                        (pull-forward allowed)│                 │
                    ┌─────────────────────────┤                 │
                    ▼                         ▼                 ▼
              Phase 2 (Py CI)           Phase 3 (matrix)   Phase 4 (bench program)
                    └────────────┬────────────┘                    │
                                 ▼                                 │
                          Phase 5 (parity) ◄──(early-start option)─┘
                                 │
              Phase 1 released ──┴──► Phase 6 (ops/docs)
```

Hard edges: E6 requires D-001 ruled, the OQ-2 fork resolved, E5 GREEN and its own authorization. C/D-type remote and destructive actions are user-authorized only — never inferred. Tag/push/publish are individually gated.

---

## Open questions for the user (kept at four, sharpened with evidence; four more added — ordered by what blocks execution)

**Execution-blocking:**

- **OQ-5 (new, blocks everything): D-001 ruling** — accept the Mac E5 run-2 GREEN (valid despite the `LC_ALL=C sort` locale change on the BOX 3.1(c) pipeline), or require re-verification without the locale change (e.g., compare sorted sets rather than raw strings)? E is held on this today (`decisions.md` L18: "Awaiting USER ruling").
- **OQ-2 (sharpened from R1 Q2 context; A2 — the single biggest scope hole): E3=B vs the executable gate** — the recorded product decision defers the ≥1.3× semantic gate out of Phase 0, but `run_bench.py` hard-fails below 1.3 and has no rescope flag, and `e3-decision-request.md` L53 says no real Rust semantic path exists. Which: (i) strict-A (build the semantic path first — unscoped), (ii) authorized gate amendment implementing B, or (iii) run E6 as-is and accept FAIL artifacts as evidence? This determines whether Phase 1 has an exit at all.
- **OQ-6 (new): delete the running Agent37 instance `qolohnofwe`?** It is a live cost/safety item (HANDOFF §5.2/§6.2; `decisions.md` L33); Phase 6's lifecycle automation deliberately does not own this decision.
- **OQ-7 (new): release-cut authorization granularity** — Phase 1 step 3 bundles tag, wheel publication and release notes, and the standing rule requires explicit authorization per destructive/public act. Which of tag / publish / notes do you pre-authorize, and which stay individually gated? Related: is release/tag/publish in scope at all, or does this engagement stop at verified artifacts + recorded SHA256s?

**Roadmap-shaping (the original four, kept and sharpened):**

- **OQ-1 (was Q1): Is the Phase 1–6 ordering above the intended roadmap?** No authoritative Phase 1–6 spec exists in-repo (verified again during review). If the real numbering differs, this file must be corrected before any P-task plans against it.
- **OQ-2b (was Q2): Is Phase 1 (execute gates + release cut) part of "Phase 0 done" or Phase 1 proper?** Largely answered by events: the five-action chain ran inside "Phase 0", so the default presented here is Phase 1 = E6 + artifacts + release cut. Confirm or correct.
- **OQ-3 (was Q3, sharpened): pull Python CI forward?** The fix is likely one CI-extras/imports decision plus one `Server.list_tools` API investigation — cheap relative to the release cut. Pull it ahead of the release, or keep it in Phase 2?
- **OQ-4 (was Q4, options corrected per B3): wheel matrix scope.** The archived, validated release wheel set is **cp312-macOS + cp311-Linux + pure py3**; cp314-macOS exists only as a CI artifact. Options: (a) ship exactly that validated set for this release and defer the rest to Phase 3, (b) add the genuinely missing cp312/cp313 Linux targets first, or (c) pursue the full ubuntu/macos × 3.11–3.14 matrix (which is primarily a CI bug-fix plus per-target verification). Are the proposed targets actually required?

---

## Explicit non-actions in producing this revision

No code, config, workflow, runbook or ledger was modified. `plans/phase-plan.md` was left untouched. No benchmarks, builds, remote-host access, or credential use. Exactly one file was written: `plans/phase-plan-r2.md`.

---

## Appendix A — CHANGES_REQUESTED resolution map

| Review item | Resolution in this file |
|---|---|
| r2 summary #1 (refresh/quarantine Phase 0 tables; A1) | Phase 0 "What is actually done" rewritten to post-action reality; R1 left untouched as superseded snapshot |
| r2 summary #2 (tag-cut duplication) | Tag removed from Phase 0 exit; lives only in Phase 1's separately authorized release step |
| r2 summary #3 (`~95%`) | Dropped; completion restated as two layers (prep complete / execution one action left) |
| r2 summary #4 (12/12 CI vs E2 caveat) | Rust CI row states the wheel legs were macOS 3.13 + Ubuntu 3.14 only |
| r2 summary #5 (diagram vs entries) | Authoritative edge list added; diagram derived from it; Phase 6 entry corrected |
| r2 summary #6 (split Phase 1; Phase 3 wording) | Phase 1 = reconcile → E → artifacts → per-act-authorized cut; Phase 3 targets marked "proposed, to confirm via OQ-4" |
| r2 summary #7 (missing open questions) | OQ-5/6/7 added; OQ-2 carries the E3 fork and the threshold-ownership question |
| detailed A2 (E3=B contradiction) | Stated in E3 row, Phase 1 step 0, Phase 4, OQ-2 |
| detailed A3 (Phase 1 duplicates done work) | Done actions marked DONE with evidence; no re-authorization; SOURCE_HASHES edit not folded into C |
| detailed A4 (D-001, `qolohnofwe` absent) | Both in Phase 0 remains-table and OQ-5/OQ-6; Phase 1 entry names D-001 |
| detailed A5 (E5 HEAD-pin drift) | E5 row records the `6f7ba48`→`62096dd` drift, `.gitignore`-only delta, re-freeze-or-waiver requirement |
| detailed A6 (test-number overstatement) | Local-tests row carries the two-file subset and cargo first-run disclosure; Phase 2 exit metric replaced |
| detailed A7 (session-3 state) | State pointer added after the header |
| detailed B1 (edge list) | Same as r2 summary #5 |
| detailed B2 (Phase 2 root cause) | Cause corrected to CI-env extras; exit = full suite in CI matrix; cross-branch work authorization-gated |
| detailed B3 (Phase 3 facts) | cp311-Linux/cp312-macOS marked built+validated; matrix work reframed as CI bug-fix; Q4 options aligned to actual wheel set |
| detailed B4 (Phase 4 split) | Product decision vs measurement program split; gate single-runs remain descriptive-valid |
| detailed B5 (Phase 5 entry) | Concrete entry + early-start sequencing option |
| detailed B6 (Phase 6 automation) | Prepare/verify only; deletion stays user-authorized per action |
