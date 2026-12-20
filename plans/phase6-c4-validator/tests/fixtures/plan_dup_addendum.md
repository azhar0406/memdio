> **SUPERSEDED (frozen history, R1).** Current revision: `plans/phase-plan-r5.md`
> (chain r1 → r2 → r3 → r4 → r5). E6 is complete (4/4 runs ACCEPTED) and `v0.2.0` is
> released; any status row below that says otherwise is stale. `plans/phase-plan-evidence-audit.md`
> lists this file's stale claims.

# memdio — Phase 0–6 Plan (RECONSTRUCTED)

**Status:** reconstruction only. No implementation started, nothing committed, pushed, deleted, or run on any remote host.
**Author:** supervisor (deepseek/deepseek-flash), 2026-12-11, with the fleet held and zero workers running.
**Reviewed by:** nobody yet. This document is unapproved until the user reviews it.

---

## How this document was built, and how much to trust it

Sources read (all in-repo):

| Source | Used for |
|---|---|
| `.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11.md` | Phase 0 state, the four pending authorizations |
| `.cao-tasks/20261205-phase0-resume/gate-ledger-recheck-20261211.md` | E1–E6 per-gate truth, live-state facts, stale claims |
| `.cao-tasks/20261205-phase0-resume/backlog.md` | ready vs blocked-on-user split |
| `dev-result.md` | distribution work, cp314-macOS-only limitation, unverified platforms |
| `e6-gate-run-checklist-draft.md` | E6 sequence, artifacts, pass criteria |
| `release-handoff-review.md`, `release-handoff-review-2.md` | E1–E6 verdict history |
| `e3-decision-request-review.md`, `e4-*`, `manifest-pending-recheck.md`, `macos-wheel-check-proposal-review.md`, `wheel-link-validation-execution-review-2*.md` | gate evidence and review outcomes |
| `docs/history/memdio-complete-plan.md`, `docs/history/progress-checklist.md` | **disambiguation only — see warning below** |

**Confidence policy.** Phase 0 is **HIGH** confidence: it is written down, audited and independently reviewed. Phases 1–6 are **INFERRED**: no authoritative Phase 1–6 specification for this engagement exists in the repository. Each inferred phase below carries its own confidence tag and the evidence that motivated it. Nothing marked INFERRED should be treated as scope until the user confirms it.

> ### ⚠ Disambiguation warning
> `docs/history/memdio-complete-plan.md` has its own "Phase 1 / Phase 2 / Phase 3" headings — *Core Engine with Hardware Adaptation (Weeks 1-4)*, *Delta Updates & Versioned Indexing (Weeks 5-6)*, *Production Features (Weeks 7-8)*. That is a **different, historical product roadmap** with a different numbering, and `docs/history/progress-checklist.md` has a third numbering (MVP / Enhanced / Production Ready). **Neither is the Phase 0–6 plan referred to for this engagement.** They were deliberately not merged into the phases below, because doing so would silently change scope. All Phase 1–6 content below is derived from the real open seams in the Phase 0 evidence, not from those documents.

---

# Phase 0 — Release-readiness preparation

**Confidence: HIGH. Status: PREPARATION COMPLETE (~95%); execution gates not run.**

## What is actually done

| Item | State | Evidence |
|---|---|---|
| Branch state | `phase0-commit` = `phase0-ci-verify` = `origin` = **`6f7ba48`**; `main` = `c1c4848` | `branch-state-recheck-20261211.md` |
| Rust CI | **12/12 jobs green at `6f7ba48`** on both phase0 branches (cargo test 3.11–3.14 + maturin wheels ubuntu/macos) | `ci-status-20261211.md`, `macos-ci-run-result.md` (run 48561980378) |
| Local tests | pytest **45/45**, cargo **43/43** | `local-test-gate-20261211.md` |
| Workspace | 1 modified tracked file (`.gitignore`, D4 patch, uncommitted) + 16 untracked entries; no source files dirty | gate ledger |
| Gate E1 | SATISFIED | `cargo-portability-fix-review-3.md` APPROVED + live CI corroboration |
| Gate E2 | SATISFIED (with caveat) | `cargo-workflow-feedback-review.md` APPROVED; live green run exists; **matrix caveat:** wheel legs exercised only macOS 3.13 + Ubuntu 3.14, so "ubuntu/macos × 3.11–3.14" is NOT demonstrated |
| Gate E3 | **RECORDED = B** (user-owned decision) | `e3-decision-request.md` L33 verbatim |
| Gate E4 | COMPLETE — Linux build-tree caveat RESOLVED; 3 wheels re-hashed byte-exact | `e4-execution-result.md`, `postfix-SOURCE_HASHES.txt` |
| Gate E5 | **NOT STARTED**, runbook re-frozen and APPROVED (19/19 paths match HEAD) | `e5-refreeze-apply-20261211.md` + diff audit |
| Gate E6 | **NOT STARTED**, runbook reviewed APPROVED | `e6-review-20261211.md` |
| D4 `.gitignore` | corrected pattern set APPLIED but **uncommitted**; deploy-safety verified; review APPROVED | `d4-*.md` |
| D5 duplicates | **READY, NOT DELETED** — 3 root files byte-identical and unreferenced; `rm` commands prepared; review APPROVED | `d5-deletion-readiness-20261211.md` |
| C re-freeze | APPLIED (14/14 rows), 3 independent reviews APPROVED; manifest addendum append-only | `c-refreeze-*.md` |
| Auth packet | updated draft written + reviewed APPROVED | `auth-packet-update-draft-20261211.md` |
> **D5 supersession — 2026-12-17 (Phase 6 C4).** The D5 statements in this section are superseded:
> the D5 row above ("READY, NOT DELETED", pre-insertion L55), the "D5 — delete 3 byte-identical
> root duplicates" item in the user-authorization table (pre-insertion L63), and the "D5 deletion"
> work-order step (pre-insertion L86). The three root
> duplicates `e4-auth-runbook-path-consistency-review.md`, `e6-gate-run-checklist-draft.md` and
> `manifest-pending-recheck.md` were deleted from the repo root and are **verified absent in this
> checkout**; `.cao-tasks/20261205-phase0-resume/` (the historical copy location named by the older
> text) is also absent from this checkout. Governing policy: `decisions.md` D-006 (L44–47: superseded
> root artifacts are moved, not deleted); the authorization table above classes this deletion as
> `destructive` and `user-only`, so the user's authorisation is the deletion authority. Historical record of the deletion and of the copies:
> `status.md:159`; the copy statement is also quoted in `plans/stale-claims-recheck.md` §4.
> The pointer `d5-deletion-readiness-20261211.md` is an **unavailable historical citation** (not
> present in this checkout); the preserved evidence is the two tracked records named here.
> Historical text above is preserved unrewritten per `plans/phase6-ops-docs.md` L101/L126.

## Blocked on explicit user authorization (do not start)

| # | Action | Type | Preconditions | Notes |
|---|---|---|---|---|
| 1 | **D5** — delete 3 byte-identical root duplicates: `e4-auth-runbook-path-consistency-review.md`, `e6-gate-run-checklist-draft.md`, `manifest-pending-recheck.md` | destructive, local | none | task-dir copies stay; irreversible → user-only |
| 2 | **C** — Agent37 Linux cp311 build-tree MD5 recapture | remote host + credentials via env-server | env-server reachable, credentials | produces `e4-a37-buildtree-md5.md` (still absent) |
| 3 | **D** — E5 per-host preflight on Mac Mini + fresh Agent37 (18/18 gates, GREEN criterion) | remote execution | C done or waived | no `postfix-preflight-{mac,a37}.txt` yet |
| 4 | **E** — E6 four gate runs `{mac,a37} × {short,long}` | benchmarks on remote hosts | **D GREEN** + separate authorization | 4 × `postfix-gate-*.json/.md`; pass only if `gate.passed == true`, semantic speedup ≥ 1.3 |
| 5 | **D4 commit** — commit the `.gitignore` patch | commit on `phase0-commit` | user go | optional; otherwise stays local |

## Known red that is NOT a gate failure

Python CI (pytest) is red at tip on both phase0 branches — pre-existing: missing `dotenv`/`openai`, `Server.list_tools`. It is also red on `main`. It must not be conflated with the green Rust workflow, and it is a strong candidate for Phase 2 below.

## Phase 0 exit criteria

E5 GREEN on both hosts, E6 four runs PASS, D5/D4/C resolved, artifacts committed with SHA256s, tag cut. **Not met today.**

---

# Phase 1 — Gate execution and the release cut

**Confidence: MEDIUM.** Motivated by: the four pending authorizations, the E6 runbook, `release-handoff-review*.md`.

**Goal:** convert Phase 0 preparation into executed, evidenced, releasable state.

**Work:**
1. D5 deletion (user-authorized) and D4 commit.
2. C: Agent37 cp311 build-tree MD5 recapture; update `postfix-SOURCE_HASHES.txt`.
3. D: E5 preflight on Mac Mini and Agent37; both GREEN.
4. E: E6 four gate runs; collect `postfix-gate-{mac,a37}-{short,long}.{json,md}`.
5. Release cut: tag, publish wheels with recorded SHA256/size, release notes stating exactly what was measured and what was not.

**Entry:** user authorizes 1–5. **Exit:** all four gate artifacts present and PASS; tag exists; nothing labelled PASS that exit-1'd.

**Risks:** E6 is benchmark execution on remote machines (never local); a single-run timing number is descriptive only — timing conclusions need ≥5 alternating repeats with median+IQR.

---

# Phase 2 — Restore Python CI to green

**Confidence: MEDIUM-HIGH.** Motivated by: an explicitly documented, reproduced red build.

**Goal:** the default (pure-Python) path is the product's default install, yet its own CI is red while the Rust workflow is green — an unsustainable asymmetry.

**Work:** fix missing `dotenv`/`openai` dependency declarations; fix `Server.list_tools` API break; make pytest green at tip on both phase0 branches and `main`; add a guard so this drift is caught before release.

**Entry:** Phase 1 tag cut or user reprioritizes. **Exit:** Python workflow green at tip on `main` and both phase0 branches; 45/45 (or higher) pytest at the pinned interpreter.

**Unknown:** whether `Server.list_tools` is an upstream API change or a local bug — needs one investigation task before estimates are meaningful.

---

# Phase 3 — Complete the wheel/target matrix

**Confidence: MEDIUM.** Motivated by `dev-result.md` limitations and the E2 matrix caveat.

**Goal:** end "verified on one interpreter" claims.

**Work:** produce and verify cp311/cp312/cp313 Linux and cp312 macOS wheels (currently **UNVERIFIED**); decide on abi3 (currently none); demonstrate the wheel legs actually cover ubuntu/macos × 3.11–3.14 rather than the two interpreters currently exercised; keep `memdio_rs_native` as a separate top-level package so co-install stays order-independent.

**Entry:** Phase 1 artifacts as the baseline. **Exit:** every claimed target built from frozen source with SHA256 recorded; install matrix green in both orders; graceful fallback on uninstall re-verified per target.

---

# Phase 4 — Benchmark and parity program (beyond the gate)

**Confidence: MEDIUM-LOW.** Motivated by the E6 runbook's optional artifacts and the standing no-local-benchmarks rule.

**Goal:** turn the minimum E6 gate into a repeatable measurement program, so performance claims survive scrutiny.

**Work:** ≥5 alternating repeats per host/workload with median+IQR; `postfix-parity-{host}.json`; timing and parity decoupled from gate pass/fail; a documented, stable definition of the semantic ≥1.3× claim and how it is measured.

**Entry:** E6 green. **Exit:** reports reproducible from committed scripts; no single-run timing conclusions anywhere in the release notes.

---

# Phase 5 — Rust/Python parity hardening

**Confidence: LOW.** Motivated by the project's stated parity rule (`rust-ai-tooling.md`: ports are parity-verified, byte-identical where Python defines the format) and the distribution follow-up work.

**Goal:** every Rust port carries parity tests against the Python reference's outputs.

**Work:** parity test harness usable by CI; coverage sweep over codecs/formats (`encode`/`decode` round-trips, ECC `ecc_encode(300)==364`-style invariants); loader contract tests (`MEMDIO_USE_RUST=1`, `backend()`, `fallback_reason()`); document every place parity is approximate, if any exist.

**Entry:** Phase 2/3 stability. **Exit:** parity suite green in CI on all claimed targets; no silent divergence paths.

---

# Phase 6 — Operational release and documentation consolidation

**Confidence: LOW.** Motivated by the volume of stale claims the gate ledger had to correct (11 consolidated stale statements) and by the handoff/review sprawl in the repo root.

**Goal:** make the release maintainable by someone who was not in the session.

**Work:** one authoritative release/runbook set (replacing the current root-level scatter of `e*-review.md`, `release-handoff-review*.md`, `HANDOFF-*`); automated stale-claim sweep (hash/pin drift detection against HEAD); remote-host lifecycle automation (Agent37 create/verify/delete, no credentials persisted); archived evidence index; final release state audit.

**Entry:** Phase 1 released. **Exit:** a single runbook path reproduces a release from a clean checkout; no stale pins or hashes in any shipped doc.

---

## Sequencing and dependencies

```
Phase 0 (prep) ──[E5 green → E6]──► Phase 1 (execute + cut)
                                         │
                    ┌────────────────────┼────────────────────┐
                    ▼                    ▼                    ▼
              Phase 2 (Py CI)      Phase 3 (matrix)     Phase 4 (bench program)
                    └────────────────────┴────────────► Phase 5 (parity)
                                                             │
                                                             ▼
                                                   Phase 6 (ops/docs)
```

Hard edges: E6 requires E5 GREEN plus its own authorization. C/D/E touch remote hosts and credentials. Destructive and remote actions are user-authorized only — never inferred.

## Open questions for the user

1. Is the Phase 1–6 ordering above the intended roadmap, or is the real numbering different? If different, this file should be corrected before any work is planned against it.
2. Is Phase 1 (execute gates + cut release) considered part of "Phase 0 done", or is it Phase 1 proper?
3. Does the Python CI red build belong in Phase 2, or is it urgent enough to pull forward ahead of the release cut?
4. Wheel matrix scope: are cp311/312/313 Linux and cp312 macOS actually required targets, or is cp314 macOS + one Linux sufficient for this release?

## Explicit non-actions in producing this document

No worker was used (fleet held, worker `3e33bb05` closed on instruction). No code, config, workflow, runbook or ledger was modified. No benchmarks, builds or remote host access. Only this file was created, plus `status.md` updated.

> **D5 supersession — 2026-12-17 (Phase 6 C4).** The D5 statements in this section are superseded:
> the D5 row above ("READY, NOT DELETED", pre-insertion L55), the "D5 — delete 3 byte-identical
> root duplicates" item in the user-authorization table (pre-insertion L63), and the "D5 deletion"
> work-order step (pre-insertion L86). The three root
> duplicates `e4-auth-runbook-path-consistency-review.md`, `e6-gate-run-checklist-draft.md` and
> `manifest-pending-recheck.md` were deleted from the repo root and are **verified absent in this
> checkout**; `.cao-tasks/20261205-phase0-resume/` (the historical copy location named by the older
> text) is also absent from this checkout. Governing policy: `decisions.md` D-006 (L44–47: superseded
> root artifacts are moved, not deleted); the authorization table above classes this deletion as
> `destructive` and `user-only`, so the user's authorisation is the deletion authority. Historical record of the deletion and of the copies:
> `status.md:159`; the copy statement is also quoted in `plans/stale-claims-recheck.md` §4.
> The pointer `d5-deletion-readiness-20261211.md` is an **unavailable historical citation** (not
> present in this checkout); the preserved evidence is the two tracked records named here.
> Historical text above is preserved unrewritten per `plans/phase6-ops-docs.md` L101/L126.
