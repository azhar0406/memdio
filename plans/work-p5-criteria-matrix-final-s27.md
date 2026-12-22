# Phase 5 criteria 1–16 evidence matrix — final (s27, read-only)

**Task:** one table mapping every Phase 5 exit criterion to (a) the evidence file(s) that currently
exist under `phase5-results/`, (b) the latest evidence-review verdict, (c) the file's last
sha256/date, and (d) the open blocker — with C13 (CI-only, user-gated) and C16 (pending reviews /
final approval) called out explicitly.
**Mode:** READ-ONLY. Only this file is written. No evidence, plan, source, index, ledger or
`decisions.md` edit; no test, build, snapshot or benchmark; no Git-mutating command (only
`git status --porcelain`, `git rev-parse`, `git diff --name-only`).
**Capture:** 2026-12-18 · `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`) · worktree dirty (`memdio_rs/__init__.py`,
`memdio-rs/README.md`, `PARITY.md`, `decisions.md`, ledger, `status.md`, `memdio-issues.md` all ` M`).

| Input | Identity | Used for |
|---|---|---|
| `plans/phase5-exit-criteria.md` | 29 L | the 16 criterion texts + the Local-only / CI tags (`:5-20`) |
| `plans/work-p5-evidence-map-s26.md` | 177 L · full per-criterion hashes | column semantics (`:17-31`), prior binding audit (`:42-57`, `:63-125`) |
| `plans/work-p5-exit-table-s26.md` | status table + approval anatomy (`:65-105`) | criterion-level verdicts |
| `plans/work-p5-refreeze-plan-s27.md` | 80 L · `591a802f…` | post-fix disposition per criterion (`:62-79`) |
| `plans/work-p5-c16-final-gate-status-s27.md` | 12,207 B · 09:46Z | C16 open-item register (`:45-118`) |
| `plans/work-p5-c16-companion-refcheck-s27.md` | 12,613 B · 09:57Z | C16 companion citation state (`:12-40`) |
| `plans/work-p5-c13-user-request-s27.md` | 8,083 B · 08:52Z | C13 user-only asks (`:22-40`) |
| `plans/work-p5-c13-matrix-audit-s27.md` | — | 16-cell matrix definition |
| `plans/work-p5-c15-rerun-s27.txt` | 2,964 B · 09:21:29Z | post-`PARITY.md` c15 proof |
| `plans/work-p5-postfix-parity-run-s27.{md,txt}` | 09:09Z | post-fix local suite state |

---

## 0. Bottom line

**Phase 5 cannot exit. 7 of 16 criteria are approved *and* byte-bound to the file on disk; 5 are
approved but the approving review names an earlier/sibling file; 1 is conditional; 3 (C12, C13, C16)
have no criterion-level approval at all.** Independently of the review ledger, the Python ECC fix
(12-18 08:23:52Z, `memdio_rs/__init__.py` → `79db5302…e6ee4`) invalidates the *re-execution* premise
of **11** criteria whose evidence predates it — those files still say PASS for the bytes of 12-17,
not for the current source. Only C2, C12 and C14 are provably unaffected (Rust/fixture inputs
byte-identical, `plans/work-p5-refreeze-plan-s27.md:65,75,77`).

The two hard, non-delegable blockers are unchanged:

- **C13** — no evidence exists and none can exist without a committed SHA, a read-only `Actions: read`
  credential and a dispatched/observed CI run: **user-only** actions (`plans/work-p5-c13-user-request-s27.md:15-40`).
- **C16** — evidence exists but is PENDING: every s27 C16 review is CHANGES_REQUESTED and the final
  sign-off review has no approved successor (`plans/work-p5-c16-final-gate-status-s27.md:60-118`).

---

## 1. How to read the matrix

Three verdict columns, deliberately separate (semantics from `plans/work-p5-evidence-map-s26.md:17-31`):

- **Approval of record (binding)** — the review that adjudicated *this criterion's evidence*, read
  literally from its verdict line, plus whether it names the exact file now on disk:
  `bound` / `version-mismatch` (names an earlier generation) / `unbound` (names no file of this
  criterion) / `conditional` / `none`.
- **Latest criterion-scoped review** — the newest `plans/review-*c<N>-*.md` on disk. These s26/s27
  files almost always review a *work report about* the evidence, so their verdict neither re-opens
  nor withdraws the approval of record; it is listed because "latest verdict" was asked for.
- **Post-fix state** — whether the evidence still describes the live source after the 08:23:52Z ECC
  fix and the `PARITY.md` edit (09:11:28Z): `frozen` (inputs unchanged), `stale — re-run`
  (criterion re-execution pending), `blocked`, or `pending`.

Sizes, sha256 prefixes and mtimes below were read live at this capture; full hashes for the s24
generation are in `plans/work-p5-evidence-map-s26.md:63-125` and reproduce.

---

## 2. The matrix

### 2.1 Criteria 1–8

| # | Criterion (`phase5-exit-criteria.md`) | Evidence file(s) on disk — B · sha256 · mtime (UTC) | Approval of record (binding) | Latest criterion-scoped review (scope) | Post-fix state · open blocker |
|---|---|---|---|---|---|
| 1 | Golden vectors stable (`:5`) | `phase5-results/c1-goldens-check-final-s24.txt` — 5,093 · `0b8f76d477c18c27…` · 12-17 07:52 | `review-p5-c1-snapshot-evidence-fix-s24.md` APPROVED (12-17 08:22) — **version-mismatch**: names the 1,264 B `-s24` file (`work-p5-evidence-map-s26.md:63-68`) | `review-work-p5-c1-l1-10-bo-s26.md` APPROVED (12-18 06:16), report scope | **stale — re-run.** Final file is not byte-bound; regenerate after the ECC fix (runbook step 1) |
| 2 | Rust byte parity (`:6`) | `phase5-results/c2-byte-parity-final-s24.txt` — 7,551 · `b3edf050087cbc7a…` · 12-17 07:52 | `review-p5-c2-snapshot-evidence-s24.md` APPROVED (12-17 06:53) — **version-mismatch**: names the 4,249 B `-s24` file; "largest binding gap" (`work-p5-evidence-map-s26.md:69-73`) | `review-work-p5-c2-l61-100-bo-s26.md` **CHANGES_REQUESTED** (12-18 06:21), no fix file on disk | **frozen** (Rust inputs identical, `work-p5-refreeze-plan-s27.md:65`). Blocker: binding gap + open CR. The macOS leg is *not* required — criterion is Local-only and the Mac Mini run is "optional only with written authorization" (`phase5-exit-criteria.md:3,25`) |
| 3 | Native/Python byte parity + guards (`:7`) | `phase5-results/c3-native-python-byte-parity-final-s24.txt` — 5,516 · `7dbc44e7dc1db1c0…` · 12-17 07:52 | `review-p5-c3-final-evidence-s24.md` APPROVED (12-17 08:06) — **bound** (path + hash), plus `review-work-p5-c3-pairing-recheck-fix-s24.md` APPROVED (09:02) | `review-work-p5-c3-l55-73-bn-s26.md` APPROVED (12-18 06:14) | **stale — re-run.** This is the direct verdict on the fallback fix (test treats `memdio_rs` as authority, `work-p5-refreeze-plan-s27.md:66`) |
| 4 | Codec matrix (`:8`) | `…-local-debian-py3.11-USE_RUST0.txt` — 2,818 · `8787971e98844e41…` · 12-17 04:35; `…USE_RUST1.txt` — 2,817 · `8d94c63ba0a6a146…` · 04:35 | `review-p5-c4-evidence-s24.md` APPROVED (12-17 06:51) — **bound for RUST0 only**; RUST1 named by no review (`work-p5-evidence-map-s26.md:77-80`) | `review-work-p5-c4-l25-34-bp-s26.md` APPROVED (12-18 06:41) | **stale — re-run both legs.** Highest-priority pair: the `USE_RUST=0` leg *is* the changed fallback |
| 5 | Determinism (`:9`) | `phase5-results/c5-codec-determinism-s24.txt` — 858 · `9e2b135314297235…` · 12-17 06:50 | `review-p5-c5-evidence-s24.md` APPROVED (12-17 06:53) — **bound** | `review-work-p5-c5-l10-19-bp-s26.md` APPROVED (12-18 06:37) | **stale — re-run.** One local leg; the 16-cell matrix belongs to C13, not here (`phase5-exit-criteria.md:9`) |
| 6 | Loader contract (`:10`) | `phase5-results/c6-loader-pipeline-parity-s24.txt` — 1,895 · `f157e6541edecdf0…` · 12-17 07:15 | `review-p5-c6-evidence-s24.md` APPROVED (12-17 07:44) — **bound** | `review-work-p5-c6-l1-9-bo-s26.md` APPROVED (12-18 06:36) | **stale — re-run** (loader + fallback path) |
| 7 | Opt-out/fallback leg (`:11`) | `phase5-results/c7-optout-leg-s24.txt` — 1,256 · `7cf065056d829720…` · 12-17 06:51 | `review-p5-c7-mapping-verify-s23.md` APPROVED **(narrow)** 12-17 04:27 — **unbound**: names `c4-*`, predates this file (`work-p5-evidence-map-s26.md:87-90`) | `review-work-p5-c7-optout-claims-check-fix-s26.md` APPROVED (12-18 05:02) | **stale — re-run.** Also no HEAD re-execution (gap G8, `work-p5-exit-table-s26.md:231-241`) |
| 8 | Native-required gate fails without native (`:12`) | red `phase5-results/c8-red-leg-scratch-venv.txt` — 35,134 · `c2c29cfbe7b89724…` · 12-17 03:45; green `phase5-results/c8-native-green-run.txt` — 1,212 · `49e12730d1c8706a…` · 03:35 (81 passed in 38.12 s) | `review-p5-c8-ready-check-fix4-s24.md` APPROVED (12-17 07:52) — red leg **bound**; green file only header-audited (`work-p5-evidence-map-s26.md:91-95`) | `review-work-p5-c8-red-l61-120-bo-s26.md` **CHANGES_REQUESTED** (12-18 06:29); fix `plans/work-p5-c8-red-l61-120-bo-fix-s26.md` (06:35) **unreviewed** | **stale — re-run the pair** (green must pair with the new C3). Blocker: open CR + unreviewed fix; red leg needs a scratch venv with network |

### 2.2 Criteria 9–16

| # | Criterion (`phase5-exit-criteria.md`) | Evidence file(s) on disk — B · sha256 · mtime (UTC) | Approval of record (binding) | Latest criterion-scoped review (scope) | Post-fix state · open blocker |
|---|---|---|---|---|---|
| 9 | No numeric tolerance (`:13`) | `phase5-results/c9-no-tolerance-grep.txt` — 720 · `a3e5cb7486198bbc…` · 12-16 18:45 | `review-p5-c9101115-audit-s23.md` APPROVED + `review-p5-c10-c11-c15-verify-fix-s24.md` APPROVED (12-17 07:44) + `review-work-p5-c9-c10-c15-status-fix-s24.md` APPROVED (09:53) — **bound** | `review-work-p5-c9-l1-13-bo-s26.md` APPROVED (12-18 06:32) | **pin-only re-run.** `INDEX.md:19,40`'s "wrong command / NOT ACCEPTANCE-GRADE" note is **stale** — the command was corrected and the correction approved |
| 10 | No `_PyMC` framing authority (`:14`) | `phase5-results/c10-no-pymc-grep.txt` — 447 · `311b2b005cb57bc8…` · 12-16 18:45 | same three approvals (12-17 04:00 / 07:44 / 09:53) — **bound** | `review-work-p5-c10-l1-9-bm-s26.md` **CHANGES_REQUESTED** (12-18 05:52); **no fix file** | **pin-only re-run.** Blocker: open CR on the report's wording (first grep vs the filtered pipeline); the evidence file itself is verified |
| 11 | No conditional ECC path (`:15`) | `phase5-results/c11-no-conditional-ecc-grep.txt` — 399 · `8c002f6e978978f1…` · 12-16 18:45 | `review-p5-c10-c11-c15-verify-fix-s24.md` APPROVED **conditionally** (12-17 07:44): grep bound, criterion left CONDITIONAL pending C4–C8 parity (`work-p5-evidence-map-s26.md:102-106`) | `review-work-p5-c11-l1-9-bo-s26.md` APPROVED (12-18 06:40) — all 9 lines byte-equal; but `review-work-p5-c11-conditional-s26.md` **CHANGES_REQUESTED** | **pin-only re-run** + **no re-issued criterion verdict** although the stated condition (C4–C8) is met on disk |
| 12 | Rust verification loop (`:16`) | `phase5-results/c12-rust-verification-loop.txt` — 6,875 · `743c2444edc7f215…` · 12-17 07:46 · `C12-VERDICT=PASS`; raw logs `phase5-results/c12-raw-final-s24-fix2/` | **none** — only header/replayability approvals; "**Not approved:** the criterion-12 outcome" (`plans/work-p5-c12-status-s25.md:85`) | `review-work-p5-c12-l91-107-bo-s26.md` **CHANGES_REQUESTED** (12-18 06:34); fix `plans/work-p5-c12-l91-107-bo-fix-s27.md` (08:21) **unreviewed** | **frozen** (`work-p5-refreeze-plan-s27.md:75`). Blocker: reviewer sign-off only — `cargo-clippy`, `cargo-machete`, `cargo-deny` are all installed at `/root/.cargo/bin` and the file records all 7 steps exit 0 (`phase5-results/c12-rust-verification-loop.txt:63-69`), so `INDEX.md:22,46`'s "tools not installed" is stale |
| 13 | CI parity matrix green for every claimed target (`:17`) | **none.** `phase5-results/c13-parity-ci-run.json` absent; `phase5-results/ci/` absent; only the workflow `.github/workflows/parity.yml` | **n/a** — contract-only approvals (`review-p5-c13-evidence-presence-audit-s24.md` APPROVED; `review-work-p5-c13-jobid-raw-facts-s24.md` APPROVED) | `review-work-p5-index-c13-c16-proposal-s27.md` APPROVED (12-18 09:42) — index rows only, does not close C13 | **blocked — user-only.** 16 cells (2 OS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, `work-p5-c13-matrix-audit-s27.md:10-14`); `gh` absent (`command -v gh` → 127); needs a committed SHA — see §4 |
| 14 | Phase 4 schema compatible (`:18`) | `phase5-results/c14-phase4-schema-fixture.json` — 9,403 · `8828a0f0326ae7fa…` · 12-16 18:47 | `review-p5-c14-repro-recheck-fix-s24.md` APPROVED (12-17 08:28) + `review-p5-c14-command-check-s24.md` APPROVED (06:47) — **bound** | `review-work-p5-c14-l1-10-bn-s26.md` APPROVED (12-18 06:12); earlier `review-work-p5-c14-l221-275-bl-s26.md` **CHANGES_REQUESTED** (06:02) with fix (06:27) **unreviewed** | **frozen** (committed Phase 4 fixtures, `work-p5-refreeze-plan-s27.md:77`). Blocker: open CR on the report only |
| 15 | Shipped docs match test suite (`:19`) | `phase5-results/c15-parity-doc-set-equality.txt` — 2,342 · `5d62a9689d4789f4…` · 12-16 18:45 (lists **6** files) | same three approvals as #9 (12-17 04:00 / 07:44 / 09:53) — **bound** | `review-work-p5-c15-evidence-recheck-bc-s26.md` APPROVED (12-18 06:34) | **stale — content drift.** `PARITY.md` was edited at 09:11:28Z (` M`, 205 L / 14,726 B / `92e07106…`) and now lists **7** test files; a plan-side rerun at 09:21:29Z is `SET EQUALITY: PASS` but is **not** in `phase5-results/` (`plans/work-p5-c15-rerun-s27.txt:39-55`) |
| 16 | No divergent shipped path / unapproved exception (`:20`) | `phase5-results/c16-divergence-review.md` — 15,496 · `f8c77bdc7f50f5ba…` · 12-17 04:28 (**truncated**, ends mid-D5) + companion `phase5-results/c16-divergence-review-completion-s24.md` — 10,716 · `7695b39716a156d4…` · 12-18 09:30 | **none.** Only the completion *plan* is approved (`review-p5-c16-completion-plan-s24.md` APPROVED 12-17 09:14); no review approves the evidence as complete | `review-work-p5-c16-companion-precheck-s27.md` **CHANGES_REQUESTED** (12-18 09:57); 6 earlier s27 C16 reviews, **all** CHANGES_REQUESTED | **pending.** Sign-off review `review-work-p5-c16-final-approval-s26.md` is CHANGES_REQUESTED with no successor — see §5 |

---

## 3. What the matrix counts

| Class | Criteria | Count |
|---|---|---|
| Approved **and** byte-bound to the file on disk | 3, 5, 6, 9, 10, 14, 15 | **7** |
| Approved, but the approval names an earlier/sibling file (binding gap) | 1, 2, 4 (RUST1 unbound), 7 (unbound), 8 (green unbound) | **5** |
| Approved **conditionally** (grep bound, criterion not signed off) | 11 | **1** |
| **No criterion-level approval** | 12 (header-scope only), 13 (contract only), 16 (plan only) | **3** |

| Post-fix state (after `__init__.py` 08:23:52Z + `PARITY.md` 09:11:28Z) | Criteria | Count |
|---|---|---|
| `frozen` — inputs provably unchanged | 2, 12, 14 | **3** |
| `stale — re-run required` (11 rows of the refreeze plan) | 1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 15 | **11** |
| `blocked` — cannot be produced by an agent | 13 | **1** |
| `pending` — manual completion + reviews | 16 | **1** |

No criterion moves to a stronger state than the s26 exit table records
(`plans/work-p5-exit-table-s26.md:31-45`); the s27 work added *fixes and reviews that are still
unapproved*, not approvals. Criterion 11's stated condition (C4–C8 parity) is now met on disk, but no
review re-issued it, so it stays CONDITIONAL (`work-p5-evidence-map-s26.md:102-106`).

---

## 4. C13 — the CI-only criterion (user-only blocker)

**Criterion text:** `.github/workflows/parity.yml` must have Ubuntu **and** macOS × Python 3.11–3.14 ×
`MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` must identify a *successful*
run with **all** matrix jobs successful, "no target silently dropped"
(`plans/phase5-exit-criteria.md:17`).

**Live state:** 16 cells required — 2 OS × 4 Python × 2 Rust toggles
(`plans/work-p5-c13-matrix-audit-s27.md:10-14`). Required evidence
`phase5-results/c13-parity-ci-run.json` **absent**; `phase5-results/ci/` **absent**; `gh` not installed
(`command -v gh` → 127). Only capture-contract documents are approved
(`review-p5-c13-evidence-presence-audit-s24.md`, `review-work-p5-c13-jobid-raw-facts-s24.md`).

**The four user-only asks** (`plans/work-p5-c13-user-request-s27.md:22-40`):

1. Approve the `EXPECTED_HEAD_SHA` as a full 40-hex SHA in an approved record — currently
   `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`, or the new tip if the ECC fix is committed first.
2. Authorize a read-only `Actions: read` credential scoped to `azhar0406/memdio` via the approved
   protected mechanism (never pasted in chat, evidence or a command line).
3. Arrange one green Parity run at that SHA (`workflow_dispatch` on `phase5-parity`, or a push).
4. Cancel stale queued runs so the latest run is the one observed.

**Two structural preconditions that are also user-gated:** a **committed** SHA (the ECC fix is
uncommitted) and the push/tag permission, which `decisions.md:62` records as **NOT AUTHORIZED**.
An agent cannot close C13 by any local action; the O6 exception is a fallback and is **not**
equivalent to green CI (`work-p5-c13-user-request-s27.md:15-18`).

---

## 5. C16 — pending reviews and final approval (the other hard blocker)

**Criterion text:** record manual code-path review and confirm every intentional deviation has an
approved `decisions.md` entry and is recorded in Phase 5 evidence
(`plans/phase5-exit-criteria.md:20`).

**Live evidence state:** the primary `phase5-results/c16-divergence-review.md` is 15,496 B /
`f8c77bdc…c1da`, **truncated mid-§D5** (final bytes `src/lib.rs:641-735` (`#[`), no overall verdict;
per-deviation "Verdict: APPROVED" lines at `:100,155,191,223` do **not** constitute an overall
approval. The companion `phase5-results/c16-divergence-review-completion-s24.md` (10,716 B /
`7695b397…`, §A–§H) now exists but is untracked and unreviewed.

**Why C16 is still PENDING** (`plans/work-p5-c16-final-gate-status-s27.md:60-118`):

- D3-ECC fix is **uncommitted and unreviewed** (`memdio_rs/__init__.py` `79db5302…`; no `.so` rebuild
  needed — no Rust source changed).
- D3 classification, D4 grounding and D5 export scope/README fixes are all "fix authored, review
  owed"; D5 additionally needs a **USER-or-SUPERVISOR declaration**.
- The companion is unreviewed and carries stale §E/§F labels; its citations were re-checked at
  09:57Z (`plans/work-p5-c16-companion-refcheck-s27.md:12-40`) and the precheck review is
  CHANGES_REQUESTED.
- **Final sign-off** `plans/review-work-p5-c16-final-approval-s26.md` (12-17 19:16Z) is
  **CHANGES_REQUESTED** and has **no fix or successor**; its one RC (decision-owner table) is not
  recorded as applied anywhere.

Every s27 C16 review on disk is CHANGES_REQUESTED (`work-p5-c16-ecc-tests-s27.md` 09:31,
`work-p5-c16-native-surface-list-fix-s27.md` 09:41, `work-p5-c16-companion-precheck-s27.md` 09:57) —
the dominant reason C16 cannot close is **review capacity, not missing work**
(`work-p5-c16-final-gate-status-s27.md:87-88`).

---

## 6. Post-fix staleness register (why 11 criteria need re-execution)

| Criterion | Consumed input | Changed at | Disposition (`work-p5-refreeze-plan-s27.md`) |
|---|---|---|---|
| 1 | `gen_parity_goldens.py` imports `memdio_rs` | `__init__.py` 08:23:52Z | regenerate `:64` |
| 3 | fallback is the test's authority | same | regenerate `:66` |
| 4 | `tests/test_codec_parity_matrix.py:36` imports `memdio_rs` | same | regenerate both legs `:67` |
| 5 | fallback + native determinism | same | regenerate both legs `:68` |
| 6 | loader + fallback | same | regenerate both legs `:69` |
| 7 | `USE_RUST=0` matrix + determinism | same | regenerate `:70` |
| 8 | green run must pair with the new C3 | same | regenerate the pair `:71` |
| 9/10/11/15 | test files / `PARITY.md` / `encoder.py` pins | `PARITY.md` 09:11:28Z | pin-only regenerate `:72-74,78` |
| 2 | `cargo test --test byte_parity` (Rust only) | — | **frozen** `:65` |
| 12 | Rust sources + 13 pins unchanged | — | **frozen** `:75` |
| 14 | committed Phase 4 fixtures | — | **frozen** `:77` |

Two corrections to that plan, both material for the matrix:

1. `:78` calls `PARITY.md` "unchanged" for C15. It is **not**: `git status --porcelain PARITY.md` →
   ` M`, 205 L / 14,726 B / `92e07106…`, and it lists 7 test files where the s24 evidence lists 6.
   C15 is content-stale, not pin-only.
2. `:36` records `memdio_rs/__init__.py` as 24,432 B; the live file is 20,568 B with the **same**
   sha256 `79db5302…` — pin by hash, never by size.

---

## 7. Documents not to use for this matrix

| Document | Defect |
|---|---|
| `phase5-results/INDEX.md` | 6+ stale rows: C5/C6/C7 "PENDING" (`:15-17`) though approved; `c9` "NOT ACCEPTANCE-GRADE / wrong command" (`:19,40`) though corrected and approved at 12-17 09:53; C12 "tools not installed" (`:22,46`) though the loop file records all 7 steps exit 0 and the tools are present; C16 "PENDING" without noting the companion; C13 "CI-ONLY" with no user-gate detail (`:23,26`) |
| `plans/work-p5-exit-live-check-s27.md` | Factually wrong: c1 "5,080 B" / "12 passed in 14.66s" (`:14`); c4 sizes swapped (`:17-18`); c10 399 B and c11 442 B (belong to the other file, `:24-25`); c12 graded from the *raw* `c12-raw-test.txt` (`:26`); c14 "27,600 B" vs live 9,403 (`:28`); c16 "Verdict: APPROVED" (`:30,69`) — the primary has no overall verdict and is truncated. **Do not cite it** |
| `plans/work-p5-refreeze-plan-s27.md:78` | C15's `PARITY.md` is not unchanged (see §6) |
| `phase5-results/c16-divergence-review.md` | Truncated by design; never read as a complete review |

## 8. Read-only statement

No file was created or edited except this matrix. No evidence, plan, source, index, ledger,
`decisions.md` or `PARITY.md` write; no test, build, snapshot, benchmark or network call; no
`git add/commit/push/mv`. All sizes, sha256 values and mtimes were read live at HEAD `e1b9066`;
the 16 criterion verdicts above rest on review files that exist on disk and were re-read, not on the
plans that summarise them.