# Review — Phase 6 C5 prep fix, session 24

**Verdict: CHANGES_REQUESTED.** The explicit 160-row C3 manifest, four C1 rows, contingent C2 row, 69 cited rewrite occurrences, and strict zero link gate are present and their current source hashes/line counts reproduce. The verification procedure is nevertheless not executable or internally satisfiable, and the governing summary path has changed since this revision.

## Required changes

1. **Make V1 a real all-chunk validator, not pseudocode that rejects the prescribed manifest** (`plans/phase6-c5-prep-s23.md` §8–§10).
   - `parse_this_file_table()` and `parse_manifest()` are undefined, so the only supplied Python snippet cannot run.
   - The §8 grammar excludes `chunk=C2`, excludes its `scope=tracker`, and has no production for `memdio-issues.md -> docs/history/memdio-issues.md`, although §5 and §9 require that row after option B.
   - V1 compares `set(man)` to the 160-row §2 C3 table only, while §9 requires the same manifest to contain four C1 rows and optionally one C2 row. A correctly emitted 164/165-row manifest therefore cannot satisfy the stated equality.
   - Supply an executable parser and exact all-chunk expected-set construction (C1 + C3 + authorized C2), including date handling and negative tests for malformed, duplicate, missing, extra, and unauthorized rows.

2. **Replace the impossible V2 five-way equality with per-source reconciliation** (§9–§10 V2).
   - The C3 execution log cannot contain C1/C2 actuals; committed moves disappear from status/diff; uncommitted moves produce no `pre-move-SHA..HEAD` rename log; and untracked moves are explicitly visible only in the filesystem/log views. Thus the five sources cannot all describe the same set in any single valid execution state.
   - Define the authoritative per-chunk actual logs and how each Git/filesystem source contributes staged, unstaged, committed, tracked, and untracked evidence. Compare their normalized union to the approved all-chunk set, with omissions, extras, duplicates, collisions, and unexpected modifications failing closed. Do not claim that a destination's existence independently proves its old-path identity.

3. **Make content/rewrite and tree checks consistent with the 69 approved edits** (§10 V3–V7).
   - V3 only inverse-applies R1/R2. The moved `phase3-linux-targets.md` also requires R4, so its reconstructed bytes cannot match the frozen hash after the mandated typo repair. Include every approved transformation on moved files, including R4, using exact occurrence-aware replacements.
   - V4's set semantics cannot distinguish the six duplicated file/line/target identities in §7 (for example three identical `phase3-abi3-decision.md:19` Cargo.lock rows). Add occurrence/column spans or exact old/new line content and validate multiplicity; otherwise “exactly 69” is not checkable.
   - V7 permits only C4 edits to protected live files, while §7.1 permits an assigned C3 owner for the live R3 file. It also does not account for the preserved flat untracked summary appearing in `git status`. Align the allowed-status/edit sets with §7.1 and §12.
   - Provide executable fail-closed checks (or complete scripts) for V2–V7 rather than prose assertions.

4. **Refresh the summary-path/ownership resolution against the now-governing execution plan** (§1 and §12).
   - The current `plans/phase6-execution-plan.md:175-176` explicitly assigns C5 `plans/archive/CONSOLIDATION-SUMMARY.md` and its verification command checks that flat path. Row 12 also names the flat file; row 13 still names `plans/archive/phase0/CONSOLIDATION-SUMMARY.md`.
   - Therefore §12's statement that the phase0 file is “the only path in the approved execution plan and … inside C5's declared file set” is no longer true. Reconcile the execution-plan conflict and obtain/record the governing reviewed decision before C5 writes either file; do not unilaterally designate phase0 as approved. Update V6/V7 and the writable-path list to match that decision.
   - Revalidate the gate's baseline/precondition narrative at execution time. The absolute requirement itself must remain `--strict` exit 0 with `FAIL=0 WARN=0`; historical counts are diagnostic only.

## Checks performed (read-only)

- Parsed all 160 C3 rows: contiguous numbering, unique source/destination pairs, no wildcards, nine untracked rows, no destination collisions, and zero current hash or line-count mismatches. Parsed 94 protected rows with no overlap or missing source. All four C1 hashes/line counts and the contingent C2 hash/line count also match.
- Parsed §7 as 69 rows (57 R1, 10 R2, one R3, one R4); every old target occurs at its cited line. Confirmed the duplicate identities that V4's set comparison would collapse.
- No moves, source edits, or Git-mutating commands were performed for this review.
