# Independent gate review: C3 external-reference hold search (s38)

**Verdict: APPROVED.** No blocking findings and no required fixes.

## Implementation and scope

- `scripts/c3_external_refs.py` imports only Python stdlib modules. Sorted file discovery, sorted manifest rows, sorted/deduped hits, and `sort_keys` serialization make output deterministic for an unchanged input tree. The module imported successfully with bytecode writing disabled.
- The JSON row set exactly equals the signed manifest's sorted `ARCHIVE CANDIDATE` set: 3,308 unique rows; every row has that disposition. No KEEP LIVE or DEFER row is present.
- Discovery covers every regular file recursively under `phase5-results/`, `scripts/`, `tests/`, `memdio-rs/`, and `docs/`, plus root-level `*.md` only. `.git` and `__pycache__` are skipped; symlinks are not followed. Binary/unreadable/lossy handling is explicit and counted.
- Token/final-component comparison and the odd-character fallback implement path and basename matching with prefix, suffix, extension, and longer-path boundaries. Markdown/path punctuation is handled without treating `.bak` or a longer filename as a hit.

## Artifact consistency

- JSON parses and recomputation gives `rows_searched=3308`, `rows_held=279`, `rows_eligible_to_move=3029`, and `total_hits=6234`; every row's `count == len(hits)`.
- Kind counts are path=3,128 and basename=3,106. Root counts are `phase5-results/`=6,201, `scripts/`=5, and root `status.md`=28, matching the result report.
- The 159-line hold list is within the 200-line limit, contains every one of the 279 held paths, and matches JSON/result counts. The result records the required compile/run/parse/determinism/spot-check/no-move acceptance commands and outputs.
- Independent in-memory rescan reproduced every row and all 6,234 hits. `scripts/c3_archive_move.py` appeared after the saved scan, raising only `files_scanned` from 7,869 to 7,870; it contributed no hits, and the held/eligible sets are unchanged. Newer `status.md` content also produced no hit difference. This is input-tree drift in metadata, not nondeterminism or a hold-set error.

## Independent `rg` verification

- **12/12 held rows passed**, with the reported file/line and match kind confirmed: `.tmp-d10-plans-state.json`; `phase3-abi3-decision.md`; `phase4-orchestration-spec.md`; `review-phase3-ci-matrix-analysis-20261212.md`; `review-phase5-verify-scope-session21.md`; the two space-containing `review-d13-lazy-imports-20261212 2.md` and `review-phase2-ci-fix-20261212 2.md`; `phase5-ci-capture-recipe.md`; `review-p5-advisory-recheck-s24.md`; `review-p5-c16-completion-plan-s24.md`; `work-p5-c10-l1-9-bm-s26.md`; and `work-p6-c3-readme-review-s34.md`.
- These checks covered hidden dotfiles, spaces, path and basename kinds, both snapshot manifest/git-status evidence, direct `phase5-results` evidence, `scripts/c3_classify_plans.py`, `scripts/phase5_verify.sh`, and root `status.md`.
- An independent `rg --pcre2` boundary probe accepted all four valid forms and rejected all seven invalid forms: prefix/suffix extensions, `.bak`, embedded longer paths, and punctuation variants.
- **7/7 non-held rows returned no fixed-string `rg` match** across all required roots and root Markdown files: the six rows listed in the developer result plus the odd punctuation basename ``work-p5-c6-exit-claims-s26.md`,content:``.

## Repository state

Branch `phase5-parity`, HEAD `ef144c1`; zero rename/delete status entries and zero staged entries. `plans/archive/` contains only `CONSOLIDATION-SUMMARY.md`. No moves, staging, commits, pushes, or verification-suite mutations were performed; this report is the reviewer's only repository write.

`memdio encode` timed out after 60 seconds and returned no memory ID; the verdict is based on direct repository and `rg` evidence.
