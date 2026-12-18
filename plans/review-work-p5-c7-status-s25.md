# REVIEW — plans/work-p5-c7-status-s25.md (session 25)

**Reviewed:** 2026-12-17 (~13:30Z), reviewer terminal, read-only. Live repo `/home/node/work/memdio`, HEAD `e1b9066`.
**Method:** evidence file read in full and hashed; every command, count and HEAD claim checked against it; criterion-7 definition and prior-review scope read in the cited governance files; the `64fae9b → e1b9066` diff over the affected sources/tests inspected. No source, test, evidence or plan file was modified; no git mutations; no benchmarks.

## Verdict: CHANGES_REQUESTED

Every factual claim in the file is accurate, but the present-tense PASS conclusion overstates what a re-read of pre-HEAD evidence can support, and the Review Summary overstates the review coverage.

## Required changes

1. **Qualify the Conclusion as evidence-carry-forward, not fresh verification.** The evidence (`phase5-results/c7-optout-leg-s24.txt`) was captured 2026-12-17T06:51:07Z at HEAD `64fae9b`; current HEAD is `e1b9066`, and after `64fae9b` the sources under test changed: `memdio-rs/src/dsp.rs`, `lib.rs`, `multichannel.rs` (net −89/+147 across 5 files) and `tests/_parity_native.py` (the `MEMDIO_PARITY_REQUIRE` enforcement helper the C7 command depends on), plus a non-behavioral import removal in `tests/test_codec_determinism.py` (`dfdef82`). No rerun of the criterion-7 command exists at `e1b9066`. The Conclusion "Phase 5 Criterion 7 is satisfied … verified as all-green" must be restated as, e.g.: "PASS carried forward from the s24 evidence at HEAD `64fae9b` (16 passed, exit 0); no rerun at current HEAD `e1b9066`; rerun pending (recorded as gap G8 in `plans/work-p5-exit-table-s26.md`, and listed under 'pending reruns c…c7…' in `plans/work-p5-evidence-tree-s25.md`)."
2. **Fix the Review Summary overstatement.** The only review of the C7 mapping (`plans/review-p5-c7-mapping-verify-s23.md:2–3`) states: "APPROVED for the narrow collection, selector, naming, and provenance verification. **This is not approval of Phase 5 criterion 7 as satisfied**" — and it predates the evidence file. "The result in `c7-optout-leg-s24.txt` provides the direct proof required for Criterion 7" should be reworded to note that the command matches the `phase5-exit-criteria.md:11` proof requirement, but that no review has approved criterion 7 itself on this evidence.

## Claims verified against live files (all pass)

| Claim | Result |
|---|---|
| Primary artifact `phase5-results/c7-optout-leg-s24.txt` exists | ✓ (1,256 B; sha256 `7cf06505…63ca58`) |
| Command `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` | ✓ evidence line 1, verbatim |
| 16 tests passed | ✓ line 14 `16 passed in 14.72s`; line 13 has exactly 16 progress dots, `[100%]`, no `s`/`F`/`E` markers |
| Exit code 0 | ✓ line 16 `Exit Code: 0` |
| "Verified at HEAD `64fae9b`" | ✓ evidence line 5; `64fae9b` exists, is an ancestor of current HEAD `e1b9066` |
| Criterion 7 = "Opt-out Leg" (pure-Python `MEMDIO_USE_RUST=0` parity + determinism) | ✓ `plans/phase5-exit-criteria.md:11`: "Opt-out/fallback leg preserves parity. Proof: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exits 0. Local-only." Command matches exactly |
| "C7 specifically targets the `rust=0` column of the parity matrix" | ✓ consistent with `plans/phase5-ci-evidence-plan.md:30` ("exactly the `USE_RUST=0` half of the matrix") |
| Both cited test files exist and are tracked | ✓ (22,337 B / 7,668 B) |

## Non-blocking observations (no change required)

- The developer's own later verify pass (`plans/work-p5-c7-status-verify-s26.md`) independently flags the same two defects (stale-HEAD/no-rerun qualification; narrow review scope) — this review concurs.
- Evidence file contains a `PytestDeprecationWarning` (asyncio fixture scope) — warning only, matches the warning pattern seen in the C1/C3 evidence; no action.
- The "Verification Logic" paragraph is a fair description of what the command demonstrates, modulo the stale-HEAD qualification above.
