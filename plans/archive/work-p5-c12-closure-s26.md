# P5 C12 approved-evidence closure and open review families (s26)

**Scope:** read-only assembly of the C12 evidence and review chain visible in `plans/` and
`phase5-results/` at this capture. This is an artifact/review inventory, not a fresh execution,
replay, or approval of Criterion 12 overall. Historical timestamps below are capture times, not
claims about the current checkout state. No source, decision, or evidence was changed; no Git
mutation, test, build, or benchmark was run. This file is the only write.

## 1. What the approved C12 evidence establishes

Criterion 12 is the local-only five-command Rust gate in `plans/phase5-exit-criteria.md:16`:
`cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`, `cargo test --locked`,
`cargo machete`, and `cargo deny check` from `memdio-rs/`, all exiting zero. The evidence chain
supports a **recorded local PASS** for the historical input state. It does not, by itself, turn
every C12 report/review into an approved deliverable or establish an independently rerun current
state.

| Chain step | Evidence and exact scope |
|---|---|
| Canonical recorded run | `phase5-results/c12-rust-verification-loop.txt:1–3,19–37,39–46,53–83,95–107` records capture HEAD `64fae9b` and a dirty worktree; 12 named input hashes; the pinned 1.85.0 toolchain and dependency versions; five Criterion-12 commands; seven recorded zero exits including the two auxiliary steps; 115 Rust test passes; clean machete; deny success with three non-fatal license warnings; and `C12-VERDICT=PASS`. The command/cwd inconsistency for the auxiliary pytest line is separately recorded below. |
| Raw backing | `phase5-results/c12-raw-final-s24-fix2/results.tsv:1–7` has seven rows, all exit 0, at 07:46:04–07:46:11Z. `test.log` records suite totals 29+72+5+8+1+0+0 = 115, corroborated in `plans/work-p5-c12-final-check-verify-s24.md:31–40`. `input-hashes.txt` lists 12 specific paths; it is a subset manifest, not a full tree/environment identity certificate. |
| Header / inventory terminal approval (A1) | `plans/review-p5-c12-evidence-header-check-fix2-s24.md:3,9–38,52–68` is **APPROVED** for `plans/work-p5-c12-evidence-header-check-fix2-s24.md`. It closes the header-check chain's two latest required changes, including distinguishing the 04:35 1.100.1 capture from the 07:46 pinned 1.85.0 run and correcting evidence-header/replay claims. The approvals consolidation records the terminal chain at `plans/work-p5-c12-approvals-consolidation-s24.md:35–55`. |
| Replayability terminal approval (A2) | `plans/review-work-p5-c12-replayability-check-fix-s24.md:3,7–12` is **APPROVED** for `plans/work-p5-c12-replayability-check-fix-s24.md`. It requires the recorded dirty state or a tree matching the listed inputs plus documented environment conditions; it expressly says the 12 hashes are only a subset, worktree matching is time-bound, and no new replay was performed. The original `review-p5-c12-replayability-check-s24.md` issue is closed only within this fix's scope. See also `plans/work-p5-c12-approvals-consolidation-s24.md:57–76`. |
| Independent final-check verification | `plans/work-p5-c12-final-check-verify-s24.md:19–23,27–44,50–65,69–88,110–121,125–144` rechecked the canonical hash/size, 13 raw files, seven exit rows, 115 passes, all 12 listed hashes, versions, and binary hash/size/build ID. It found no discrepancy in the five-command gate evidence, but documented caveats and is not itself a review verdict approving all C12 work. |

### Important boundary on the PASS record

The canonical loop's header says the commands were run from `memdio-rs/`, but its auxiliary
pytest command uses `tests/test_native_python_byte_parity.py`, which resolves from the repository
root, while `../.venv/bin/python` resolves from `memdio-rs/`. `plans/work-p5-c12-doc-link-check-fix-s24.md:186–214`
and `plans/work-p5-c12-final-check-verify-s24.md:58–65,110–121` preserve this as a recorded
command/cwd inconsistency: an exit 0 does not prove which test path was opened. A separate 07:47
run under `phase5-results/c12-raw-final-s24-toolchain-fix/` records a root-relative pytest command,
its own run window, and a native rebuild. It is a distinct capture, not a correction to the 07:46
record (`plans/work-p5-c12-evidence-header-check-fix2-s24.md:14–36,151–171`; see also
`plans/work-p5-c12-final-check-verify-s24.md:92–117`).

Likewise, matching the 12 named hashes does not prove all source/test inputs, tool/transitive
dependencies, environment, or advisory data match; this limitation is explicit in the approved
replayability review and `plans/work-p5-c12-final-check-verify-s24.md:71–88`. Treat “C12 PASS” as
the recorded local evidence outcome, not an overall C12 approval or a claim of fresh execution.

## 2. Remaining open C12 review families

The entries below are distinct families, not a count of every historical negative review file.
The latest work/fix and its review state govern the lifecycle; a later fix that has no review is
**pending review**, not closed. Two old negative chains are resolved within their scope: evidence
headers by A1 and the initial replayability restoration-target issue by A2. The following families
still have unresolved required work, a CHANGES_REQUESTED latest review, or an unreviewed successor.

| Family | Latest relevant work and review state | Required actions / closure condition |
|---|---|---|
| **C12 finish / completion** | `plans/work-p5-c12-finish-s24.md` is CHANGES_REQUESTED by `plans/review-p5-c12-finish-s24.md:3–8`. `plans/work-p5-c12-finish-fix2-proposal-s24.md:8–12` says the expected `work-p5-c12-finish-fix-s24.md` does not exist and that `review-p5-c12-finish-fix-s24.md` actually reviews the unrelated `work-p5-rerun-checklist-fix2-s24.md`. The latest C12 finish artifact is therefore a **proposal**, not a reviewed fix. | Convert the proposal into the correctly named, concrete finish correction; supply the literal five-command chained C12 run on the approved pinned toolchain with durable no-clobber evidence; reconcile the report's stale stable/1.100.1/dependency descriptions with the exact 1.85.0 / resolved dependency capture; fix the missing/mis-targeted finish-fix review lineage. Proposal R1–R3 and its limits are in `plans/work-p5-c12-finish-fix2-proposal-s24.md:21–34,218–241`; the original review's three RCs are at `plans/review-p5-c12-finish-s24.md:3–8`. Do not treat its R4 operative-doc edits or R5 CI work as C12 closure (proposal `:235–241`). |
| **C12 versions reconciliation** | `plans/work-p5-c12-versions-reconcile-s24.md` is CHANGES_REQUESTED by `plans/review-p5-c12-versions-reconcile-s24.md:3–8`. Successor `plans/work-p5-c12-versions-reconcile-fix-s24.md` exists, but the prior consolidation says it had no review (`plans/work-p5-c12-approvals-consolidation-fix-s24.md:28–32,41–42`). | Obtain a review of the fix. Verify it preserves the distinction between current toolchain probes and historical provenance; fixes mtime/run-window attribution; distinguishes four direct captures from four byte-identical snapshot copies; and labels missing host metadata / reconstructed probe commands accurately. The three RCs and the fix's RC map are at `plans/review-p5-c12-versions-reconcile-s24.md:3–8` and `plans/work-p5-c12-versions-reconcile-fix-s24.md:22–34,38–70,81–112,125–176`. Its 07:45:19Z `-fix` versions-file mtime remains later than its 07:43:32–07:44:14Z run window and must remain an explicit provenance gap (`work-...-fix-s24.md:27–31,105–112`). |
| **C12 documentation/link audit** | `plans/work-p5-c12-doc-link-check-s24.md` is CHANGES_REQUESTED by `plans/review-work-p5-c12-doc-link-check-s24.md:3–9`. The corrective successor `plans/work-p5-c12-doc-link-check-fix-s24.md` exists and states the old path-like/backtick totals are withdrawn, but no review of this successor is present in the C12 review set. | Review the correction against the three RCs: preserve/enumerate the exact 22-document capture and time scope; separate actual Markdown destinations from backticked citations and resolve paths contextually rather than through unrelated fallback directories; retain the actual 07:46 pytest cwd/path defect without implying which path executed. The fix's conclusions and explicit non-claims are at `plans/work-p5-c12-doc-link-check-fix-s24.md:10–25,54–80,147–184,186–223`. |
| **C12 replayability recheck lineage** | `plans/work-p5-c12-replayability-recheck-s24.md` and its first correction have CHANGES_REQUESTED reviews (`plans/review-work-p5-c12-replayability-recheck-s24.md:3–9` and `plans/review-work-p5-c12-replayability-recheck-fix-s24.md:3–7`). A second correction exists at `plans/work-p5-c12-replayability-recheck-fix2-s24.md`, but the prep review says it had no located review (`plans/review-work-p5-c12-replayability-recheck-fix-prep-s24.md:5–15`). | Review the latest fix2 itself. Check all six prep-review requirements: identify the exact correction and recount accurately; document only commands actually run, with time/cwd/exits; preserve the pytest cwd/path mismatch and avoid inference from exit 0; treat hashes as a subset and replay as not independently demonstrated; verify lineage/HEAD with capture-time limits; and correct the false analogous-review identity without claiming fix2 is approved. See prep review `:7–15`, the first fix review `review-work-p5-c12-replayability-recheck-fix-s24.md:3–13`, and fix2 `work-p5-c12-replayability-recheck-fix2-s24.md:10–50`. |
| **C12 status refresh** | `plans/work-p5-c12-status-s25.md` is CHANGES_REQUESTED by `plans/review-work-p5-c12-status-s25.md:1–17`; no later fix/review appears in the C12 set. | Correct the hash/HEAD claims to the 12-file subset; separate the 07:46 binary from the 07:47 rebuild and qualify the auxiliary parity claim; distinguish the earlier 04:36 status entry from the later run; make the review census and “open” labels time-bounded and auditable. Keep the recorded local PASS distinct from approval of the overall criterion. RCs: `review-work-p5-c12-status-s25.md:3–15`. |
| **C12 raw-log audit** | `plans/work-p5-c12-raw-log-audit-s25.md` is CHANGES_REQUESTED by `plans/review-work-p5-c12-raw-log-audit-s25.md:1–17`; no later correction/review appears in the C12 set. | Correct the root raw transcript's test summary (115 successful tests, captured tail/exit) without conflating transcript completeness with the old 1.79 invocation's failed tool availability; apply the actual evidence-plan header rule; distinguish the stale root `c12-raw-*` logs from the canonical 07:46 fix2 evidence and separate 07:47 capture; make claims reproducible with exact file/line citations. RCs: `review-work-p5-c12-raw-log-audit-s25.md:3–15`. |
| **C12 versions status audit** | `plans/work-p5-c12-versions-s25.md` is CHANGES_REQUESTED by `plans/review-work-p5-c12-versions-s25.md:1–16`; no later correction/review appears in the C12 set. | Distinguish root stable 1.100.1 probes from the nested project pin 1.85.0; scope “not available” to the historical 1.79 capture rather than the host; enumerate the later four direct version captures plus snapshot copies and state their chronology. RCs: `review-work-p5-c12-versions-s25.md:3–15`. |

### Scope note on old reviews

`plans/work-p5-c12-approvals-consolidation-s24.md:80–93` reports three residual C12 items at its
10:03Z capture (finish, versions-reconcile, plus their lineage). That is historical, not a complete
current list: later C12 reviews add documentation/link, replayability-recheck, status, raw-log, and
versions-s25 families. The current detailed verdict sources are cited row-by-row above. The old
`review-p5-c12-finish-fix-s24.md` is especially easy to misread; it does not review a C12 finish fix,
and the expected work artifact is absent, as documented in `plans/work-p5-c12-finish-fix2-proposal-s24.md:8–12,228–241`.

## 3. Closure checklist

1. Preserve the canonical 07:46 run and its 13-file raw directory as historical, pinned-toolchain,
   local evidence. Do not rewrite its dirty-state or auxiliary pytest limitations.
2. Keep A1 and A2 as **narrow, terminal approvals** only: evidence-header/inventory fix2 and
   replayability-check fix. They do not cover the later status, raw-log, versions, documentation, or
   replayability-recheck deliverables.
3. Obtain review dispositions for the latest C12 work in every open family above; repair the finish
   fix naming/mis-targeting; and carry the versions-capture mtime mismatch as unresolved provenance
   until supported evidence closes it.
4. Only then can a reviewer reconcile whether C12 may be called approved overall. This report does
   not make that decision and does not claim any fresh test or cargo run.
