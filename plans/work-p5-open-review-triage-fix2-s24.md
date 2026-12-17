# P5 Open-Review Triage — Fix 2 (s24)

**Exact UTC census capture:** `2026-12-17T09:40:26Z`.
**Mode:** read-only inventory and review-history synthesis; no evidence/source files, Git state, tests, or benchmarks were changed/run.

## 1. Scope, census, and counting rules

The live census scope is the top-level `plans/review-p5-*.md` glob (not only `*s24*`, and not review mentions in other documents). One row is included per distinct review file. The scan found **94 files**. Verdict counts below are based on each file’s explicit `**Verdict:**` line; `CHANGES REQUESTED` spelling/punctuation variants are normalized to `CHANGES_REQUESTED`. `BLOCKED` is kept separate from changes-requested. A verdict is a review artifact’s outcome, not by itself the lifecycle state of its requested work.

| Census verdict | Count | Meaning |
|---|---:|---|
| APPROVED | 35 | That review artifact passed; it does not automatically approve later revisions or a broader phase. |
| CHANGES_REQUESTED | 58 | That review requested changes at its own review point; determine current lifecycle from later work/reviews. |
| BLOCKED | 1 | Review could not assess the requested artifact; record as blocked until artifact/replacement is identified and reviewed. |
| Total | 94 | Includes all matching files present at the capture time above. |

**Reconciliation with the preceding triage:** its 76-row list was not exhaustive. The review `plans/review-p5-open-review-triage-fix-s24.md` specifically reports an 89-file checkpoint and 13 files absent from that 76-row census. That is the review’s point-in-time comparison, not this refreshed live count. Five additional files exist in the present 94-file capture relative to that reported 89-file checkpoint; therefore use the dated 94-file census below for the current inventory. Do not combine the 89 checkpoint’s counts with the present census.

### Census (one row per review file)

| Review file | Verdict |
|---|---|
| `review-p5-advisory-recheck-s24.md` | APPROVED |
| `review-p5-c1-c2-rerun-fix-s24.md` | CHANGES_REQUESTED |
| `review-p5-c1-c2-rerun-fix2-s24.md` | APPROVED |
| `review-p5-c1-c2-rerun-s23.md` | CHANGES_REQUESTED |
| `review-p5-c1-snapshot-evidence-fix-s24.md` | APPROVED |
| `review-p5-c1-snapshot-evidence-s24.md` | CHANGES_REQUESTED |
| `review-p5-c10-c11-c15-verify-fix-s24.md` | APPROVED |
| `review-p5-c10-c11-c15-verify-s23.md` | CHANGES_REQUESTED |
| `review-p5-c10-c11-status-recheck-fix-s24.md` | CHANGES_REQUESTED |
| `review-p5-c10-c11-status-recheck-s24.md` | CHANGES_REQUESTED |
| `review-p5-c11-evidence-inventory-s24.md` | APPROVED |
| `review-p5-c11-test-evidence-s24.md` | BLOCKED |
| `review-p5-c12-evidence-header-check-fix-s24.md` | CHANGES_REQUESTED |
| `review-p5-c12-evidence-header-check-fix2-s24.md` | APPROVED |
| `review-p5-c12-evidence-header-check-s24.md` | CHANGES_REQUESTED |
| `review-p5-c12-finish-fix-s24.md` | CHANGES_REQUESTED |
| `review-p5-c12-finish-s24.md` | CHANGES_REQUESTED |
| `review-p5-c12-replayability-check-s24.md` | CHANGES_REQUESTED |
| `review-p5-c12-versions-reconcile-s24.md` | CHANGES_REQUESTED |
| `review-p5-c13-capture-acceptance-s24.md` | CHANGES_REQUESTED |
| `review-p5-c13-evidence-presence-audit-s24.md` | APPROVED |
| `review-p5-c13-post-push-summary-s24.md` | CHANGES_REQUESTED |
| `review-p5-c13-script-draft-fix-s23.md` | APPROVED |
| `review-p5-c13-script-draft-s23.md` | CHANGES_REQUESTED |
| `review-p5-c13-status-fix-s24.md` | CHANGES_REQUESTED |
| `review-p5-c13-status-s24.md` | CHANGES_REQUESTED |
| `review-p5-c14-command-check-s24.md` | APPROVED |
| `review-p5-c14-command-repro-s23.md` | CHANGES_REQUESTED |
| `review-p5-c14-hash-audit-s24.md` | APPROVED |
| `review-p5-c14-parta-exit-audit-s24.md` | CHANGES_REQUESTED |
| `review-p5-c14-repro-fix2-s24.md` | APPROVED |
| `review-p5-c14-repro-recheck-fix-s24.md` | APPROVED |
| `review-p5-c14-repro-recheck-s24.md` | CHANGES_REQUESTED |
| `review-p5-c16-completion-plan-s24.md` | APPROVED |
| `review-p5-c16-crosscheck-s24.md` | CHANGES_REQUESTED |
| `review-p5-c16-decision-options-s24.md` | APPROVED |
| `review-p5-c16-deviation-disposition-s24.md` | CHANGES_REQUESTED |
| `review-p5-c16-truncation-audit-s24.md` | APPROVED |
| `review-p5-c2-ci-cells-plan-s24.md` | CHANGES_REQUESTED |
| `review-p5-c2-snapshot-evidence-s24.md` | APPROVED |
| `review-p5-c3-final-evidence-s24.md` | APPROVED |
| `review-p5-c3-pairing-recheck-s24.md` | CHANGES_REQUESTED |
| `review-p5-c3-rerun-s23.md` | APPROVED |
| `review-p5-c3-snapshot-evidence-s24.md` | CHANGES_REQUESTED |
| `review-p5-c4-c7-mapping-s23.md` | CHANGES_REQUESTED |
| `review-p5-c4-evidence-s24.md` | APPROVED |
| `review-p5-c5-evidence-s24.md` | APPROVED |
| `review-p5-c6-evidence-s24.md` | APPROVED |
| `review-p5-c7-mapping-verify-s23.md` | APPROVED |
| `review-p5-c8-ready-check-fix-s23.md` | CHANGES_REQUESTED |
| `review-p5-c8-ready-check-fix2-s24.md` | CHANGES_REQUESTED |
| `review-p5-c8-ready-check-fix3-s24.md` | CHANGES_REQUESTED |
| `review-p5-c8-ready-check-fix4-s24.md` | APPROVED |
| `review-p5-c8-ready-check-s23.md` | CHANGES_REQUESTED |
| `review-p5-c8-rerun-s23.md` | APPROVED |
| `review-p5-c9101115-audit-s23.md` | APPROVED |
| `review-p5-ci-capture-filenames-s24.md` | APPROVED |
| `review-p5-ci-capture-recipe-fix2-s24.md` | CHANGES_REQUESTED |
| `review-p5-ci-workflow-fix-s23.md` | APPROVED |
| `review-p5-citations-noncn-s24.md` | CHANGES_REQUESTED |
| `review-p5-commit-staging-plan-fix-s24.md` | CHANGES_REQUESTED |
| `review-p5-commit-staging-plan-s24.md` | CHANGES_REQUESTED |
| `review-p5-deferrals-note-s24.md` | APPROVED |
| `review-p5-evidence-c123-s23.md` | CHANGES_REQUESTED |
| `review-p5-evidence-file-audit-fix-s24.md` | CHANGES_REQUESTED |
| `review-p5-evidence-file-audit-fix2-s24.md` | APPROVED |
| `review-p5-evidence-file-audit-s24.md` | CHANGES_REQUESTED |
| `review-p5-evidence-header-audit-fix-s24.md` | APPROVED |
| `review-p5-evidence-header-audit-s24.md` | CHANGES_REQUESTED |
| `review-p5-final-evidence-citation-check-fix-s24.md` | CHANGES_REQUESTED |
| `review-p5-final-evidence-citation-check-s24.md` | CHANGES_REQUESTED |
| `review-p5-final-freeze-audit-s24.md` | CHANGES_REQUESTED |
| `review-p5-final-freeze-report-fix-s24.md` | APPROVED |
| `review-p5-final-freeze-s24.md` | CHANGES_REQUESTED |
| `review-p5-full-validation-rerun-s23.md` | APPROVED |
| `review-p5-gap-table-fix-s24.md` | CHANGES_REQUESTED |
| `review-p5-index-audit-fix-s24.md` | CHANGES_REQUESTED |
| `review-p5-index-audit-fix2-s24.md` | APPROVED |
| `review-p5-index-audit-s24.md` | CHANGES_REQUESTED |
| `review-p5-index-update-proposal-a7cccead-s24.md` | CHANGES_REQUESTED |
| `review-p5-index-update-proposal-fix-s24.md` | CHANGES_REQUESTED |
| `review-p5-index-update-proposal-retry-s24.md` | CHANGES_REQUESTED |
| `review-p5-loader-native-test-s23.md` | APPROVED |
| `review-p5-open-review-triage-fix-s24.md` | CHANGES_REQUESTED |
| `review-p5-open-review-triage-s24.md` | CHANGES_REQUESTED |
| `review-p5-rerun-checklist-fix-s24.md` | CHANGES_REQUESTED |
| `review-p5-rerun-checklist-s23.md` | CHANGES_REQUESTED |
| `review-p5-s24-approved-ledger-s24.md` | CHANGES_REQUESTED |
| `review-p5-snapshot-final-integrity-fix-s24.md` | CHANGES_REQUESTED |
| `review-p5-snapshot-final-integrity-s24.md` | CHANGES_REQUESTED |
| `review-p5-stable-snapshot-s24.md` | CHANGES_REQUESTED |
| `review-p5-tool-versions-audit-fix-s24.md` | APPROVED |
| `review-p5-tool-versions-audit-s24.md` | CHANGES_REQUESTED |
| `review-p5-untracked-classification-s23.md` | CHANGES_REQUESTED |

## 2. Complete required-change register and current mapping

For each non-approved review below, the required-change section is copied in full from that review; no `...` or manual-extraction placeholder is used. “Current mapping” lists only exact work-report paths named by the review or present under the corresponding exact stem, and other review files that cite that same report. A matching filename is a trace lead, not proof that its required changes are fixed. A follow-up review is closure evidence only when it explicitly reviews the updated artifact and approves the same issue/scope. If a `BLOCKED` review has no required-change section, its blocking finding is stated from its own text.

### `review-p5-c1-c2-rerun-fix-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. Complete the report: its lines 5 and 14–15 refer to §§3–5 and exact capture commands, but the file ends at line 42 with only §§1–2. Provide the actual correction, commands and local-vs-CI distinction, with timestamped current evidence status. The original S23 report still contains the wrong date, summary, and macOS characterization, and `c2-byte_parity-ubuntu.txt` still has the misleading UBUNTU heading and elided output; label and correct or explicitly supersede them without rewriting historical outputs as if new.
2. Close the original C1/C2 acceptance blocker, not merely plan it: select the authorized final input/toolchain state, preserve recoverable tracked and relevant untracked bytes, rerun both criteria against the same frozen inputs, capture exact commands, before/after verification, host/interpreter/tool versions, complete verbatim output and actual exit codes. Record source identity and any remaining drift; hold broader C1–C3 acceptance until a matching rebuilt native C3 run. The report itself says those reruns were not performed and the 04:34 snapshot cannot retroactively identify the 03:23/03:27 runs.
3. Reconcile the newer `phase5-results/c2-byte-parity-s24.txt` rather than asserting all evidence remains S23. It records a 06:51 full-output live-worktree run with a snapshot reference, but the run's live working directory is not the snapshot `tree/`, and the live lockfile, toolchain, build script and byte-parity test currently differ from snapshot bytes. Establish the actual run-time input identity with contemporaneous proof or treat it as historical and rerun on the chosen verified state; do not infer snapshot attribution from a manifest reference alone. Keep local C2 distinct from hosted macOS CI evidence.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c1-c2-rerun-fix-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: `plans/review-p5-c1-c2-rerun-fix2-s24.md` (APPROVED; cites `work-p5-c1-c2-rerun-fix-s24.md`).
- Lifecycle assessment: potentially resolved only for the exact reviewed report/scope; retain any other unresolved criteria and do not transfer this approval to another report.
- Full work-report path set referenced/matched: `plans/work-p5-c1-c2-rerun-fix-s24.md`.

### `review-p5-c1-c2-rerun-s23.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Prove one recoverable, stable source state.** Both headers list 13 modified tracked paths and a full HEAD SHA, but neither identifies their contents, relevant untracked inputs or whether they changed during/between the runs. Thus the statement that the evidence describes “exactly” that dirty state is not reproducible; a filename list and SHA of the underlying commit are insufficient. As required by `plans/review-p5-evidence-c123-s23.md`, rerun C1 and C2 on the same intended final stable snapshot, ideally an isolated clean checkout, or retain a recoverable patch and relevant untracked inputs with hashes. Capture before/after status and source hashes, prevent concurrent edits, preserve exact outputs and exit codes, and label the snapshot tested. C3 also needs the same snapshot and rebuilt native provenance for the prior C1–C3 review to close; do not claim that broader review resolved from C1–C2 alone.
2. **Preserve full, faithful command output and clarify host.** `phase5-results/c2-byte_parity-ubuntu.txt:49–80,87–88` explicitly elides test lines; retain the full unedited output and real command exit in replacement evidence, as the prior review required. The filename follows the evidence plan's OS naming, but its `UBUNTU` heading incorrectly labels a Debian 12 host; retain the required path if necessary and explicitly title the evidence Debian/Linux, not Ubuntu runner evidence. `plans/work-p5-c1-c2-rerun-s23.md` misquotes the summary as “0 measured out of 72 filtered”; the evidence says **0 measured, 0 filtered out**. Correct this and the report date (`2026-12-16`) which precedes the reported Dec 17 runs.
3. **Distinguish local criterion 2 from missing macOS/CI evidence.** Only `c2-byte_parity-ubuntu.txt` exists; the macOS-named file and corresponding CI log remain unprovided. State that hosted macOS job evidence remains open and must come from a verified matching green CI run, not this Debian result. Criterion 2 itself is local-only and its command does not require macOS, so do not characterize the local criterion as inherently macOS- or CI-only; a separate local macOS execution is also possible but would not replace the requested CI artifact. Avoid asserting all session outputs are untracked without checking them.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c1-c2-rerun-s23.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-c1-c2-rerun-s23.md`.

### `review-p5-c1-snapshot-evidence-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
**Correct the evidence attribution and final-acceptance status.** The commands execute `memdio-rs/tests/gen_parity_goldens.py` and its live input/golden paths under `/home/node/work/memdio`; they do not execute under `phase5-results/source-snapshot-s24/tree/`. Recording the snapshot manifest's SHA-256 does not prove that the live inputs matched those snapshot bytes at 07:45, and the record has no before/after hashes for the generator and golden inputs/outputs. Accordingly:

- Label `phase5-results/c1-goldens-check-s24.txt` and `plans/work-p5-c1-snapshot-evidence-s24.md` as **historical live-tree checks; snapshot hash cited for reference only**, not final snapshot-attributed C1 acceptance evidence.
- Reconcile them with `plans/work-p5-c1-c2-rerun-fix2-s24.md:43,340–342`, which explicitly gives that historical classification and names the later 07:47:58Z C12-frozen-state run as its C1 evidence. Point to that reviewed frozen evidence or capture a durable C1 result with the same before/after frozen input hashes, exact run identity, complete output and exit codes. Do not infer retroactive snapshot provenance from the manifest digest alone.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c1-snapshot-evidence-s24.md`.
- Follow-up work explicitly cited by this review: `plans/work-p5-c1-c2-rerun-fix2-s24.md`.
- Subsequent review evidence: `plans/review-p5-c1-snapshot-evidence-fix-s24.md` (APPROVED; cites `work-p5-c1-c2-rerun-fix2-s24.md`, `work-p5-c1-snapshot-evidence-s24.md`); `plans/review-p5-open-review-triage-s24.md` (CHANGES_REQUESTED; cites `work-p5-c1-snapshot-evidence-s24.md`).
- Lifecycle assessment: PENDING REVISION / RE-REVIEW for the cited follow-up; do not count it as resolved.
- Full work-report path set referenced/matched: `plans/work-p5-c1-c2-rerun-fix2-s24.md`, `plans/work-p5-c1-snapshot-evidence-s24.md`.

### `review-p5-c10-c11-c15-verify-s23.md` — CHANGES_REQUESTED
**Complete required changes:**
`plans/work-p5-c10-c11-c15-verify-s23.md:8,29–40` calls all three criteria PASS, while `plans/phase5-exit-criteria.md:15` requires both the clean ECC grep **and the parity tests above to pass**. This work reran only the grep, not those tests or a verification of their current, provenance-matched results. Report C11's grep component as PASS and the full criterion as conditional/unverified pending valid parity-test evidence; do not claim the full criterion is satisfied from the grep alone. The same qualifier should apply to the summary.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c10-c11-c15-verify-s23.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: `plans/review-p5-c10-c11-c15-verify-fix-s24.md` (APPROVED; cites `work-p5-c10-c11-c15-verify-s23.md`).
- Lifecycle assessment: potentially resolved only for the exact reviewed report/scope; retain any other unresolved criteria and do not transfer this approval to another report.
- Full work-report path set referenced/matched: `plans/work-p5-c10-c11-c15-verify-s23.md`.

### `review-p5-c10-c11-status-recheck-fix-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Narrow the outstanding C11 rerun requirement** (`plans/work-p5-c10-c11-status-recheck-fix-s24.md:159–167, 234–240`). The report says “Full green confirmation requires re-running all six commands” and “re-run all six commands fresh,” but its own table at L131 records `c3-native-python-byte-parity-final-s24.txt` as final-frozen-state evidence, and provenance at L155 confirms that C3 is the only C3–C8 capture matching manifest `b3944c7e…`. The approved C11 evidence inventory likewise marks C3 PROVEN and identifies G1–G5 (C4–C8) plus G6 supporting grep captures as pending. Revise these statements to require fresh final-state evidence for the still-pending C4–C8 items and G6 greps, not all six C3–C8 commands. Keep C11 full criterion CONDITIONAL / UNVERIFIED until those remaining items are complete.

Read-only review. No source, test, or evidence files were changed; no tests or benchmarks were run.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c10-c11-status-recheck-fix-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-c10-c11-status-recheck-fix-s24.md`.

### `review-p5-c10-c11-status-recheck-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **§3 table, C6 row — wrong subject and invented filename.** The row says "DSP parity" with
   `c6-dsp-parity-s24.txt (name per fix report)`. Criterion 6 (exit-criteria L10) is **Loader
   contract**, and the fix report (L74) names **`c6-loader-pipeline-parity-s24.txt`** — which
   exists. `c6-dsp-parity-s24.txt` exists nowhere. Fix both the label and the path.
2. **§3 table, C7 row — swapped subject.** The row says "loader pipeline parity" with
   `c7-optout-leg-s24.txt`. Criterion 7 (L11) is the **Opt-out/fallback leg**; "loader pipeline
   parity" belongs to C6. The two rows' subjects are exchanged (the filenames are right).
3. **§2, "All three `test_*parity*.py` files".** There are **four** on disk
   (`test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`,
   `test_native_python_byte_parity.py`, `test_parity_native_locator.py`). Say four — or cite the
   glob's actual expansion.
4. **§2, c10 evidence "Recorded: raw exit 1".** The evidence file records
   `Exit code: 0 (expected: inverted grep found no matches)` — the *negated* exit, not the raw 1.
   §3's c11 wording ("Recorded: exit 0") is correct; make §2 match it.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c10-c11-status-recheck-s24.md`.
- Follow-up work explicitly cited by this review: `plans/work-p5-c12-toolchain-fix-s24.md`.
- Subsequent review evidence: `plans/review-p5-advisory-recheck-s24.md` (APPROVED; cites `work-p5-c12-toolchain-fix-s24.md`); `plans/review-p5-c3-pairing-recheck-s24.md` (CHANGES_REQUESTED; cites `work-p5-c12-toolchain-fix-s24.md`).
- Lifecycle assessment: PENDING REVISION / RE-REVIEW for the cited follow-up; do not count it as resolved.
- Full work-report path set referenced/matched: `plans/work-p5-c10-c11-status-recheck-s24.md`, `plans/work-p5-c12-toolchain-fix-s24.md`.

### `review-p5-c11-test-evidence-s24.md` — BLOCKED
**Blocking finding (review has no Required Changes section):** **Verdict: BLOCKED.** The requested `plans/work-p5-c11-test-evidence-s24.md` does not exist in the working tree or anywhere under the repository; it is not a tracked file. The available C10/C11/C15 reports are different artifacts and cannot establish what the requested report claims.  The exact commands, results, and pending-status statements therefore cannot be reviewed. Provide the specified artifact or identify an authoritative replacement, then review its evidence read-only. No source changes, Git mutations, tests, or benchmarks were performed.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c11-test-evidence-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: `plans/review-p5-c11-evidence-inventory-s24.md` (APPROVED; cites `work-p5-c11-test-evidence-s24.md`).
- Lifecycle assessment: potentially resolved only for the exact reviewed report/scope; retain any other unresolved criteria and do not transfer this approval to another report.
- Full work-report path set referenced/matched: `plans/work-p5-c11-test-evidence-s24.md`.

### `review-p5-c12-evidence-header-check-fix-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Correct file citations and separate the two pinned-toolchain runs** (`plans/work-p5-c12-evidence-header-check-fix-s24.md:21–32,68–86,118–120`). The 07:46 canonical loop explicitly cites `phase5-results/c12-raw-final-s24-fix2/` (`c12-rust-verification-loop.txt:99–100`), whose seven-row `results.tsv` matches that loop. The 07:47 `c12-raw-final-s24-toolchain-fix/` is a separate subsequent capture, not the loop's raw log directory; name both and describe their relationship without implying identical runs. The latter directory has no `chain.log` despite the claim that both directories do. Distinguish individual recorded zero exits from an independently recorded chain exit, and scope the pass to recorded historical runs and inputs rather than implying current-tree validation.
2. **Correct the S3 header-conformance and replay claims** (`:38–60,137–150`). `plans/phase5-ci-evidence-plan.md:73–75` requires **every evidence file to begin with** command, tool versions, host OS and UTC, not merely that fields be distributed across separate captures; collective availability does not establish that contract. State what each actual header contains and what is missing, distinguishing supporting raw files from the primary evidence. The 07:46 loop additionally declares all commands run from `memdio-rs/` but gives `../.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py`: that test path exists at repository root, not under `memdio-rs/`. The 07:47 results record a different root-relative invocation. Flag the 07:46 command/working-directory inconsistency and require reliable contemporaneous provenance or corrected evidence before claiming exact replayability; do not infer a test failure from the documentation discrepancy.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c12-evidence-header-check-fix-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-c12-evidence-header-check-fix-s24.md`.

### `review-p5-c12-evidence-header-check-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Name the evidence files.** The report says "exit codes from loop.txt" — **no `loop.txt`
   exists** in either evidence directory (`c12-raw-final-s24/` and `-toolchain-fix/` contain
   `chain.log`, `results.tsv`, `versions.txt`; the loop file is
   `phase5-results/c12-rust-verification-loop.txt`). And "present in versions.txt" never says
   *which* `versions.txt` — there are two, with different toolchains (see RC3). Cite exact paths.
2. **State the exit values.** The task asks for *exit consistency*, but the report never reports a
   single exit code. The facts are available and simple: `results.tsv` in both directories shows
   all steps `exit 0` (fmt/clippy/test/machete/deny, plus pytest_native in the fix dir), and the
   canonical loop file records `exit 0` for all seven steps (07:46:04–07:46:11Z). Report them.
3. **Reconcile the two `versions.txt` files.** `c12-raw-final-s24/versions.txt` (04:35Z,
   pre-toolchain-fix) records `rustc 1.100.1`, `cargo 1.100.1`, `rustfmt 1.11.0-stable`,
   `clippy 0.1.100` — it does **not** match the report's claimed 1.85.0 set, and the loop file
   itself preserves it as `PREVIOUS CANONICAL … generated 04:36Z on the stable=1.100.1 toolchain`.
   "Anomalies: None detected" is therefore wrong: the header/version check must say which capture
   is canonical (the 07:47Z toolchain-fix one) and why the 04:35Z capture differs.
4. **Fix the self-referential closing line.** "Detailed findings are written to
   `plans/work-p5-c12-evidence-header-check-s24.md`" — that *is* this file. Either expand the file
   with the real detail or drop the line.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c12-evidence-header-check-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-c12-evidence-header-check-s24.md`.

### `review-p5-c12-finish-fix-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. Resolve the Rust toolchain/MSRV and CI conflict identified in `plans/review-p5-c12-finish-s24.md:5`: the current `memdio-rs/rust-toolchain.toml:16` still says floating `stable`, Cargo uses PyO3 0.29, and both Rust and parity workflows still specify 1.79. Honor the 1.79 requirement with an authorized advisory resolution, or obtain explicit authorization for an MSRV change, pin a reproducible supported compiler and update all relevant CI/build contracts. Do not declare C12 green until this is resolved.
2. Freeze and identify the approved input state, resolve lock/advisory drift, and rerun the five C12 checks with complete versioned no-clobber evidence as requested in the prior review. The historical C12 record claims PyO3 0.29.0/serde_json 1.0.157, while the live lock currently has 0.29.3/1.0.154; do not attribute that older PASS to the current state without matching contents and hashes.
3. Build the native binding from that same frozen snapshot and selected interpreter; record its hash, ABI and build provenance, and rerun the native-required Python byte-parity/authority/ECC tests and affected gates. The supplied checklist includes a future recipe, but its own lines 7–9 say no build or test was performed.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: not identified by exact review basename.
- Follow-up work explicitly cited by this review: `plans/work-p5-rerun-checklist-fix2-s24.md`.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-rerun-checklist-fix2-s24.md`.

### `review-p5-c12-finish-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Resolve the mandatory MSRV/toolchain conflict before claiming completion.** `rust-ai-tooling.md:5,25–26,62` explicitly requires Rust 1.79; `memdio-rs/rust-toolchain.toml` replaces it with floating `stable`, and `memdio-rs/Cargo.toml` moves PyO3 to 0.29. The crate registry confirms PyO3 0.29.0 requires Rust 1.83; `.github/workflows/parity.yml:48–50` and `.github/workflows/rust.yml:40–42,101–103` still explicitly select 1.79. The new `memdio-rs/tests/byte_parity.rs` `as_chunks` also requires a newer Rust release. Restore the required toolchain/compatible code and resolve the security advisory under an explicitly authorized policy, **or** obtain an explicit change to the project's 1.79/MSRV requirement, use a reproducible pinned supported compiler, and update every CI/toolchain/build contract with a matching green run. Do not silently substitute a floating compiler or weaken the advisory gate.

2. **Re-establish immutable run provenance and dependency/security results.** The report and `phase5-results/c12-rust-verification-loop.txt` claim PyO3 0.29.0 and serde_json 1.0.157, but the live `memdio-rs/Cargo.lock` during review has PyO3 0.29.3 and serde_json 1.0.154. Shared worktree changes may have occurred after the run; the evidence records no complete input or lockfile digest to distinguish them. Freeze/preserve the exact approved source, lock, policy/config, and toolchain contents, record their hashes before/after, reconcile versions against the required advisory floor, and rerun all five required steps including `cargo deny check` with fresh non-clobber evidence. Preserve the historical pass as a historical result only.

3. **Prove parity against the rebuilt binding at the reviewed snapshot.** The Rust `cargo test` log includes 72 Rust golden tests, but does not show that the changed PyO3 binding was rebuilt for the selected interpreter and passed the Python/native byte-parity and authority/ECC tests. Build the extension against the frozen dependencies/toolchain; record binary hash, build command and interpreter/ABI, then rerun the native-required parity tests and affected gates without benchmarks. Do not infer cross-language byte parity from historical extension or Rust-only logs.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c12-finish-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-c12-finish-s24.md`.

### `review-p5-c12-replayability-check-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Correct §6's “git at `64fae9b` or …” alternative** (`plans/work-p5-c12-replayability-check-s24.md:59,65–75`). The canonical evidence explicitly describes a **dirty worktree** at HEAD `64fae9b` (`phase5-results/c12-rust-verification-loop.txt:2–3`), so a bare checkout of that commit does not reproduce the measured inputs. I compared the commit with the recorded/live hashes: `Cargo.toml`, `Cargo.lock`, `rust-toolchain.toml`, `src/lib.rs`, both Rust test files, and both workflow files all differ; root `deny.toml` is not even present in that commit. Require **HEAD `64fae9b` plus the complete recorded dirty input state**, or another tree proven to match all 12 entries in `c12-raw-final-s24-fix2/input-hashes.txt` (including untracked/root `deny.toml`). Do not present the commit alone as a replayable alternative. The “yes, with conditions” verdict can remain once this restoration condition is stated correctly.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c12-replayability-check-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-c12-replayability-check-s24.md`.

### `review-p5-c12-versions-reconcile-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Separate current rustup observations from historical execution provenance** (`plans/work-p5-c12-versions-reconcile-s24.md:22–30,65–79,115–123`). The contemporaneous 04:35 C12 record says `rust-toolchain.toml` was `stable` and cargo steps ran in `memdio-rs/`; neither that fact nor today's root default `stable=1.100.1` establishes the directory used for the original version probes. The two short 1.85 files do not record their probe directories or rustup overrides; matching today does not prove their historical commands. The richer file records `pwd=/home/node/work/memdio` and a separate override path, not the working directory of each probe. Label command sets, directory and rustup-selection explanations as reconstructed hypotheses unless independently evidenced; preserve the actual historical stable pin and approved re-pin timeline.
2. **Correct version-capture timestamps and run attribution** (`:11–16,20–30,87–89`). `c12-raw-final-s24-fix/versions.txt` has mtime 07:45:19Z, after its 07:43:32–07:44:14Z C12 window; it cannot be asserted to have been captured at that run's start or at 07:43Z. Report mtimes as filesystem metadata, start/end files as run windows, and `utc_start` embedded in the richer file separately. Explicitly flag the mismatch and unknown write/capture time instead of resolving it by assumption. Give a timestamp and exact commands for the present read-only probe itself if recorded.
3. **Correct scope and missing metadata** (`:11–12,20,48–61,115–123`). Four files are in direct raw-run directories, but recursive search under `phase5-results/` finds eight paths including four byte-identical final-snapshot copies. State both scopes and distinguish copies from distinct live captures. The 195-byte `-fix`/`-fix2` files contain no host/OS fields, so don't claim the same host as a recorded per-file fact; use corroborating context with source and qualification. Keep the reconstructed probe set clearly distinct from a recovered shell command/redirection, and cite source files for both recorded and inferred fields.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c12-versions-reconcile-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-c12-versions-reconcile-s24.md`.

### `review-p5-c13-capture-acceptance-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Make run/attempt selection and artifact binding executable** (`plans/work-p5-c13-capture-acceptance-s24.md:27–29,39–41,59–62`). Define the workflow/branch selection scope before applying expected SHA or event filters, and stop if the newest relevant run is pending, failed, on a different SHA or has an unexpected event; no older fallback. Specify complete pagination or fail closed. Use an attempt-specific jobs endpoint and bind its individual jobs to the selected attempt. The artifact-list response's `workflow_run` does not expose `run_attempt` (verified against run 49016910869), so do not require a nonexistent field in every raw response or assume run ID/SHA proves artifact attempt on a rerun: require independently verifiable attempt provenance or block ambiguous captures. Recheck the selected run/attempt and relevant latest-run state before publication to detect reruns/races.
2. **Specify actual content, workflow and authorization gates** (`:35,41,48,54–57`). Require verification of the fetched workflow-at-SHA's triggers, exact matrix and relevant step commands/conditions, not merely named step conclusions; check the expected per-cell golden, Rust parity and pytest logs, and the conditional red-leg control logs in the applicable cell, rather than accepting any single log. Validate JUnit totals and executed tests (not an all-skipped suite), including the relevant test evidence. Define separately authorized Actions-read credentials and a successful safe download probe, or explicitly block archives and raw job-log capture, without recording secrets. Require safe archive extraction, artifact expiry/availability and request provenance. Distinguish seven-day workflow artifact retention from the evidence plan's unresolved 90-day requirement; recording 7 days is not satisfying that policy.
3. **Fix time-scoped status** (`:8–12`). Run 49016910869 is an old failed observation, not the latest known parity run. At 2026-12-17 09:20:40Z the read-only workflow runs API showed newest branch run 50018575849 at fba10873a37b queued (nine returned); evidence remains absent. Timestamp observations and require a fresh query before capture; avoid the unqualified assertion that no green run exists.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c13-capture-acceptance-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-c13-capture-acceptance-s24.md`.

### `review-p5-c13-post-push-summary-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Refresh and timestamp latest run and branch facts** (`plans/work-p5-c13-post-push-summary-s24.md:9–28`). At 2026-12-17 09:08Z the read-only branch API returned full head `c53a224015aa183161aeaf70db6a567ad420819e`; its Parity run `50014301787` and Rust `50014301802` were queued, and CI `50014302037` completed failure. Preserve `d468cfc5` and `dfdef82` as historical observations, not current branch state. A run's SHA is not itself proof of remote branch tip; query the branch separately and record time, workflow, IDs, full SHA, status and conclusions. C13 is blocked by no proven green 16-cell parity result; the separate CI workflow failure is context, not a substitute C13 gate.
2. **Provide concrete, safe and complete capture steps** (`:40–50`). Do not direct execution to `plans/phase5-ci-capture-recipe-fix-s24.md` without noting its CHANGES_REQUESTED review: the selector can accept incomplete/older results and archive downloads lack an authorized credential path. Specify or cite a reviewed, usable alternative with actual read-only API/run-selection commands, bind the latest Parity run/attempt to an independently approved full commit SHA and workflow, require complete 16 unique target cells and relevant successful steps, and stop on queued, failure, missing evidence, truncation or SHA mismatch. Compare a commit SHA with an approved **commit SHA**; the local snapshot manifest/identity digest is a different kind of identity and is not directly comparable to `head_sha`. No unauthorised push, rerun, or token use.
3. **Inventory all missing capture outputs and authorization blockers** (`:32–36,46–50`). Besides run metadata and full raw jobs JSON, the evidence plan requires the sidecar and actual per-job logs; relevant JUnit artifacts and workflow-at-SHA/attempt and request provenance must be checked to substantiate the matrix/steps. Explain that artifact/log downloads require separately authorized read-only access or remain blocked, that uploads currently retain seven days versus the plan's 90-day requirement, and that validated capture needs hashes/UTC and safe staging without presenting partial evidence as complete. Retain exact missing paths and distinguish raw jobs response from the derived run-and-jobs summary.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c13-post-push-summary-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-c13-post-push-summary-s24.md`.

### `review-p5-c13-script-draft-s23.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Broken jq for latest-run selection.**
   `.runs[] | sort_by(.created_at) | reverse | select(...) | first` fails
   (`jq: error: Cannot index number with string "created_at"`, rc 5) because
   `sort_by` runs per run object. Fix:
   `[.runs[] | select(.status=="completed")] | sort_by(.created_at, .id) | reverse | first`.
   Also, the fallback to `.runs[0]` when no successful run exists defeats the
   recipe's fail-closed selection: it then records a failed run instead of exiting
   non-zero (recipe step 2 exits 1 when `conclusion != success`).
2. **Broken / placeholder jq for the jobs extraction.**
   `.jobs[] | select(.id == $id) // empty ? . else []` is a syntax error
   (`jq: 1 compile error`); it compares a job id against a run id; and the next
   block (`jq -n --arg url "$LATEST_HALLOW" ... --arg html_url "$LATEST_HALLOW" ...`)
   ends in a literal `...` placeholder. `LATEST_HALLOW` is populated from
   `head_branch`, so it is not the run URL or html_url.
3. **Invalid bash.** `echo "Rate limit low ... ${RATE | jq -r '.core.reset_time'}"`
   is a bad substitution (`bash: bad substitution`) and aborts under
   `set -euo pipefail`. Use `$(echo "$RATE" | jq -r ...)`.
4. **Evidence JSON cannot be produced as written.** The heredoc embeds comment
   text (`"selection": "$sel",   # pass-selected-run-json variable`), which is not
   valid JSON, and leaves `$sel` undefined. `$EXPECTED_SET_STR` is built with
   `awk '{print $1}'` then `sed`, which yields only the OS column, not the 16 names.
   `tool_versions` interpolates raw command output unquoted. The run object comes
   from a jq filter over `runs.json`, but the `RUN_URL` string is later passed to
   `eval`.
5. **Step 5's final assertion is wrong.** `.validation.all_jobs_success == true`
   is compared against the count `ALL_JOBS_SUCCESS`, and
   `expected_matrix` is compared to a hand-written `("..." ...)` concatenation.
   A test of the comparison form returned false/rc 1 against a matching value
   because `expected_matrix` would be an array while the right side is a string.
6. **Step conclusions are never validated.** Criterion 13's proof needs the
   `Parity pytest` step success in all 16 cells and the red-leg step in its
   designated cell (ubuntu-latest, py3.11, rust=0). The draft never reads
   `jobs[].steps[]` (`name`/`conclusion`), so a green job whose pytest step was
   skipped (`skipped` still leaves a failed-step-less job only if the job
   succeeded) cannot be distinguished, and no red-leg cell check exists. Add:
   every job's `Parity pytest` step conclusion == success, and the
   `Native-required gate (red leg)` step success in exactly the ubuntu/py3.11/rust=0 job
   (HEAD `parity.yml:89,100` names).
7. **Run fields are not actually validated.** `head_branch`, `event`, full 40-char
   `head_sha`, and `html_url` are extracted but never asserted; only the
   conclusion reaches the `validation` block. Assert each explicitly (branch ==
   `phase5-parity`, event in {push, pull_request, workflow_dispatch}, SHA matches
   `^[0-9a-f]{40}$`).
8. **The recipe forbids jq.** `plans/phase5-ci-capture-recipe.md:14` pins
   "No `gh` CLI, no `jq`, no auth token. Only `curl` and `python3`". A jq-based
   draft contradicts the approved recipe unless the operator approves a change;
   otherwise rewrite the checks in python3 (json/re/itertools) as the recipe does.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c13-script-draft-s23.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: `plans/review-p5-c13-script-draft-fix-s23.md` (APPROVED; cites `work-p5-c13-script-draft-s23.md`).
- Lifecycle assessment: potentially resolved only for the exact reviewed report/scope; retain any other unresolved criteria and do not transfer this approval to another report.
- Full work-report path set referenced/matched: `plans/work-p5-c13-script-draft-s23.md`.

### `review-p5-c13-status-fix-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Make the capture/inspection transcript fail closed and internally consistent** (`plans/work-p5-c13-status-fix-s24.md:80–132,170–175`). The `if jq -e 'has("message")' ...` guard treats invalid JSON or a jq type error as if no API error were present. Validate response JSON/object schemas explicitly and stop on parse/type errors, missing or incomplete run/job fields, truncated pages, or mismatched run ID/head. The run-list URLs select the latest run but job URLs are hardcoded to old IDs, so after a new run the script silently pairs different runs; derive job URLs from each fetched run and check identity before drawing conclusions. Make inspection honor `$OUT`, create a unique non-clobber capture directory, and assert all conditions rather than merely printing counts. Preserve raw captured responses or their durable accessible location alongside hashes; a hash alone cannot reproduce tables once the response has been deleted. The promotion procedure must select and validate a specified matching successful run with 16 distinct expected cells, rather than reuse the hardcoded historical run.
2. **Correct the scope of Rust workflow validation** (`:59–61`). `rust.yml` runs more than cargo tests and wheel builds (including formatting and other Rust-job steps). Say that its success does not establish the separate parity matrix or validate the local tree, without inaccurately narrowing its actual contents.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c13-status-fix-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-c13-status-fix-s24.md`.

### `review-p5-c13-status-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Add an explicit, evidence-based criterion 13 conclusion.** `plans/work-p5-c13-status-s24.md` ends after API notes without saying `BLOCKED`, evaluating the exit criterion, or checking its required evidence files. State that criterion 13 remains **BLOCKED / NOT GREEN**: the latest `parity.yml` run `49016910869` at remote head `8a16badee49ac874dcc51eecb162cc4f638e57c5` has conclusion `failure`, with all 16 matrix jobs failing step 9 (`Golden vector check`). Confirm and record the status of `phase5-results/c13-parity-ci-run.json` and `phase5-results/ci/<run-id>/matrix-jobs.json` (both evidence locations are absent at review time). Do not generate a green-c13 evidence JSON from this failed run. Promotion requires a later completed successful branch run, all exact 16 unique matrix jobs successful, and validated captured evidence. Keep the existing caveat that the old `rust.yml` success does not validate the differing local HEAD.

2. **Make the exact command transcript self-contained and fail-closed.** Before the first `curl -o /tmp/opencode/p5c13/...`, include `mkdir -p /tmp/opencode/p5c13` (or record the actual setup command used); otherwise the shown commands fail in a clean environment. Preserve the HTTP-status checks and reject non-200/API-error responses before deriving conclusions. Keep the raw responses with the report or record enough immutable response metadata/hashes to audit the quoted tables after `/tmp` is cleaned.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c13-status-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-c13-status-s24.md`.

### `review-p5-c14-command-repro-s23.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Make the authoritative check reproducible and describe its scope accurately.** `plans/work-p5-c14-command-check-s23.md:34` describes `/tmp/opencode/c14_check.py` as “CLI + four fixtures” but that script does not execute or assert the CLI check; the CLI was run separately in rows 2–3. Give the complete exact commands and a durable, self-contained script/heredoc (rather than relying on an ephemeral `/tmp` file), capture each exit independently, and label the combined result as such. Preserve the `python`-not-found observation as environment-specific, not as a failure of the fixture assertions.
2. **Complete the revised checklist CLI assertion before declaring the whole c14 command issue resolved.** Its current `plans/work-p5-rerun-checklist-s23.md:208–216` checks only that help exits 0 and the word `aggregate` is absent; it does not verify the promised supported option list or rule out an undocumented aggregate subcommand. Assert the required option contract and explicitly check that invoking `aggregate` is rejected, with captured exits, while retaining the direct-fixture path and valid JSON. Update the work report to distinguish the fixed nested-path bug from this remaining command-contract gap. When running the body with `python3` rather than `uv run python`, ensure any emitted command metadata records the actual invocation.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: not identified by exact review basename.
- Follow-up work explicitly cited by this review: `plans/work-p5-c14-command-check-s23.md`, `plans/work-p5-rerun-checklist-s23.md`.
- Subsequent review evidence: `plans/review-p5-rerun-checklist-fix-s24.md` (CHANGES_REQUESTED; cites `work-p5-rerun-checklist-s23.md`); `plans/review-p5-c14-command-check-s24.md` (APPROVED; cites `work-p5-c14-command-check-s23.md`, `work-p5-rerun-checklist-s23.md`); `plans/review-p5-final-evidence-citation-check-s24.md` (CHANGES_REQUESTED; cites `work-p5-c14-command-check-s23.md`, `work-p5-rerun-checklist-s23.md`); `plans/review-p5-c14-hash-audit-s24.md` (APPROVED; cites `work-p5-c14-command-check-s23.md`, `work-p5-rerun-checklist-s23.md`); `plans/review-p5-final-evidence-citation-check-fix-s24.md` (CHANGES_REQUESTED; cites `work-p5-c14-command-check-s23.md`, `work-p5-rerun-checklist-s23.md`).
- Lifecycle assessment: PENDING REVISION / RE-REVIEW for the cited follow-up; do not count it as resolved.
- Full work-report path set referenced/matched: `plans/work-p5-c14-command-check-s23.md`, `plans/work-p5-rerun-checklist-s23.md`.

### `review-p5-c14-parta-exit-audit-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Make the proposed evidence destination match the durability claim** (`plans/work-p5-c14-parta-exit-audit-s24.md:64–74, 96–114`). The prose says the snippet writes to an approved durable evidence path and that the artifact survives both paths. But the snippet redirects stdout to `/tmp/opencode/c14_cli.json`; `EVIDENCE` is assigned but never used, and the JSON-verifier hard-codes the same scratch path. Either wire one explicitly approved durable destination through the redirection/write and verifier, or label this strictly as a scratch-only fail-closed demonstration and remove the durable-evidence claims. Keep the PASS/failure exit behavior as implemented.

Read-only review. No source or evidence file changed; no benchmark was run.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c14-parta-exit-audit-s24.md`.
- Follow-up work explicitly cited by this review: `plans/work-p5-c14-repro-recheck-s24.md`.
- Subsequent review evidence: `plans/review-p5-c14-hash-audit-s24.md` (APPROVED; cites `work-p5-c14-parta-exit-audit-s24.md`).
- Lifecycle assessment: potentially resolved only for the exact reviewed report/scope; retain any other unresolved criteria and do not transfer this approval to another report.
- Full work-report path set referenced/matched: `plans/work-p5-c14-parta-exit-audit-s24.md`, `plans/work-p5-c14-repro-recheck-s24.md`.

### `review-p5-c14-repro-recheck-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Make Part B runnable and fail closed** (§2, lines 87–135). The `rpaths` arrays contain one real `r01` path followed by literal strings `".../r02.json"` through `".../r05.json"`. These resolve as `/home/node/work/memdio/.../r02.json`, which do not exist. I ran the embedded code verbatim: it exits 1 with `FileNotFoundError` before producing the claimed JSON or `PART_B_EXIT=0`. Replace the placeholders with actual round paths or generate them with a glob, assert exactly five distinct round docs per fixture, then execute the corrected full script and record its actual result. Do not retain the current successful Part B claim until that reproduction succeeds.

2. **Make Part A's process exit reflect the assertions** (§1, lines 29–60). The script accumulates failures and prints `verdict: FAIL` when an assertion fails, but it never calls `sys.exit(1)` for that state. Therefore the following `echo "PART_A_EXIT=$?"` can report 0 despite a failing verdict. Add an explicit nonzero exit when `fail` is nonempty, and verify both the real PASS path and, if practical, a controlled assertion-failure path. The current live values themselves match expectations (`--help` rc 0; `aggregate` rc 2 with the expected rejection; no missing/unexpected options), but the exit is not a trustworthy gate as written.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c14-repro-recheck-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: `plans/review-p5-c14-parta-exit-audit-s24.md` (CHANGES_REQUESTED; cites `work-p5-c14-repro-recheck-s24.md`).
- Lifecycle assessment: PENDING REVISION / RE-REVIEW for the cited follow-up; do not count it as resolved.
- Full work-report path set referenced/matched: `plans/work-p5-c14-repro-recheck-s24.md`.

### `review-p5-c16-crosscheck-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Correct D3's live control flow and risk assessment** (`plans/work-p5-c16-crosscheck-s24.md:153–175,246–296`). Rust calls `decode_block` on a partial block and preserves its data prefix only on error (`memdio-rs/src/lib.rs:166–195`); Python `ecc_decode` instead slices a block up to 255 bytes and takes `block[:223]` (`memdio_rs/__init__.py:163–178`). Thus neither “both do not attempt correction” nor “Python appends trailing partial verbatim” accurately describes that case. CRC is checked before ECC, and zlib success is conditional, so neither universal rejection nor an asserted different `Ok(String)` outcome follows without a valid same-input example. Independently analyze the actual paths including full-block and caller fallbacks, CRC-valid framing, and relevant tests; report unproven outcomes as risks, not observed results. Keep C16 pending until reviewed evidence resolves them.
2. **Do not pre-authorize an exception or prescribe it as the only remedy** (`:264–300,325–334`). Criterion 16 requires no divergent shipped path or unapproved exception and a decision record for intentional deviations. A corrective parity fix and verification, a reviewed finding of no divergence, or a separately user-approved exception are distinct possible resolutions. Do not propose a prefilled APPROVED ruling or assert N2 approves a possible accept/reject/output difference: `PARITY.md:43` requires same-stage acceptance/rejection and identical bytes on acceptance. Record any decision only after proper authorization, with no implied user approval.
3. **Reconcile D1/D4/D5 and H8 status against actual evidence** (`:14,42–54,64–85,180–240,307–322`). The register and later tables contradict one another: the source review retracts D1 and rescinds D4 despite stale headings; D5 is an unfinished source section, not evidence that exports are outside C16. Establish current shipped export/caller scope before classifying D5 or assigning approval needs; do not conclude that an intentional difference is exempt merely because it is not individually forbidden. The exception ledger reports E2 open on a historical “H8 absent” claim, while the live Python and Rust sources contain `sincos_poly`; distinguish stale ledger text from independently verified implementation and required parity evidence rather than asserting H8 is absent or closed. Preserve accurate decision/ruling identifiers and scope.
4. **Fix numeric and evidentiary inaccuracies** (`:130–150`). For a 960-sample segment at 48 kHz, NumPy rFFT has 481 bins at 50 Hz; Rust's ≥4× next-power-of-two padding yields 4096 points, 2049 nonnegative bins, ~11.71875 Hz spacing—not 1024/46.875 Hz (`memdio-rs/src/dsp.rs:204–222`). Distinguish documented classification from user-approved decision, cite actual current paths/lines, and explicitly note that the underlying C16 review records earlier HEAD `c1ec536` while current HEAD is `64fae9b` with modified Rust files.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c16-crosscheck-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: `plans/review-p5-open-review-triage-s24.md` (CHANGES_REQUESTED; cites `work-p5-c16-crosscheck-s24.md`).
- Lifecycle assessment: PENDING REVISION / RE-REVIEW for the cited follow-up; do not count it as resolved.
- Full work-report path set referenced/matched: `plans/work-p5-c16-crosscheck-s24.md`.

### `review-p5-c16-deviation-disposition-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Record the demonstrated public ECC divergence, not only a potential one** (`plans/work-p5-c16-deviation-disposition-s24.md:39,61–82`). Both `_loader.py:48–61,86–100` backend surfaces expose `ecc_decode`. A read-only same-input probe of the installed native extension and the live fallback using `code = memdio_rs.ecc_encode(b'hello')` produced 37 encoded bytes; `memdio_rs.ecc_decode(code)` returned all 37 bytes, while `memdio_rs_native.ecc_decode(code)` returned `b'hello'` (5 bytes). This is a valid partial codeword, without corruption. Clearly identify the tested native binary provenance limitation and reproduce with source-matched build/evidence before attributing it to a frozen source; separately analyze the live source and loader's same-named exported API. Add boundary cases (`<=32`, `33–254`, full and multi-block, parity/data corruption) and full-frame/CRC paths; no new exception is approved. Keep C16 blocked pending verified resolution.
2. **Correct D4's claimed implementation and qualify closure** (`:40,84–97`). Live `memdio_rs/__init__.py` has `_rs_encode`, but no `_rs_decode`: `ecc_decode` is the strip-only loop at 163–178. Also, `memdio/core/multichannel.py:139–154` contains a current `except ImportError` that re-raises rather than silently substituting. Distinguish the removed silent ImportError fallback from existing fail-loud ImportError handling; do not say the historical `except ImportError` allegation means no such current path exists. Ground the historical pre-H8 assertion in a verifiable source or label it as the primary review's unverified historical claim; close only that specific silent-substitution allegation after checking the actual relevant shipped paths.
3. **Keep D1 and D5 dispositions appropriately scoped** (`:38,41,45–59,100–120`). D1's retraction confirms both code paths contain zlib/RS/framing, not that all bytes and edge cases are equivalent; do not direct “no code change” as a global conclusion before the manual inventory and test evidence are reconciled. For D5, describe the native binding and Rust helper visibility accurately as the report does, but characterize cross-language tests as existing test definitions, not proof of an executed current run. Verify exact helper equivalence, public/loader exposure and current evidence before classifying the surface as internal or closing it.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c16-deviation-disposition-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-c16-deviation-disposition-s24.md`.

### `review-p5-c2-ci-cells-plan-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Fix the capture script's blocking shell/Python errors.**
   - Create `/tmp/opencode/c13` before the first `curl -o` writes there.
   - Step 1 (`plans/work-p5-c2-ci-cells-plan-s24.md:40`) runs the JSON response as a Python program. Replace it with JSON parsing that checks `resources.core.remaining` and aborts below the required threshold.
   - Step 7 creates only `phase5-results/ci`, then copies into the nonexistent `phase5-results/ci/$RUN_ID/`; create that run-specific directory before `cp`.
   - Step 8 places the evidence filename after the here-doc terminator, so it is not an argument and `sys.argv[1]` raises `IndexError`. Invoke `python3 - phase5-results/c13-parity-ci-run.json <<'PY' ... PY` (or pass the path normally without stdin script syntax).

2. **Make the evidence validation recompute, rather than assert, the result.** Step 6 hardcodes `validation.matrix_names_ok = True`; Step 8 then trusts that constant and does not compare names with the expected 16-cell set, verify unique names, or check job status/conclusion consistently. Derive all validation fields from the captured jobs, and make final verification independently require the exact 16 names, one successful completed job per cell, the selected run's success, and agreement between primary and raw JSON. Keep the existing Step 5 fail-closed checks, but do not use a hardcoded boolean as evidence.

3. **Correct provenance and unsupported status/retention statements.** `generated_by` names `plans/phase5-ci-capture-recipe.md`, not this procedure; record the actual recipe and command versions used. The claimed latest failed run `49016910869` needs a dated, reproducible API capture or should be labeled unverified/stale. Local files under `phase5-results/` do not acquire a 90-day retention policy from GitHub Actions artifact settings; distinguish workflow artifact retention from repository evidence retention. The next-step commit must remain subject to the repository's user-authorized Git/publishing rules.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c2-ci-cells-plan-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-c2-ci-cells-plan-s24.md`.

### `review-p5-c3-pairing-recheck-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **§1 embedded command does not reproduce the §1 table for the 5 nested files** (`:26-43`). The command builds the snapshot path as `tree/memdio-rs/$(basename "${f#memdio-rs/}")`, which strips `src/`/`tests/`. For `memdio-rs/src/lib.rs` it looks for `tree/memdio-rs/lib.rs` (nonexistent), so `sha256sum` fails and the loop prints `DIFFER`, while the table claims MATCH. I ran the loop as written: Cargo.toml/`Cargo.lock`/`build.rs`/`rust-toolchain.toml` MATCH, but src/lib.rs, src/dsp.rs, src/multichannel.rs, tests/byte_parity.rs, tests/dsp_parity_and_ecc.rs print DIFFER. Replace `basename` with the repo-relative path (`${f#memdio-rs/}` unchanged) and rerun so the command produces the claimed 9/9 MATCH.

2. **§3 manifest `contents` structure is misdescribed** (`:190-207`). The document says `contents` is "a dict of path -> value, with the native `.so` path as a key", then later "a flat dict of path -> scalar value (int/string)". Both are wrong: `contents` is `{entry_count, tracked_count, untracked_count, venv_binary_count, total_bytes}` - a counters dict, with no `.so` and no `memdio-rs/` path keys. The native artifact is referenced by the manifest's `native` field and by the one `origin="venv-binary"` entry in `files[]`, not by `contents`. Correct the wording and cite `native`/`files[]`; the conclusion that the manifest references the native artifact is true, the stated mechanism is not.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c3-pairing-recheck-s24.md`.
- Follow-up work explicitly cited by this review: `plans/work-p5-c12-toolchain-fix-s24.md`.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-c12-toolchain-fix-s24.md`, `plans/work-p5-c3-pairing-recheck-s24.md`.

### `review-p5-c3-snapshot-evidence-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. Resolve the native-binary/source mismatch before this is used as Criterion 3 acceptance for snapshot s24. The referenced snapshot work report (`plans/work-p5-stable-snapshot-s24.md`, §2) states the captured `.so` was built at 03:38:16Z, before `memdio-rs/src/lib.rs` and `src/dsp.rs` were edited at 04:08Z; it explicitly says the binary does not correspond to snapshot source and must not support a native-parity claim for that source. The C3 work report's statement that the extension hash matches the snapshot copy only proves binary identity, not that it was built from the snapshot source. Either rebuild from the exact snapshot source in an authorized isolated environment, record the new binary provenance/hash, and rerun C3, or label this run as historical/observational and leave C3 acceptance against snapshot s24 open.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c3-snapshot-evidence-s24.md`.
- Follow-up work explicitly cited by this review: `plans/work-p5-stable-snapshot-s24.md`.
- Subsequent review evidence: `plans/review-p5-stable-snapshot-s24.md` (CHANGES_REQUESTED; cites `work-p5-stable-snapshot-s24.md`); `plans/review-p5-open-review-triage-s24.md` (CHANGES_REQUESTED; cites `work-p5-stable-snapshot-s24.md`).
- Lifecycle assessment: PENDING REVISION / RE-REVIEW for the cited follow-up; do not count it as resolved.
- Full work-report path set referenced/matched: `plans/work-p5-c3-snapshot-evidence-s24.md`, `plans/work-p5-stable-snapshot-s24.md`.

### `review-p5-c4-c7-mapping-s23.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Provide an executable, fail-closed extraction and validation procedure.** `plans/work-p5-c4-c7-mapping-s23.md:81–95` uses invalid shell placeholder syntax (`CAND=<...>`), makes two separate latest-run queries (race), downloads only one artifact and replaces the other 15 with `...`. The subsequent numbered list is not executable validation. Supply exact commands/scripts with nonzero failure exits for selecting the intended candidate SHA and run once, verifying latest-run policy, run status/conclusion, all 16 unique job names and step outcomes, successful uploads, all exact artifact downloads, JUnit testcase identities/outcomes, filename set equality and each of 56 outputs. Do not overwrite existing evidence or create acceptance files before validation succeeds. Record run ID, attempt, SHA, and immutable artifact provenance/hashes; handle missing or expired artifacts as blocked.
2. **Reconcile CI evidence with the local-only criteria and prove per-criterion results.** `plans/phase5-ci-evidence-plan.md:41–48` and exit criteria 4–7 designate local evidence of record; the mapping proposes manufacturing all 56 files from CI alone. Either provide and retain the required local command outputs plus clearly labeled CI supplemental copies, or obtain/document an authorized change to that requirement. The single four-module CI invocation is not literally the separate c4–c7 commands; preserve its actual command and use JUnit testcase IDs/results to support each subset, including the rust=0 matrix and determinism tests, rather than claiming separate commands ran. Ensure the selected test set satisfies all applicable acceptance requirements and identify any deselected tests or skips.
3. **Correct unsupported artifact contents and provenance.** The golden and Rust logs contain command output but do not themselves record explicit exit codes; obtain those from verified job step results and do not require a nonexistent “exit 0” last line (`:128–132`). All five red-leg outputs, including `red-leg-junit.xml`, are written inside `pytest-logs/`, not artifact root (`:65–71`); upload artifacts can be partial when earlier steps fail. Do not invent interpreter patch version, tool versions, wheel identity or timestamps from matrix labels or `createdAt` (`:145–149`); obtain them from actual job logs or add reviewed instrumentation, and treat absent required provenance as a blocker. Record actual UTC execution times and tool versions, with source where verified.
4. **Update current locator and qualify historical run claims.** The current modified `tests/_parity_native.py:117–165` does search the active interpreter's `sys.path` for installed native packages, contrary to `:183–186`; revise to describe the fix and its uncommitted state and require a new CI run on the final committed candidate to prove it works there. The claim “no green run exists” (`:180`) is stronger than a historical observation of one failed run and cannot be independently verified here (`gh` is unavailable). State the observed run ID/SHA and observation time, and treat current run status as unverified until authenticated run/job data is captured.
5. **Preserve explicit disposition of the two open workflow-policy gaps.** Both artifact upload steps currently retain 7 days versus the plan's 90; immediate extraction mitigates expiry but does not by itself satisfy the stated CI 90-day retention requirement (`:187–188`). Keep the mismatch open pending a workflow fix or authorized equivalent retention policy. The `-k "not test_c6_1mib"` selector is indeed currently a no-op; retain the issue and obtain a decision before any change, then regenerate test IDs/counts and confirm the approved byte-layer/signal-level scope. Treat 39/11/12/4/12 as a source-state-specific observation, not a permanent substitute for expected-ID validation. Do not silently adopt either proposed selector choice.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c4-c7-mapping-s23.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-c4-c7-mapping-s23.md`.

### `review-p5-c8-ready-check-fix-s23.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Correct the G6 test-set comparison.** `plans/work-p5-c8-ready-check-s23.md:111` correctly identifies the selector as a no-op, but then says CI and the red leg select the same two 1 MiB tests. The full C8 red leg runs only `tests/test_native_python_byte_parity.py`; it does not select `tests/test_codec_parity_matrix.py::test_p_c08_c6_1mib`. The CI parity job runs both files and selects both IDs. Say the selector does not exclude the *shared native-file* 1 MiB test; distinguish the different overall file sets and the CI red leg's single-test invocation. No selector-caused exclusion is shown.
2. **Make the optional reproduction safe and accurately described.** `:113–171` calls the block an exact safe recipe and says to capture each exit, but it records none of the exit codes, omits the driver's actual `sys.path` assertion and log/forbidden-pattern checks, and does not reproduce the recorded output. Its `rm -rf` deletes the fixed scratch repository, venv, home and logs from the historical run; all four currently exist and may be needed for review or in concurrent use. Either remove the purported exact recipe and retain the already-correct statement that the transcript is insufficient, or use freshly allocated unique scratch paths, capture/check each command and the expected diagnostic and controls, and accurately describe any remaining differences. Never overwrite historical evidence or a shared fixed scratch path.
3. **Specify a genuinely identifiable stable snapshot.** `:96–99` treats a full dirty-state inventory alone as an alternative to a committed/archived source tree. A list of modified paths does not identify their content, untracked inputs or submodule state. Require a content-addressed manifest plus preserved exact contents, or a committed/archived complete snapshot, with binary hash and build provenance. Preserve the existing unverified-pairing and final-gate qualifications.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c8-ready-check-fix-s23.md`.
- Follow-up work explicitly cited by this review: `plans/work-p5-c8-ready-check-s23.md`.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-c8-ready-check-fix-s23.md`, `plans/work-p5-c8-ready-check-s23.md`.

### `review-p5-c8-ready-check-fix2-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
- In `plans/work-p5-c8-ready-check-fix2-s24.md:17–32`, explicitly distinguish the **CI red-leg step** from both the historical full-file C8 red run and CI's four-file parity step. `.github/workflows/parity.yml:121–155` runs only `tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5` for the CI red leg, not the entire native test file or either 1 MiB case. State that the full-file observation applies to the historical C8 red run, while the separate CI parity step selects both 1 MiB cases. This was explicitly required by `plans/review-p5-c8-ready-check-fix-s23.md:7`.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c8-ready-check-fix2-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-c8-ready-check-fix2-s24.md`.

### `review-p5-c8-ready-check-fix3-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. Correct `plans/work-p5-c8-ready-check-fix3-s24.md:29`: snapshot `07a76158` identifies the preserved 04:34 snapshot, not “the current tree.” The live verifier reports drift in Rust inputs and the native extension, among other paths; the 06:51 C3 evidence ran in the live worktree and cites the snapshot without proving that its source bytes matched it. Describe the manifest and `.so` hash as snapshot/historical identities only; do not claim they identify the current tree or establish the C3 execution inputs. Preserve the existing final-acceptance hold and require contemporaneous source and build/binary provenance for both legs.
2. Separate the historical evidence invocation from the current helper script in §1 row B. The recorded historical C8 run used `/tmp/opencode/p5-c8-rerun-venv` and an isolated copied repo with both a single-test red leg and the full-file red leg; `scripts/phase5_verify.sh:127–154` is a different current implementation, using `.venv-scratch-crit8`. Cite the historical full-file command as the observed run, and discuss the script independently. Both full-file invocations include the native 1 MiB case; do not imply the historical transcript was produced by that script without evidence.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c8-ready-check-fix3-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-c8-ready-check-fix3-s24.md`.

### `review-p5-c8-ready-check-s23.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Correct G6's selector claim.** `plans/work-p5-c8-ready-check-s23.md:62` says CI excludes `test_zlib_stream_c6_1mib` with `-k "not test_c6_1mib"`. The actual ID does not contain that contiguous substring; the selector is currently a no-op. Both 1 MiB IDs were independently confirmed by a prior collect-only run (`plans/review-p5-c4-c7-mapping-s23.md`). Do not claim a CI-versus-red selection difference; flag the selector for its separately owned resolution.
2. **Qualify source-state and pairing assertions.** `:7–8,24,37–49,59` says both records disclose the same working-tree state and calls c8 bit-reproducible from the recorded hashes. C8 lists only three modified files and four input hashes; c3 lists many other dirty files and source blob identities. Common HEAD, filenames, interpreter and test count do not establish all relevant contents or prove the c8 green loaded the same binary as c3. Two key locator/test hashes can be corroborated against the current c3 blob identities, which strengthens but does not complete the pairing. Report the c8 in-file green control as observed, the c3 timestamp citation as stale, and explicitly mark full shared-snapshot and native binary hash/build identity as unverified for final acceptance. Require an identifiable stable snapshot and extension hash/build provenance when regenerating final paired evidence, consistent with the existing C1–C3 review; keep present artifacts as historical observations.
3. **Distinguish review readiness from Phase 5 acceptance, and avoid unsupported reproduction claims.** `:12–16` asserts criterion 8 and all review sub-requirements are satisfied while `:60` acknowledges the still-unsafe `run_criterion8_red` path, which accepts arbitrary nonzero errors. The manual evidence may be handed to review, but do not claim the script or final gate is approved; keep its correction and stable-state verification explicitly open. `:61` calls the driver commands fully recorded, but the transcript is output excerpts and does not specify complete exact copy and environment commands for every step. Provide an exact safe reproduction recipe or explicitly say the recorded output is insufficient for bit-for-bit reproduction; do not imply a rerun must fail identically before it is actually tested. Correct the old c3 citation when an authorized evidence owner regenerates or annotates the historical record.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-c8-ready-check-s23.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: `plans/review-p5-c8-ready-check-fix-s23.md` (CHANGES_REQUESTED; cites `work-p5-c8-ready-check-s23.md`).
- Lifecycle assessment: PENDING REVISION / RE-REVIEW for the cited follow-up; do not count it as resolved.
- Full work-report path set referenced/matched: `plans/work-p5-c8-ready-check-s23.md`.

### `review-p5-ci-capture-recipe-fix2-s24.md` — CHANGES_REQUESTED
**Required changes:** Review text has no standard required-changes heading; inspect the complete review body directly before disposition. This is a classification note, not a substitute for the review’s contents.

> # Review — Phase 5 CI capture recipe fix2 (developer fd060806), s24
> 
> **Verdict: CHANGES_REQUESTED.** The two-stage recipe is complete, honest about its blocked state,
> and every fixture result it claims reproduces — but two summary lines miscount their own fixture
> tables. Two one-word fixes.
> 
> ## The recipe verifies
> 
> - **Review closure map is accurate:** all four required changes of
>   `review-phase5-ci-capture-recipe-fix-s24.md` are addressed — RC1 (download authorization → §2's
>   Actions-read gate, in-memory credential path, probe, explicit BLOCKED), RC2 (fail-closed selector
>   → §3), RC3 (contents/steps validation → §4), RC4 (budget/commands/publication → §5), plus the
>   keep-accurate row for §1 ✓.
> - **Workflow facts verify against `parity.yml`:** job id `parity`, 4×2×2 = 16 cells, red-leg
>   condition `ubuntu-latest / 3.11 / rust=0` (L121), both upload steps with `retention-days: 7`
>   (L207/L217) ✓. The working-tree vs HEAD-blob sha256 claim (`1f46e543…` vs `f3858a5a…`, 98/15
>   uncommitted) is true at the capture instant: HEAD was `64fae9b` (blob `f3858a5a…`) and the
>   working tree carried the `dfdef82` content, which was committed 08:28:07Z — right after the
>   08:26–08:28Z capture ✓. The "validate the workflow at the selected SHA, never the local file"
>   decision follows from that correctly.
> - **Stage A/B split and docs citations verify:** the fetched GitHub docs page contains "Anyone with
>   read access" (listing) and "fine-grained token" (download, Actions: read) ✓; the credential path
>   (env `GH_ACTIONS_READ_TOKEN`, process-substituted config, `:?` fail-closed, secret scan) and the
>   302/Location probe gate are coherent ✓.
> - **All fixture results reproduce:** I re-ran both validators. `select.py` over the 9 fixture files
>   + the empty-`EXPECTED_HEAD_SHA` invocation gives exactly the 10 rows in §3.3 — `PASS selected
>   run 100 attempt 1 sha aaaaaaaaaaaa`, `attempt 2`, and the 8 FAIL messages verbatim. `matrix_cases.py`
>   gives exactly §4.4's 10 rows (`PASS 16/16 … total tests=160` + 9 FAILs) ✓. Budget arithmetic
>   checks out: 4 + 1 + 16 + 4 = 25; 25 + 32 = 57; 25 + 16 = 41 ✓. Staging/atomic publish, the
>   raw-log-vs-transcript rule (A6), and the §7 non-claims (Stage B blocked; run `49016910869`
>   failure is historical; 7-vs-90-day retention) are all consistent with the C13 evidence ✓.
> 
> ## The two defects
> 
> 1. **§3.3 summary line:** "3 PASS / 7 FAIL" — the table immediately above it has **2 rc=0 rows +
>    8 rc=1 rows** (positive, attempt 2 are the passes). Fix: `2 PASS / 8 FAIL`.
> 2. **§4.4 summary line:** "1 PASS / 10 FAIL" — the table has **1 rc=0 row + 9 rc=1 rows**. Fix:
>    `1 PASS / 9 FAIL`.
> 
> ## Notes (non-blocking)
> 
> - The dispatch label said "P5-C16-DEVIATION-DISPOSITION-FIX", but the named details file is the CI
>   capture recipe fix2 — this review covers the details file. (The C16 disposition memo + its
>   CHANGES_REQUESTED review exist as separate artifacts.)
> - §6.2's `check.py` is labelled "decision core" (3 argv) while §5.2 shows a 4-arg invocation — the
>   abridgement is disclosed and the full file "writes the inventory/checks", so acceptable.
> - §4.3's "errors == 0" predicate is not in the abridged validator (only tests/failures); presumably
>   in the full file — same abridgement caveat.
> 
> *Read-only review: parity.yml, the docs page, both `/tmp/opencode/p5c13fix2` validators re-run,
> budget re-derived, git history checked; no edits, no git mutations.*

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: not identified by exact review basename.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Remaining action: identify an authorized work artifact or replacement; this review remains unresolved/blocked.

### `review-p5-citations-noncn-s24.md` — CHANGES_REQUESTED
**Required changes:** Review text has no standard required-changes heading; inspect the complete review body directly before disposition. This is a classification note, not a substitute for the review’s contents.

> # Review — Phase 5 non-cN citation audit (developer 8c863443), s24
> 
> **Verdict: CHANGES_REQUESTED.** Every row the audit *does* contain verifies verbatim, and both
> directory listings match live exactly — but the task's own headline example ("four named PARITY
> test files") is unmet: two of the four appear nowhere in the document, and the other two plus
> `byte_parity.rs` have no rows of their own.
> 
> ## What verifies
> 
> - **Every marker in the table reproduces verbatim:**
>   - `.github/workflows/parity.yml` → the red-leg `echo "red-leg pytest exit code: $rc"` line ✓
>     (L197 area of the workflow).
>   - `PARITY.md` → the bullet `` `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py`
>     → exit 0 `` at L183 ✓, and §3.1 documents the env var ✓.
>   - `decisions.md` → the criterion-9 scoping quote (verbatim file set, `test_rust_dsp_cross_language.py`
>     out of scope, "never scanned", A2 finding 6) matches L162 of decisions.md ✓.
>   - `memdio-rs/bench/run_repeats.py` → the "pure functions (statistics, seeding, ordering,
>     aggregation, exit-code…)" docstring line ✓ (L7).
>   - All four phase-4 fixture JSONs carry `"exit_code": 1` ✓ (a37 long/short, mac2 long/short).
>   - `source-snapshot-final-s24/manifest.json` sha256 = `b3944c7e…` ✓.
> - **Both directory listings are exact:** `memdio-rs/bench` (18 entries incl. `__pycache__`) and
>   `phase5-results/` (45 entries) diff clean against live — the c12-raw dirs and snapshot paths the
>   task asked about are covered by these listings ✓.
> - The ❌/✅ convention (❌ = flag list / glob / `r01..r05` range, i.e. non-literal items) is
>   coherent, even though unstated.
> 
> ## The defect
> 
> - **The task's example is unmet.** Exit criteria cite four named PARITY test files:
>   `tests/test_native_python_byte_parity.py` (criterion 3 and 8), `tests/test_codec_parity_matrix.py`
>   (4, 7, 9, 10), `tests/test_codec_determinism.py` (5, 7, 9), `tests/test_loader_pipeline_parity.py`
>   (6); plus `memdio-rs/tests/byte_parity.rs` (9). The audit has own rows only for the glob and
>   `test_rust_dsp_cross_language.py`. `test_native_python_byte_parity.py` and
>   `test_loader_pipeline_parity.py` appear **nowhere** in the document; the other two named files and
>   `byte_parity.rs` are visible only inside the decisions.md / exit-criteria marker quotes, not as
>   listed items.
> - **Fix:** add rows for the four named test files (and `byte_parity.rs`) with existence + marker, or
>   state the scoping rule explicitly (e.g. "named test files are covered via the c9 file-set quote in
>   the decisions.md row") so the omission is deliberate rather than accidental.
> 
> ## Notes (non-blocking)
> 
> - The audit says "exit criteria and gap table" without naming which of the three gap-table files
>   (s24 / fix / fix2) it audited; all three cite the same paths, so the result is unaffected.
> - The ❌ legend could be stated once above the table for the reader.
> 
> *Read-only review: exit criteria, all three gap tables, PARITY.md, decisions.md, parity.yml,
> run_repeats.py, both directory listings diffed live, four fixture JSONs re-grepped, snapshot sha
> re-hashed; no edits, no git mutations.*

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-citations-noncn-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-citations-noncn-s24.md`.

### `review-p5-commit-staging-plan-fix-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Provide a working, exact-path mechanism for the ignored native snapshot payload.** The 697-path Commit A pathspec includes `phase5-results/source-snapshot-s24/native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`, but root `.gitignore:7` ignores `*.so` (independently confirmed with `git check-ignore`). The printed plain `git add --pathspec-from-file=...` therefore cannot stage the complete snapshot. Add a narrowly scoped, explicitly authorized `git add -f -- <that exact .so>` step, or a reviewed `.gitignore` exception included in the same commit; never use broad force-add. Verify the staged native blob hash and the full 697-file retrieved snapshot. Also add `mkdir -p /tmp/opencode/retrieved` before `tar -x -C` in §1. Until Commit A actually exists, describe durability as **planned**, not “now preserved in Git”; the current HEAD contains no such commit.

2. **Remove the unchanged evidence file from the expected staged-diff set, or verify it separately.** §2 correctly says `phase5-results/local-evidence.md` is tracked and unchanged, but Appendix A and the preflight's `A.expected.txt` include it. `git add` produces no staged entry for unchanged content, while §7.5 compares only `git diff --cached --name-only` with that expected list; the check must fail even after correct staging (confirmed the file is tracked and `git diff --quiet` returns 0). Keep it in the evidence inventory if useful, but distinguish the 29 reviewed A inputs from the actual expected index diff and validate unchanged tracked evidence by its HEAD/blob identity.

3. **Replace the self-referential hash instruction with an external approval record or separate commit.** §2 says to hash `plans/work-p5-commit-staging-plan-fix-s24.md` after review and add it to B “with that hash.” Embedding that hash in this same file changes the file and invalidates the hash; leaving it out of `APPROVED MANIFEST` means the current preflight will not emit it in B's pathspec. Use a detached reviewed manifest/approval artifact, or commit the finalized plan separately and then verify its committed blob against the independent review hash. Correct the “0 unbucketed plans/every remaining untracked entry is bucketed” wording while the plan itself is excluded.

4. **Specify a valid per-commit sequence and verify staged bytes, not only names.** The preflight requires the original HEAD and an empty index, so after Commit A it cannot be rerun unchanged for B or C. §7.5 also hardcodes `A.expected.txt` while saying to repeat for B and C. Define explicit A/B/C expected files and commands, plus the permitted HEAD transition after each reviewed commit. Immediately after each authorized add, compare every staged blob (`:path` or equivalent) with the approved hash and verify index-versus-worktree state; the current name-only diff and `git diff --cached --check` do not detect content replacement between preflight and staging.

5. **Close the remaining preflight coverage gaps before calling every addition fail-closed.** `extra_u` deliberately exempts every untracked path below `source-snapshot-s24/`, including unlisted new top-level metadata; the snapshot verifier rejects extras only below `tree/` and `native/`. Allow only the 691 manifest payload paths plus the six reviewed metadata files, and stop on any other snapshot addition. Do not emit usable pathspec files/commands as though stageable when errors are already known; gate their emission on a clean result or mark them unusable on failure.

6. **Re-review and rebucket the current C12 workflow drift rather than merely refreshing hashes.** The generator's C12 hold omits `.github/workflows/rust.yml` and `.github/workflows/parity.yml`, although the C12 review and vote require their toolchain/MSRV changes. At review time `rust.yml` is an unapproved modified file and `parity.yml` has approved-hash drift including the 1.85.0 toolchain change. Add the workflow surfaces to the C12/D hold (or explicitly partition reviewed non-C12 hunks), update the appendices/manifest through a fresh review, and keep all staging stopped while the current preflight FAILs.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-commit-staging-plan-fix-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-commit-staging-plan-fix-s24.md`.

### `review-p5-commit-staging-plan-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Preserve the snapshot evidence durably before excluding it from Git** (`plans/work-p5-commit-staging-plan-s24.md:84–86,100–104,181–194`). Proposed evidence including `phase5-results/c2-byte-parity-s24.txt` and `c5-codec-determinism-s24.txt` references `source-snapshot-s24/manifest.json`, but the plan excludes the entire untracked snapshot and relies on keeping it locally. A digest alone cannot recover the manifest, differing source bytes, or recorded binary on another machine. Specify an approved durable, retrievable archive including manifest and required inputs, record its immutable location and hashes, and verify retrieval, or hold the dependent evidence until an authorized alternative is in place. Do not claim a snapshot-reproducible evidence bundle without it.
2. **Make the proposed staged bundle internally coherent** (`:84–90,104,113–120,190–199`). A stages `INDEX.md` but excludes all `c3-*` and `c12-*`, while the index points to those files as present; the message also says advisory-clean Rust and an evidence bundle while C12 remains on hold. Define the exact reviewed A path set and either hold the index and other artifacts whose references are missing or supply an explicitly accurate, review-approved historical inventory. Reconcile the exclusion of all `c12-*` with the separate optional failed-log treatment; do not imply C12 or Phase 5 is green. Also correct the claim that `plans/archive/CONSOLIDATION-SUMMARY.md` is in Appendix A: it is not listed there, and identify a single authorized bucket or explicit hold for it.
3. **Provide executable, safe regeneration and pre-staging verification** (`:7,181–207`). Section 7 only describes a Python walk; it does not provide the promised generator. The sample hashes cover only a subset of §2, none of the §5 evidence, and none of the 198 appendix documents; it does not verify the index is clean or compare approved bytes immediately before `git add`. Provide a concrete read-only generator and explicit path lists with hashes for all intended files (including plans), compare filesystem and staged/index state, stop on additions, missing paths, hash drift, existing staged work, or unresolved ownership/review holds, and re-review regenerated lists before any authorized staging. Avoid broad directory staging in the concurrent worktree.
4. **Correct the status classification** (`:96–98`): the paragraph labelled “outside `plans/`, `phase5-results/`, `deny.toml`” lists only Phase 5 results paths. Recompute that category with a reproducible command or state there are none at capture, separately showing explicitly unbucketed plans. Preserve timestamped counts as historical where the shared tree has moved.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-commit-staging-plan-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-commit-staging-plan-s24.md`.

### `review-p5-evidence-c123-s23.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Re-establish criterion 1 on the source revision to be accepted.** The c1 record explicitly used an uncommitted generator with `stable_document()`, but the current `memdio-rs/tests/gen_parity_goldens.py` no longer has that fix and matches HEAD. Independent recheck on 2026-12-16: `uv run python memdio-rs/tests/gen_parity_goldens.py --check` exits **1** with `DRIFT: tests/parity_vectors/codec_vectors.json`. File mtimes show the generator and other scoped files changed at 18:50:04Z, after the recorded 18:47–18:48 runs. Treat the old PASS as historical only, not a current Phase 5 criterion-1 PASS. Restore/land the reviewed golden fix as appropriate, then rerun on the intended final source and record the output and exit status.
2. **Make all three results reproducible against one identifiable, stable source state.** C1, C2 and C3 ran against different uncommitted edits in a shared worktree; these edits are no longer present, and `64fae9b` alone does not identify them. Capture and preserve the exact source snapshot (prefer an isolated clean checkout of the intended commit) and run all three commands against it, without concurrent edits; record full commit SHA, clean status or a recoverable patch and relevant untracked inputs, and ensure the state remains unchanged through all runs. Rebuild the native extension from that same snapshot and record the actual extension path selected by `tests._parity_native.find_extension()` (plus its hash/build provenance) so c3 cannot accidentally attest a stale binary. Preserve full command output and exits and label results for the exact state tested; retain the original records as historical evidence if useful.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-evidence-c123-s23.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-evidence-c123-s23.md`.

### `review-p5-evidence-file-audit-fix-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Timestamp the bounded inventory** (`plans/work-p5-evidence-file-audit-fix-s24.md:9–25`). The prior review explicitly required a timestamp and inclusion/exclusion rules. The 13 top-level matches presently reproduce, but the report supplies no capture instant for this mutable file set; record the actual scan time if known, or label it unavailable and recapture with a UTC timestamp. Preserve the explicit nonrecursive scope and separate support artifacts.
2. **Correct recorded versus inferred result metadata** (`:93–98`). The final C3 output records `11 passed`, not explicit `0 skipped` / `0 errors`; distinguish literal output from any inference and note the missing explicit counters. The superseded C12 file records a separate first `cargo deny` invocation from the repository root that exited **1**, before its five successful correctly scoped steps and successful chain. Include that historical failed attempt and its working-directory explanation instead of summarizing every recorded result as exit 0. Keep this distinct from the ultimately passing historical chain.
3. **State all material provenance and header gaps precisely** (`:53–79,95–97`). The earlier snapshot amendment explicitly says `lib.rs` and `dsp.rs` were modified between the old native build and snapshot, so the snapshot inputs differ from the historical build inputs in at least those files; unknown exact build bytes are not the whole finding. Also record that C7's relative command lacks an explicit working directory, and C5 states a snapshot path and digest but not the snapshot ID or identity digest. Retain the existing warning that hashes alone do not bind execution to snapshot inputs.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-evidence-file-audit-fix-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-evidence-file-audit-fix-s24.md`.

### `review-p5-evidence-file-audit-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Audit the complete defined evidence scope.** Enumerate the applicable `phase5-results/*s24*` / final evidence files with timestamp, exact inclusion/exclusion rules, and an explicit per-file table of command, versions, host/uname, UTC, exit/result, snapshot ID/digest, and missing or inconsistent fields. The current report names only two C1 files, does not provide the claimed full anomaly list, and cannot support “all checked files” as a phase-wide assessment. Separate supporting scripts, checksums and provenance amendments from run evidence rather than treating all filenames as equivalent.
2. **Correct and verify snapshot identities.** `c1-goldens-check-s24.txt` cites the earlier `source-snapshot-s24/manifest.json`, SHA-256 `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`; `c1-goldens-check-final-s24.txt` cites `source-snapshot-final-s24/manifest.json`, SHA-256 `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`. Both files exist and their digests reproduce read-only. Compare each evidence header with its own referenced manifest and identity, not with a different freeze.
3. **Document substantive provenance and header limitations.** A matching cited digest identifies a snapshot but does not prove the live-run inputs matched it; distinguish pre-freeze and final evidence, historic native hash/build provenance and final rebuilt binary, current tree drift, and unavailable or non-contemporaneous fields. Carry the verifier missing-checksum/live-drift caveats and the earlier provenance amendment where relevant. Do not silently infer missing header fields or claim a cross-file metadata audit from two samples.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-evidence-file-audit-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-evidence-file-audit-s24.md`.

### `review-p5-evidence-header-audit-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Account for every snapshot path and its own disposition** (`plans/work-p5-evidence-header-audit-s24.md:12–16,134–146`). The 697 snapshot files are summarized by category, not included in the requested table of files and missing fields. Supply a reproducible, compact per-path inventory or an accompanying manifest/table with explicit N/A classifications for source/binary/metadata and per-file header statuses for the 22 copied `phase5-results` files. The snapshot `c12-rust-verification-loop.txt` differs from the live file (it records the earlier FAIL), so assess it separately; do not inherit its live status. Keep the snapshot untouched.
2. **Separate observed header presence from policy exemptions** (`:27–35,51–60,93–96`). Section 3 says every evidence file must begin with the specified fields and also lists raw CI logs; it does not establish the report's categorical rule that supporting raw C12 logs need no S3 header. The task explicitly asks for all files and missing fields. Retain the existing per-file raw-log observations, but report their actual missing fields and header conformance separately from any proposed non-standalone/exemption interpretation, identifying that interpretation as unapproved unless an authoritative exception is cited. Distinguish fields present in the leading header from exit codes merely present in output footers, rather than calling the combined 15-file count unqualified S3-header completeness.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-evidence-header-audit-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-evidence-header-audit-s24.md`.

### `review-p5-final-evidence-citation-check-fix-s24.md` — CHANGES_REQUESTED
**Required changes:** Review text has no standard required-changes heading; inspect the complete review body directly before disposition. This is a classification note, not a substitute for the review’s contents.

> # Review — Phase 5 final evidence citation check, correction (developer 14e5352a), s24
> 
> **Verdict: CHANGES_REQUESTED.** All three required changes are made and the central corrections are
> sound — C16 incomplete/pending, the C14 hash separation, and the expanded coverage all verify — but
> the correction's own line citations contain three errors, which matters extra in a document whose
> job is precise citation checking.
> 
> ## What verifies
> 
> - **RC1 (C16 completeness + cross-table consistency) ✓:** the live C16 finding reproduces —
>   15,496 bytes; 243 newline-terminated lines plus an unterminated final line that ends literally at
>   `` `memdia-rs/src/lib.rs:641-735` (`#[ `` (the fix's "244 lines" is the correct line count); D1
>   heading "UNDOCUMENTED-DEVIATION" at L38 with the D1′ retraction at L76; D4 "rescinded (pre-H8)"
>   at L239; D3 severe heading L110 with the verdict line at L238. The variant cross-check's content
>   claims verify: original :40 ("deviation register … Review incomplete; waiting for source fixes")
>   and :54 ✓; fix :40 ("Proper evidence header. **PENDING rerun…**) and the :46–49 "Entirely
>   Missing (2)" bucket ✓; fix2 :86 row + :96–99 ("exists (243 lines, 15,496 B) … review itself is
>   complete; only the rerun … pending") + :149 + :151–155 (14/16 qualified) ✓. C13 json+txt both
>   absent ✓; `c2-byte_parity-macos.txt` and `plans/work-p5-c2-macos-run-s23.md` both absent ✓;
>   the prior report's own "15 of 16 … one intentional absence" at :47/:52–54 ✓.
> - **RC2 (C14 hash + metadata) ✓:** `c14-phase4-schema-fixture.json` hashes to `8828a0f0…` (9,403 B)
>   and `work-p5-rerun-checklist-s23.md` to `1b37e275…` — different files, as the checklist itself
>   documents at `work-p5-c14-command-check-s23.md:210–214` ✓; no c14 sidecar exists (only the JSON
>   in `phase5-results/`) ✓; the JSON carries no command/tool/host/UTC header fields ✓; the four
>   reaggregation PASS verdicts with empty diffs are recorded per fixture ✓.
> - **RC3 (expanded, qualified coverage) ✓:** the criterion-14 table lists exactly the 24 paths the
>   JSON records (4 aggregates + 20 round docs, names match), all exist; the reproducibility script
>   re-runs to `fixtures=4 input_paths=24 missing=0`, overall PASS, `[PASS, PASS, PASS, PASS]` ✓.
>   The typed scopes (§5.1–6), the required-action-vs-disclaimed-reference distinction, the staleness
>   qualification (prior report :98–106 cited correctly), and the variant-provenance paragraph all
>   verify — including the header-staleness cites (original :140–144; fix :34–35,39; fix2 :35–40,
>   101–106) ✓.
> 
> ## The three defects
> 
> 1. **§2 cross-check table, "Summary-table treatment" column — two misattributed line-cite pairs.**
>    The original row says "`:85` pending; `:87` says 11/16 pass…" but original :85/:87 are section
>    headers (`## 4. Pattern Gaps` / `### 4.1 s24 Runs`); the actual summary is at :167 (Review
>    pending) and :169 (11/16). The fix row says "`:167` says review pending; `:169` overall gives
>    11/16" but the fix file has only 96 lines — its own summary is :85 (Review pending) and :87
>    (**13/16**, not 11/16). The cited content is right; the numbers are attached to the wrong rows.
> 2. **§5 staleness paragraph:** "The fix2 table itself states c1/c2/c3 final evidence filenames
>    exist (`c1-goldens-check-final-s24.txt`, …)" — the fix2 gap table contains zero occurrences of
>    "final"; its rows :71–73 cite the *generic* names. The final-s24 names come from the prior
>    citation check (:98–100). Re-attribute the sentence.
> 3. **§4, minor:** the "seven recorded checks per fixture" enumeration follows the exit-criteria's
>    framing (six field checks + the reaggregation equality, with the flat-field remark folded in)
>    rather than the JSON's recorded checks, whose 7th is `accuracy has no flat decode_errors_total`.
>    State which framing is meant (or list the JSON's seven).
> 
> ## Notes (non-blocking)
> 
> - §3's "What the C14 JSON does establish" and §6's corrected-claims list are accurate and well
>   qualified; the read-only claim holds (no evidence/source/Git changes; script re-run only).
> - The fix's §2 correctly rejects "all 16 primary paths exist" using the prior report's own count —
>   a nice catch.
> 
> *Read-only review: c16-divergence-review.md re-read and re-measured; c14 JSON re-parsed and
> re-hashed; the reproducibility script re-run; all three gap tables, the prior citation check, and
> the c14-command-check line cites resolved; ls probes for the missing C2/C13/C14 artifacts; no
> edits, no git mutations.*

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-final-evidence-citation-check-fix-s24.md`.
- Follow-up work explicitly cited by this review: `plans/work-p5-c14-command-check-s23.md`, `plans/work-p5-rerun-checklist-s23.md`.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-c14-command-check-s23.md`, `plans/work-p5-final-evidence-citation-check-fix-s24.md`, `plans/work-p5-rerun-checklist-s23.md`.

### `review-p5-final-evidence-citation-check-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Correct C16 completeness and cross-table claim consistency** (`plans/work-p5-final-evidence-citation-check-s24.md:12–15,43–46,93–106`). `phase5-results/c16-divergence-review.md` ends mid-line immediately after the D5 heading (`#[`); D5 has no completed analysis or verdict. D1/D4 headings also contradict their later retractions, and D3's approval inference is unresolved. The gap-table claim “manual review completed … D1–D5 with per-deviation verdicts” is inconsistent with the file, not verified by its 243-line size. Report C16 incomplete and pending, and audit claimed metadata and pass/partial statuses independently for each table variant. Do not say all 16 primary paths exist when C13 is absent; also explicitly account for the missing macOS C2 evidence and the absent C13 JSON/sidecar as separate outstanding evidence, not intentional successful records.
2. **Fix the fabricated C14 hash mismatch and metadata assessment** (`:42,99–100`). The `1b37e275…` digest is the SHA-256 of `plans/work-p5-rerun-checklist-s23.md` itself, not a fixture digest recorded in that checklist (`plans/work-p5-c14-command-check-s23.md:211–214`); the evidence JSON hashes to `8828a0f0…`. These are different files, so comparing the hashes is not evidence of a mismatch. The JSON records fixture paths and PASS values, but lacks the full command/tool/host/UTC evidence header claimed by the gap tables; check for a separate sidecar and qualify the claim. Separately note that the recorded reaggregation verdicts exist, without treating their presence as independent proof of present input identity.
3. **Expand and qualify citation/claim coverage** (`:18–25,49–90,102–109`). The `cN` token-only extraction cannot support “every evidence path” and misses non-`cN` paths such as the four explicitly named Phase 4 aggregate fixtures and their round documents in criterion 14; verify them separately with an explicit scope, existence, and results. Treat a named missing path differently from an explicitly acknowledged historical/nonexistent reference (fix2's missing review reference is expressly disclaimed). Report existing stale evidence as historical results, not automatically valid for the final freeze: C1/C2/C3 generic runs predate the cited snapshot and headers citing a new manifest do not by themselves prove run-input identity. Preserve original/fix header inaccuracies rather than treating fix2 corrections as if all variants were consistent.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-final-evidence-citation-check-s24.md`.
- Follow-up work explicitly cited by this review: `plans/work-p5-c14-command-check-s23.md`, `plans/work-p5-rerun-checklist-s23.md`.
- Subsequent review evidence: `plans/review-p5-c14-hash-audit-s24.md` (APPROVED; cites `work-p5-c14-command-check-s23.md`, `work-p5-final-evidence-citation-check-s24.md`, `work-p5-rerun-checklist-s23.md`); `plans/review-p5-final-evidence-citation-check-fix-s24.md` (CHANGES_REQUESTED; cites `work-p5-c14-command-check-s23.md`, `work-p5-rerun-checklist-s23.md`).
- Lifecycle assessment: PENDING REVISION / RE-REVIEW for the cited follow-up; do not count it as resolved.
- Full work-report path set referenced/matched: `plans/work-p5-c14-command-check-s23.md`, `plans/work-p5-final-evidence-citation-check-s24.md`, `plans/work-p5-rerun-checklist-s23.md`.

### `review-p5-final-freeze-audit-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Qualify completeness and restoration** (`plans/work-p5-final-freeze-audit-s24.md:24–26,57–62`). The snapshot verifies selected manifest entries, not a complete execution environment or the exact live worktree at test time. Explicitly audit the README's exclusions: `.venv` apart from one native binary, ignored files including the raw build log and `.cao-tasks`, build artifacts, external dependencies and `.git` are not preserved. The README's restore recipe uses live `git archive HEAD`, not the captured commit, and can add files absent at capture; it needs the captured revision or a tree-only restore plus a stated dependency on unavailable environment inputs. Describe whether excluded inputs were examined or are unknown. The later C1–C3 reports cite the digest, but that citation alone does not prove the live execution inputs matched the snapshot; require contemporaneous source/binary comparison before asserting exact execution identity.
2. **Correct stronger-verifier availability and guarantees** (`:68,122–131`). `phase5-results/source-snapshot-s24-verify-v2.py` defaults to the older snapshot but supports `--snapshot`; using it with the final directory and `--expected-manifest-sha256 b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808 --json` returned PASS and checked all 1542 files. Distinguish this usable integrity mode from a final-specific, fully validated strict live comparison: its live exclusions are hardcoded for the older snapshot and support-file hashes are reported, not authenticated against trusted expected values. Do not say the in-snapshot verifier is itself covered by the manifest; it is an unverified top-level support file, as §2.2 F3 correctly states.
3. **Narrow the build-input and tamper claims** (`:18–21,74–78,146–150`). Equal pre/post hashes establish matching endpoints for the eight listed inputs, not absence of all input drift during the build or completeness of the build inputs; they do not independently prove the compiler or binary was produced from those bytes. Keep the existing missing-log and non-reproducibility caveats prominent. Also distinguish tested content corruption from adversarial or manifest-plus-checksum tampering, which the report correctly says can pass.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-final-freeze-audit-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-final-freeze-audit-s24.md`.

### `review-p5-final-freeze-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Correct test-to-snapshot attribution** (`plans/work-p5-final-freeze-s24.md:20,65–71`). The evidence headers cite the manifest and state that tests ran in the live worktree; that citation identifies the intended snapshot but does not prove the commands ran against its exact bytes. Replace “prove they ran against the preserved contents” with this limitation and require contemporaneous comparison of relevant source and binary inputs before claiming an exact match. The three final evidence files were created after the snapshot and are not among its 1542 entries; identify them as separate, independently preservable evidence. Do not treat a cited digest as an authentication of those results.
2. **Correct verifier availability and snapshot scope** (`:24–34,68–70`). `phase5-results/source-snapshot-s24-verify-v2.py` defaults to the older snapshot but accepts `--snapshot phase5-results/source-snapshot-final-s24` with `--expected-manifest-sha256 b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`; its integrity mode returned PASS for this final snapshot. Qualify that the digest needs an external trusted source, top-level hashes are reported rather than authenticated, and its strict live exclusions target the older snapshot. State the snapshot is selected content, not a complete reproducible environment: excluded venv/dependencies, ignored inputs and `.git` are not established irrelevant; the README's restore recipe uses current HEAD rather than the captured commit.
3. **Qualify binary build provenance** (`:46–51,69`). Identical pre/post hashes establish matching endpoints for the eight recorded files, not “no drift during the build” across all inputs, nor independent proof that the recorded compiler or source produced this binary. Keep the missing raw log caveat, and correct “only” the summary is preserved: the pre/post hash records and results TSV are also included in the snapshot.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-final-freeze-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-final-freeze-s24.md`.

### `review-p5-gap-table-fix-s24.md` — CHANGES_REQUESTED
**Required changes:** Review text has no standard required-changes heading; inspect the complete review body directly before disposition. This is a classification note, not a substitute for the review’s contents.

> # Review — P5 gap-table fix (s24)
> 
> **Verdict: CHANGES_REQUESTED.** No `plans/review-p5-gap-table-s24.md` exists, so this is a
> self-directed revision of `plans/work-p5-gap-table-s24.md`. The fix improves one real defect
> (§3.1 "Entirely Missing" 5 → 2: c5/c6/c7 now correctly recognised as present under their s24
> names) and trims the table, but it repeats a stale header claim, adds two wrong naming-mismatch
> rows, contradicts its own summary arithmetic, and drops several accurate details the original had.
> 
> ## Verified live against criterion 1–16 evidence (the factual base is mostly sound)
> 
> - c1 `--check OK: no drift`, `EXIT=0`; c2 `72 passed`; c3 `11 passed`; c4 both legs `12 passed`;
>   c5 `4 passed`; c6 `12 passed`; c7 `16 passed`; c8 red leg `exit: 1` (nonzero, as required);
>   c9 inverted grep no matches, exit 0; c12 five steps all `exit 0` with 29+72+5+8+1 = 115 tests;
>   c14 four fixtures × 7 checks, all `PASS`, per-fixture verdicts `PASS`; c15 `SET EQUALITY: PASS`
>   + empty forbidden-wording grep; c16 exists (243 lines, D1–D5 with per-deviation verdicts).
> - The §2 "Exists" column and the pass/fail marks for rows 1–12, 14, 15 match the live files.
> 
> ## Defects
> 
> 1. **§3.2 / §2 rows 10, 11, 15 — stale "missing header" claim (repeated from the original).**
>    The fix says C10/C11/C15 are "Missing tool version, host OS, UTC timestamp". All three carry
>    the full header: `Exact command` + `Tool version: grep 3.8` + `Host OS: Debian 12` +
>    `UTC timestamp: 2026-12-16T18:45:09Z` (c10 L1–7, c11 L1–7) and `Tool version`/`Host OS`/`UTC`
>    at c15 L23–25, with exit codes. Their mtimes (12-16 18:45) predate **both** tables, so the
>    claim was already stale in the original and the fix did not correct it. The "Present But
>    Incomplete Header (3)" bucket should be empty (or re-scoped to a genuinely missing field).
> 
> 2. **§3.4 / §2 rows 8, 12 / §4 table — C8 and C12 are not naming mismatches.** The fix lists
>    five "naming inconsistencies" including `c8-red-leg-scratch-venv.txt` and
>    `c12-rust-verification-loop.txt`. Per `phase5-ci-evidence-plan.md` S3 (L31, L35) those are
>    exactly the expected names. The real mismatches are only **c5/c6/c7** (matrix names vs the
>    `-s24` local-only files). Rows 8/12's "Gap: File naming does not match exit criteria pattern"
>    and the §4 table's "⚠️ Naming mismatch" for 8/12 should go; the exit criteria name no evidence
>    files at all, so "exit criteria pattern" is the wrong referent even for c5–c7 (S3 is).
> 
> 3. **§4 "Overall: 13/16 criteria pass" contradicts the table's own 14 ✅ rows.** Either the
>    summary or one of the ✅ marks is wrong; as written the count is unreproducible from the table
>    (14 rows show ✅ in "Passes Verified"; rows 13 and 16 do not).
> 
> 4. **§3.1 "Entirely Missing (2)" includes C16, which is not missing.** `c16-divergence-review.md`
>    exists (243 lines, 15,496 B) with D1–D5 analysis and per-deviation verdicts (D2 APPROVED N1,
>    D3/D4 severe, D5 intentional). The correct framing is "Missing (1): c13" + "Pending status (1):
>    c16" — and the fix drops the original's accurate nuance ("Manual review completed with
>    deviation register"), making c16 look emptier than it is.
> 
> 5. **§4 table row 10 has a mojibake replacement character** () in the "Fails" column where every
>    other row uses ❌ — a rendering artifact that should be fixed.
> 
> 6. **Information loss vs the original (fix-forward):**
>    - c12's "3 non-fatal license warnings" (0BSD/Unlicense/Zlib) is dropped from §2 row 12 and
>      §3.3, making c12 look fully green when the deny step carries warnings (verified: L83).
>    - c4's "0 skipped" and the c5/c6/c7 pass counts (4/12/16) are dropped from §2 (c7's "16 passed"
>      survives only in the row note).
>    - c9's scope-exclusion note (excludes `test_rust_dsp_cross_language.py` per the 2026-12-13
>      supervisor decision) is dropped.
>    - c14's seven-check detail is reduced to "All 7 checks PASS" (the fixture list and the exact
>      asserted fields are gone).
>    - The §5 "Evidence Header Compliance" section and the §8 "Grounding" section are dropped
>      entirely — the grounding list (exit-criteria source, evidence source, INDEX source, s24
>      decision source, supervisor decisions) is what made the table auditable.
> 
> ## Recommended fix-forward
> 
> - Correct the c10/c11/c15 header claim (headers exist; bucket empty or re-scoped).
> - Reduce §3.4 to the three real mismatches (c5/c6/c7) and drop the 8/12 naming rows from §2/§4.
> - Make §4's overall count reproducible from the table (14 ✅ → "14/16 pass, 1 CI-only, 1 pending"
>   or adjust the marks).
> - Split §3.1 into "Missing (1): c13" and "Pending (1): c16 (review exists, D1–D5 verdicts)".
> - Fix the row-10 mojibake; restore the c12 license-warning note, the c4/c5/c6/c7 counts, the c9
>   scope note, the c14 check detail, and the grounding section.
> 
> *Read-only review; no edits, no Git mutations, no benchmarks; evidence files re-read live.*

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-gap-table-fix-s24.md`.
- Follow-up work explicitly cited by this review: `plans/work-p5-gap-table-s24.md`.
- Subsequent review evidence: `plans/review-p5-open-review-triage-s24.md` (CHANGES_REQUESTED; cites `work-p5-gap-table-fix-s24.md`).
- Lifecycle assessment: PENDING REVISION / RE-REVIEW for the cited follow-up; do not count it as resolved.
- Full work-report path set referenced/matched: `plans/work-p5-gap-table-fix-s24.md`, `plans/work-p5-gap-table-s24.md`.

### `review-p5-index-audit-fix-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
- The fix embeds **its own** 13-file list (§2), not the script's. It never mentions
  `audit_index.py` / `audit_index_fix.py`, and never reconciles the two artifacts the review named:
  the `c12-raw-*.txt` glob entry (reported missing although all six files exist) and the
  brace-pattern/cross-reference strings treated as expected files.
- Live script run now reports **9 missing / 26 unlisted / 6 stale-still-present**; the fix's §1
  reports **18 listed / 31 on disk / 0 missing / 13 unlisted / 6 stale**. The two number sets are
  never bridged, so the review's "reconcile before quoting counts" requirement is unmet. (The
  26-vs-25 drift is itself time-bound: `source-snapshot-final-s24/` landed at 07:51Z, after the
  review's 07:55Z write.)

## Required change 2 — re-attribute Present-Unlisted and state the tree/ finding: PARTIAL

- **Direction right:** §2 is top-level-oriented and §6.8 adds a Supporting Files section —
  consistent with the review's re-attribution.
- **Under-counted:** the fix's 13 (or 15 table rows) misses the script's top-level unlisted set:
  `source-snapshot-final-s24/`, `audit_index.py`, `audit_index_fix.py`, `INDEX.md` itself, the
  six `c12-raw-final-s24*` dirs, and the two `c12-raw-final-s23*` dirs (~11 more entries; the
  review's count was 25). None of these appear anywhere in the fix.
- **The real finding is never stated:** the fix nowhere says INDEX.md does not index the snapshot
  `tree/` contents at all — the review's "that is the real finding" sentence has no counterpart.

## Required change 3 — concrete stale-statuses bucket: PARTIAL

- **c5/c6/c7 matrix-name mismatch — ADDRESSED.** §2.2 and §6.4–6.6 both attribute the outdated
  16/16/8-cell rows to the supervisor's s24 local-only Debian decision and propose the real
  canonical names (`c5-codec-determinism-s24.txt` etc.). Matches the review.
- **c12 BLOCKED vs C12-VERDICT=PASS — only implicit.** §6.7 proposes rewriting the row's
  "clippy/machete/deny BLOCKED" text, but never states the row is stale or that the canonical file
  records all five steps with `# C12-VERDICT=PASS` (clippy 0.1.85, cargo-machete 0.10.1,
  cargo-deny 0.22.3 — all verified live). The review wanted the stale status *listed*, not just a
  proposed rewrite.
- **c9/c10/c11/c15 header claims — MISSING.** The review verified all four now carry Tool version /
  Host OS / command headers (and c9's inverted `!`); the fix never mentions them (they appear only
  in the §8.1 existence-check list).
- **c16 PENDING vs the existing review — MISSING.** The 243-line `c16-divergence-review.md` with
  D1–D5 verdicts at HEAD `c1ec536` (older than current `64fae9b`) is never discussed; §6 has no
  c16 update and the Supporting Files section does not include it.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-index-audit-fix-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: `plans/review-p5-index-update-proposal-a7cccead-s24.md` (CHANGES_REQUESTED; cites `work-p5-index-audit-fix-s24.md`).
- Lifecycle assessment: PENDING REVISION / RE-REVIEW for the cited follow-up; do not count it as resolved.
- Full work-report path set referenced/matched: `plans/work-p5-index-audit-fix-s24.md`.

### `review-p5-index-audit-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Embed the actual discrepancy list** in the report (or a sibling file it names), instead of
   "see detailed list in plans/work-p5-index-audit-s24.md" pointing at itself. The script output
   (9 missing / 25 unlisted / 6 stale-still-present) is the natural content; reconcile the script's
   brace-pattern and `c12-raw-*.txt` glob artifacts (those six files exist) before quoting counts.
2. **Re-attribute Present-Unlisted** to the top-level `phase5-results/` entries (25 files: s24
   evidence, snapshot dirs, provenance amendments, `audit_index.py`), and state explicitly that
   INDEX.md does not index the snapshot `tree/` contents at all — that is the real finding, not
   "several markdown files … in tree/plans".
3. **Make the stale-statuses bucket concrete:** list the stale INDEX rows found (c12 BLOCKED vs
   C12-VERDICT=PASS; c9/c10/c11/c15 header claims; c16 PENDING vs the existing 243-line review at
   an older HEAD; c5/c6/c7 matrix-name mismatch) rather than declaring them "not verifiable".

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-index-audit-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-index-audit-s24.md`.

### `review-p5-index-update-proposal-a7cccead-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
Provide the P5 INDEX update proposal for review: compare `phase5-results/INDEX.md` with the live `phase5-results/` inventory and `plans/work-p5-index-audit-fix-s24.md`, then give exact minimal INDEX edits/additions with appropriate evidence and stale-status qualifications. The submitted `plans/phase6-c6-execution-checklist-fix2-s24.md` is a Phase 6 C6 checker execution checklist (1,316 lines); it does not mention `phase5-results/INDEX.md` or propose its edits, so it cannot establish completion of this task.

A separate `plans/work-p5-index-update-proposal-fix-s24.md` exists, but it was not identified as this developer's deliverable. Its existence is not evidence that the submitted C6 checklist fulfills the P5 task. No INDEX or source file was edited and no Git mutation or benchmark was run during this review.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: not identified by exact review basename.
- Follow-up work explicitly cited by this review: `plans/work-p5-index-audit-fix-s24.md`, `plans/work-p5-index-update-proposal-fix-s24.md`.
- Subsequent review evidence: `plans/review-p5-index-update-proposal-fix-s24.md` (CHANGES_REQUESTED; cites `work-p5-index-update-proposal-fix-s24.md`).
- Lifecycle assessment: PENDING REVISION / RE-REVIEW for the cited follow-up; do not count it as resolved.
- Full work-report path set referenced/matched: `plans/work-p5-index-audit-fix-s24.md`, `plans/work-p5-index-update-proposal-fix-s24.md`.

### `review-p5-index-update-proposal-fix-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Provide complete, internally consistent INDEX edits** (`plans/work-p5-index-update-proposal-fix-s24.md:237–260,299–315`). The proposal replaces only the main rows and adds sections. Current INDEX lines 37–55 and 65–70 still claim C5–C7/C16 are missing, C9/C10/C11/C15 lack correct headers, and C12 tools are blocked; lines 79–83 still request obsolete reruns, deletion and a macOS run. Supply exact replacements/removals for all affected summaries, header lists, next steps and the historical tracking-status statement. Do not say all stale statuses are addressed or 45/45 classified by the specified edits while these contradictory sections remain.
2. **Correct C16's incompleteness and retain the pending gate** (`:205,256,372–373`). `phase5-results/c16-divergence-review.md` ends mid-line at the start of D5; it does not contain D1–D5 analyses with verdicts. Its D1/D4 headings also conflict with subsequent retractions, and D3 requires resolution. Mark the file present but the manual review incomplete and criterion 16 pending; specify completion/reconciliation, not just an older-HEAD refresh. Presence must not be mistaken for acceptance.
3. **Fix inaccurate evidence and provenance assertions in the exact proposed rows** (`:245–247,259–260`). The original C1 file is a 03:23 run on a dirty worktree, not a demonstrated canonical final-freeze run; the final C1/C2/C3 headers cite the snapshot but citation alone does not prove the live-run input state matched it. Both the original and final C3 outputs report `11 passed` without explicit zero-skip counters; do not attribute `0 skipped` to every run. The C14 JSON has fixture checks/verdicts but lacks the full command/tool/host/UTC header claimed in the untouched row. Preserve recorded results as historical, state provenance limits and fix the C14 header claim. Retain C12's recorded cargo-deny warnings rather than implying warning-free verification.
4. **Correct snapshot inventory descriptions** (`:166–175,274–282,380–382`). The snapshot manifests contain 691 and 1,542 entries respectively, including one native binary each; do not assert the remaining 690/1,541 are necessarily files physically under `tree/` without enumerating their actual snapshot paths. Cite per-snapshot manifest digests and clarify that directory counts include support files and are capture-time counts; do not prohibit future indexing of source copies as though that were an approved policy.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-index-update-proposal-fix-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-index-update-proposal-fix-s24.md`.

### `review-p5-index-update-proposal-retry-s24.md` — CHANGES_REQUESTED
**Required changes:** Review text has no standard required-changes heading; inspect the complete review body directly before disposition. This is a classification note, not a substitute for the review’s contents.

> # Review — P5 INDEX update proposal, submit retry (developer f3235bf3), s24
> 
> **Verdict: CHANGES_REQUESTED.** The deliverable now exists and is nearly perfect: every substantive
> claim reproduces (65 checks). One defect: the E3 edit block states two different line ranges for the
> same deletion.
> 
> ## What verifies
> 
> - **The task's own complaint is resolved:** `plans/work-p5-index-update-proposal-s24.md` (332 lines)
>   is the requested deliverable — a three-way comparison of `phase5-results/INDEX.md` vs the live
>   inventory vs the audit, with minimal edits E1–E8 and a 45/45 classification — and it never
>   mentions the Phase 6 C6 checklist that the prior review rejected ✓.
> - **Headline counts reproduce live** (re-running the §6 script's own logic): 45 top-level entries =
>   37 files + 8 directories; 20 literally named in INDEX.md; 25 unlisted (17 files + 8 dirs); 0
>   required-and-missing ✓.
> - **INDEX.md facts:** 83 lines / 8,095 B / sha256 `d4801f33…` / mtime `04:36:25Z` / tracked and
>   clean ✓; `git ls-files phase5-results` = 2,310 tracked paths with both snapshot directories and
>   `git status --porcelain` empty ✓ (supersedes INDEX.md's own stale "only two committed" line 5).
> - **All 17 unlisted files:** every byte size and first-16 hash matches §3.1 exactly (U1 `9ae47b0b…`
>   through U17 `b092ede6…`), including the amendment sidecar's `a84a5cf7…` pairing ✓.
> - **All 8 directories:** file counts 6/6/11/12/13/19/697/1,548 match U18–U25 ✓; `tree/` copies
>   690/1,541 match §3.2's note ✓; U20 holds the only `chain.log`/`chain_meta.txt` ✓.
> - **Row-by-row table (§2):** all 16 rows check out against live evidence — c1 PASS (both runs),
>   c2-ubuntu 72 passed, c3 11 passed (canonical/-s24 with 0 skipped) + c8 green control 81 passed,
>   c5 4 passed, c6 12 passed in 11.59s, c7 16 passed in 14.72s, c9 inverted-grep empty with the
>   verbatim file set, c10/c11 headers present, c12 loop (107 lines, 07:46:29Z, all exit 0,
>   `C12-VERDICT=PASS`), c14 JSON, c15 set-equality PASS, and c16 = 15,496 B / 243 lines truncated
>   mid-D5 with the `HEAD:` blob byte-identical and the review recorded at `c1ec536` ✓. Rows 4/8/13/14
>   correctly left untouched ✓.
> - **§5 completeness arithmetic is exact:** rows 1–16 name 24 unique files = the 12 already named +
>   the 12 newly named (U3–U14), `c2-byte_parity-ubuntu.txt` counted once ✓; 24 + 3 + 2 + 6 + 2 + 6 +
>   2 = 45 ✓ — every top-level entry classified, 0 unlisted ✓.
> - **§7 reconciliation table:** the audit's 31/18/13 counts are genuinely unreproducible (its §2 has
>   14 rows including the canonical c12-loop row and a double-counted c8 row — both identified); the
>   fix proposal's "28 listed / 9 missing / 26 unlisted" are token-level counts ✓; its row-16 "243-line
>   D1–D5 review with verdicts" is indeed corrected here to PRESENT (incomplete, truncated) ✓; its
>   §3.3 disposition arithmetic (12+3+2+6+2 = 25) matches ✓.
> - **Provenance:** HEAD `c53a224` was correct at the 08:52:34Z capture (committed 08:51:30Z; the
>   current `fba1087` came at 09:15:46Z) ✓; all E2/E4/E5/E6 line cites (11–13/15–17/19–20/22/25–26,
>   48–55, 57–70, 77–83) and the kept-section ranges (1–4, 7–9, 28–35, 72–75) verify ✓; the §6 script
>   reproduces its assertions ✓; the read-only claim holds (INDEX.md untouched; no git mutations by
>   this task) ✓.
> 
> ## The one defect
> 
> **§4.3 E3 states two different ranges for the same deletion.** The heading says "delete two
> obsolete summary sections (**lines 37–46**)" while the body says "Delete **lines 37–47**: both the
> … block (37–42) and the … block (44–46), **including the blank separators**". Line 46 is the c12
> bullet, line 47 the trailing blank before `## Missing / not acceptable` (line 48). "Including the
> blank separators" makes 37–47 the operative range; the heading's 37–46 is off by one. Unlike the
> defensible boundary labels in earlier reviews, this is the same section contradicting itself —
> align the heading to the body's range.
> 
> ## Notes (non-blocking)
> 
> - §1.2's audit critique is fair and fully evidenced (the "11 genuinely unlisted vs 17 live"
>   arithmetic checks).
> - E7/E8 correctly classify support artifacts and raw runs as non-evidence; the deletion deferral
>   ("separate authorized action") is the right call for a read-only proposal.
> 
> *Read-only review: §6 script re-run (45/37/8, 20/25, all 25 paths exist); INDEX.md re-measured and
> re-hashed; all 17 files re-hashed and sized; 8 directories re-counted; tree/ copies re-counted;
> git ls-files/status re-checked; every row claim resolved against its evidence file; the audit and
> the fix proposal re-read; git status checked; no edits, no git mutations.*

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: not identified by exact review basename.
- Follow-up work explicitly cited by this review: `plans/work-p5-index-update-proposal-s24.md`.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-index-update-proposal-s24.md`.

### `review-p5-open-review-triage-fix-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. Add exact UTC capture time and define the census scope. It says “All P5 Reviews” but currently `plans/` has 89 `review-p5-*.md` files; 13 are absent from its 76-row census (some postdate the report). Refresh the count or clearly bound it to a capture instant and separate BLOCKED from CHANGES_REQUESTED.
2. Replace literal `...` truncations and “Review findings need manual extraction” placeholders with each review's complete required changes. In particular, the C10/C11 status review's corrections are mislabeled as still outstanding despite its approved fix/review; trace that lifecycle correctly. Other rows must retain all numbered findings, not summaries that omit obligations.
3. Correct the Action Map's “Current Fix Mapping.” It frequently points only to the reviewed original work file, not a subsequent fix, and does not establish whether a later review covers that fix. For each item distinguish original work, actual follow-up fix, subsequent review/verdict, and any remaining action. Do not mark closure by filename alone. Recheck the specifically required stable-snapshot, C1 snapshot, C16 crosscheck, and commit-staging examples against their full review findings.
4. Provide a lifecycle summary that identifies genuinely unresolved actions, pending re-reviews, blocked items, and resolved/superseded history without implying every historical non-approved verdict is currently open.

Read-only review; no source files or evidence were changed and no tests/benchmarks were run.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-open-review-triage-fix-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-open-review-triage-fix-s24.md`.

### `review-p5-open-review-triage-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Re-scan the defined scope with a UTC capture and a consistent count.** `plans/work-p5-open-review-triage-s24.md:7–22,82–117` counts the C3 review twice, both states 22 and 23 distinct not-approved reviews, and includes later-approved reviews in “open.” Use one row per review file with exact verdict (`CHANGES REQUESTED` normalized as changes), separately count historical non-approved verdicts, superseded/resolved findings, pending re-reviews and truly open work. `review-p5-c14-repro-recheck-s24.md` was already present at 08:16:54Z, before the triage file's 08:18:43Z mtime, but is omitted. There are also later reviews; refresh or clearly bound the scan. At this review, 55 P5 s24 review files exist, so the old 36 cannot be called a current exhaustive count.
2. **Correct the existence and lifecycle mapping** (`:55–77,127–153`). `plans/work-p5-c1-snapshot-evidence-s24.md`, `plans/work-p5-gap-table-fix-s24.md`, `plans/work-p5-stable-snapshot-s24.md`, and `plans/work-p5-c16-crosscheck-s24.md` all existed before the triage was written; they are reviewed originals, not missing fixes. Distinguish original reviewed work, actual subsequent fix, and subsequent review. Do not call a fix “awaiting re-review” when the cited review already reviews that same fix; trace newer artifacts and their verdicts explicitly. Avoid reversed “supersedes” relationships. The later approved `review-p5-c1-snapshot-evidence-fix-s24.md` must be considered in a refreshed triage.
3. **Give each non-approved review its actual complete action summary, not a substitute task** (`:55–77,127–174`). For example, the stable-snapshot review requires correcting binary provenance, fail-closed verification/live-drift semantics and completeness/restore claims; the C1 snapshot review requires truthful live-vs-snapshot attribution; the C16 crosscheck requires D3 control flow, exception authority, D1/D4/D5 status and numeric corrections; the commit-staging fix has six concrete required changes, not the unrelated three listed. Read all numbered and singular required-change sections, including reviews whose verdict has Markdown formatting or spaces. Cite exact follow-up work/review and distinguish claimed fix from approved resolution; do not infer closure from filenames alone.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-open-review-triage-s24.md`.
- Follow-up work explicitly cited by this review: `plans/work-p5-c1-snapshot-evidence-s24.md`, `plans/work-p5-c16-crosscheck-s24.md`, `plans/work-p5-gap-table-fix-s24.md`, `plans/work-p5-stable-snapshot-s24.md`.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-c1-snapshot-evidence-s24.md`, `plans/work-p5-c16-crosscheck-s24.md`, `plans/work-p5-gap-table-fix-s24.md`, `plans/work-p5-open-review-triage-s24.md`, `plans/work-p5-stable-snapshot-s24.md`.

### `review-p5-rerun-checklist-fix-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Correct local versus CI acceptance** (`plans/work-p5-rerun-checklist-s23.md:93–112,256`). Exit criteria 4–7 are local-only (`plans/phase5-exit-criteria.md:8–11`), not 16/16/16/8 mandatory local records. Provide local evidence named for the true host and state that the 16 hosted cells are criterion 13 evidence; optional additional local cells must not become an unstated acceptance gate. Do not represent hosted CI logs as equivalent to complete local c4–c7 proofs: the current workflow excludes `test_c6_1mib` in its pytest step. Require the exact local full-file commands for local criteria and distinguish CI's filtered command.

2. **Finish stable-snapshot and native provenance** (`:9–36,69–86`). The hash list omits real inputs including `memdio-rs/build.rs`, `memdio-rs/bench/run_repeats.py` (imported by determinism tests), Cargo config and other build/test scripts; it silently ignores missing paths and `git diff` omits staged changes. Enumerate and hash all relevant exact inputs, include staged and unstaged changes and required missing-file errors, and capture versions/environment and the actual loaded native binary hash/path plus build-input identity. At c13 explicitly require the target SHA's source/workflow/fixtures to match the reviewed local snapshot or label CI as evidence for a different revision; a dirty local snapshot plus `headSha == EXPECTED_SHA` alone cannot establish this.

3. **Make c8 an executable causal recipe** (`:114–125`). Replace descriptive copy/install/probe instructions with exact commands for the fresh tree, complete required files/dependencies, hashes, clean environment, `find_spec` and locator probes, targeted and whole-file tests, captured exit codes and assertions. The listed sanitization does not unset an inherited `MEMDIO_PARITY_REQUIRE`, so the claimed flag-unset control can run with it still set; explicitly unset it for that control and set it only for red runs. Assert the expected specific setup error and exclude collection/import errors; retain paired c3 positive evidence for the matching snapshot and interpreter.

4. **Remove prohibited wrapper bypass** (`:131`). `RUSTC_WRAPPER= ...` directly conflicts with `rust-ai-tooling.md:25,79,85`, which prohibits setting/unsetting the wrapper or disabling kache. Diagnose wrapper failures with permitted tooling and leave the gate blocked if needed; do not offer a bypass.

5. **Harden evidence capture and c13 verification** (`:40–65,145–162`). The sample fails to reliably capture a failing command if invoked with inherited `set -e`; explicitly disable/handle errexit around the command, capture the exit and restore shell state. Add required metadata before the no-clobber publication, and provide actual no-clobber JSON/stdout/stderr capture with correct exits. For c13 supply executable validation of run conclusion, exact 16 target job identities/statuses, attempts and relevant guard/red-leg logs, plus non-overwriting artifact download commands. `gh run download` retrieves uploaded artifacts, not general job logs; fetch job logs separately when required. Missing CLI/auth/artifacts must remain BLOCKED.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: not identified by exact review basename.
- Follow-up work explicitly cited by this review: `plans/work-p5-rerun-checklist-s23.md`.
- Subsequent review evidence: `plans/review-p5-c14-command-check-s24.md` (APPROVED; cites `work-p5-rerun-checklist-s23.md`); `plans/review-p5-final-evidence-citation-check-s24.md` (CHANGES_REQUESTED; cites `work-p5-rerun-checklist-s23.md`); `plans/review-p5-c14-hash-audit-s24.md` (APPROVED; cites `work-p5-rerun-checklist-s23.md`); `plans/review-p5-final-evidence-citation-check-fix-s24.md` (CHANGES_REQUESTED; cites `work-p5-rerun-checklist-s23.md`).
- Lifecycle assessment: PENDING REVISION / RE-REVIEW for the cited follow-up; do not count it as resolved.
- Full work-report path set referenced/matched: `plans/work-p5-rerun-checklist-s23.md`.

### `review-p5-rerun-checklist-s23.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Fix native setup and stable-state provenance.** `:33–35` invokes `maturin develop` without activating or explicitly setting the virtual environment; maturin needs a selected venv. Use a subshell, set `VIRTUAL_ENV` and `PATH` or activate `.venv`, run the locked build, and check the import using the absolute interpreter after returning to the root. State that Rust/native implementation, Cargo manifests/lockfile, build configuration or interpreter changes require a rebuild; a Python-test-only edit does not inherently require one (`:476`). `git status --short` exit 0 is not proof of a clean source tree and “only untracked” can include untracked source or generated extension artifacts. Identify all criterion inputs (including workflow, locator/helpers, manifests, config, dependencies and fixtures), capture their tracked/untracked status and hashes plus before/after drift, identify the built wheel/interpreter, and block or explicitly document a stable reviewed dirty snapshot rather than presenting a HEAD hash as its identity.
2. **Repair c14 — the proposed script fails on all current fixtures.** `:374` expects top-level `accuracy`, but the committed fixture stores it at `workloads.short.accuracy` or `workloads.long.accuracy`. The script also fails to check absence of flat `decode_errors_total`, omits the required reaggregation equality check when using that path, and prints text rather than the promised JSON evidence. Supply an executable reviewed check against all four actual workload paths, including absence of the flat field and the CLI contract; if reaggregating, compare with the committed block exactly. Capture valid JSON evidence with command, inputs, results and exit status (metadata inside JSON or in a separate header sidecar).
3. **Make the c8 negative control isolated and causal.** `:269–291` does not sanitize `PYTHONPATH`, `HOME`, virtualenv/user-site variables, or probe the actual native locator; the locator can discover a build artifact even when import initially fails. Its scratch copy omits `pyproject.toml`, potentially changing collection/configuration; the asserted `ModuleNotFoundError` is not the required proof of the native-required fixture failure. Specify a fresh uniquely named scratch tree/venv and home, exact clean environment, copied input files plus hashes, `find_spec` and actual locator probes, identified native-dependent test plus whole-file red run, the expected `NativeExtensionRequired` failure, a flag-unset negative control and paired c3 green. Assert the exact expected failure, not merely an arbitrary nonzero exit. Replace unconditional `rm -rf` of fixed shared paths with non-destructive isolated setup and authorized cleanup.
4. **Correct c12 and c13 acceptance.** Criterion 12 requires **all five** fmt/clippy/test/machete/deny commands to exit 0; `:478` wrongly calls three optional and permits failure. Record each version and exit, including skipped/not-run steps after a failure, and keep the gate blocked until all five pass. Criterion 13's `gh run list --limit 1` yields neither JSON nor job details and may select a different branch/commit or a stale run. Give exact authenticated commands to retrieve workflow run metadata and full jobs for the intended immutable SHA, check completed/success for all 16 distinct required OS/Python/rust cells with no extras replacing missing cells, and retain run ID, SHA, workflow, URLs, attempts and per-job results. Missing access or run is blocked, not green. Keep JSON files valid; the universal plain-text header cannot precede JSON (`:75–90`).
5. **Correct c4–c7 execution/evidence and invalid assumptions.** One local `.venv` run cannot establish 16 OS/Python/opt-in cells (`:193–199`), and c4–c6 commands do not set `MEMDIO_USE_RUST` or select an OS/Python matrix. Distinguish the local criterion proofs from CI matrix evidence, give per-cell environment/interpreter commands or reference authenticated CI job artifacts, and avoid asserting target coverage from local output. For c7, opt-out does not imply no native extension is used anywhere: direct native parity tests may load it independently; prove loader fallback where applicable. Specify skips, exit capture and expected evidence without inferring backend from environment alone.
6. **Fix dependent reruns and evidence-writing instructions.** The source-change table (`:449–461`) incorrectly says a Rust source change only requires c12 and a determinism test change only c5; changes can invalidate native byte parity, loader, golden, matrix, c7/c8 and c13 evidence as applicable. Provide a conservative dependency map or require reassessment and rerun of all affected criteria, including rebuilt native and a fresh matching CI run. Give exact output/exit capture commands that preserve failures, avoid overwriting prior evidence, and update the index only after review. Distinguish read-only source review from commands that build/install, write evidence, create/delete scratch data or require authorization; don't assert evidence is already committed (`:473–474`). Preserve c1–c3 actual outputs rather than hard-coding test counts as enduring acceptance criteria.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-rerun-checklist-s23.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: `plans/review-p5-c14-command-repro-s23.md` (CHANGES_REQUESTED; cites `work-p5-rerun-checklist-s23.md`); `plans/review-p5-rerun-checklist-fix-s24.md` (CHANGES_REQUESTED; cites `work-p5-rerun-checklist-s23.md`); `plans/review-p5-c14-command-check-s24.md` (APPROVED; cites `work-p5-rerun-checklist-s23.md`); `plans/review-p5-final-evidence-citation-check-s24.md` (CHANGES_REQUESTED; cites `work-p5-rerun-checklist-s23.md`); `plans/review-p5-c14-hash-audit-s24.md` (APPROVED; cites `work-p5-rerun-checklist-s23.md`); `plans/review-p5-final-evidence-citation-check-fix-s24.md` (CHANGES_REQUESTED; cites `work-p5-rerun-checklist-s23.md`).
- Lifecycle assessment: PENDING REVISION / RE-REVIEW for the cited follow-up; do not count it as resolved.
- Full work-report path set referenced/matched: `plans/work-p5-rerun-checklist-s23.md`.

### `review-p5-s24-approved-ledger-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Reproduce a complete, timestamped census** (`plans/work-p5-s24-approved-ledger-s24.md:8–14,27–72`). `plans/review-p6-readiness-gate-table-s24.md` was last modified at 08:56:58Z, before the stated 08:57:39Z capture, is explicitly APPROVED, and reviews `plans/work-p6-readiness-gate-table-s24.md` (08:26:44Z). It is absent. At least 40, not 39, qualifying reviews existed by that timestamp (113, not 112, total qualifying review files by current mtime); recompute the actual distribution and mappings with a reproducible enumeration, and account for concurrent writes without asserting a precise atomic cutoff that was not captured. Refresh or clearly freeze the ledger as of a new, explicitly recorded time, including new approvals since 08:57. Explain the filename/session scope and verify the reviewed artifact from review content, not the first similarly named file alone.
2. **Correct staleness semantics and substantiate lineage** (`:21–23,38,76–117,143–153,166–167`). An approval still applies to the reviewed version; it does not automatically become invalid because another document is newer. Flag coverage of the successor as unreviewed/changed rather than calling the original approval STALE unless a review was actually superseded or underlying claims became stale. In particular, the C14 recheck explicitly confirms the original approved reproduction rather than superseding it; the C6 fix2 explicitly supersedes the approved artifact. Identify the C6 fix2's stated reliance on a CHANGES_REQUESTED review at a path now APPROVED as a provenance conflict, not a resolved chain. Clarify why the newer C10/C11 status report supersedes claims but is not counted as a stale-claim flag, and distinguish rechecks, rework, actual supersession and historical snapshots consistently.
3. **Update successor review status or preserve historical qualifications** (`:93–106,132–137,166–167`). C6 fix2 was later APPROVED at 08:59:55Z and C7 fix3 later received CHANGES_REQUESTED (`plans/review-phase6-c7-deferred-plan-fix3-s24.md`); a separate inventory fix has also since been approved by report. If using a refreshed census, capture these outcomes with paths and times; otherwise state expressly these statuses held only at the historical capture, not as present-tense facts. Never infer lack of review solely from absence of a conventionally named review file or from filesystem mtimes.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-s24-approved-ledger-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-s24-approved-ledger-s24.md`.

### `review-p5-snapshot-final-integrity-fix-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Correct the historical drift table** (`plans/work-p5-snapshot-final-integrity-fix-s24.md:117–145,181–184`). Its 07:51–07:53 row says zero content differences, while the cited original C6 output and this fix's own explanation record three warning-only content differences in the historical exit-0 `--repo` capture. Distinguish the snapshot's capture instant from the later verifier invocation; record the observed three differences at the latter, without asserting the state at the former was independently measured.
2. **Qualify v2 strict live matching and verifier scope** (`:84–86,98–108,186–198,298`). Both verifiers check for extra files under `tree/` and `native/`, not merely listed entries; explain that the unverified completeness gap is outside those trees and in excluded capture inputs. V2's strict live check examines manifest paths, the native binary and new **untracked** paths; it does not enumerate newly tracked paths absent from the manifest, ignores excluded/ignored files, and silently proceeds if `git status` fails (`phase5-results/source-snapshot-s24-verify-v2.py:163–198`). Thus strict mode does not fail on *any* live drift or establish exact worktree parity, even with the older-directory exclusion. Qualify its guarantees and note that compare/strict cannot authenticate unmanifested live inputs. Distinguish these limits from the manifest-digest integrity mode, which can still be run without live strict mode.
3. **Clarify independent trust and report the correct deliverable** (`:67–83`). A review or prior report is only an external-to-snapshot citation, not automatically an independently trusted anchor; explicitly condition authentication on the expected digest having been trusted and bound to the intended capture before verification. Report the snapshot integrity fix path rather than the unrelated C13 post-push status artifact.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-snapshot-final-integrity-fix-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-snapshot-final-integrity-fix-s24.md`.

### `review-p5-snapshot-final-integrity-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Correct verifier availability and trust limits** (`plans/work-p5-snapshot-final-integrity-s24.md:102–107`). `phase5-results/source-snapshot-s24-verify-v2.py` accepts `--snapshot phase5-results/source-snapshot-final-s24 --expected-manifest-sha256 b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`; integrity mode reproduced PASS, 1542/1542 and the expected identity. State that the digest must come from an independently trusted source; the manifest and its colocated checksum/identity alone do not authenticate an untampered capture. V2's support-file hashes are informational and its strict live exclusions were designed for the older snapshot. Qualify “integrity confirmed/intact” as consistency of the selected manifest entries against the cited digest, not completeness or build provenance; excluded environment and unmanifested top-level support files are not established safe by the default verifier.
2. **Report live drift and fail-open semantics accurately** (`:61–75,108–119`). Timestamp the recorded `--repo` result as a historical capture, not a current fact: at review time HEAD is `dfdef82` and the same command returns exit 1, with 2,674 tracked paths absent from the manifest after the index expanded; three captured-entry content differences and native hash still reproduce. This does not itself mean the snapshot is corrupt. Even in the historical exit-0 run, content drift is warning-only; the script also warns rather than fails on changed native binary. Do not label differences benign or assert `source_matches_build_inputs` proves snapshot-time identity without contemporaneous complete input evidence. Record the live result and clarify that `--repo` PASS does not mean exact worktree parity.
3. **Qualify the fail-open and output claims** (`:18–25,27–30,77–87,115–119`). The missing checksum reproduced in an isolated copy as WARN + PASS exit 0; this is not the only limitation. Verifier checks only listed entries, does not authenticate support files or excluded inputs, and has warning-only live drift; an independent `sha256sum` is useful only when compared with an externally trusted expected digest. C4 (`sha256sum -c`) does depend on the checksum file, contrary to the text grouping it with the independent hash. Provide capture time and label shortened C6/C7 output as excerpts rather than “full outputs.”

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-snapshot-final-integrity-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-snapshot-final-integrity-s24.md`.

### `review-p5-stable-snapshot-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Correct and qualify historical binary provenance** (`plans/work-p5-stable-snapshot-s24.md:85–103,157–164`, snapshot `README.md:74–87`, `manifest.json` `native.build_provenance`). The work report states rustc/cargo 1.100.1 as the binary's build toolchain and says provenance is satisfied, while the contemporaneous C3 build report and evidence record pinned rustc/cargo **1.79.0** for that same binary hash and build (`plans/work-p5-c3-rerun-s23.md:21–26`, `phase5-results/c3-native-python-byte-parity.txt:9–15,51–54`). The report's supposed snapshot Cargo.toml/Cargo.lock hashes `2de957b6…`/`d16308e2…` also disagree with the manifest's actual `27b19b82…`/`710a5bee…`. Resolve with contemporaneous build logs or explicitly mark each unresolved field unknown; distinguish snapshot-time source hashes from actual build-time inputs, mtime from verified build time, and recorded command from independently proven execution. Do not claim complete provenance or a matching binary until demonstrated. Preserve the historical snapshot: if its manifest requires correction, create a separately identified, newly hashed amendment or replacement, not a silent mutation.
2. **Make verification contract fail closed and distinguish live drift from snapshot integrity** (`verify_snapshot.py:55–69,136–195`, work report `:112–134`). A missing `manifest.sha256` only warns and returns PASS; independently reproduced in an isolated copy. `--repo` reports changed source/binary bytes as WARN and still returns PASS (currently observed), despite its docstring saying it verifies the live checkout matches. Require a trusted externally recorded manifest digest and an explicit strict live-match mode that fails on content/missing/new relevant untracked inputs and native drift, or clearly separate the integrity-only PASS from a non-matching/unknown live comparison with a machine-readable result and never present it as equality. Validate missing checksum, missing/altered/extra entries and live drift with isolated fixtures; retain the immutable original verifier alongside any corrected replacement.
3. **Narrow completeness and restoration claims** (`work report :29–30,61–73,143–161`, snapshot README exclusions). The archive excludes the venv (other than the binary), external Python/Rust dependencies, ignored files and `.git`; the assertion that excluded files are not relevant is not established for all execution environments, and the restore command depends on a live repo's current `HEAD`, not the recorded SHA. Describe it as a preserved selected-file content snapshot, not a complete reproducible execution environment, document exactly what is needed to restore or rebuild, and use the captured commit identity (or restore from the preserved tree alone) without claiming independence from Git when using `git archive`. Record whether excluded ignored inputs, tool versions and runtime dependencies were checked or remain unknown.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-stable-snapshot-s24.md`.
- Follow-up work explicitly cited by this review: `plans/work-p5-c3-rerun-s23.md`.
- Subsequent review evidence: `plans/review-p5-open-review-triage-s24.md` (CHANGES_REQUESTED; cites `work-p5-stable-snapshot-s24.md`).
- Lifecycle assessment: PENDING REVISION / RE-REVIEW for the cited follow-up; do not count it as resolved.
- Full work-report path set referenced/matched: `plans/work-p5-c3-rerun-s23.md`, `plans/work-p5-stable-snapshot-s24.md`.

### `review-p5-tool-versions-audit-s24.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Fix the stale toolchain story (§3, §4, §6).** The audit says rust.yml uses `stable (1.79.0)`
   and "pyo3 0.29 aligns with toolchain 1.79.0". Live state: `memdio-rs/rust-toolchain.toml`
   pins `channel = "1.85.0"` (explicit approved MSRV exception, vote v1797491336 = Decision A,
   `decisions.md:190+`), and all three workflows pin `toolchain: "1.85.0"` (rust.yml:42,103;
   parity.yml:50). pyo3 0.29 declares `rust-version = 1.83`, so it does **not** align with 1.79 —
   that is precisely why the bump happened. The c12 evidence (`phase5-results/c12-rust-verification-loop.txt`)
   records rustc/cargo 1.100.1 with the note "rust-toolchain.toml bumped from 1.79.0". The audit
   must reconcile these three sources instead of asserting the pre-bump state; note also that
   1.85.0 (pin) vs 1.100.1 (c12 execution) is itself an unresolved consistency question the audit
   should surface, not hide.
2. **Withdraw or fix finding §6.1 (parity.yml blank line).** The claim "blank line … breaks YAML
   parsing, and inflates step count" is false: `parity.yml` parses cleanly (`.venv/bin/python -c
   "import yaml; yaml.safe_load(...)"` → OK), and the diff around the interpreter-guard step shows
   a blank line *removed* plus real content changes (shell: bash, set -euo pipefail), not a stray
   empty step. Either drop the finding or restate it against the actual diff.
3. **Re-attribute the "missing pins" (§2, §3, §6.2).** `uv.lock` is the **pypi** lock; `flate2`,
   `pyo3`, `pyo3-build-config` and `maturin` are Rust/build-side and belong to
   `memdio-rs/Cargo.lock` / workflow pins, where they are present and consistent: Cargo.lock has
   `pyo3 0.29.3` and `flate2 1.1.11` (matching Cargo.toml's `1.1.11` + zlib feature); maturin is
   installed via pip in the workflows rather than lock-pinned (consistent, not a gap). Rewrite the
   three ⚠️ rows as "expected absent from uv.lock; verified in Cargo.lock/workflows" so the summary
   stops counting them as unresolved gaps.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-tool-versions-audit-s24.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-tool-versions-audit-s24.md`.

### `review-p5-untracked-classification-s23.md` — CHANGES_REQUESTED
**Complete required changes:**
1. **Produce a complete, explicit per-file inventory and reconcile the count.** Sections 2–3 use broad patterns and grouped counts rather than identifying each path, disposition, reason and owner; `plans/archive/` is counted as one status entry rather than enumerated contents. Section 1 calls one root file plus 18 evidence files “20 entries” (that sum is 19). Capture a timestamped NUL-safe `git ls-files --others --exclude-standard` inventory, enumerate each non-secret file explicitly, classify ignored caches separately, and mechanically compare the inventory with the classification for missing, duplicate and extra rows. On review the moving tree has 127 untracked files, including 20 under `phase5-results/` and 106 under `plans/`; that drift is not by itself a defect in the earlier snapshot, but a fresh scan and review are required before staging. Classify later-created files and distinguish existing ignored paths from untracked files.
2. **Replace blanket stage recommendations with conditional, reviewed decisions.** `:26–34` says all evidence should be staged despite identifying c2 mislabeling and a failing c12 record, and grouped plan globs can include unreviewed files or concurrently created sensitive content. Specify exact files eligible only after source/content/provenance and secret review, label stale/failed transcripts as historical and never as green, and explicitly hold ambiguous Phase 6 and archive files pending an authorized disposition. Incorporate the outstanding C1/C2 stable-snapshot and C8 pairing review findings rather than calling same-run provenance merely optional for final acceptance. No implicit approval to stage or push follows from a classification.
3. **Qualify the secret and current-state assertions.** A filename/pattern scan is not proof of “No secrets” (`:16–19`); report scan scope and limitations, quarantine uncertain paths without printing contents, and require an appropriately authorized final secret review before staging. Refresh the cited `deny.toml`, c12 and index status before making current claims: these are shared, changing files, and the recorded SPDX defect and run-3 failure are historical unless independently rechecked. Avoid claiming an individual cargo-deny failure means a failure on every future run after the configuration changes.
4. **Reconcile index and report state without altering evidence.** The current `phase5-results/INDEX.md` claims it is tracked although `git ls-files` shows it is untracked; its c2/c12 statuses also require current evidence review. Flag the inconsistency for its owner and ensure the eventually committed index accurately describes actual files and gate status, without relabeling a Debian capture as Ubuntu. A Phase 5 commit/push must remain blocked on the relevant unresolved evidence and authorization, not just the existence of files.

**Current fix mapping (artifact-level; not closure by filename):**
- Original corresponding work: `plans/work-p5-untracked-classification-s23.md`.
- Follow-up work explicitly cited by this review: none; no follow-up fix is explicitly cited in this review.
- Subsequent review evidence: none found in this census explicitly reviewing these work-report paths after this review file. Lifecycle remains UNRESOLVED or PENDING REVIEW as appropriate; filename similarity is not closure.
- Full work-report path set referenced/matched: `plans/work-p5-untracked-classification-s23.md`.

## 3. Required example lifecycle corrections

### C10/C11 status recheck

`review-p5-c10-c11-status-recheck-s24.md` requests corrections to C6/C7 subjects and evidence filenames, the four-file parity glob, the C10 recorded negated-grep exit, and provenance distinctions. `plans/work-p5-c10-c11-status-recheck-fix-s24.md` implemented those corrections, but its subsequent review `plans/review-p5-c10-c11-status-recheck-fix-s24.md` is **CHANGES_REQUESTED**: narrow C11 fresh reruns to still-pending C4–C8 and G6 grep evidence, while recognizing C3 as proven against the final manifest; retain full C11 as CONDITIONAL/UNVERIFIED until pending evidence is complete. Therefore the original fixes are addressed in the fix artifact, but the current status-recheck lifecycle is **pending another revision/re-review**, not resolved. Separately, `review-p5-c11-test-evidence-s24.md` remains **BLOCKED** because the specifically requested `work-p5-c11-test-evidence-s24.md` was absent; do not merge this blocked item with the status-recheck review.

### Stable snapshot

`review-p5-stable-snapshot-s24.md` has three complete required changes in §2: (1) correct historical native-binary/toolchain and Cargo input provenance, mark unproven fields unknown, and amend/reidentify rather than silently mutate the historical snapshot; (2) make verification fail closed with trusted external manifest digest and distinct strict live-match behavior, testing missing/altered/extra entries and drift; (3) narrow completeness/restoration claims, enumerate excluded environment inputs and restore using the captured commit/tree rather than implying a complete independent environment. A later candidate `work-p5-stable-snapshot-fix-s24.md` exists, but its existence alone is not approval; resolve only if an exact subsequent review approves those same issues.

### C1 snapshot evidence

`review-p5-c1-snapshot-evidence-s24.md` requires the historical live-tree run to be labelled as such, not snapshot-attributed; reconcile with the later frozen-state C1 run in `work-p5-c1-c2-rerun-fix2-s24.md` or capture durable evidence with before/after hashes, run identity, full output, and exits. `review-p5-c1-snapshot-evidence-fix-s24.md` is APPROVED for its fix artifact; this closes the earlier C1 snapshot attribution correction within that scope, not unrelated later evidence/release gates.

### C16 crosscheck

`review-p5-c16-crosscheck-s24.md` has four obligations: correct D3 live control flow and describe unproven outcomes as risks; do not pre-authorize an exception and distinguish corrective parity fix/no-divergence finding/user-approved exception; reconcile D1/D4/D5/H8 against current shipped callers and evidence; correct FFT numeric values and HEAD/provenance attribution. Track its exact follow-up as `work-p5-c16-crosscheck-fix-s24.md` and the subsequent review verdict; do not treat the deviation-disposition workstream as a replacement for the crosscheck or infer issue closure from a separate C16 review.

### Commit staging plan fix

`review-p5-commit-staging-plan-fix-s24.md` requires all six changes, not the old three-item summary: narrowly authorized force-add of the exact ignored native `.so` or reviewed ignore exception, verify native blob plus 697-file snapshot, and correct extraction directory/durability language; remove unchanged tracked evidence from staged-diff expectation or verify separately; replace self-referential hash with detached approval manifest or separate commit and fix unbucketed status; define per-commit A/B/C sequences and verify staged bytes/HEAD transitions; close untracked-snapshot exclusions and suppress usable pathspecs on failed preflight; rebucket/re-review C12 `rust.yml`/`parity.yml` workflow drift and stop staging while preflight fails. The later `work-p5-commit-staging-fix2-s24.md` is a candidate, not closure without a later approval of the fix.

## 4. Lifecycle summary (do not equate historical verdicts with open work)

The 94-file census is a count of review artifacts, not a count of independently open defects. Use the following lifecycle vocabulary and evidence rule:

- **Resolved within reviewed scope:** a later review explicitly approves the identified fix/revision and covers the same obligation. Examples include the C1 snapshot attribution correction reviewed APPROVED in `review-p5-c1-snapshot-evidence-fix-s24.md`, and the approved C10/C11/C15 verification fix review `review-p5-c10-c11-c15-verify-fix-s24.md` for its own scope. Approval does not spill into a different artifact or acceptance gate.
- **Pending re-review:** a fix report exists, but its latest review requests changes or no review of that revision is present. C10/C11 status-recheck fix is the concrete example: its latest fix review requests one narrowing correction.
- **Unresolved:** the latest applicable review still has unaddressed required changes, or the chain cannot establish that the reviewed fix satisfies them. Keep the exact action list and reviewer evidence attached; do not silently carry a stale original review status as current without checking the later chain.
- **Blocked:** the reviewer could not assess the specified artifact or a prerequisite is absent. Keep separate from CHANGES_REQUESTED. C11 test-evidence review is blocked for missing requested report; it is not evidence that tests failed.
- **Superseded history:** retain prior verdicts as history; mark an old review superseded only when a later review/fix explicitly covers the same subject. An approved newer sibling does not erase separate issues or broaden its scope.

**Current result:** 35 review files have an APPROVED verdict, 58 have a CHANGES_REQUESTED verdict, and 1 is BLOCKED at this capture. These are artifact-verdict counts only. Each action lifecycle must be decided from the complete register and exact follow-up review chain; the register does not label all 58 historical CHANGES_REQUESTED reviews as currently open. The C10/C11 status-recheck follow-up remains pending; C11 test evidence is blocked; the C1 snapshot correction is resolved only within its reviewed scope.

## 5. Read-only caveats

No source or evidence files were changed, no Git mutations were run, and no tests or benchmarks were run. Census and verdicts are point-in-time; new review files or verdict changes after the stated UTC capture require a fresh scan. This triage is not an approval of any work item or a substitute for the reviewer’s full source document.
