# WORK (fix) — P6 C3 prep final recheck (session 24)

**Task:** correct `plans/work-p6-c3-prep-final-recheck-s24.md` per `plans/review-p6-c3-prep-final-recheck-s24.md` (CHANGES_REQUESTED), grounded in the APPROVED `plans/phase6-c3-prep-fix-s24.md` and its review.
**Mode:** READ-ONLY. No move, edit of checked documents, git mutation, test or benchmark.
**Census captured:** 2026-12-17T09:16:44Z · **HEAD:** `fba10873a37b6ecf585b06e0208407b73e48578a` (`phase5-parity`) · **Host:** Debian GNU/Linux 12, x86_64.

## 0. Verdict of this correction

The original recheck is **not usable as a C3 execution input**: it treats a historical observation as an approved move list, states three wrong live facts, compares unlike quantities, and turns the post-move gate into an optional item. This document replaces those sections. No exact C3 move set is approved.

## 1. RC1 — Ground in approved current prep

- Governing document: `plans/phase6-c3-prep-fix-s24.md` (47226 B, 2026-12-17 04:39), APPROVED by `plans/review-phase6-c3-prep-fix-s24.md`.
- Its §0: the S23 203-row table is **historical, captured 2026-12-16, not authoritative for execution**. Do not execute its rows or regenerate a move list by filename convention.
- The nine files named in the old §3.1 (`e6-acceptance-checklist.md`, `e6-verify-completion.md`, `phase3-abi3-decision.md`, `phase3-linux-targets.md`, `phase3-wheel-matrix.md`, `phase4-orchestration-spec.md`, `phase4-runbook-mac.md`, `release-cut-workflow.md`, `review-phase3-ci-matrix-analysis-20261212.md`) are **historical link-audit observations**, not an approved move list. Each requires individual `KEEP LIVE` / `ARCHIVE CANDIDATE` / `DEFER/USER-GATED` disposition with owner, rationale and explicit approval. All nine are present and **tracked** (verified with `git ls-files --error-unmatch`).
- `release-cut-workflow.md` is also a C7 sibling input; do not assume archival.
- Keep the D-003 hold and per-file sign-off. The 57 `../` link rewrites and the typo fix are content edits **outside** the leaf-move-only scope; they need separate approval and ownership (prep §3.2). Link rewrites and typo fixes are not part of a move.
- Control files (`phase6-docs-merge-map.md`, `phase6-chunk-precheck.md`, `phase6-user-gated-items.md`, `phase6-c2-rulings-brief.md` and the Phase 6 execution/ops/dry-run/readiness/C-prep records) stay live unless a reviewed replacement exists. `GEMINI.md`, `memdio-issues.md`, `plans/phase-plan.md` D5 row and `docs/release/` belong to other owners (C2/C4/C7).

## 2. RC2 — Corrected live facts

Each row was checked at 09:16Z:

| Item | Old recheck said | Live fact | Consequence |
|---|---|---|---|
| `plans/README.md` | PRESENT, C3-owned | **ABSENT** (`ls` fails; `docs/README.md` also absent) | No ownership is proven by existence; the C1/C3 overlap on this path must be reconciled before it is created |
| `plans/archive/CONSOLIDATION-SUMMARY.md` | "untracked stub" | **TRACKED** (`git ls-files --error-unmatch` exit 0), 2,453 B, clean tree | Any "untracked" wording is historical only |
| `plans/phase6-docs-consolidation-plan.md:300 → ./phase-plan-r4.md` | BREAKS, fix required | **RESOLVES now** (`plans/phase-plan-r4.md` exists, 44,420 B; archive target absent) | Not a broken link; only a separately authorized adjustment if that target is approved and moved |
| Top-level `plans/*.md` ownership | all C3-owned | Only paths with a C3 disposition are C3-owned | Do not count the whole directory as C3 scope |
| `plans/phase-plan.md` stale markers | "remove stale markers" | `plans/phase-plan.md` is C4-owned | Do not instruct removal; report to C4 |
| `git mv` | unconditional move command | `git mv` applies to **tracked** files only | Untracked files need an independently authorized preservation/staging procedure |

## 3. RC3 — Reproducible timestamped census

Capture: **2026-12-17T09:16:44Z**, HEAD `fba1087`. The old recheck's header (HEAD `64fae9b` at 08:51Z) was already wrong: `b413cdf` had landed at 08:38:45Z and HEAD advanced further.

Exact commands and results:

| Command | Result |
|---|---|
| `git rev-parse HEAD` | `fba10873a37b6ecf585b06e0208407b73e48578a` |
| `ls -1 plans \| wc -l` | 665 entries |
| `find plans -maxdepth 1 -type f \| wc -l` | 665 files |
| `find plans -maxdepth 1 -name '*.md' \| wc -l` | **664 Markdown** |
| tracked Markdown (per-path `git ls-files --error-unmatch`) | 662 |
| `git ls-files --others --exclude-standard plans/*.md \| wc -l` | 2 untracked |
| `find plans -maxdepth 1 -name 'review-*.md' \| wc -l` | 286 |
| `find plans -maxdepth 1 -name 'work-*.md' \| wc -l` | 232 |
| `find plans/archive -maxdepth 1 -name '*.md' \| wc -l` | 1 (`CONSOLIDATION-SUMMARY.md`) |
| strict checker, same instant | `Scanned 2151 Markdown files, 890 relative link(s). OK=531 WARN=0 FAIL=359`, exit 2 |

Arithmetic: 664 top-level Markdown = 662 tracked + 2 untracked. Exclusions: `.git/`, `.venv/` and other hidden roots are not counted; snapshot subtrees are not under `plans/` and are counted by the checker only (2151 = 664 top-level plus files elsewhere, including the preserved snapshot trees).

Comparisons made like-for-like:
- The prep's **49** was a historical reference count from one grep command, **not** a total Markdown baseline; its **63** was a different command result. `626 − 49` was therefore never a measured Markdown increase. The old recheck's 626 figure is also stale: the census above gives 664.
- The APPROVED prep's own snapshot recorded **344** top-level `plans/*.md` at its time; now 664. The +320 drift is real and is why the prep requires a fresh census and per-file dispositions.
- Drift vs the approved inventory: 664 current top-level files against the 203-row historical table + 141 named additions = 344 seen by the prep. The 320 later paths are **unclassified** and must each be dispositioned before any move.
- `phase5-results/` currently holds a separate Markdown set (counted by the checker but never added to `plans/*.md` totals); scripts count separately.

## 4. RC4 — Gate and reporting

- The **post-move strict link check is a required future gate** (prep §3.4), not an optional low-priority item: same root, tool version and normalization, with published exit code, totals and per-link introduced/repaired/unchanged lists. Zero newly introduced failures are required, and the absolute gate stays blocked until `FAIL=0 WARN=0` or the governing criteria explicitly say otherwise.
- **No execution has happened**, so nothing is "verified": no move, typo fix or link rewrite was performed, and therefore no before/after comparison exists. Distinguish "not executed" from "passed".
- Do not assert session-wide no-deletions or other owners' inactivity without evidence; this recheck only observed that the nine files and other-owner paths exist as expected.
- Independent baseline/per-link diff: the prep requires a fresh `--strict --json` baseline at a unique path before any approved move, plus a full per-link inventory keyed by (post-mapping source path, occurrence/kind, target). Aggregate totals alone are not accepted.
- Reporting: this document supersedes the old recheck's conclusions; the completion message must cite `plans/work-p6-c3-prep-final-recheck-fix-s24.md`.

## 5. Remaining open items

1. Reconcile C1/C3 ownership of `plans/README.md` (absent).
2. Signed path/ownership amendment for summary flat-vs-`phase0/` (C5's call; see `work-p6-c5-contingency-verify-s24.md`).
3. Per-file dispositions for all 664 top-level Markdown paths.
4. Separate approval for any link rewrite or typo fix.
5. Green absolute strict gate before C3 acceptance.

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p6-c3-prep-final-recheck-fix-s24.md` | This correction (new) |
| `plans/work-p6-c3-prep-final-recheck-s24.md`, `plans/review-p6-c3-prep-final-recheck-s24.md`, `plans/phase6-c3-prep-fix-s24.md`, `plans/review-phase6-c3-prep-fix-s24.md`, `plans/phase6-c3-prep-s23.md` | Read only |

Read-only. No edit of checked documents, no Git mutation.
