# Phase 5 local exit report — DRAFT (session 26)

**Task:** P5-REPORT-DRAFT-S26 — redraft the Phase 5 local exit report against the evidence state on
disk at the current HEAD.
**Mode:** READ-ONLY. Only this report file was written. No source, test, evidence, plan, decision,
ledger or `PARITY.md` edit; no Git mutation; no test, build, benchmark or network call. Every size,
hash, verdict and CI fact below is quoted from a file read at capture time.
**Capture:** 2026-12-17T14:00–14:15Z. **Worktree:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), committed 2026-12-17T10:41:26Z.
**Criteria:** `plans/phase5-exit-criteria.md`, SHA-256
`3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` (read in full).
**Predecessor:** `plans/work-p5-phase5-final-report-draft-s24.md` (91 lines, capture 08:3xZ @ `64fae9b`)
— this draft supersedes its status rows, not its structure.

---

## 0. Exit determination

**Phase 5 is NOT ready to exit locally, and is not ready to exit on CI either.**

- **14 of 16 criteria** have a real local proof artifact on disk whose proof command returned the
  required result; all of them were captured at `64fae9b`, not at the current `e1b9066`.
- **C13 is BLOCKED**: no green parity run exists and the two required CI evidence files are absent.
- **C16 is PENDING/BLOCKED**: the manual divergence review of record is truncated mid-sentence and no
  review approves it.
- **C12 has no criterion-level approval**: its transcript says `C12-VERDICT=PASS`, but every approval
  is scoped to the header or to replayability; 13 of 15 criterion-scoped C12 reviews are
  CHANGES_REQUESTED.
- **C11 is conditionally approved only**: its grep evidence is bound and approved, but the approving
  review left the criterion itself CONDITIONAL pending parity evidence, and no review re-issued C11
  after that condition was met.
- **C1, C2 and C7 have binding gaps**: the approvals name earlier evidence generations (C1, C2) or do
  not name the file at all (C7).

This document is a draft for the supervisor. It is **not** an exit declaration and must not be cited
as one.

---

## 1. Evidence state, criteria 1–16

Sizes and SHA-256 prefixes were measured today; the full hashes are in
`plans/work-p5-evidence-map-s26.md`.

| # | Status | Final evidence file (size; SHA-256 prefix) | Captured | Evidence approval |
|---|---|---|---|---|
| 1 | PASS (local) | `phase5-results/c1-goldens-check-final-s24.txt` (5,093 B; `0b8f76d477c1`) — two `--check` runs, exit 0, 21 output bytes each, `C1-VERDICT=PASS` | 07:52Z, frozen-snapshot header | APPROVED (`review-p5-c1-snapshot-evidence-fix-s24`; `review-p5-c1-c2-rerun-fix2-s24`) but both name the earlier 1,264 B file |
| 2 | PASS (local, Debian) | `phase5-results/c2-byte-parity-final-s24.txt` (7,551 B; `b3edf050087c`) — 72 passed, exit 0 | 07:52Z | APPROVED (`review-p5-c2-snapshot-evidence-s24`) but names the earlier 4,249 B file |
| 3 | PASS (local) | `phase5-results/c3-native-python-byte-parity-final-s24.txt` (5,516 B; `7dbc44e7dc1d`) — 11 passed | 07:52Z | APPROVED (`review-p5-c3-final-evidence-s24`, `review-work-p5-c3-pairing-recheck-fix-s24`) — **bound** |
| 4 | PASS (local, Debian py3.11) | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` (2,818 B; `8787971e9884`) and `…USE_RUST1.txt` (2,817 B; `8d94c63ba0a6`) — 0 skips, both "stands as PASS" | 04:35Z | APPROVED (`review-p5-c4-evidence-s24`); binds RUST0 only |
| 5 | PASS (local) | `phase5-results/c5-codec-determinism-s24.txt` (858 B; `9e2b13531429`) — `4 passed`, `skip_or_failure_check=PASS` | s24 | APPROVED (`review-p5-c5-evidence-s24`) |
| 6 | PASS (local) | `phase5-results/c6-loader-pipeline-parity-s24.txt` (1,895 B; `f157e6541ede`) — 12 passed | s24 | APPROVED (`review-p5-c6-evidence-s24`) |
| 7 | PASS (local, carry-forward) | `phase5-results/c7-optout-leg-s24.txt` (1,256 B; `7cf065056d82`) — 16 passed, exit 0 | 06:51:07Z, HEAD `64fae9b` | APPROVED **narrow** (`review-p5-c7-mapping-verify-s23`, 04:27) which predates the file and names no artifact of record |
| 8 | PASS (local) | `phase5-results/c8-red-leg-scratch-venv.txt` (35,134 B; `c2c29cfbe7b8`, import failure + `forbidden_ABSENT`) and `c8-native-green-run.txt` (1,212 B; `49e12730d1c8`, 81 passed) | 07:4xZ | APPROVED (`review-p5-c8-ready-check-fix4-s24`); binds the red leg |
| 9 | PASS (local) | `phase5-results/c9-no-tolerance-grep.txt` (720 B; `a3e5cb748619`) — inverted grep, empty match set | 2026-12-16 18:45:20Z | APPROVED (`review-p5-c9101115-audit-s23`; restated `review-work-p5-c9-c10-c15-status-fix-s24`) |
| 10 | PASS (local) | `phase5-results/c10-no-pymc-grep.txt` (447 B; `311b2b005cb5`) — empty after the `DSP` filter | 2026-12-16 18:45:20Z | APPROVED (`review-p5-c9101115-audit-s23`) |
| 11 | PASS (local, conditional) | `phase5-results/c11-no-conditional-ecc-grep.txt` (399 B; `8c002f6e9789`) — exit 0, no matches | 2026-12-16 18:45:20Z | APPROVED for the grep only; `review-p5-c10-c11-c15-verify-fix-s24` leaves **C11 itself CONDITIONAL/UNVERIFIED** |
| 12 | PASS transcript, **unapproved** | `phase5-results/c12-rust-verification-loop.txt` (6,875 B; `743c2444edc7`) — `C12-VERDICT=PASS`, 115 tests, 7 steps exit 0 in `c12-raw-final-s24-fix2/` | 07:46:33Z | **No criterion-level approval.** Two narrow approvals (header, replayability) vs 13 CHANGES_REQUESTED |
| 13 | **BLOCKED** | **none.** `phase5-results/c13-parity-ci-run.json` and `phase5-results/ci/<run-id>/matrix-jobs.json` do not exist; there is no `phase5-results/ci/` directory | — | Only *contract* approvals (presence audit, job-id facts, capture-acceptance prep); none approves a green run |
| 14 | PASS | `phase5-results/c14-phase4-schema-fixture.json` (9,403 B; `8828a0f0326a`) — `criterion: 14`, 4 fixtures, `has_aggregate_subcommand: false` | s24 | APPROVED (`review-p5-c14-repro-recheck-fix-s24`; `review-p5-c14-command-check-s24`) |
| 15 | PASS | `phase5-results/c15-parity-doc-set-equality.txt` (2,342 B; `5d62a9689d47`) — "Verdict: PASS", set equality both directions | 2026-12-16 | APPROVED (`review-p5-c9101115-audit-s23`) |
| 16 | **PENDING** | `phase5-results/c16-divergence-review.md` (15,496 B; `f8c77bdc7f50`) — **truncated**: 243 lines + unterminated L244 ending `` #[ ``, no D5, no overall verdict | s23/s24 | **No evidence approval.** Plan approvals only (completion plan, D3-ECC scope); companion draft CHANGES_REQUESTED |

Tally: **14 PASS (local)** with the C1/C2/C7 binding caveats and the C12 approval gap · **1 BLOCKED**
(C13) · **1 PENDING** (C16).

---

## 2. How strong the approvals are

- **Bound approvals (11):** C3, C4 (RUST0 only), C5, C6, C8 (red leg), C9, C10, C11 (grep scope),
  C12 (header scope), C14, C15. Only C3's approval names path, size *and* hash.
- **Non-binding approvals (3):** C1 and C2 (approvals name earlier generations; the `-final-s24` files
  are named only by an inventory audit / a CHANGES_REQUESTED review), C7 (review approves the mapping
  work and never names the evidence file, and predates it).
- **No evidence approval (2):** C13 (nothing to approve) and C16 (document incomplete).
- **Verdict-in-name is not approval:** the s25/s26 reviews named `review-work-p5-c<nn>-*` are mostly
  CHANGES_REQUESTED and review *recheck reports*, not evidence. Per
  `plans/work-p5-fix-triage-s26.md`, 71 of 72 resolvable P5 CHANGES_REQUESTED reviews are still open;
  they do not withdraw the evidence verdicts but they do mean the surrounding reporting is unapproved.

---

## 3. Hard blockers to a local exit

### 3.1 C13 — no green CI parity run (exit blocker)

- Required files absent: `phase5-results/c13-parity-ci-run.json`, `phase5-results/ci/<run-id>/matrix-jobs.json`.
- The workflow itself is correct: `.github/workflows/parity.yml` defines 16 cells
  (`ubuntu-latest`/`macos-latest` × Python 3.11–3.14 × `MEMDIO_USE_RUST` 0/1).
- Live CI fact: the tip run `50034004995` was **queued** with all 8 `ubuntu-latest` jobs `success` and
  all 8 `macos-latest` jobs never started; the only *completed* parity run on the branch is
  `49016910869` (2026-12-12) = **failure, all 16 jobs**; a repo-wide `status=success` query returns
  `total_count: 0`.
- This host can observe but not produce the run (no `gh`; macOS runners are the stuck legs).
- **Closing condition:** a parity run at the branch tip with all 16 jobs `success`, plus the two JSON
  captures, plus a review of that run.

### 3.2 C16 — the divergence review is truncated and unapproved (exit blocker)

- The file stops mid-sentence; **D5 is missing**, and there is no final D1–D5 register and no criterion
  verdict. It is byte-identical to its HEAD blob, so this is not local damage.
- Open deviations behind it: **D3-ECC** (37-byte partial codeword → 37 bytes from the Python fallback
  vs 5 bytes from `memdio_rs_native`), **D3** (corrupt partial-block boundary), D4 (historical
  allegation to ground or withdraw), **D5** (PyO3 export scope, unclassified).
- No user ruling was recorded for code fix (O1) vs user-approved exception (O2); `decisions.md` has no
  E7/E8 entry.
- **Closing condition:** a reviewed completion companion in `phase5-results/` with §A–§H and a
  per-deviation verdict (original preserved byte-exact), plus the O1/O2 ruling in `decisions.md`.

---

## 4. Criterion-level gaps short of "blocked"

| Gap | State | Closing condition |
|---|---|---|
| **C12 sign-off** | Transcript PASS at 07:46Z; only header/replayability approvals; 13 CR reviews | One criterion-level review of `c12-rust-verification-loop.txt` at its current hash |
| **C11 sign-off** | Grep APPROVED; criterion left CONDITIONAL pending C4–C8 parity evidence, which now exists on disk | A review re-issuing C11 as approved (or a recorded exception) |
| **C1/C2 binding** | Final 5,093 B / 7,551 B files not named by the approving reviews | A review that names the final files and their hashes |
| **C7 binding** | Evidence approved only "in substance" by a narrow, earlier review | A criterion-7 review that names `c7-optout-leg-s24.txt` |
| **No HEAD re-execution** | C4, C5, C6, C7, C8, C9 run only at `64fae9b`; DSP/parity sources changed after it | Re-run each criterion command at `e1b9066` and capture fresh evidence |
| **C2 macOS leg** | Debian-only evidence; 16-cell matrix is C13's job | Authorized Mac run, or record the leg as deferred (§4 of the criteria doc) |
| **C14 residual** | Fixture and CLI contracts approved; two audit items still open in older CRs | Close the C14 CRs listed in `plans/work-p5-fix-triage-s26.md` |

Non-blocking but exit-relevant hygiene: `phase5-results/INDEX.md` is stale/incorrect on at least six
rows (it wrongly calls C9's command wrong and C10/C15 headers incomplete) — do not use it as the
evidence index; use `plans/work-p5-evidence-map-s26.md`.

---

## 5. What is solid today

1. **A verified snapshot of record**: `phase5-results/source-snapshot-final-s24/manifest.json`,
   id `p5-final-s24-20261217T075112Z-faa149c6`, 1,542 files / 30,602,759 bytes; 31/31 manifest entries
   reproduced and the verifier returns PASS.
2. **14 criteria with real local transcripts**, each carrying its exact command, host, Python/rustc
   versions and a terminal verdict line.
3. **A clean evidence tree**: `phase5-results/` is git-clean; the C1/C2/C3 final evidence files are
   byte-identical to their HEAD blobs.
4. **Correct CI workflow and artifact names**, verified independently of any green run.

---

## 6. Decisions needed from the user (no agent can supply these)

1. **Authorize the CI push** for C13 (D-011/D-012 govern pushes/merges). Without a green tip run and
   the two JSON captures, C13 cannot be closed by any amount of local work.
2. **Rule on C16**: O1 (fix the D3-ECC / D3 divergences in source) or O2 (record an approved exception
   in `decisions.md`), and declare the **D5** scope. The companion cannot be finalized before this.
3. **Optional**: authorize a Mac Mini byte-parity run for the C2 macOS leg, else record it as deferred
   under the criteria document's "may be deferred" list.

---

## 7. Ordered path to an exit declaration (shortest first)

1. Re-run C4–C9 at `e1b9066` and capture fresh evidence (removes the stale-HEAD class of objections).
2. Obtain C12 criterion-level sign-off, then C11 re-issue.
3. Get C1/C2/C7 binding reviews on the final files.
4. Complete C16 (needs decision 2) and review the companion.
5. Authorize the CI push, capture the green run (needs decision 1), review C13.
6. Rebuild `phase5-results/INDEX.md` from the evidence map, then write the final exit report.

---

## 8. Read-only statement

Only `plans/work-p5-report-draft-s26.md` was created. No other file was written or modified; no Git
mutation, no test, no benchmark, no network. Counts and hashes are scoped to 2026-12-17T14:00–14:15Z on
a concurrently edited worktree.
