# Phase 5 exit report — DRAFT (session 24)

**Task:** compile a draft Phase 5 exit report for criteria 1–16 from current evidence files, latest
APPROVED/CHANGES reviews, `decisions.md` and `phase5-exit-criteria.md`; mark each PASS/BLOCKED/PENDING
with exact evidence paths; list the user decisions needed.
**Mode:** READ-ONLY. No source edit, no git-mutating command, no benchmark. This file is the only write.
**Capture:** 2026-12-17T08:3xZ, branch `phase5-parity` @ `64fae9b` (0 commits ahead of its upstream).

**DRAFT verdict: Phase 5 is NOT ready to exit.** Local criteria are largely evidenced; the CI-only
criterion (13) is red/absent and several criteria still need rerun or disposition.

---

## 0. Sources and how to read this draft

- Criteria text: `plans/phase5-exit-criteria.md` (1–16).
- Evidence inventory: `phase5-results/INDEX.md` (dated 2026-12-17 but captured ~04:36Z, i.e. before
  several s24 reruns at 06:50–07:50Z; where INDEX disagrees with a later file, the later file wins
  and the row says so).
- Reviews: latest `plans/review-p5-*.md` per criterion (exact names in each row).
- Decisions: `decisions.md` (D-001…D-016; D-011 push, D-012 merge to main, D-016 Mac runs, the
  2026-12-17 MSRV vote `v1797491336`).
- Local baseline (read-only, this session): strict link check is RED in the working tree
  (1963 md files, 872 links, OK=528 WARN=0 FAIL=344, exit 2) — drift, not a gate value.

**Legend:** **PASS** = criterion proof exists and is acceptance-grade · **PASS (local)** = local-only
proof, CI/hosted leg outstanding · **PENDING** = evidence missing or not acceptance-grade ·
**BLOCKED** = needs a capability or user decision this host/user gate lacks.

---

## 1. Per-criterion status

| # | Criterion (short) | Status | Exact evidence path(s) | Latest review / note |
|---|---|---|---|---|
| 1 | Golden vectors stable | **PASS (local)** | `phase5-results/c1-goldens-check-final-s24.txt` (exit 0, C1-VERDICT=PASS) | `plans/review-p5-c1-snapshot-evidence-fix-s24.md` APPROVED; older s24 review CHANGES_REQUESTED is superseded |
| 2 | Rust byte parity | **PASS (local, Debian) / PENDING macOS** | `phase5-results/c2-byte-parity-final-s24.txt` (72 passed, exit 0, C2-VERDICT=PASS); historical `c2-byte_parity-ubuntu.txt` | `plans/review-p5-c2-snapshot-evidence-s24.md` APPROVED; `plans/review-p5-c2-ci-cells-plan-s24.md` CHANGES_REQUESTED (16-cell plan). macOS leg needs a Mac run (D-016 allows Mac Mini with authorization) |
| 3 | Native/Python byte parity + guards | **PASS (local)** | `phase5-results/c3-native-python-byte-parity-final-s24.txt` (11 passed, exit 0, C3-VERDICT=PASS) | `plans/review-p5-c3-final-evidence-s24.md` APPROVED; paired with c8 red leg |
| 4 | Codec matrix (norm pin + MC3M) | **PASS (local, Debian py3.11)** | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` + `...USE_RUST1.txt` (12/12 each, 0 skipped) | `plans/review-p5-c4-evidence-s24.md` APPROVED; supervisor ruled c4 Local-only (INDEX row 4) |
| 5 | Determinism | **PASS (local) / PENDING matrix** | `phase5-results/c5-codec-determinism-s24.txt` (4 passed, exit 0) | No dedicated review of the s24 rerun; the `{py}×{os}` 16-cell matrix is not produced |
| 6 | Loader contract | **PASS (local) / PENDING matrix** | `phase5-results/c6-loader-pipeline-parity-s24.txt` (12 passed, exit 0, 0 skipped) | No dedicated review of the s24 rerun; 16-cell matrix not produced |
| 7 | Opt-out leg | **PASS (local)** | `phase5-results/c7-optout-leg-s24.txt` (16 passed, exit 0) | `plans/review-p5-c7-mapping-verify-s23.md` APPROVED (narrow: collection/selector/naming/provenance) |
| 8 | Red leg without wheel | **PASS (local)** | `phase5-results/c8-red-leg-scratch-venv.txt` (native-import failure, exit ≠ 0) + `c8-native-green-run.txt` (81 passed, exit 0) | `plans/review-p5-c8-ready-check-fix4-s24.md` APPROVED |
| 9 | No numeric tolerance | **PASS (recheck done; evidence file stale)** | `phase5-results/c9-no-tolerance-grep.txt` is NOT acceptance-grade per INDEX row 9; `plans/work-p5-c9-c10-c11-final-recheck-s24.md` §Criterion 9 concludes PASS with the correct command | Regenerate the evidence file from the recheck's exact command before citing it |
| 10 | No `_PyMC` authority | **PASS (recheck done; header incomplete)** | `phase5-results/c10-no-pymc-grep.txt` (exit 0, empty match set, incomplete header); `plans/work-p5-c9-c10-c11-final-recheck-s24.md` §Criterion 10 concludes PASS | Add the missing header |
| 11 | No conditional ECC path | **PASS** | `phase5-results/c11-no-conditional-ecc-grep.txt`; recheck §Criterion 11 | `plans/review-p5-c10-c11-c15-verify-fix-s24.md` APPROVED |
| 12 | Rust verification loop | **PASS (local) pending review** | `phase5-results/c12-raw-final-s24-fix2/results.tsv` (fmt/clippy/test/machete/deny/maturin/pytest all exit 0, 07:46Z) and `c12-raw-final-s24-toolchain-fix/results.tsv` (all exit 0 incl. pytest_native, 07:47Z, toolchain 1.85.0 / pyo3 0.29.3); canonical `c12-rust-verification-loop.txt` (C12-VERDICT=PASS) is older | `plans/review-p5-c12-finish-fix-s24.md` CHANGES_REQUESTED (3 changes: toolchain/MSRV conflict, frozen input state, native provenance) — the toolchain pin is now 1.85.0 (vote `v1797491336`) but the review is not yet satisfied/re-reviewed |
| 13 | CI parity matrix green | **BLOCKED** | Required `phase5-results/c13-parity-ci-run.json` + `phase5-results/ci/<run-id>/matrix-jobs.json`: **both absent** (`plans/work-p5-c13-final-presence-audit-s24.md` §1). Latest documented parity run is a **failure** (16/16 matrix jobs red at "Golden vector check") | `plans/review-p5-c13-status-fix-s24.md` CHANGES_REQUESTED. Needs GitHub REST access (this host lacks `gh`) and a push + green run |
| 14 | Phase 4 schema compatible | **PASS** | `phase5-results/c14-phase4-schema-fixture.json` (overall PASS, 4 fixtures × 8 checks PASS, CLI option-contract PASS) | `plans/review-p5-c14-repro-recheck-fix-s24.md` APPROVED; `plans/review-p5-c14-command-check-s24.md` APPROVED |
| 15 | Docs/test filename set equality | **PASS (header incomplete)** | `phase5-results/c15-parity-doc-set-equality.txt` (SET EQUALITY PASS both directions; forbidden-wording grep empty, exit 1 = expected; verdict PASS) | `plans/review-p5-c10-c11-c15-verify-fix-s24.md` APPROVED; add header (host/UTC/tools) per `plans/work-p5-c15-wording-final-s24.md` |
| 16 | No divergent shipped path / exception | **PENDING** | `phase5-results/c16-divergence-review.md` (D1 APPROVED N1; D1′; D2 APPROVED N1; D3 silent-fallback finding open; D4 rescinded; D5 undocumented-deviation finding) | `plans/review-p5-c16-crosscheck-s24.md` CHANGES_REQUESTED and `plans/review-p5-c16-deviation-disposition-s24.md` CHANGES_REQUESTED — keeping 16 pending is correct; each deviation needs a `decisions.md` entry |

**Tally (draft):** PASS/PASS-local: 1,2,3,4,5,6,7,8,9,10,11,12(?),14,15 · PENDING: 16 · BLOCKED: 13 · plus header/regeneration tidy-ups on 9, 10, 15 and the c12 review.

---

## 2. Open reviews that still block acceptance

| Criterion | Review file | Verdict | Core requirement |
|---|---|---|---|
| 12 | `plans/review-p5-c12-finish-fix-s24.md` | CHANGES_REQUESTED | Resolve toolchain/MSRV vs CI conflict, freeze approved input state, rebuild native binding with provenance and rerun the 5 checks |
| 13 | `plans/review-p5-c13-status-fix-s24.md` | CHANGES_REQUESTED | Evidence-based conclusion; no minted green JSON; correct run/job facts |
| 16 | `plans/review-p5-c16-crosscheck-s24.md`, `plans/review-p5-c16-deviation-disposition-s24.md` | CHANGES_REQUESTED | Evidence-based disposition for each deviation; correct D4/D3 statements; no invented approvals |
| 9/10/11 | `plans/review-p5-c10-c11-status-recheck-s24.md` | CHANGES_REQUESTED | (older) status recheck; superseded by `work-p5-c9-c10-c11-final-recheck-s24.md` for the conclusions |

---

## 3. User decisions needed

1. **CI push for criterion 13** (required): push `phase5-parity` and run `parity.yml` on GitHub, then capture `c13-parity-ci-run.json` + `ci/<run-id>/matrix-jobs.json`. The last run failed at the golden-vector check, so source fixes must land first. Needs your authorization (D-011/D-012 govern pushes/merges; no push is made by this draft).
2. **Mac Mini c2 leg** (optional, per source-plan OQ-6): authorize a macOS byte-parity run, or record c2 as macOS-deferred/open exit item.
3. **Any exception for criterion 16**: approve a `decisions.md` entry for each intentional deviation (D3 silent-fallback and D5 PyO3-export items are currently open), or keep 16 pending.

---

## 4. Deferrals already allowed by the criteria document

Per `plans/phase5-exit-criteria.md` ("May be deferred"): Agent37 determinism evidence (post-harness
ops step), Mac Mini parity (only with written authorization), cross-host hash equality involving Mac
Mini, decode-side floating-point magnitude equality, 1 MiB signal-level cases, and pre-H5 local green
matrix. None of these should be claimed as PASS without the authorized run and record.

## 5. Caveats on this draft

- INDEX.md (~04:36Z) predates the s24 reruns; rows 5, 6, 7, 9, 10, 12 here cite the later files.
- No criterion is marked PASS on a review alone: each PASS cites an evidence file that exists on disk.
- The strict link gate is RED in the working tree (344 failures at capture) and is owned by the
  link-fix plan / C6; it is not a Phase 5 exit criterion but it blocks repo hygiene claims.
- This is a DRAFT for the supervisor; it is not an exit declaration.

*Prepared for session 24. Read-only: no source edits, no git mutations, no benchmarks.*
