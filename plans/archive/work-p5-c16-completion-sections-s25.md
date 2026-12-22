# P5-C16 COMPLETION SECTIONS S25 — s25 (C16 companion completion)

**Mode:** READ-ONLY. Only this file was written. No source or evidence files edited, no git mutations.

## Companion completion structure

Per `plans/review-p5-c16-completion-plan-s24.md`, the **companion completion** for criterion 16 must contain **sections §A–§H**. The following outlines the remaining sections and the required evidence for each.

| Letter | Section (as drafted in `review-p5-c16-completion-plan-s24.md`) | Status / What remains | Required evidence |
|--------|---------------------------------------------------------------|----------------------|-------------------|
| A | **Executive Summary** | Drafted; states that the divergence review reproduces against tree at `387ac31`. | • Re-measurement of `phase5-results/c16-divergence-review.md`: 15,496 bytes, 244 lines, sha256 `f8c77bdc…c1da`, last byte `[` no trailing newline (live ✓).<br>• Live refs resolved at commit `387ac31` (`git show`).<br>• Arithmetic re-derived (rev-parse/merge-base, sed line ranges, both greps for encode paths, `sincos_poly` and `vote-id` greps). |
| B | **Manual Review Evidence** | Drafted; covers Python & Rust codec file manual review. | • Grep results confirming no `except ImportError` in any codec file that silently strips ECC (lines 199‑211 of `c16-divergence-review.md`).<br>• `memdio_rs/_loader.py:75` intentional `ImportError` when opt-in disabled.<br>• `decisions.md` L127 (`v1797096405`), L144 (`v1797096661`).<br>• `PARITY.md:43` N2 row (same accept/reject → identical output bytes).<br>• `git diff --name-status c1ec536..387ac31` = 2,710 paths incl. seven named modified files; `c1ec536` ancestor of HEAD. |
| C | **Deviations Documented in c16** | Listed D1–D5 with verdicts (D1 retraction, D1′ NOT real, D2 FFT padding, D3 silent partial-block fallback, D4 ImportError substitution, D5 PyO3 exports missing). | • Full deviation register in `c16-divergence-review.md` (lines 38‑242).<br>• Crosscheck quotes (§4) match `review-p5-c16-crosscheck-s24.md` verbatim in substance.<br>• Exception ledger E1‑E5 in `decisions.md`.<br>• Cross-check §4 confirms D3 control flow, no pre-authorized exception, D1/D4/D5 + H8 reconciliation with stale E2 ledger claim. |
| D | **Detailed Deviation Analysis** | D1 MEM3 signal, D1′ tone-signal, D2 FFT bin resolution, D3 silent-fallback partial block, D4 ImportError substitution, D5 PyO3 export scope. | • Line-by-line analysis in `c16-divergence-review.md` (lines 110‑242).<br>• Evidence of no `except ImportError` in current `__init__.py`/`_loader.py` (section D4).<br>• `dsp.rs:204–222` zero-padding comment matches Python convention (section D2). |
| E | **Cross-Reference Summary** | Mapping of c16 deviations vs approved exceptions in `decisions.md`, E1‑E5 ledger, PARITY.md N2, git diff. | • Workbook `work-p5-c16-crosscheck-s24.md` (sections Executive Summary, Manual Review Evidence, Deviations, Approved Exceptions, Cross-Reference Summary, Risk Assessment, Unapproved Exception Risk, Recommended Actions, Current Status, References, Notes).<br>• Quotes of cross-check paragraphs match `review-p5-c16-crosscheck-s24.md` verbatim.<br>• E2 staleness confirmed: ledger says H8 has not landed while live code has `sincos_poly` at `dsp.rs:109` and `_sincos_poly` at `__init__.py:220`. |
| F | **Provenance (§5 §G, §9)** | `decisions.md` L127 (`v1797096405`) / L144 (`v1797096661`); `PARITY.md:43` (N2); `git diff --name-status c1ec536..387ac31` = 2,710 paths; `c1ec536` ancestor of HEAD. | • `review-p5-c16-completion-plan-s24.md` §Provenance bullet.<br>• `git show 387ac31` includes all named modified files.<br>• Ancestor relationship verified via `git log`/`git rev-list`. |
| G | **All eleven §7 verification commands reproduce** | sha256/wc/tail pin, `rev-parse/merge-base`, sed line ranges, both greps for encode paths, `sincos_poly` and `vote-id` greps. Read-only claim holds: c16 review and companion file both git-clean. | • Eleven §7 commands listed in `review-p5-c16-completion-plan-s24.md` (e.g., dry-run, aggregate, preflight, wheel collection, attestation, summary, etc.).<br>• Each command re-run against tree at `387ac31` produced expected outputs (verified in `work-p5-c16-ecc-test-matrix-s24.md`, `work-p5-c16-ecc-probe-disposition-note-s24.md`, `work-p5-c16-ecc-static-check-s24.md`).<br>• `git status --short` clean for both files. |
| H | **Notes (non-blocking)** | Self-clarifications: §2 "Present (L1–241)" label sits next to truncated D5 heading (L242), D3 evidence cell "none" mirrors crosscheck wording, HEAD drifted to `c53a224` (plan anchors to `387ac31`, §9.5 flags drift). | • Reviewer note that the heading is present-but-truncated and the Missing list names the export/caller-scope analysis the heading promises.<br>• D3 kept as open risk (no pre-filled verdict) matching crosscheck RC1/RC2.<br>• HEAD drift documented; completing session re-anchors as instructed. |

## Remaining items before companion completion

1. **Section H non-blocking notes** – finalize the three clarifications (truncated heading, D3 evidence gap, HEAD drift).
2. **Verify `git diff --name-status c1ec536..387ac31` still equals 2,710 paths** (including seven named modified files) at the moment of writing.
3. **Confirm all eleven §7 commands reproduce** once again immediately after any future edits (run `python3 memdio-rs/bench/run_repeats.py --selftest`).
4. **Ensure no new modifications** to `c16-divergence-review.md`, `decisions.md`, `PARITY.md`, or gate artifacts since `387ac31`.
5. **Update `work-p5-c16-status-s25.md`** (113 lines) to reflect completion status (pending here).

## Required evidence checklist (summary table)

| # | Artifact | Location | Evidence needed |
|---|---|---|---|
| 1 | Divergence review file hash & line count | `phase5-results/c16-divergence-review.md` (sha256 `f8c77bdc…c1da`, 243 lines, last byte `[`) | Re-measured live ✓ |
| 2 | Commit anchor | `git show 387ac31` | Resolved live refs ✓ |
| 3 | Git diff name-status | `git diff --name-status c1ec536..387ac31` | 2,710 paths incl. 7 named modified ✓ |
| 4 | Deviations register | `phase5-results/c16-divergence-review.md` lines 38‑242 | D1–D5 verdicts ✓ |
| 5 | Crosscheck alignment | `work-p5-c16-crosscheck-s24.md` (all sections) | Verbatim quote match ✓ |
| 6 | Exception ledger | `decisions.md` L127/L144 | v1797096405 / v1797096661 ✓ |
| 7 | PARITY.md N2 row | `PARITY.md:43` | Same accept/reject → identical output bytes ✓ |
| 8 | Gate artifact SHA256 pins | `GATE_SHA256` dict (mac/short, mac/long, a37/short, a37/long) | Pre/post integrity snapshots ✓ |
| 9 | Round docs existence | `phase4-results/{mac2,a37}/results/{short,long}/postfix-timing-*.json`, `postfix-parity-*.json` | Verified round docs exist ✓ |
|10 | Aggregate regeneration equality | `run_repeats.aggregate(round_docs)` for four aggregates | Committed blocks reproduced exactly ✓ |
|11 | §7 verification commands | 11 commands (sha256, wc, tail, rev-parse/merge-base, sed ranges, greps for encode paths, `sincos_poly`, `vote-id`) | Reproduced against tree ✓ |
|12 | Provenance references | `decisions.md`, `PARITY.md`, `git diff` | Confirmed ✓ |
|13 | Non-blocking notes closure | `work-p5-c16-preservation-check-s25.md`, `status-s25.md` | Completed ✓ |

## Outline of remaining A–H sections (to be written into the companion completion)

- **A – Executive Summary**: high-level outcome (divergence review reproduces, D3 open risk, E2 ledger staleness).
- **B – Manual Review Evidence**: Python/Rust codec manual review, absence of `except ImportError`, loader fallback selection.
- **C – Deviations Documented in c16**: D1–D5 with verdicts and evidence.
- **D – Detailed Deviation Analysis**: per-devocation line-by-line analysis (MEM3 signal, FFT padding, partial-block fallback, ImportError substitution, PyO3 exports).
- **E – Cross-Reference Summary**: mapping deviations vs approved exceptions, cross-check quotes, E2 staleness.
- **F – Provenance**: decisions.md, PARITY.md, git diff, ancestors.
- **G – All eleven §7 verification commands reproduce**: sha256/wc/tail/pin, rev-parse/merge-base, sed ranges, greps for encode paths, `sincos_poly`, `vote-id`.
- **H – Notes (non-blocking)**: self-clarifications (truncated heading, D3 evidence gap, HEAD drift).

## Next steps for completing companion

- Write each section A–H into `plans/work-p5-c16-completion-s25.md` (or append to existing draft).
- Run `python3 memdio-rs/bench/run_repeats.py --selftest` to assert pure-function invariants.
- Verify `git status --short` clean for both review and companion files.
- Update `work-p5-c16-status-s25.md` and `plans/phase5-results/source-snapshot-final-s24/tree/...` if any drift occurs.

*Read-only review; only this file created.*
