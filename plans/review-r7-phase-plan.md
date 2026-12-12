VERDICT: CHANGES_REQUESTED

# Third Independent Review — `plans/phase-plan.md` (R7)

**Subject:** `plans/phase-plan.md` (180 lines, 12,890 B)
**Deduplication baseline:** `plans/review-phase-plan-r2.md` (148 lines) and `plans/review-phase-plan-evidence.md` (158 lines). Every finding below is **NEW** and not already reported in either prior review.
**Cross-checked against:** `decisions.md` (lines 1–49), `status.md` (lines 1–268), `rust-ai-tooling.md` (lines 1–137), `.cao-tasks/20261205-phase0-resume/e3-decision-request.md` (lines 1–60), `.cao-tasks/20261205-phase0-resume/e6-gate-run-checklist-draft.md` (lines 1–20), `.cao-tasks/20261205-phase0-resume/e6-review-20261211.md` (lines 1–42), and `docs/history/artifacts-2026-12-11/INDEX.md`.

---

## 1. New Internal Consistency Problems

1. **Direct internal contradiction between Gate E3 (`RECORDED = B`) and Gate E6's pass criterion (`semantic speedup >= 1.3`) — plus omitted E6 gate conditions (`plans/phase-plan.md` L45 vs L61 vs L87).**
   - L45 records Gate E3 as `RECORDED = B (user-owned decision)` citing `e3-decision-request.md` L33 verbatim. That verbatim ruling defers the `>=1.3x` semantic speedup gate out of Phase 0 and scopes Phase 0 to codec correctness and proxy rejection only.
   - Sixteen lines later, L61 states E6 passes `only if gate.passed == true, semantic speedup >= 1.3`, directly contradicting L45 without flagging the contract conflict.
   - Additionally, L61 omits two mandatory E6 conditions from the cited checklist (`e6-gate-run-checklist-draft.md` L9, L20): `exit 0` and explicit `MEMDIO_ACCURACY_TOLERANCE=0.25`. Phase 1 Exit (L87) then references `nothing labelled PASS that exit-1'd` without ever defining `exit 0` in Phase 0 L61 or accounting for harness exit code `2` (Python backend load failure, no report written; `e6-review-20261211.md` L19).
   - *(Prior reviews missed this: R2 L90 only noted Phase 4 circularity with L61; `review-phase-plan-evidence.md` L64 marked L61 VERIFIED.)*

2. **Phase 5 contradicts the `rust-ai-tooling.md` parity rule it cites (`plans/phase-plan.md` L133 vs L137).**
   - L133 grounds Phase 5 in `rust-ai-tooling.md` (L6), which mandates: *"ports are parity-verified (byte-identical where the Python defines the format), **never approximate**."*
   - L137 then prescribes: *"document every place parity is approximate, if any exist."* Allowing documented approximations conflicts with the "never approximate" rule cited four lines earlier unless the plan explicitly scopes a user-approved exception or rule change.

3. **Count and numbering mismatch between "four pending authorizations", the 5-row blocked table, and Phase 1's "authorizes 1–5" (`plans/phase-plan.md` L15, L56–62, L76, L80–87).**
   - L15 and L76 both refer to *"the four pending authorizations"*, but the blocked table (L56–62) has **5** numbered rows: `1=D5`, `2=C`, `3=D`, `4=E`, `5=D4 commit`.
   - Phase 1 Work (L81–85) then renumbers the 5 items to `1=D5+D4`, `2=C`, `3=D`, `4=E`, `5=Release cut`, and L87 says `Entry: user authorizes 1–5`. Thus "1–5" means two different sets in Phase 0 vs Phase 1, and L87 silently folds "Release cut" into the same authorization bundle.

4. **Sequencing diagram creates a logical deadlock between Phase 0 and Phase 1 (`plans/phase-plan.md` L70, L81–85, L158).**
   - R2 flagged only the duplicate "tag cut" (L70 vs L85). In fact, **all** of Phase 0 Exit (L70: E5 GREEN, E6 four runs PASS, D5/D4/C resolved, artifacts committed, tag cut) duplicates Phase 1 Work (L81–85).
   - Worse, the diagram at L158 draws `Phase 0 (prep) ──[E5 green → E6]──► Phase 1 (execute + cut)`, placing `[E5 green → E6]` on the transition edge *before* Phase 1 starts—even though E5 and E6 are Phase 1 Work items 3 and 4 (L83–84). Phase 1 cannot both require E5/E6 to enter and be the phase that executes E5/E6.

5. **Three mutually inconsistent wheel/interpreter sets across L18, L46, L113, and L176.**
   - L18 cites `dev-result.md` for the `cp314-macOS-only limitation`.
   - L46 cites `e4-execution-result.md` (whose actual 3 rebuilt/re-hashed wheels are Mac `cp312`, Linux `cp311`, and pure-Python).
   - L113 lists `cp311/cp312/cp313 Linux and cp312 macOS` as the unverified targets while simultaneously demanding `ubuntu/macos x 3.11–3.14` (which is 8 targets and also omits `cp314` Linux and `cp311`/`cp313` macOS).
   - L176 (Q4) asks whether `cp314 macOS + one Linux` is sufficient, overlooking that E4's verified Mac wheel is `cp312`, not `cp314`.

6. **Additional entry-criteria vs sequencing-diagram mismatches for Phases 2, 3, and 4 (`plans/phase-plan.md` L101, L115, L127 vs L158–162).**
   - R2 caught only Phases 5 and 6. In prose, Phases 2, 3, and 4 have three different entry triggers: Phase 2 = `Phase 1 tag cut or user reprioritizes` (L101), Phase 3 = `Phase 1 artifacts as the baseline` (L115), Phase 4 = `E6 green` (L127). The diagram (L158–162) instead depicts all three branching identically after `Phase 1 (execute + cut)`.

7. **Broken root-relative source citations and non-existent `HANDOFF-*` root scatter (`plans/phase-plan.md` L18–21, L149).**
   - L18–21 cite 8+ files as repo-root paths (`dev-result.md`, `e6-gate-run-checklist-draft.md`, `release-handoff-review.md`, `release-handoff-review-2.md`, `e3-decision-request-review.md`, `manifest-pending-recheck.md`, `macos-wheel-check-proposal-review.md`, `wheel-link-validation-execution-review-2*.md`). None exist at the repo root today (archived to `docs/history/artifacts-2026-12-11/` per `INDEX.md`, or kept only under `.cao-tasks/20261205-phase0-resume/` after D5).
   - L149 also refers to root-level `HANDOFF-*` scatter, but `HANDOFF-*.md` files live in `.cao-tasks/20261205-phase0-resume/`, not the repo root.

---

## 2. Missing Per-Phase Acceptance Criteria

Neither prior review audited acceptance-criteria completeness per phase. Each phase in `plans/phase-plan.md` is missing testable exit criteria for work items it explicitly lists:

| Phase | Stated Exit (line) | Missing Acceptance Criteria |
|---|---|---|
| **Phase 0** | L70: E5 GREEN, E6 4 runs PASS, D5/D4/C resolved, artifacts committed w/ SHA256s, tag cut | (1) Explicit E3=B gate-contract acceptance rule for E6; (2) Closure of open user rulings/disclosures (D-001 Mac locale ruling, D4 branch-topology deviation, Agent37 `qolohnofwe` teardown); (3) Mandatory `exit 0` and `MEMDIO_ACCURACY_TOLERANCE=0.25` logged per run; (4) Remote `$WORK` cleanup & zero-credential-persistence check; (5) Explicit git/push invariant (`phase0-commit` == `phase0-ci-verify` == `origin`, or explicit no-push state). |
| **Phase 1** | L87: all four gate artifacts present and PASS; tag exists; nothing labelled PASS that exit-1'd | (1) Verification criteria for Work items 1–3 (D5 deletions, D4 commit, C `postfix-SOURCE_HASHES.txt` update, D E5 GREEN) are completely absent from Exit; (2) All 8 gate files (`4 x {.json,.md}`) present and schema-valid, plus exit code `2` (no report) explicitly treated as FAIL; (3) Release-cut criteria for Work item 5 (tag name/type, target commit, wheel publish destination & SHA256/size verification, release-notes accuracy check); (4) Agent37 instance deletion confirmed (404 + empty list) and no credentials persisted. |
| **Phase 2** | L101: Python workflow green at tip on `main` and both phase0 branches; 45/45+ pytest at pinned interpreter | (1) Which pinned interpreter(s) satisfy the gate (single version vs 3.11–3.14); (2) Verification criterion for the drift guard promised in Work L99 (`add a guard so this drift is caught before release`); (3) Non-regression check confirming Rust CI stays 12/12 green; (4) No skipped/xfailed tests masking the 8 collection errors (`dotenv`/`openai`/`Server.list_tools`). |
| **Phase 3** | L115: every claimed target built from frozen source w/ SHA256; install matrix green both orders; uninstall fallback re-verified | (1) Frozen target matrix definition (OS x arch x Python versions); (2) Wheel-link / dynamic-library audit (`auditwheel` / macOS dylib check per E2); (3) Recorded `abi3` decision artifact (listed in Work L113, absent from Exit); (4) CI proof that wheel legs actually execute every declared Python version (fixing E2's 2-interpreter collapse); (5) Functional opt-in smoke check (`MEMDIO_USE_RUST=1` -> `backend()=="rust"` + round-trip) per target. |
| **Phase 4** | L127: reports reproducible from committed scripts; no single-run timing conclusions in release notes | (1) Quantitative completion check for `>=5` alternating repeats with median+IQR in archived `postfix-timing-*.json` per host/workload; (2) Pass/schema criterion for `postfix-parity-{host}.json` (listed in Work L125, absent from Exit); (3) User-approved, documented definition of `semantic >=1.3x` (Work L125, absent from Exit); (4) Proxy-rejection (`proxy: false` on both Python and Rust) and no-local-benchmarks compliance check. |
| **Phase 5** | L139: parity suite green in CI on all claimed targets; no silent divergence paths | (1) Explicit symbol/format coverage scope (all exported `memdio_rs_native` functions, codecs, ECC invariants); (2) Loader contract test pass criteria (`MEMDIO_USE_RUST=1`, `backend()`, `fallback_reason()`, listed in Work L137 but absent from Exit); (3) Resolution/sign-off on byte-identical vs approximate parity against `rust-ai-tooling.md`; (4) Full `rust-ai-tooling.md` verify loop (`cargo check`, `cargo fmt --check`, `cargo clippy`, `cargo test`, `cargo machete`, `cargo deny`, MSRV 1.79.0). |
| **Phase 6** | L151: single runbook path reproduces release from clean checkout; no stale pins or hashes in shipped docs | (1) Concrete verification method for "reproduces a release from a clean checkout" without violating no-push/no-publish rules; (2) CI integration and fail-on-drift behavior for the automated stale-claim sweep (Work L149); (3) Security & teardown criteria for remote-host lifecycle automation (Work L149: zero persisted credentials, 404 delete check, user authorization gate); (4) Verification criteria for the archived evidence index and final release state audit (both in Work L149, absent from Exit). |

---

## 3. Contradictions with `decisions.md`

| `decisions.md` Reference | Decision / Live Fact | Contradiction in `plans/phase-plan.md` |
|---|---|---|
| **D-001** (L6–18) | Mac E5 preflight ran (run 1 failed BOX 3.1(c) on macOS locale `sort`; run 2 passed rc 0 with `LC_ALL=C sort`). **E is HELD awaiting USER ruling** between option (a) and option (b). | L47 & L60 state E5 is `NOT STARTED` and L61 lists only `D GREEN + separate authorization` as E6 blockers, omitting D-001 entirely. |
| **D-002** (L20–24) & **D-006** (L45, L48) | User authorized full fleet deploy (`16/16 HTTP 201, zero FAILED`). | L4 & L180 state `fleet held and zero workers running` with no superseding status banner, leaving the document's operational premise stale. |
| **D-003** (L26–30) | While E is held, workers are authorized to plan and review Phases 1–6 (writing single-file plans under `plans/`, planning-only mode). | L158–167 & L101/L115/L127/L139/L151 model Phases 1–6 purely sequentially after Phase 0/1 with no distinction between planning (active now under D-003) and execution. |
| **Pending** (L33) | Active remote Agent37 instance `qolohnofwe` (C-capture) is still running and requires USER approval to delete. | Completely omitted from `plans/phase-plan.md` — absent from the Blocked table (L56–62), Open questions (L171–176), and Phase 0/1 exit criteria. |
| **D-006** (L47) | 9 superseded root `.md` artifacts were already moved (not deleted) to `docs/history/artifacts-2026-12-11/` with `INDEX.md`; only binding/config `.md` files remain in root. | L18–21 still reference those moved files at root paths, and Phase 6 (L145, L149) still scopes cleanup of root-level `e*-review.md` / `release-handoff-review*.md` / `HANDOFF-*` sprawl that no longer exists. |
| **D-006** (L49) | **E6 remains held on BOTH D-001 AND the new E3=B gate-contract choice (both USER decisions).** | L61 hard-codes `gate.passed == true, semantic speedup >= 1.3` without surfacing the E3=B gate-contract blocker in L56–62 or L171–176. |

*(Note: `decisions.md` D-004 [duplicate review assignment] and D-005 [worker recycling] are operational process records and do not directly contradict `plans/phase-plan.md`.)*

---

## 4. Prioritized New Changes Requested

1. **(Blocker) Resolve the E3=B vs E6 gate-contract contradiction** (L45 vs L61) and align L56–62 and L171–176 with `decisions.md` D-006 (L49): E6 is blocked on **both** D-001 and the USER's E3=B gate-contract ruling; add `exit 0`, `MEMDIO_ACCURACY_TOLERANCE=0.25`, and exit-code-2 handling to E6 criteria.
2. **(Blocker) Add Agent37 `qolohnofwe` teardown** (`decisions.md` L33) to the user-authorization table and Phase 0/1 exit criteria.
3. **(Blocker) Fix the Phase 0 -> Phase 1 deadlock and numbering collision** (L15, L56–62, L70, L76, L80–87, L158): stop placing `[E5 green -> E6]` before Phase 1 while listing E5/E6 inside Phase 1, reconcile "four" vs "5" authorizations, and align Phase 0/1 item numbering.
4. **(Major) Add missing per-phase acceptance criteria** for Phases 0–6 per Section 2 above so every Work item has a corresponding verifiable Exit criterion.
5. **(Major) Reconcile Phase 5 parity wording** (L133 vs L137) with `rust-ai-tooling.md` L6 ("never approximate") — either remove "approximate" or explicitly require a user rule-change decision.
6. **(Major) Reconcile interpreter/wheel target sets** across L18, L46, L113, and L176 (E4's actual Mac `cp312` + Linux `cp311` vs `cp314` macOS vs full `3.11–3.14` matrix) and align Phases 2–4 prose entry criteria with the sequencing diagram (L158–162).
7. **(Minor) Update broken source paths and Phase 6 root-sprawl scope** (L18–21, L145, L149) to reflect `decisions.md` D-006 (`docs/history/artifacts-2026-12-11/`) and `.cao-tasks/20261205-phase0-resume/`, and add a status banner noting `decisions.md` D-002/D-003/D-006 supersede the authorship-time "fleet held" state.

---

## 5. Verification Scope

- **Verified by direct file read:** `plans/phase-plan.md`, `plans/review-phase-plan-r2.md`, `plans/review-phase-plan-evidence.md`, `decisions.md`, `status.md`, `rust-ai-tooling.md`, `.cao-tasks/20261205-phase0-resume/e3-decision-request.md`, `.cao-tasks/20261205-phase0-resume/e6-gate-run-checklist-draft.md`, `.cao-tasks/20261205-phase0-resume/e6-review-20261211.md`, `docs/history/artifacts-2026-12-11/INDEX.md`, and filesystem existence checks for all cited root/task paths.
- **Not run (out of scope per reviewer rules):** No source edits, no remote host access, no local benchmarks, no git commits.
