# Review — Phase 6 C2 vote prep S23

**Verdict: CHANGES_REQUESTED**

## Confirmed facts

- The three decision topics match the open execution-plan questions: GEMINI disposition, `memdio-issues.md` disposition, and README performance-table sourcing. `decisions.md` contains no prior ruling on these three topics. D-006 supports move-not-delete for the issues file; D-007 keeps the 1.3x semantic-speedup claim deferred.
- Live tree: `GEMINI.md` and `AGENTS.md` are absent, untracked, ignored at `.gitignore:200` and `:199`, and have no commits in reachable refs checked. `memdio-issues.md` is tracked, 376 bytes, and contains the four-line session-4 CRC note. Root still has eight Markdown files.
- `README.md:18-26` contains the five performance rows and `:28` the single-run/provenance footnote quoted by the prep.
- Current tracked snapshots are **61 GEMINI lines / 15 files** and **35 memdio-issues lines / 15 files** (`git grep`; the live check earlier recorded 58/15 and 33/14, and its reviewer recorded 60/15 and 34/15, demonstrating shared-tree drift). There are **zero Markdown links** to `GEMINI.md`, `AGENTS.md`, or `memdio-issues.md`.

## Required changes

1. **Replace the unsupported 158/75 reference counts and rewrite consequences.** `plans/phase6-c2-vote-prep-s23.md:21-23`, `:36`, `:43`, `:49`, `:60`, `:95`, `:106`, and the summary at `:199-200` present 158/75 as live, actionable references without commands or scope. Use exact reproducible commands and fresh line/unique-file counts, and distinguish tracked snapshots from untracked work products. Most importantly, these are prose mentions, not Markdown links: they do not “keep resolving,” become “dead links,” or automatically require wholesale rewriting. Identify the small active decision-document edit set separately from historical/append-only records, and require a fresh complete scan after a ruling rather than hard-coding 158/75.

2. **Make Q1's options executable and correct its copied banner and tracking claims.**
   - Lines `50-53` assign Q1 the Phase-4 **UNVERIFIED** banner. That text belongs to Q5. The actual Q1 texts are the merge map's `> **NOTE — legacy pointer.** Redirect: see AGENTS.md for the canonical single-agent convention.` (`phase6-docs-merge-map.md:47`) and the consolidation plan's `LEGACY — see AGENTS.md as primary pointer` (`phase6-docs-consolidation-plan.md:248`).
   - Option A's “restore first, then `git rm`” sequence (`:35`, `:45`) is not an executable consequence of the checked state: the file is absent, untracked, and no content was found in this checkout or reachable refs. A strict-absence ruling needs no `git rm`; it should explicitly address the active prose/ignore policy instead. Removing the ignore entry is not technically required merely to leave the file absent.
   - Option B's claim that recreating `GEMINI.md` is “outside C2's file set” (`:58`) is false: C2 explicitly owns that path. The open issue is **authorization and tracking policy**, not path ownership. A `.gitignore` edit is outside C2, while `git add -f` is a technical alternative to editing it; neither is currently authorized.
   - Both options must disclose that the surviving/redirect target `AGENTS.md` is also absent and ignored. Creating/tracking AGENTS is outside C2's declared set. Quote the full success criterion (`phase6-docs-consolidation-plan.md:420`): one pointer **OR two when authorized**, not exactly one only.

3. **Correct Q2's active-reference and move consequences.** The file's presence, size, content, and `git mv` feasibility are correct, but `:96-106` incorrectly reduce the decision to 75 rewrites and call the listed records universally historical/no-active-use. The tracked set also includes active execution/consolidation/merge/precheck documents. No Markdown link rewrite is forced by the move. Specify the authorized active-document updates separately from historical mentions, preserve append-only history, and state the concrete root effect: keep leaves eight root Markdown files; move produces seven and archives the tracked file under `docs/history/`.

4. **Qualify Q5 Option A and enforce the README edit window for both options.** The merge map (`phase6-docs-merge-map.md:58`) says to replace each number with a ≥5-repeat median+IQR figure. Therefore `:160` and `:201` cannot promise “table unchanged” or “no table change”: values must change if the verified figures differ. Any footer/citation edit at `README.md:28` is outside C2's L18-26 authorization and needs an explicit scope expansion; this applies to Option A as well as the footer variant discussed at `:167`. Before presenting Verify as ready, record per-row candidate provenance and the inspected search scope, or state that verification remains blocked pending a comprehensive evidence search. Keep new benchmark runs unauthorized and retain the D-007 prohibition on reintroducing the 1.3x claim. Option B must select one exact banner string and place it inside L18-26 unless scope is expanded.

5. **Restore the governing verification gate.** Cross-ruling note `:191` repeats the live-check error rejected by `plans/review-phase6-c2-live-check-s23.md:7`: a README-only checker run is a diagnostic, not an authorized replacement for the repository-wide clean gate. State that the repo-wide gate remains open at FAIL=86 pending separate link remediation; do not imply C2 can scope it away. If the prep discusses C2 readiness, also record the separate `uv pip install -e . --dry-run` and `git grep` checks as not run/not assessed rather than omitting them.

## Assessment

The ballot topics and basic live-file facts are right, but the current options would misinform the voter about reference churn, file ownership, required actions, and acceptance. No source files were changed, no benchmarks were run, and no git-mutating commands were used in this review.
