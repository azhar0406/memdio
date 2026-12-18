# Phase 5 exit-criteria status table, criteria 1-16 (session 26)

**Task:** P5-EXIT-TABLE-S26 — compile the Phase 5 exit-criteria status table (1-16) from the latest
approved evidence and reviews at the current HEAD, with exact file paths and gaps.
**Mode:** READ-ONLY. Only this report file was written. No source, test, `PARITY.md`, decision,
evidence, ledger or Git file was modified; no git mutation, no test/build/benchmark, no network call
by this task. All run results below are quoted from the cited reports and evidence files.
**Capture:** 2026-12-17T12:54:17Z. **Worktree:** `/home/node/work/memdio`.
**Branch / HEAD:** `phase5-parity` @ `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`),
committed 2026-12-17T10:41:26Z. Worktree at capture: 91 entries (1 modified tracked file `status.md`,
90 untracked plan/review files; `phase5-results/` itself is clean).
**Criteria source:** `plans/phase5-exit-criteria.md` (SHA-256
`3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`), read in full today.
**Evidence index:** `phase5-results/INDEX.md` (SHA-256
`d4801f33c4d9f9b9d68f9483da72fc932c35bf5e12d96908befcf6f40f9555cb`) — several rows are stale or
wrong; see G7.
**Snapshot of record:** `phase5-results/source-snapshot-final-s24/manifest.json`, snapshot id
`p5-final-s24-20261217T075112Z-faa149c6`, 1,542 files / 30,602,759 bytes, identity digest
`faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88`; re-verified PASS by
`plans/work-p5-snapshot-integrity-s25.md` (verifier
`phase5-results/source-snapshot-final-s24/verify_snapshot.py`).

---

## 0. Conventions used in this table

- **APPROVED** means the exact-name review file exists and its first verdict line is
  `**Verdict: APPROVED**`; each cited verdict was read today, not inferred from filenames.
  `plans/work-p5-open-review-census-s25.md` shows most `plans/work-*.md` files have no exact-name
  review, so "no review" below is a real coverage fact, not a naming artefact.
- **Status vocabulary:** `PASS (local)` = the criterion's own proof command has been executed with
  the required result; `BLOCKED` = the criterion cannot be proven from the available evidence.
  Criteria 1-12, 14, 15 are local-only by their own text; 13 is CI-only; 16 is a manual review.
- **HEAD-level confirmation** distinguishes (a) a fresh re-execution of the criterion command at
  `e1b9066`, (b) a read-only recheck of approved evidence plus byte-identity of inputs, and (c) no
  HEAD-level check at all.
- The s25 refresh reports are **untracked** in the worktree and **unreviewed** (no exact-name
  review exists for any of them); they corroborate the approved s23/s24 evidence but do not replace
  its approval. Approved evidence was captured at `64fae9b`/`e7c2381`; the live rechecks are what
  carry it to `e1b9066`.

---

## 1. Bottom line

| Measure | Count |
|---|---|
| Criteria total | 16 |
| Proven locally (`PASS (local)`) | **14** — 1-12, 14, 15 |
| Blocked / not provable | **2** — 13 (CI), 16 (manual review + user decisions) |
| Criteria with an unambiguous criterion-level APPROVED review | **12** — 1-10, 14, 15 |
| Criteria approved only conditionally | **1** — 11 |
| Criteria with no criterion-level approval | **2** — 12 (partial approvals only), 13 (contract approvals only) |
| Criteria with no review of the *current* evidence version | **12** — all s25 rechecks are unreviewed |
| Phase 5 exit verdict at `e1b9066` | **NOT READY** — C13 and C16 are open; C12 has no sign-off |

The table is **not** a claim that Phase 5 has exited. 14/16 criteria are proven locally; the exit
blockers are the CI-green requirement (13), the truncated/unapproved C16 manual review with open
D3-ECC and unanswered user decisions (16), and the absence of a criterion-12 approval.

---

## 2. Status table, criteria 1-16

| # | Criterion (short) | Status | Evidence of record (approved) | Review of record | HEAD `e1b9066` confirmation | Gap |
|---|---|---|---|---|---|---|
| 1 | Golden vectors stable | **PASS (local)** | `phase5-results/c1-goldens-check-final-s24.txt` (5,093 B; `C1-VERDICT=PASS`) | `plans/review-p5-c1-snapshot-evidence-fix-s24.md` APPROVED; `plans/review-p5-c1-c2-rerun-fix2-s24.md` APPROVED | `plans/work-p5-c1-golden-check-s25.md`: two `--check` runs, exit 0, no drift (13:40Z) | none; s25 rerun unreviewed |
| 2 | Rust byte parity | **PASS (local)** | `phase5-results/c2-byte-parity-final-s24.txt` (7,551 B; 72 passed, exit 0) | `plans/review-p5-c2-snapshot-evidence-s24.md` APPROVED | `plans/work-p5-c2-byte-parity-s25.md`: `cargo test --locked --test byte_parity`, 72 passed, exit 0 | G11 (macOS not required by criterion text) |
| 3 | Native/Python byte parity + guards | **PASS (local)** | `phase5-results/c3-native-python-byte-parity-final-s24.txt` (5,516 B; 11 passed, exit 0) | `plans/review-p5-c3-final-evidence-s24.md` APPROVED; `plans/review-work-p5-c3-pairing-recheck-fix-s24.md` APPROVED | `plans/work-p5-c3-native-parity-s25.md`: 11/11 passed, 0 skipped, exit 0 | none |
| 4 | Codec matrix (norm pin + MC3M) | **PASS (local, Debian py3.11)** | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` (2,818 B) and `...USE_RUST1.txt` (2,817 B); 12/12 each, 0 skipped | `plans/review-p5-c4-evidence-s24.md` APPROVED | `plans/work-p5-c4-recheck-s25.md`: evidence intact, reproducible, `--collect-only` only — **no rerun** | G8 (no HEAD re-execution) |
| 5 | Determinism | **PASS (local)** | `phase5-results/c5-codec-determinism-s24.txt` (858 B; 4 passed, exit 0) | `plans/review-p5-c5-evidence-s24.md` APPROVED | `plans/work-p5-c5-determinism-s25.md`: 4 passed, 0 skipped, exit 0 | G10 (snapshot-manifest key) |
| 6 | Loader contract | **PASS (local)** | `phase5-results/c6-loader-pipeline-parity-s24.txt` (1,895 B; 12 passed, exit 0, 0 skipped) | `plans/review-p5-c6-evidence-s24.md` APPROVED | `plans/work-p5-c6-loader-parity-s25.md`: 12 passed, exit 0 | G10 (snapshot-manifest key) |
| 7 | Opt-out / fallback leg | **PASS (local)** | `phase5-results/c7-optout-leg-s24.txt` (1,256 B; 16 passed, exit 0) | `plans/review-p5-c7-mapping-verify-s23.md` APPROVED (narrow: collection, selector, naming, provenance) | `plans/work-p5-c7-status-s25.md`: evidence re-read; **no rerun** | G8; narrow review predates the s24 file |
| 8 | Native-required gate fails without native | **PASS (local)** | `phase5-results/c8-red-leg-scratch-venv.txt` (35,134 B; native-import failure, exit ≠ 0) + `phase5-results/c8-native-green-run.txt` (1,212 B) | `plans/review-p5-c8-ready-check-fix4-s24.md` APPROVED | `plans/work-p5-c8-status-s25.md`: drift check — Rust/tests/workflow byte-identical, native `.so` sha256 `d70bd1e9…` matches manifest; **no rerun** | G8 |
| 9 | No numeric tolerance | **PASS (local)** | `phase5-results/c9-no-tolerance-grep.txt` (720 B; correct inverted grep, exit 0, empty output) | `plans/review-p5-c9101115-audit-s23.md` APPROVED; `plans/review-p5-c10-c11-c15-verify-fix-s24.md` APPROVED; `plans/review-work-p5-c9-c10-c15-status-fix-s24.md` APPROVED | `plans/work-p5-c9-c10-c11-c15-recheck-s25.md` §1: `! grep` exit 0 (raw grep 1) | G7 (INDEX row 9 misstates the file's command) |
| 10 | No `_PyMC` framing authority | **PASS (local)** | `phase5-results/c10-no-pymc-grep.txt` (447 B; exit 0, empty after `DSP` filter) | same three approvals as #9 | `plans/work-p5-c9-c10-c11-c15-recheck-s25.md` §2: `! grep` exit 0 | G7 (INDEX says header incomplete — it is complete) |
| 11 | No conditional ECC path | **PASS (local) — condition met, not re-approved** | `phase5-results/c11-no-conditional-ecc-grep.txt` (399 B; exit 0) + parity evidence #2-#8 | `plans/review-p5-c10-c11-c15-verify-fix-s24.md` APPROVED **conditionally** (full C11 left CONDITIONAL pending parity evidence); `plans/review-p5-c10-c11-status-recheck-fix-s24.md` CHANGES_REQUESTED (same condition) | `plans/work-p5-c9-c10-c11-c15-recheck-s25.md` §3: `! grep` exit 0 | G6 |
| 12 | Rust verification loop (fmt/clippy/test/machete/deny) | **PASS (local) — UNAPPROVED** | `phase5-results/c12-rust-verification-loop.txt` (6,875 B, SHA-256 `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`) + `phase5-results/c12-raw-final-s24-fix2/` (7 steps, all exit 0, 07:46:04-11Z; 115 tests) | 2 partial approvals: `plans/review-p5-c12-evidence-header-check-fix2-s24.md`, `plans/review-work-p5-c12-replayability-check-fix-s24.md`; 9 CHANGES_REQUESTED (G5) | `plans/work-p5-c12-status-s25.md`: read-only reconciliation of evidence; **no rerun** | G5 |
| 13 | CI parity matrix green for every claimed target | **BLOCKED (CI-only)** | **Missing:** `phase5-results/c13-parity-ci-run.json` and `phase5-results/ci/<run-id>/matrix-jobs.json` | Contract only: `plans/review-p5-c13-evidence-presence-audit-s24.md` APPROVED; `plans/review-work-p5-c13-jobid-raw-facts-s24.md` APPROVED; `plans/review-work-p5-c13-capture-acceptance-fix3-verify-prep-s24.md` APPROVED — none approves a green run | `plans/work-p5-c13-ci-status-s25.md` (REST query 11:32-11:35Z): no green Parity run; tip run `50034004995` queued (8 ubuntu success / 8 macOS never started); only completed run `49016910869` failed; repo-wide success count 0 | G1 |
| 14 | Phase 4 schema compatible | **PASS (local)** | `phase5-results/c14-phase4-schema-fixture.json` (9,403 B, SHA-256 `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`; `overall: PASS`, 4 fixtures x 7 checks, no `aggregate` subcommand) | `plans/review-p5-c14-repro-recheck-fix-s24.md` APPROVED; `plans/review-p5-c14-command-check-s24.md` APPROVED | `plans/work-p5-c14-fixture-census-s25.md`: 24/24 fixture files byte-identical, PASS; `plans/work-p5-c14-round-consistency-s25.md`: 24/24 parse/aggregate-consistent, PASS; `plans/work-p5-c14-cli-contract-s25.md`: CLI contract APPROVED | G9 (residual audits) |
| 15 | Shipped docs match test suite | **PASS (local)** | `phase5-results/c15-parity-doc-set-equality.txt` (2,342 B; set equality PASS both directions, forbidden-wording grep exit 1) | same three approvals as #9 | `plans/work-p5-c9-c10-c11-c15-recheck-s25.md` §4: diff 0, Python PASS, wording greps exit 1 | G7 (INDEX says header incomplete — it is complete) |
| 16 | No divergent shipped path / unapproved exception | **BLOCKED / PENDING** | `phase5-results/c16-divergence-review.md` (15,496 B, SHA-256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`) — truncated, no D5 section, no overall verdict | Plans only: `plans/review-p5-c16-completion-plan-s24.md` APPROVED; `plans/review-work-p5-c16-d3ecc-decision-scope-fix-s24.md` APPROVED. Companion draft review `plans/review-phase5-c16-truncation-companion-draft-s24.md` **CHANGES_REQUESTED** | `plans/work-p5-c16-status-s25.md`; `plans/work-p5-c16-preservation-check-s25.md` (preservation PASS); `plans/work-p5-c16-ecc-probe-s25.md` (D3-ECC divergence reproduced); `plans/work-p5-c16-user-brief-status-s25.md`; `plans/work-p5-c16-completion-sections-s25.md` | G2, G3, G4 |

---

## 3. Approval anatomy (why "PASS" and "approved" are not the same count)

| Criterion | Criterion-level review verdict | Note |
|---|---|---|
| 1 | APPROVED | `plans/review-p5-c1-snapshot-evidence-fix-s24.md`; second approval `plans/review-p5-c1-c2-rerun-fix2-s24.md` |
| 2 | APPROVED | `plans/review-p5-c2-snapshot-evidence-s24.md` |
| 3 | APPROVED | `plans/review-p5-c3-final-evidence-s24.md` + pairing recheck fix |
| 4 | APPROVED | `plans/review-p5-c4-evidence-s24.md` |
| 5 | APPROVED | `plans/review-p5-c5-evidence-s24.md` (this corrects `plans/work-p5-phase5-final-report-draft-s24.md:40`, which says "no dedicated review") |
| 6 | APPROVED | `plans/review-p5-c6-evidence-s24.md` (same correction to `:41`) |
| 7 | APPROVED (narrow) | `plans/review-p5-c7-mapping-verify-s23.md` — collection/selector/naming/provenance only |
| 8 | APPROVED | `plans/review-p5-c8-ready-check-fix4-s24.md` |
| 9 | APPROVED | `plans/review-p5-c9101115-audit-s23.md` |
| 10 | APPROVED | same |
| 11 | CONDITIONAL | `plans/review-p5-c10-c11-c15-verify-fix-s24.md` approved the *report* that leaves C11 conditional; `plans/review-p5-c10-c11-status-recheck-fix-s24.md` repeats "CONDITIONAL / UNVERIFIED until C4-C8 evidence". C4-C8 are now approved (see #4-#8), so the stated condition is met, but no review has re-issued C11. |
| 12 | NOT APPROVED | `plans/work-p5-c12-status-s25.md` §5: "Not approved: the criterion-12 outcome." |
| 13 | NOT APPROVED | Only capture-contract/workflow reviews are approved; the criterion needs a green run. |
| 14 | APPROVED | `plans/review-p5-c14-repro-recheck-fix-s24.md` (re-ran Part B verbatim, `PART_B_EXIT=0`, 4/4 fixtures) and `plans/review-p5-c14-command-check-s24.md` |
| 15 | APPROVED | same group as #9 |
| 16 | NOT APPROVED | Completion *plan* approved; the completion *content* does not exist and the draft is CHANGES_REQUESTED. |

**Current-evidence coverage:** every approval above reviews evidence captured at `64fae9b`
(2026-12-17T07:51-52Z) or earlier. The `e1b9066` rechecks are new, untracked and unreviewed.
`plans/work-p5-open-review-census-s25.md` counts 13 unreviewed s25 latest work files, and no
`plans/review-*-s25.md` exists on disk.

---

## 4. Gap register (exact paths and closing condition)

### G1 — C13: no green Parity run; required CI evidence absent (exit blocker)

- Required files, both absent: `phase5-results/c13-parity-ci-run.json`,
  `phase5-results/ci/<run-id>/matrix-jobs.json`.
- Workflow matrix itself is correct: `.github/workflows/parity.yml` = ubuntu-latest/macos-latest x
  Python 3.11-3.14 x `MEMDIO_USE_RUST=0,1` = 16 cells (verified by
  `plans/work-p5-c13-workflow-audit-s25.md`; artifact names verified by
  `plans/work-p5-c13-artifact-names-s25.md`).
- Live CI fact (`plans/work-p5-c13-ci-status-s25.md`, capture 11:32-11:35Z): tip run `50034004995`
  is `queued` with 8/8 `ubuntu-latest` jobs `success` and all 8 `macos-latest` jobs never started;
  the only completed Parity run on the branch is `49016910869` (2026-12-12) = **failure**, all 16
  jobs; repo-wide `status=success` query returns `total_count: 0`. `gh` is not installed on this
  host; the query used the unauthenticated REST API.
- Closing condition: a Parity run at the branch tip with all 16 jobs `success`, plus the two JSON
  captures above. This host can only observe, not produce it (no `gh`, and macOS runners are the
  stuck legs).

### G2 — C16: the manual review of record is truncated and unapproved (exit blocker)

- `phase5-results/c16-divergence-review.md`: 15,496 B, 243 terminated lines + unterminated L244,
  SHA-256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, tracked/unmodified;
  content stops at `` (`#[ ``, with **no D5 analysis, no final D1-D5 register, no criterion
  verdict** (`plans/work-p5-c16-status-s25.md` §2; `plans/work-p5-c16-preservation-check-s25.md`).
- Approved route exists: `plans/work-p5-c16-completion-plan-s24.md` (APPROVED by
  `plans/review-p5-c16-completion-plan-s24.md`) requires a companion with sections §A-§H, original
  preserved byte-exact.
- Companion state: `plans/phase5-c16-truncation-companion-draft-s24.md` is superseded by
  `plans/phase5-c16-truncation-companion-draft-fix-s24.md` (untracked); its review
  `plans/review-phase5-c16-truncation-companion-draft-s24.md` is **CHANGES_REQUESTED**; the fix
  draft has not been reviewed, and no companion file exists in `phase5-results/` (behind the
  authorization gate).
- Closing condition: reviewed companion completion in `phase5-results/` (original untouched), with
  §A-§H and a per-deviation verdict.

### G3 — C16: open deviations and unanswered user decisions (exit blocker)

From `plans/work-p5-c16-status-s25.md` §1 and `plans/work-p5-c16-user-brief-status-s25.md`:

| Item | State | Evidence / note |
|---|---|---|
| D3-ECC (fallback vs native ECC) | **OPEN, blocks C16** | Probe re-run at `e1b9066` in `plans/work-p5-c16-ecc-probe-s25.md`: a 37-byte valid partial codeword returns **37 bytes** from `memdio_rs.ecc_decode` (Python fallback) vs **5 bytes** from `memdio_rs_native`; no source fix landed |
| D3 (corrupt partial-block boundary) | **OPEN** | distinct from D3-ECC; `memdio-rs/src/lib.rs` L157-L204 / L541-L557 |
| D1 (retracted framing claim) | Retracted; **record reconciliation open** | `plans/work-p5-c16-deviation-disposition-fix-s24.md` |
| D2 | APPROVED (N1) with corrected numbers | same disposition doc |
| D4 | Corrected claim; historical allegation to ground or withdraw | same |
| D5 (PyO3 export scope) | **Unclassified** — needs user/supervisor scope declaration | no executed equivalence |
| User decision O1 (code fix) / O2 (user-approved exception E7/E8) / defer | **OPEN** — no ruling recorded | `grep -nE '\bE7\b|\bE8\b' decisions.md` returns no match; `plans/work-p5-c16-decision-options-s24.md` |

- Closing condition: user ruling (O1 or O2) recorded in `decisions.md`, with D3-ECC/D3/D4/D5
  dispositioned and evidence recorded in Phase 5 evidence — per `plans/phase5-exit-criteria.md:20`.

### G4 — C16: exception ledger contradicts the live source

- `plans/phase5-exception-ledger.md:10` (and note `:18`) still records **E2 OPEN** and asserts
  "`dsp.rs`/`lib.rs` still call libm … H8 has not landed." That is stale: H8's shared polynomial is
  present (`memdio-rs/src/dsp.rs:109` `fn sincos_poly(x: f64)`, used by `sin`/`cos` at L128-L135),
  and `phase5-report.md` records H8 as DONE.
- Impact: the ledger cannot yet serve as the "every deviation has an approved entry" register that
  C16 requires. Closing condition: reconcile the ledger to H8-landed reality without adding any
  unapproved exception.

### G5 — C12: no criterion-level approval; CR families still open

- Criterion outcome explicitly not approved (`plans/work-p5-c12-status-s25.md` §5).
- Partial approvals (2): `plans/review-p5-c12-evidence-header-check-fix2-s24.md`,
  `plans/review-work-p5-c12-replayability-check-fix-s24.md`.
- CHANGES_REQUESTED files (9; 3 effectively closed):
  `plans/review-p5-c12-finish-s24.md`, `plans/review-p5-c12-finish-fix-s24.md`,
  `plans/review-p5-c12-evidence-header-check-s24.md` (closed by A1),
  `plans/review-p5-c12-evidence-header-check-fix-s24.md` (closed by A1),
  `plans/review-p5-c12-versions-reconcile-s24.md`,
  `plans/review-p5-c12-replayability-check-s24.md` (superseded by A2),
  `plans/review-work-p5-c12-doc-link-check-s24.md`,
  `plans/review-work-p5-c12-replayability-recheck-s24.md`,
  `plans/review-work-p5-c12-replayability-recheck-fix-s24.md`.
- 4 open CR families; 3 deliverables unreviewed:
  `plans/work-p5-c12-versions-reconcile-fix-s24.md`,
  `plans/work-p5-c12-doc-link-check-fix-s24.md`,
  `plans/work-p5-c12-replayability-recheck-fix2-s24.md` (the "finish" family still has only the
  proposal `plans/work-p5-c12-finish-fix2-proposal-s24.md`).
- Evidence itself is strong: the 7-step loop (`fmt`, `clippy`, `test`, `machete`, `deny`, `maturin`,
  `pytest`) all exit 0 at 07:46:04-11Z; 115 tests; 12/12 input hashes reproduce. `cargo deny` emits
  3 non-fatal license warnings.
- Closing condition: re-reviews of the three deliverables plus a criterion-12 sign-off (or a
  consolidation doc with an APPROVED verdict).

### G6 — C11: no re-issued approval after its condition was met

- `plans/review-p5-c10-c11-c15-verify-fix-s24.md` approved a report that keeps C11
  "CONDITIONAL / UNVERIFIED pending valid parity-test evidence";
  `plans/review-p5-c10-c11-status-recheck-fix-s24.md` (CHANGES_REQUESTED) demanded the wording be
  narrowed to "C4-C8 evidence + G6 greps", not "all six commands".
- The demanded evidence now exists and is approved: C4 `plans/review-p5-c4-evidence-s24.md`, C5
  `plans/review-p5-c5-evidence-s24.md`, C6 `plans/review-p5-c6-evidence-s24.md`, C7
  `plans/review-p5-c7-mapping-verify-s23.md`, C8 `plans/review-p5-c8-ready-check-fix4-s24.md`;
  the G6 greps pass live (`plans/work-p5-c9-c10-c11-c15-recheck-s25.md` §1-§4).
- Closing condition: one review note that C11's condition is satisfied; or accept the C11 row as
  PASS on the strength of the C4-C8 approvals (a documentation decision, not new evidence).

### G7 — `phase5-results/INDEX.md` is stale/incorrect on at least six rows

| Row | INDEX claim | Live fact |
|---|---|---|
| 2 | macOS evidence `PENDING` | criterion 2 is local-only; macOS belongs to C13 |
| 9 | "command is `grep -r -v ... plans/phase5-exit-criteria.md`; not acceptance-grade" | `phase5-results/c9-no-tolerance-grep.txt` contains the correct inverted grep over the verbatim criterion file set, exit 0, full header |
| 10 | header incomplete | `c10-no-pymc-grep.txt` has command, tool versions, host, UTC, exit 0 |
| 11 | header missing | `c11-no-conditional-ecc-grep.txt` carries the same header block |
| 12 | "clippy/machete/deny BLOCKED" | PASS since 07:46Z (`phase5-results/c12-rust-verification-loop.txt`) |
| 15 | header incomplete | `c15-parity-doc-set-equality.txt` has both commands, versions, host, UTC, exits |
| header line | "only `local-evidence.md` and `INDEX.md` committed" | `git ls-files phase5-results` = 2,310 tracked files |
| 16 | `PENDING` (reason not stated) | PENDING/BLOCKED for the reasons in G2-G4 |

- Closing condition: an edit task rewrites INDEX rows 2, 9, 10, 11, 12, 15, 16 and the
  presence-check line. **Not done here (read-only).**

### G8 — no HEAD re-execution for C4, C7, C8 (and C12)

- C4: `plans/work-p5-c4-recheck-s25.md` ran only `pytest --collect-only`; the two evidence files are
  byte-identical to the snapshot (`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST{0,1}.txt`).
- C7: `plans/work-p5-c7-status-s25.md` re-read `phase5-results/c7-optout-leg-s24.txt`; no rerun.
- C8: `plans/work-p5-c8-status-s25.md` verified source/test/workflow byte-identity and the native
  `.so` hash; no rerun.
- C12: `plans/work-p5-c12-status-s25.md` reconciled the 07:46Z logs read-only; no rerun.
- Residual risk: local green-ness can drift with rustup/advisory-DB/runner state. Closing condition
  (if a fresh stamp is wanted): re-execute each criterion command at `e1b9066` and attach outputs.

### G9 — C14 residual audit gaps

- `plans/review-p5-c14-parta-exit-audit-s24.md` (CHANGES_REQUESTED) found the Part A verification
  snippet in `plans/work-p5-c14-repro-recheck-s24.md:47-59` was **fail-open** (a FAIL verdict could
  exit 0). The fix `plans/work-p5-c14-parta-exit-audit-fix-s24.md` makes the snippet fail-closed but
  labels its output scratch-only (`/tmp/opencode/c14_cli.json`) and is **unreviewed**.
- `plans/review-work-p5-c14-fixture-hash-final-census-s24.md` (CHANGES_REQUESTED) demanded a
  complete 24-file hash census. `plans/work-p5-c14-fixture-census-s25.md` supplies it (24/24
  byte-identical to the snapshot; PASS) but is **unreviewed**; it also corrects the s24
  misattribution of `memdio-rs/Cargo.lock`'s hash as the C14 evidence hash.
- These do not undo the approved C14 result (the evidence JSON and its re-aggregation are approved);
  they are audit-trail gaps. Closing condition: review the two s25/s24 fix files.

### G10 — C5/C6 evidence provenance key

- The approved evidence is keyed to the earlier snapshot manifest
  `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` (see
  `plans/review-p5-c5-evidence-s24.md`), not the final-s24 manifest `b3944c7e…`.
- The s25 reruns (`plans/work-p5-c5-determinism-s25.md`, `plans/work-p5-c6-loader-parity-s25.md`)
  are green at `e1b9066`, so acceptance is unaffected. Closing condition: one provenance note, or
  leave as a historical-record caveat.

### G11 — C2 macOS leg

- `phase5-results/INDEX.md` row 2 and `plans/work-p5-gap-table-fix2-s24.md` §3.3 call C2 "partial"
  because a macOS file is missing. Criterion 2's own text (`plans/phase5-exit-criteria.md:9`) is
  **Local-only** and names only `cargo test --locked --test byte_parity`.
- So C2 is PASS; the macOS leg is a C13/matrix-completeness concern. Closing condition: none for
  C2; do not restate it as a C2 gap.

### G12 — unreliable s25 header artefact (do not use)

- `plans/work-p5-evidence-header-check-s25.md` reports "Compliant Files: None found" and lists
  binary `.so` files and documentation as missing headers; its own list contradicts direct
  inspection of `c1-goldens-check-final-s24.txt`, `c9-…txt`, `c10-…txt`, `c11-…txt`,
  `c15-…txt` (all carry full headers) and `plans/work-p5-gap-table-fix2-s24.md` §5 (11 compliant).
- Treat it as a failed mechanical scan; superseded by
  `plans/work-p5-c9-c10-c11-c15-recheck-s25.md` §0-§4.

---

## 5. Corrections this compilation makes to prior tables

| Prior document | Correction |
|---|---|
| `plans/work-p5-gap-table-fix2-s24.md` (§3.1 row 16) | C16 is **not** "review complete, rerun pending": the review is truncated at 15,496 B with no D5/verdict, and the companion is unauthorised and its draft is CHANGES_REQUESTED (G2). |
| `plans/work-p5-gap-table-fix2-s24.md` (§3.3) | C2 is not "partial"; criterion 2 is local-only (G11). |
| `plans/work-p5-phase5-final-report-draft-s24.md:40-41` | C5 and C6 **do** have dedicated APPROVED reviews (`review-p5-c5-evidence-s24.md`, `review-p5-c6-evidence-s24.md`). |
| `plans/work-p5-phase5-final-report-draft-s24.md:44-46,50` | C9/C10/C11/C15 evidence files are acceptance-grade with complete headers; the INDEX claims to the contrary are stale (G7). C11 remains conditional (G6). |
| `phase5-results/INDEX.md` | Rows 2, 9, 10, 11, 12, 15, 16 and the presence-check line are stale/incorrect (G7). |
| `plans/work-p5-evidence-header-check-s25.md` | Not usable; see G12. |

---

## 6. Read-only statement

Only `plans/work-p5-exit-table-s26.md` (this file) was created. The task executed no test, build,
benchmark, probe or Git mutation; it read files and ran read-only `git rev-parse`, `git log`,
`git status`, `git ls-files`, `ls`, `stat`, `sha256sum`, `wc`, and text searches. All numeric facts
are quoted from the cited evidence/review/report files at their own capture times; the HEAD-level
live checks are the s25 reports named in §2 and are themselves unreviewed.

**Files created:** `plans/work-p5-exit-table-s26.md`.
