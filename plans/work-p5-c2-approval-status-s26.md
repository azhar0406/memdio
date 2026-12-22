# P5 C2 — criterion 2 approval status and latest review verdicts (s26)

**Task:** record criterion 2's approval status and latest review verdicts with citations.
**Mode:** READ-ONLY; only this report written; no source/plan/decision/evidence edit, no Git
mutation, no build or test execution (no re-run of `cargo test` here), no benchmark, no network.
**Cutoff:** 2026-12-17 **14:11:37Z** · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Verdicts are first
`CHANGES_REQUESTED|APPROVED|BLOCKED` markers, mtimes via `stat`; snapshot copies under
`phase5-results/source-snapshot*/` excluded. Counts shift under concurrent authoring.

## 1. The criterion (what "approval" would attach to)

`plans/phase5-exit-criteria.md:6` — criterion **2**: "**Rust byte parity passes.** Proof:
`(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0. **Local-only.**"
`phase5-results/INDEX.md:12` (row 2) records evidence expectations
`c2-byte_parity-{ubuntu,macos}.txt` + `ci/<run-id>/byte_parity-{os}.log` and states
"**PRESENT (ubuntu)** … macOS file **PENDING** (needs macOS run). Ubuntu file has proper
evidence header."

## 2. Approval status at cutoff: **LOCAL PASS, RE-VERIFIED, APPROVED (scoped); NOT CLOSED**

| Layer | State | Evidence / citation |
|---|---|---|
| Recorded run (03:27:08–03:27:31Z) | exit 0 | `phase5-results/c2-byte_parity-ubuntu.txt` (header: host Debian 12 / kernel, UTC window, command) — "proper evidence header" per INDEX |
| Final-freeze capture (07:52:13Z, HEAD `64fae9b`) | exit 0 | `phase5-results/c2-byte-parity-final-s24.txt` (freeze into `source-snapshot-final-s24`); third versioned copy `c2-byte-parity-s24.txt`; the 3-file inventory (1 primary + 2 versioned) recorded at `status.md:1333` (13:06Z) |
| **Re-verification under review** | **APPROVED** | `review-work-p5-c2-byte-parity-s25.md` (**APPROVED**, mtime 13:04:23Z): command re-run at `e1b966`→"exit 0, summary `test result: ok. 72 passed; 0 failed; 0 ignored`"; `--list` count 72 consistent; cited suites exist (s1 29, s2/s4/s5 …), `s8_framed` covers C0–C6. Scope: the s25 run record — **not** a criterion closure |
| Evidence-batch review | APPROVED | `review-p5-c2-snapshot-evidence-s24.md` (06:53:23Z) — snapshot-evidence handling, not closure |
| CI-cell plan | **CHANGES_REQUESTED** | `review-p5-c2-ci-cells-plan-s24.md` (07:08:47); its fix `work-p5-c2-ci-cells-plan-fix-s24.md` is **unreviewed** at cutoff |
| Related s25/s26 audits | **CHANGES_REQUESTED** ×4 | inventory `review-work-p5-c2-inventory-s25.md` (13:05:19); inventory-verify (13:38:33); hash `review-work-p5-c2-hash-s26.md` (13:55:12); plus `review-p5-c2-rerun-s23.md` lineage closed by `review-p5-c2-rerun-fix2-s24.md` (07:50:56, APPROVED) |

**Census (all `review-*p5-c2*` files, 14:11:37Z): 8 files — 4 APPROVED, 4 CHANGES_REQUESTED,
0 BLOCKED.** No review carries a criterion-2 **closure** verdict; the two approvals are
run-record and evidence-handling approvals.

## 3. Why C2 cannot close yet

1. **macOS half missing.** INDEX expects `c2-byte_parity-macos.txt` + CI logs; `status.md:879`
   ("Phase 5 open: C2 macOS cell/CI artifact missing …") and the C13 census
   (`plans/work-p5-c13-blockers-s26.md:51–55,67–70`): **no green Parity run has ever existed**
   (31 runs, 0 success; macOS jobs queued since 10:41:32Z, 8/8 unscheduled). Criterion 2's own
   proof is "local-only", but the tracked evidence contract (INDEX row 2) and the CI-matrix
   criterion 13 keep the macOS cell outstanding; unblock paths are in
   `plans/work-p5-c13-unblock-options-s26.md` (options O1–O6).
2. **Open CR queue.** inventory-s25, inventory-verify-s26, hash-s26, ci-cells-plan (fix unreviewed)
   — any of these can alter the C2 evidence index once re-reviewed.
3. **No approval of the criterion itself** — approvals above bind to individual deliverables
   (a recorded+re-run test, evidence headers), per their own "Verified" sections.

## 4. Bottom line

Criterion 2: **PASS (local, ubuntu; exit 0, 72/72) / PENDING approval of closure** — exactly one
scoped APPROVED re-verification (`review-work-p5-c2-byte-parity-s25.md`, 13:04:23Z) and four open
CHANGES_REQUESTED lines; closure blocked on the macOS evidence cell (CI, C13) and the open CR
queue. Nothing here was inferred as a verdict; no verdict was created here.

## 5. Read-only compliance

Commands: `date`, `git rev-parse HEAD`, `stat`, `grep`, `sed`, `head` over the cited files.
No edits (this file only), no `git` mutation, no `cargo` execution, no benchmark, no network.
