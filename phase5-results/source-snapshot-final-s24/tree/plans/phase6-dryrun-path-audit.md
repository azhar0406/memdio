# Phase 6 Dry-Run Path Audit (read-only)

**Date:** 2026-12-16 · **Branch:** `phase5-parity` @ `64fae9b` (main @ `a4712d0`)
**Sources audited:** `plans/phase6-consolidation-dryrun.md` (2026-12-12) and, through it,
`plans/phase6-docs-consolidation-plan.md` (2026-12-12, DRAFT).
**Method:** `ls`/`find` on the working tree, `git ls-files`, `git log --all -- <path>`,
`git grep`, `git status --porcelain`. No files were moved or edited except this report.

## 1. Verdict on the dryrun/plan file lists vs the current tree

### 1.1 Paths that vanished (stale — listed as present, no longer on disk)

| Path (as listed 2026-12-12) | Where listed | State 2026-12-16 |
|---|---|---|
| `GEMINI.md` (root, 132 B) | plan §1.1/§2.3, dryrun §2–§4 (C1.4/C1.5) | **GONE.** Never tracked on any branch; `.gitignore` has an explicit `AGENTS.md` / `GEMINI.md` exclusion ("per-tool agent instruction stubs"). Locally deleted; not recoverable from this repo. The plan's Q1 (Option A delete vs B banner) is moot — Option A effectively happened off-ledger. |
| `AGENTS.md` (root, 453 B, "KEEP ONLY THIS") | plan §1.1/§2 | **GONE.** Also gitignored, never tracked. The "single agent pointer" convention file does not exist; 13 tracked files still reference `AGENTS.md` (`git grep -l`): `.gitignore`, `status.md`, `plans/phase-plan-r3.md`, `plans/phase6-chunk-precheck.md`, `plans/phase6-docs-consolidation-plan.md`, `plans/phase6-docs-merge-map.md`, `plans/phase6-execution-plan.md`, `plans/phase6-ops-docs.md`, `plans/phase6-stale-claims-20261212.md`, `plans/review-phase6-chunk-precheck-20261212.md`, `plans/review-r9-phase-plan-r2.md`, `plans/stale-claims-inventory.md`, `plans/untracked-inventory.md` — all now dangling at tree level. |
| `HANDOFF-2026-12-11-supervisor-restart.md` (root) | plan §2.3, §5, §9 | **GONE**, never tracked → unrecoverable here. Plan §9 grounding ("Git history scan: observations from …") can no longer be re-verified. |
| `docs/history/artifacts-2026-12-11/` — all 10 files (`INDEX.md`, `dev-result.md`, `e3-decision-request-review.md`, `e4-runbook-result-accuracy.md`, `macos-wheel-check-proposal-review.md`, `release-handoff-review.md`, `release-handoff-review-2.md`, `rust-analyzer-crash.md`, `wheel-link-validation-execution-review-2.md`, `wheel-link-validation-execution-review-2-caveats.md`) | plan §1.2, dryrun §2 (`docs/` = 176 KB / 22 .md) | **GONE** (directory absent). Never tracked on any branch ⇒ the D-006 "moved (not deleted)" archival is **not attestable from this checkout**; substantiation exists only in `decisions.md` L47 and `status.md` L283/L416. Untracked deletion — unrecoverable from git. |
| `.cao-tasks/20261205-phase0-resume/root-doc-triage-20261211.md` | plan §5 | **GONE.** `.cao-tasks/` is gitignored by design; only `verification/` remains. Acceptable loss (ephemeral orchestration artifacts), but the plan citation is dead. |

### 1.2 Paths that still match

- Root: `README.md` (13.7 KB, "≈13 KB" ✓), `rust-ai-tooling.md` (6.2 KB, "≈6 KB" ✓),
  `memdio-issues.md` (376 B, exact ✓), `status.md`, `backlog.md`, `decisions.md` exist.
- `memdio-rs/README.md`, `memorybench-provider/README.md`, `integrations/README.md` ✓.
- `docs/history/` legacy plans: `IMPLEMENTATION_PLAN.md`, `MVP_PLAN.md`,
  `memdio-complete-plan.md`, `progress-checklist.md` ✓ — all still **top-level** in
  `docs/history/`; the C2.2–C2.6 `legacy-plans/` move has **not** been executed.
- `docs/releases/phase0/` — exactly the 9 files the plan tree lists (4 gate md+json pairs
  + `provenance.md`) ✓, byte-for-byte path match. (The §1.2 prose header "5 .md + 5 .json"
  was already wrong at writing: it is 5 md + 4 json.)
- **Every file enumerated for the C3 category moves still exists at `plans/<name>.md`**
  (all 47 enumerated: the 12 `review-r*`/`review-e6-*`/`review-state-docs` files,
  `evidence-index.md`, `phase-plan-evidence-audit.md`, `stale-claims-inventory.md`,
  `stale-claims-recheck.md`, `open-items-register.md`, `untracked-inventory.md`,
  `action-items.md`, `e6-verify-{a37,completion,mac}.md`, `e6-acceptance-checklist.md`,
  `phase0-risk-register.md`, `e6-gate-contract-decision.md`, `e6-locale-ruling-analysis.md`,
  `e6-reviewer-a-protocol.md`, `e6-staging-integrity.md`, `release-cut-workflow.md`,
  `phase-plan{,-r2,-r3,-r4}.md`, `state-docs-fixes.md`, `review-phase-plan-{evidence,r2,r2-detailed}.md`,
  `phase1-gate-execution.md`, `phase2-python-ci.md`, `phase3-wheel-matrix.md`,
  `phase4-bench-parity.md`, `phase5-parity.md`, `phase6-ops-docs.md`,
  `e6-completion-template.md`, `d-mac-doc-addendum.md`, `review-verification-d-c.md`).
  **No C3 move has been applied.**
- dryrun §2 citation claims still hold: `status.md` cites `plans/review-*` (now **29**
  refs, "≥ 20" ✓); `decisions.md` cites `review-phase-plan-r2` and `review-verification-d-c`
  (1 each ✓); `memdio-rs/bench/run_repeats.py` has 5 `docs/releases` refs ✓ (dryrun's
  "keep `docs/releases/phase0/` frozen" warning is still load-bearing).
- C1.2/C1.3 sourcing: `README.md` L18–26 is now the perf table **plus** a footnote citing
  `phase4-results/mac2/results/` and `phase4-results/composed2/` (both exist) — the dryrun's
  "unsourced perf table" framing is stale; C1.1–C1.3 appear done, but the table lines shifted
  to L18–24 so the plan's literal "L18-26" anchor is slightly stale.

### 1.3 Counts / attributes that went stale

| Claim (2026-12-12) | 2026-12-16 actual |
|---|---|
| "root .md: 19 files" (plan §1.1) | **8** root .md (`PARITY.md`, `phase5-report.md` added; `GEMINI.md`, `AGENTS.md` gone; purge removed the rest). The 19 counted untracked stubs too. |
| "plans/ has 115 entries / review-*.md = 54 / 1.9 M" (dryrun §2) | **195 entries, 194 `.md`, 100 `review-*.md`, 2.42 MB** (190 tracked + untracked drift). 147 files in `plans/` post-date the plan's 47-file inventory. |
| "`docs/` ≈176 KB, 22 .md" (plan §1.2) | **84.6 KB, 9 .md** — exactly the tracked set after `artifacts-2026-12-11/` vanished. |
| `status.md` "179 lines, untracked"; `backlog.md` 48; `decisions.md` 35 | `status.md` **971 lines**, `backlog.md` 118, `decisions.md` 162 — and **all three are now git-tracked** (`git ls-files` confirms), contradicting plan §1.1 "untracked". |

### 1.4 Plan-internal problems the audit confirms (unchanged, but still wrong)

1. `phase-plan-r2.md` is listed twice for C3 — under `phase-plans/` (§3.4 L215, C3.11) and
   under `phase-specific/` (§3.4 L224, C3.12). One file, two destinations: the "stale manifest"
   warning in dryrun §2 applies to the plan's own tree first.
2. C5.7/Dryrun target `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` vs the actual
   (untracked, 2026-12-16) `plans/archive/CONSOLIDATION-SUMMARY.md`, which re-bases the layout:
   flat `plans/archive/` leaf-moves, filenames preserved, and renames that target
   ("Flag 4"). `plans/active/`, `docs/README.md`, `plans/README.md` and
   `plans/reference-manifest.txt` (C2.1/C3.1/C3.17/C4.7) still **do not exist**.
3. `phase6-ops-docs.md` §3.1 introduces `docs/release/` (singular) as a canonical home —
   distinct from the existing `docs/releases/` tree the plan says to freeze. An execution pass
   must not let a "consolidate docs/" glob confuse `docs/release/` (planned, absent) with
   `docs/releases/phase0/` (evidence of record, present).

### 1.5 New files that supersede the audited pair

The consolidation is no longer governed by the two audited documents:
`plans/phase6-execution-plan.md` (modified today, 2026-12-16 18:23) declares
`phase6-docs-consolidation-plan.md` "EXECUTABLE NOW — this plan executes it (chunks 1–6)";
`plans/phase6-docs-merge-map.md`, `plans/phase6-chunk-precheck.md`,
`plans/review-phase6-chunk-precheck-20261212.md`, `plans/phase6-c2-rulings-brief.md` and
`plans/archive/CONSOLIDATION-SUMMARY.md` form the live chain. Several are **uncommitted**
(`git status`: M `phase6-execution-plan.md`, M `phase6-chunk-precheck.md`,
M `review-phase6-chunk-precheck-20261212.md`, M `stale-claims-recheck.md`,
?? `plans/archive/`, `plans/phase6-c2-rulings-brief.md`, `plans/work-*.md`). The dryrun
remains valuable as the "MUST NOT be automated" list, but its file inventory is 4 days stale.

## 2. Consequences for the C1–C5 execution

1. **Manifest refresh is mandatory, again.** Re-derive the C3 list from
   `git ls-files plans` ∩ current review-*/*-20261212*/phase5-*/phase6-* naming, not from
   the plan §3.4 tree (194 files now vs 47 planned).
2. **The GEMINI.md/AGENTS.md chapter is dead** — both were gitignored stubs, already absent.
   Either restore `AGENTS.md` deliberately (tracked this time, since the 13 live references
   imply real dependents) or retire it in `decisions.md` and re-point the 13 references.
   The "single agent pointer" success criterion (§8) is currently unsatisfiable on-disk.
3. **D-006 substantiation gap:** the 9 archived root artifacts under
   `docs/history/artifacts-2026-12-11/` are untracked and gone; if their bytes still matter,
   they must be recovered from the Mac workstation (`/Users/azhar/...`) that performed D-006,
   before any further cleanup.
4. `docs/releases/phase0/` verified intact and still referenced by benchmark tooling —
   keep the dryrun's freeze rule.
5. Plan §2.2's quoted AGENTS.md content can no longer be diffed against the file (file gone);
   the quote survives only in the plan itself.

## 3. Bottom line

C1–C5 are unexecuted (no `active/`, no `archive/phase0/`, no `legacy-plans/`, no
`docs/README.md`, no manifest); all C3-enumerated source files are still at their listed
paths, so a **path-wise** re-run of the plan is still possible — but the dryrun's counts and
the plan's inventory are stale in both directions (vanished root/`docs/history` items that
were never tracked, and 147 extra `plans/` files since 2026-12-12). The live execution chain
is `phase6-execution-plan.md` + `phase6-docs-merge-map.md` + `plans/archive/CONSOLIDATION-SUMMARY.md`;
the dryrun should be amended (append-only) with §1.1 of this audit before anything is moved.
