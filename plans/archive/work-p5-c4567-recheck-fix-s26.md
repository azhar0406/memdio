# P5 C4/C5/C6/C7 evidence recheck — corrected report (s26)

**Task:** Correct `plans/work-p5-c4567-recheck-s26.md` per
`plans/review-work-p5-c4567-recheck-s26.md` (**CHANGES_REQUESTED**).
**Mode:** Read-only historical-evidence review. This revised report is the only file written; no
source, evidence, plan, decision or index input was edited. No Git mutation, test, build, benchmark,
or network call was run.
**Capture context of the source report:** 2026-12-17 13:05–13:07Z; repository
`/home/node/work/memdio`, branch `phase5-parity`, `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.
That report also recorded a pre-existing `M status.md` (`plans/work-p5-c4567-recheck-s26.md:8–9`).
The findings below distinguish run-time identity, later snapshots, reviews, and subsequent reruns;
they do not certify current acceptance of all criteria.

## 1. Evidence inventory and historical approvals

The source report’s read-only inventory verified each evidence file’s size, SHA-256, live/HEAD
blob equality, exit code and pass count (`plans/work-p5-c4567-recheck-s26.md:24–36`). The cited
prior reports also publish these hashes (see §4 below).

| Criterion | Local evidence and recorded result | Approval of record (scope) |
|---|---|---|
| C4 | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` — 2,818 B, SHA-256 `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`; 12 passed, exit 0. `...USE_RUST1.txt` — 2,817 B, SHA-256 `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`; 12 passed, exit 0. | **APPROVED** by `plans/review-p5-c4-evidence-s24.md:3–5` for the two preserved Debian legs. The review notes the separate base leg is in the work report, not a third evidence file (`:24–30`). |
| C5 | `phase5-results/c5-codec-determinism-s24.txt` — 858 B, SHA-256 `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`; 4 passed, exit 0. | **APPROVED** by `plans/review-p5-c5-evidence-s24.md:1–10` for the historical evidence, with an independent rerun at that review. |
| C6 | `phase5-results/c6-loader-pipeline-parity-s24.txt` — 1,895 B, SHA-256 `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`; 12 passed, exit 0. | **APPROVED** by `plans/review-p5-c6-evidence-s24.md:1–9` for the historical evidence, with an independent rerun at that review. |
| C7 | `phase5-results/c7-optout-leg-s24.txt` — 1,256 B, SHA-256 `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`; 16 passed, exit 0. | **No C7 criterion-evidence approval located.** `plans/review-p5-c7-mapping-verify-s23.md:3–4` approves only narrow collection/selector/naming/provenance checks and expressly says it does not approve criterion 7 as satisfied. |

These are recorded local results and historical approvals, **not** a single blanket approval of
C4–C7 or proof of current acceptance.

## 2. Provenance limits: run-time source is not established by later identity checks

The evidence headers for C5 and C6 identify the run as `HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e`
and pin the earlier manifest `phase5-results/source-snapshot-s24/manifest.json`, SHA-256
`dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` (C5 evidence `:3–7`; C6
evidence `:6–9`). C7 records abbreviated `HEAD 64fae9b` and the same manifest hash
(`phase5-results/c7-optout-leg-s24.txt:4–6`). The two C4 evidence files record a UTC time, command,
working directory and environment, but **do not record a HEAD or snapshot-manifest pin**
(`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt:5–10`, similarly USE_RUST1).
The separate C4 work report describes a base run and three run commands/window but is not itself a
HEAD/snapshot binding (`plans/work-p5-c4-evidence-s24.md:24–35`).

The manifest pinned by C5–C7 is the earlier stable snapshot, captured 2026-12-17T04:34:00Z. The
later final snapshot was captured 2026-12-17T07:51:12Z and is **not** the input pin named in those
evidence headers:

| Snapshot | Capture / identity | Rust and native entries relevant to scope |
|---|---|---|
| `phase5-results/source-snapshot-s24/manifest.json` | `2026-12-17T04:34:00Z`; manifest SHA-256 `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` | `memdio-rs/src/lib.rs` 40,551 B, `9c63da14…f9cd200ca`; native `.so` 8,983,984 B, `9db3e059…b78ce3` |
| `phase5-results/source-snapshot-final-s24/manifest.json` | `2026-12-17T07:51:12Z`; manifest SHA-256 `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` | `memdio-rs/src/lib.rs` 40,567 B, `d6708630…14b12461`; native `.so` 9,188,200 B, `d70bd1e9…b8bfd6a5` |

The manifests differ in **seven `memdio-rs/` entries**, including Rust sources/build inputs, and
the native binary SHA-256 differs (`9db3e059…b78ce3` vs `d70bd1e9…b8bfd6a5`). The three named
Python test files (`test_codec_parity_matrix.py`, `test_codec_determinism.py`,
`test_loader_pipeline_parity.py`) have the same hashes in both manifests, but that does **not**
establish identity of the complete executed surface, Rust/native implementation, or run-time
worktree bytes. Likewise, evidence-time HEAD labels and a later clean `git status` are not proof
that the working tree was clean during execution or that no evidence changed after capture.

The earlier report’s `git diff` over a later commit range and its comparison to final-snapshot test
hashes establish only those later repository/snapshot facts, not the inputs or loaded native binary
at the earlier run. Retract the earlier claim that all five evidence inputs are byte-identical to
the later source snapshot or that this establishes the earlier run’s full input provenance.

## 3. C4 command scope: two preserved legs plus a separately recorded base run

Criterion 4’s exact proof command is **unoverridden**:

```sh
MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py
```

This command and local-only scope are stated in `plans/phase5-exit-criteria.md:8`. The two
preserved C4 evidence files are instead the `MEMDIO_USE_RUST=0` and `MEMDIO_USE_RUST=1` legs, each
with the required gate and the same test file
(`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt:7–8`;
`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt:7–8`).
They show that both explicit selector configurations reported 12 passed and exit 0; do not call
either command literally identical to the unoverridden criterion command.

The separate C4 work report documents a **base run** with no `MEMDIO_USE_RUST` override, the exact
criterion command, `12 passed in 9.57s`, exit 0, alongside opt-out and native legs
(`plans/work-p5-c4-evidence-s24.md:24–32`). The base run is recorded there rather than in one of
the two preserved leg files, a boundary explicitly noted by the C4 evidence review
(`plans/review-p5-c4-evidence-s24.md:24–30`). Thus the approved C4 evidence set is two selector
legs; the base-command result is a separate documented run, not one of those two files.

## 4. Previously published evidence hashes

The hashes are not newly discovered with no prior publication. They are independently listed in
the final snapshot manifest and earlier audit reports:

| Artifact(s) | Prior publication |
|---|---|
| All five evidence files above | `phase5-results/source-snapshot-final-s24/manifest.json` (`files[]`; manifest SHA-256 `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`). The C4 files are present in this **later** snapshot; this does not bind them to their earlier run inputs. |
| C4 USE_RUST0 and USE_RUST1 | `plans/work-p5-c4-recheck-s25.md:11–14` (hashes and sizes). |
| C5, C6, C7 | `plans/work-p5-index-update-proposal-fix-s24.md:127–129` (hashes, sizes and paths). |

Therefore retract the earlier assertion that no evidence-file hash had any earlier published
value. The original evidence reviews may not individually pin these hashes, but the later
manifest and cited audit reports do.

## 5. C5/C6 later reruns; C4/C7 remain historical observations here

Independent session-25 reports record C5’s later run at HEAD `e1b9066`: 4 passed, exit 0, at
11:43:12–15Z (`plans/work-p5-c5-determinism-s25.md:5–8,16–22,39–45`). C6 also has a later run at
HEAD `e1b9066`: 12 passed, exit 0 (`plans/work-p5-c6-loader-parity-s25.md:12–30`). These are
separate rerun records and are retained as later evidence, not used to rewrite the identity of the
s24 runs.

C4’s session-25 report is a **read-only recheck**, with `pytest --collect-only`, not a fresh
criterion execution at HEAD `e1b9066` (`plans/work-p5-c4-recheck-s25.md:3–8,24–35`). C7’s later
read is likewise not a rerun; its report explicitly identifies the s24 artifact’s HEAD `64fae9b`
and notes that criterion 7 still lacks an evidence approval
(`plans/work-p5-c7-status-verify-s26.md:11–17,21–28`). This report ran no tests. Accordingly C4
and C7 remain historical evidence observations here, without a claim of current-HEAD execution,
full input identity, or unconditional criterion acceptance.

## 6. C7 evidence approval and stale INDEX are distinct issues

The existing C7 evidence file records the pure-Python opt-out command, 16 passed and exit 0, but
the only located review is the narrow mapping review, which expressly does not approve criterion 7
(`plans/work-p5-c7-mapping-verify-s23.md:3–4`; evidence details
`phase5-results/c7-optout-leg-s24.txt:1,14,16`). A later verification also says the evidence has
not been rerun at current HEAD and no review has approved C7 itself
(`plans/work-p5-c7-status-verify-s26.md:21–28`). Do not describe C7 as approved or closed.

Separately, `phase5-results/INDEX.md:15–17` still marks C5/C6/C7 **PENDING** and lists older
multi-cell `{py}×{os}` expected-name patterns; its summary/next-step statements also retain stale
missing/PENDING language (`:50–55,79`). The later recorded local files are `c5-codec-determinism-s24.txt`,
`c6-loader-pipeline-parity-s24.txt`, and `c7-optout-leg-s24.txt`. C5 and C6 have cited evidence
reviews; C7’s approval is outstanding. This is an index-maintenance discrepancy separate from
whether each criterion’s evidence is reviewed and accepted. Correcting the index requires a
separate authorized index-edit task; the stale index does not grant C7 approval.

## 7. Conclusion and limits

- **C4:** two preserved explicit-selector legs are approved and show 12 passed/exit 0; a distinct
  base-command run is recorded in the C4 work report. The evidence headers themselves lack a
  HEAD/snapshot pin. The s25 check did not rerun C4.
- **C5/C6:** approved historical evidence and separate s25 reruns at `e1b9066` are recorded; keep
  the earlier s24 run provenance distinct from those later reruns.
- **C7:** historical opt-out evidence shows 16 passed/exit 0, but no criterion-level evidence
  approval was located; later status verification also did not rerun it.
- Snapshot/test-hash matches, later HEAD comparisons, and a clean present-day status do not prove
  every source/native/worktree byte used in the older executions. The seven-entry Rust-tree and
  native-binary snapshot differences are material provenance limits.
- The INDEX’s stale status/name strings require separate maintenance. This report makes no
  source/evidence/index change and no test was run.
