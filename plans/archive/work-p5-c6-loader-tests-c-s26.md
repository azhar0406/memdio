# P5-C6-LOADER-TESTS-C-S26 — count test functions in `tests/test_loader_pipeline_parity.py`

**Task:** count test functions in `tests/test_loader_pipeline_parity.py` live.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision, index or evidence file edited; no Git mutation; no benchmark, build or test run.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity (live)

| Item | Live value |
|---|---|
| Path | `tests/test_loader_pipeline_parity.py` |
| Size / lines | 18,049 B / 485 lines |
| SHA-256 | `ce94813c9e198e461e5d949332842fc1018d13546d96f9cf09e65886148d76d0` |
| Tracked | `git ls-files --error-unmatch` succeeds; porcelain empty (clean) |

## Count

**12 test functions.** All are module-level `def test_*()` (column 0); there are no test classes, no nested test defs and no `pytest.mark.parametrize`, so the static count is also the collection count.

| # | Line | Function |
|---:|---:|---|
| 1 | 256 | `test_backend_identity_is_contractual` |
| 2 | 266 | `test_using_rust_consistent_with_backend` |
| 3 | 278 | `test_fallback_reason_matches_mode` |
| 4 | 293 | `test_non_opt_in_values_always_fallback` |
| 5 | 308 | `test_opt_in_values_use_native_when_available` |
| 6 | 323 | `test_native_present_opt_in_selects_rust_and_frames_match` |
| 7 | 384 | `test_opt_in_aliases_share_backend_outcome` |
| 8 | 398 | `test_non_opt_in_aliases_share_backend_outcome` |
| 9 | 414 | `test_framed_bytes_match_golden_for_every_case_and_payload` |
| 10 | 427 | `test_frame_is_a_real_mem3_header` |
| 11 | 448 | `test_parent_environment_is_not_polluted` |
| 12 | 465 | `test_subprocess_does_not_inherit_parent_opt_in` |

## Note

The s24 C16 truncation companion drafts (`plans/phase5-c16-truncation-companion-draft-s24.md:274`, `…-draft-fix-s24.md:322`) say this file has **3** tests. That figure is stale against the live file (12).

## Result

12 test functions, all top-level, no parametrization.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c6-loader-tests-c-s26.md` | created (this report) |
