# Review — P5 C9/C10/C15 evidence status, s24

**Verdict: CHANGES_REQUESTED.** The recorded exits and current read-only checks reproduce, but the report contains incorrect drift and C14 claims.

## Required changes

1. **Correct the 64fae9b → a10cb34 drift descriptions** (`plans/work-p5-c9-c10-c15-status-s24.md:32–35,99–101`). `tests/test_codec_parity_matrix.py` did not change between these commits, contrary to C9. Conversely, three of the four parity-glob test files changed, contrary to C15: `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`, and `test_parity_native_locator.py`. `PARITY.md` and the set of matching paths did not change. Distinguish filename-set stability from file-content stability and retain the independently reproducible current checks.
2. **Remove or correct the unrelated C14 comparison** (`:123–130`). At a10cb34 criterion 14 requires checking four Phase 4 fixtures and seven accuracy assertions, not a nonexistent JSON path or an aggregate CLI exit 2. The cited `phase5-results/c14-phase4-schema-fixture.json` has `overall: PASS`, not a top-level `structural_check` field. Do not infer C14's acceptance from the C9/C10/C15 checks.
3. **Qualify provenance and header conclusions** (`:38–41,68–70,103–105,117–119`). The criteria do not explicitly demand a snapshot ID, but the three historic evidence headers omit source revision and the recorded runs predate changed inputs; absence of a snapshot ID does not establish the historic worktree state. Distinguish header fields present and current predicate reproduction from proof of identical original inputs. State that current rechecks are observations on the verified target-matching files, not proof that the earlier evidence was generated from a10cb34.

## Verified

At the review, evidence and scoped input files matched a10cb34. C9 and C10 inverted commands exit 0; the C15 recorded parity-glob comparison returns four matching paths and the forbidden-wording grep returns 1. Reported evidence paths, commands, timestamps and recorded exits reproduce. No source/evidence edits, Git mutation, tests or benchmarks were performed.
