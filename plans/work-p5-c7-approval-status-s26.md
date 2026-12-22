# P5-C7-APPROVAL-STATUS-S26 — Criterion 7 approval status and latest review verdicts

**Task:** Record criterion 7 approval status and latest review verdicts with citations.
**Mode:** READ-ONLY. Only this report file was written. No source, test, evidence, review, plan,
index, decision or fixture file was edited; no Git mutation; no test, build, benchmark or network
call. Reads used `cat`, `nl`, `sed`, `grep`, `head`, `ls`, `stat`, `wc`, `sha256sum`, `git status`,
`git log`, `git ls-files`/`rev-parse`.
**Capture:** 2026-12-17T14:12–14:16Z UTC · worktree `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Only tracked
working-tree change is the pre-existing ` M status.md`. Untracked `plans/*-s26*.md` files are
concurrent session output. All sizes, hashes and verdicts below are point-in-time observations.

---

## 0. Bottom line

**Criterion 7 has NO criterion-level approval. It is NOT approved as satisfied.** Its evidence
shows a carried-forward local PASS: 16 passed, exit 0, captured 2026-12-17T06:51:07Z at HEAD
`64fae9b` (30 commits behind HEAD `e1b9066`), with no rerun at HEAD and an INDEX row that still says
`PENDING`. No review on record approves criterion 7 itself, and no review names the evidence file
`phase5-results/c7-optout-leg-s24.txt`. The only APPROVED review near C7 is a **narrow**
collection/selector/naming/provenance review that predates the evidence file and expressly says it
is not approval of criterion 7 (`plans/review-p5-c7-mapping-verify-s23.md:3-4,6-7`).

| Question | Answer | Citation |
|---|---|---|
| Is criterion 7 satisfied/approved? | **No criterion-level approval.** Status is `PASS (local, carry-forward)` with a binding-review gap and no HEAD rerun | `plans/work-p5-report-draft-s26.md:32-33,53,120-121`; `plans/work-p5-exit-path-s26.md:125-129,157-158` |
| What evidence exists? | `phase5-results/c7-optout-leg-s24.txt` — 1,256 B, 16 lines, SHA-256 `7cf06505…63ca58`, tracked and clean; 16 passed / exit 0 | `phase5-results/c7-optout-leg-s24.txt:1-16`; `plans/work-p5-c7-files-s26.md:19-37` |
| Is the review verdict APPROVED? | Only **APPROVED (narrow)** for mapping/collection/selector/naming/provenance, dated 04:27Z, predating the 06:51Z evidence; it does not approve criterion 7 | `plans/review-p5-c7-mapping-verify-s23.md:3-7,50-58` |
| Latest status-report verdict | `review-work-p5-c7-status-fix2-s25.md` → **APPROVED** (14:03Z) on `work-p5-c7-status-fix2-s25.md`; it explicitly records that no review approved criterion 7 itself. A later corrected report `work-p5-c7-status-fix3-s25.md` (14:04Z) is **unreviewed** | `plans/review-work-p5-c7-status-fix2-s25.md:3,7-10,19-21`; `plans/work-p5-c7-status-fix3-s25.md:103-109` |
| What does `phase5-results/INDEX.md` say? | Row 7 = **PENDING** with old matrix filenames; c7 also listed as "entirely missing" and "PENDING rerun" — stale vs the recorded file, not an approval | `phase5-results/INDEX.md:17,50,55,79`; `plans/work-p5-c4567-recheck-fix-s26.md:127-133` |
| Is C7 a hard exit blocker? | No — C7 is one of the **binding-review gaps** for the 14 local PASS rows, not among the hard blockers C12/C13/C16 | `plans/work-p5-report-draft-s26.md:32-33,71-76`; `plans/work-p5-exit-path-s26.md:125-129` |

---

## 1. Criterion text and required proof

- **Criterion 7:** "**Opt-out/fallback leg preserves parity.** Proof: `MEMDIO_PARITY_REQUIRE=1
  MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py`
  exits 0. **Local-only.**" (`plans/phase5-exit-criteria.md:11`).
- **Mapping:** C7 corresponds to the `USE_RUST=0` half of the parity matrix
  (`plans/phase5-ci-evidence-plan.md:30`, "exactly the `USE_RUST=0` half of the matrix"; recorded
  in `plans/work-p5-c7-status-fix3-s25.md:71-72` and `plans/work-p5-c7-files-s26.md:5-7,12`).
- **Semantics qualification (important):** the recorded command sets both `MEMDIO_USE_RUST=0`
  (Python/fallback codec leg) and `MEMDIO_PARITY_REQUIRE=1` (native extension **mandatory**). Both
  test modules call `require_native()` and compare native output, so the run is a
  native-required parity comparison of the Python codec leg — **not** proof that the fallback
  works without a Rust extension
  (`plans/work-p5-c7-status-fix3-s25.md:59-76`; `plans/work-p5-c7-evidence-check-s26.md:59-61`).
  Older status wording ("pure-Python implementation (without Rust extensions)" in
  `plans/work-p5-c7-status-s25.md:3` and `plans/work-p5-c7-files-s26.md:5-7,39-40`) is imprecise
  on this point; fix3 corrects it.

---

## 2. Evidence of record (live measurement 14:12Z)

| Field | Value | Citation |
|---|---|---|
| Path | `phase5-results/c7-optout-leg-s24.txt` | `plans/work-p5-c7-files-s26.md:19-25` |
| Size / lines / hash | **1,256 B**, **16 lines**, SHA-256 `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` | re-measured live; `work-p5-c7-files-s26.md:19-21`; corroborated `review-work-p5-c7-files-s26.md:9-11` |
| Git state | tracked; `git status --porcelain -- <file>` empty | re-checked; `review-work-p5-c7-files-s26.md:9` |
| Last commit touching it | `dfdef82` 2026-12-17T08:28:07Z `wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans` | `git log -1` |
| Recorded command (L1) | `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` | `phase5-results/c7-optout-leg-s24.txt:1`; matches proof requirement modulo `.venv/bin/python -m` (`plans/phase5-exit-criteria.md:11`) |
| Versions (L2) | Python 3.11.2, pytest 9.2.0 | `phase5-results/c7-optout-leg-s24.txt:2` |
| UTC / HEAD (L4–L5) | `Thu Dec 17 06:51:07 UTC 2026`; `HEAD: 64fae9b` (short SHA) | `phase5-results/c7-optout-leg-s24.txt:4-5` |
| Snapshot manifest (L6) | `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` | `phase5-results/c7-optout-leg-s24.txt:6` |
| Result | 16 progress dots `[100%]` (L13); `16 passed in 14.72s` (L14); `Exit Code: 0` (L16); no skips/failures; `PytestDeprecationWarning` only (L9–L12) | `phase5-results/c7-optout-leg-s24.txt:9-16`; `plans/work-p5-c7-evidence-check-s26.md:16-47` |
| HEAD relation | `64fae9b` exists and is an ancestor of `e1b9066`, **30 commits behind** | `plans/work-p5-c7-status-fix3-s25.md:27-28`; `plans/work-p5-c7-status-live-s26.md:31` |
| Post-capture differences | Git diff lists five named changed files incl. `memdio-rs/src/{dsp,lib,multichannel}.rs`, `tests/_parity_native.py`, and `tests/test_codec_determinism.py` (`dfdef82`, one-line `import hashlib` removal); snapshot-to-snapshot shows differing `lib.rs`, `multichannel.rs` and native `.so` (`9db3e059…` vs `d70bd1e9…`). Run-time inputs are unproven (evidence records only HEAD label + manifest hash) | `plans/work-p5-c7-status-fix3-s25.md:30-56`; `plans/work-p5-c7-status-live-s26.md:31-34` |

There is **exactly one** current C7 evidence file under `phase5-results/`
(`plans/work-p5-c7-files-s26.md:23-25`; `plans/review-work-p5-c7-files-s26.md:10`). There is **no
C7 rerun artifact at `e1b9066`** (`plans/work-p5-c7-status-live-s26.md:34`).

---

## 3. Approval status

**Status: NOT APPROVED at criterion level.** The recorded local result is a carried-forward PASS
(16 passed, exit 0 at `64fae9b`), not a fresh verification at `e1b9066`, and not criterion-level
approval (`plans/work-p5-c7-status-fix3-s25.md:14-18`; `plans/work-p5-c7-status-fix2-s25.md:11,28,32`;
`plans/review-work-p5-c7-status-fix2-s25.md:9-10,21`).

- **Binding gap:** the earlier approving review does not name `phase5-results/c7-optout-leg-s24.txt`
  and predates the file; C7's evidence is treated as approved-in-substance only, "**not
  byte-bound**" (`plans/work-p5-evidence-map-s26.md:87-90`; `plans/work-p5-report-draft-s26.md:32-33,53,120`).
- **Required closing artifact (draft/exit path):** a criterion-7 review that names
  `c7-optout-leg-s24.txt` (1,256 B, `7cf06505…`) and its hash
  (`plans/work-p5-report-draft-s26.md:120,159`; `plans/work-p5-exit-path-s26.md:157-158`).
- **G8 — no HEAD re-execution:** C7 was an evidence re-read with no pytest rerun
  (`plans/work-p5-exit-table-s26.md:73,231-240`). The table's closing condition is worded
  conditionally — "(if a fresh stamp is wanted): re-execute each criterion command at `e1b9066`
  and attach outputs" (`:239-240`); fix3 records rerun as an open question, not an unconditional
  requirement (`plans/work-p5-c7-status-fix3-s25.md:91-101`). The report draft nevertheless lists
  C4–C9 HEAD re-runs among "what remains" (`plans/work-p5-report-draft-s26.md:121`) and exit path
  repeats residual drift risk (`plans/work-p5-exit-path-s26.md:127-129`). Treat as an open gap,
  with its mandatory-vs-conditional nature unresolved in the source documents.
- **INDEX disagrees and is stale:** `phase5-results/INDEX.md:17` says **PENDING** and lists eight
  old matrix filenames (`c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt`), with
  `:50` "entirely missing", `:55` "PENDING rerun", `:79` "Regenerate … c7". Fixing the index is a
  separate maintenance task and does not grant approval (`plans/work-p5-c4567-recheck-fix-s26.md:118-133`).

---

## 4. Latest review verdicts (all C7-related reviews on disk)

| Review file | Time (UTC) | Subject | Verdict | Scope / key finding |
|---|---|---|---|---|
| `plans/review-p5-c7-mapping-verify-s23.md` | 2026-12-17T04:26:37Z (`:6`) | `work-p5-c7-mapping-verify-s23.md` | **APPROVED (narrow)** | "APPROVED for the narrow collection, selector, naming, and provenance verification. **This is not approval of Phase 5 criterion 7 as satisfied**, nor approval of the overall C4–C7 evidence mapping" (`:3-4`); predates 06:51Z evidence; collection-only, no test run (`:50-54`); reaffirms `review-p5-c4-c7-mapping-s23.md` remains CHANGES_REQUESTED (`:55-58`) |
| `plans/review-p5-c4-c7-mapping-s23.md` | 2026-12-17T03:51:46Z | `work-p5-c4-c7-mapping-s23.md` | **CHANGES_REQUESTED** | Five required changes incl. fail-closed extraction, local-vs-CI evidence, provenance, locator, retention (`:3,5-12`); not closed by the narrow approval |
| `plans/review-work-p5-c7-status-s25.md` | 13:07:17Z | `work-p5-c7-status-s25.md` | **CHANGES_REQUESTED** | Factual claims accurate, but PASS overstated and review coverage overstated; 2 required changes (qualify as carry-forward; fix review summary) (`:6-13`) |
| `plans/review-work-p5-c7-status-fix-s25.md` | 13:57:07Z | `work-p5-c7-status-fix-s25.md` | **CHANGES_REQUESTED** | 3 required changes: historical-source comparison, opt-out/native-required semantics, approval and rerun conclusions; evidence hash/16 passes/exit 0 verified (`:3-13`) |
| `plans/review-work-p5-c7-status-fix2-s25.md` | 14:03:04Z | `work-p5-c7-status-fix2-s25.md` | **APPROVED** | Both required changes from the 13:07 review resolved; every factual claim re-verified; "no review has approved criterion 7 itself on this evidence" (`:3,7-10,14-21`) |
| `plans/review-work-p5-c7-files-s26.md` | 14:07:36Z | `work-p5-c7-files-s26.md` | **APPROVED** | File row (1,256 B, 16 lines, hash, tracked, clean), single-current-file claim, content lines and criterion mapping all hold; note: no rerun at `e1b9066` (`:3,9-12,16,18-20`) |
| `plans/review-work-p5-c4567-recheck-s26.md` | 13:44:27Z | `work-p5-c4567-recheck-s26.md` | **CHANGES_REQUESTED** | Requires run-to-source provenance separation, C7 approval vs stale INDEX kept distinct, prior-hash claims corrected (`:3,7-10`) |
| no review on disk | — | `work-p5-c7-status-fix3-s25.md` (14:04:49Z) | **unreviewed** | Written to address the 13:57 CHANGES_REQUESTED on fix-s25; bounded grep at 14:12Z found no review naming it (only the report itself and `work-p5-c7-evidence-check-s26.md` mention it) |
| no review on disk | — | `work-p5-c4567-recheck-fix-s26.md` (13:55:17Z) | **unreviewed** | Corrected report after the 13:44 review; no `review-work-p5-c4567-recheck-fix-s26.md` exists |
| no review on disk | — | `work-p5-c7-status-live-s26.md`, `work-p5-c7-evidence-check-s26.md`, `work-p5-c7-evidence-lines-s26.md`, `work-p5-c7-optout-exit-s26.md` | **unreviewed** | Verification/audit reports; no review files found naming them at 14:12Z (`work-p5-c7-evidence-check-s26.md:54-55,69-70`) |

**Net review status:** the only **APPROVED** verdicts are (a) the pre-evidence narrow mapping review
and (b) two reviews of status/file reports (fix2, files-s26). Neither approves criterion 7 itself.
The latest corrected status report (`fix3`, 14:04Z) is unreviewed; earlier approved `fix2`
(14:03Z) still contains the imprecise "pure-Python fallback" phrasing that fix3 corrects
(`plans/work-p5-c7-status-fix2-s25.md:22`; `plans/work-p5-c7-status-fix3-s25.md:59-76`).

---

## 5. Latest C7 status / verification reports on disk

| Report | Time (UTC) | Verdict / state | Notes |
|---|---|---|---|
| `plans/work-p5-c7-status-s25.md` | 11:45 | "PASS (Evidence provided)" / "satisfied" | Superseded; overstated (`:6,19-22`); reviewed CHANGES_REQUESTED |
| `plans/work-p5-c7-status-verify-s26.md` | 13:04 | Factual claims confirmed; 2 defects flagged | Stale HEAD/no rerun; narrow review only (`:21-28`) |
| `plans/work-p5-c7-status-fix-s25.md` | 13:10 | "PASS (evidence re-read; no rerun; narrow review only)" | Reviewed CHANGES_REQUESTED (3 changes) |
| `plans/work-p5-c7-status-fix2-s25.md` | 13:12 | "PASS carried forward … no rerun at e1b9066; rerun pending" | **APPROVED** 14:03; still says "pure-Python fallback's correctness" (`:22`) |
| `plans/work-p5-c7-status-live-s26.md` | 13:53 | "Every checkable claim in fix2 reproduces. No defect found." | Verifies fix2 metadata/ancestry/citations (`:13-43`) |
| `plans/work-p5-c7-status-fix3-s25.md` | 14:04 | Corrected status: carried-forward local PASS, not fresh validation, not general no-Rust proof, not criterion approval; open questions (a) exact-name review, (b) optional fresh stamp | **Unreviewed**; provides the most accurate provenance/semantics analysis (`:14-18,30-101`) |
| `plans/work-p5-c7-evidence-check-s26.md` | 14:06 | Evidence claims reproduce; 2 report-level defects | D1: `work-p5-c7-evidence-lines-s26.md` states **1,312 B** (wrong; live 1,256 B) at 7 places; D2: `work-p5-c7-optout-exit-s26.md:32,50-54` repeats "no-Rust-extension mode"/drift-unaffected/unconditional-rerun overstatements (`:49-79`) |
| `plans/work-p5-c7-evidence-lines-s26.md` | 13:57 | Report with wrong byte count 1,312 | No review; defect corroborated by evidence-check D1 |
| `plans/work-p5-c7-optout-exit-s26.md` | 13:38 | Exit marker + hash verified | Report-level overstatements D2; no review |
| `plans/work-p5-c7-files-s26.md` | ~13:16 | File inventory confirmed | **APPROVED** 14:07 (review notes no rerun) |
| `plans/work-p5-c7-status-claims-s26.md` | 14:10 | "Approved" (claims in `status-live-s26` reproduce) | Not a review of criterion 7; verification of another report |

---

## 6. What would close the C7 approval gap

1. **Binding criterion-7 review** naming `phase5-results/c7-optout-leg-s24.txt` (1,256 B, SHA-256
   `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`) and either accepting the
   carried-forward evidence with its provenance limits or requiring a fresh stamp
   (`plans/work-p5-report-draft-s26.md:120,159`; `plans/work-p5-evidence-map-s26.md:87-90`;
   `plans/work-p5-exit-path-s26.md:157-158`; `plans/work-p5-c7-status-fix3-s25.md:98-101`).
2. **Optional/conditional fresh rerun** at `e1b9066` of the exact criterion command with outputs
   attached (G8 closing condition, "if a fresh stamp is wanted"; conditional per exit table and
   fix3, listed among "what remains" in draft)
   (`plans/work-p5-exit-table-s26.md:231-240`; `plans/work-p5-report-draft-s26.md:121`).
3. **INDEX maintenance** correcting row 7 and `:50,55,79` — separate task, not approval
   (`phase5-results/INDEX.md:17,50,55,79`; `plans/work-p5-c4567-recheck-fix-s26.md:127-133`).

No user-only decision is involved in C7; the missing actions are reviewer and (optional) DEV tasks
(see also `plans/work-p5-gate-decision-needs-s26.md` §4).

---

## 7. Read-only statement

Only `plans/work-p5-c7-approval-status-s26.md` was written. No source, test, evidence, review,
plan, index, decision or fixture file was modified; no Git-mutating command, test, build, pytest
rerun, benchmark, credential use or network call was performed. The only tracked working-tree
change observed remains the pre-existing ` M status.md`. All states are point-in-time observations
at 2026-12-17T14:12–14:16Z UTC. This report records status; it approves nothing.
