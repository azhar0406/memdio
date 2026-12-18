# P5-C6-TEST-NAMES-I-S26 — test function names + line numbers in tests/test_loader_pipeline_parity.py

**Task:** List the test function names in `tests/test_loader_pipeline_parity.py` live with line
numbers.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network. No test body or benchmark was
executed (`--collect-only` and `grep` are read-only collection / inspection).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (re-measured live)

| Field | Value |
|---|---|
| Path | `tests/test_loader_pipeline_parity.py` |
| Lines (`wc -l`) | **485** |
| Bytes (`wc -c`) | **18,049** |
| SHA-256 | `ce94813c9e198e461e5d…` (prefix) |
| Git | tracked, clean |
| `@pytest.mark.parametrize` markers | **0** |

## 2. Test-function count (three methods, agree)

| Method | Result |
|---|---|
| `grep -c "def test_"` | **12** |
| `pytest --collect-only -q` | **12 tests collected** (exit 0) |

**Count = 12.** No parametrization, so each function collects to exactly one test (12 → 12). This
is the 12-test set the C6 evidence file `c6-loader-pipeline-parity-s24.txt` records as `12 passed
in 11.59s`.

## 3. The 12 test functions (line numbers)

| # | Line | Test function |
|---|---:|---|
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

## 4. Grouping (by concern)

- **Backend identity / contract** (#1–#3): identity is contractual, `using_rust` consistent with
  backend, fallback reason matches mode.
- **Opt-in gating** (#4–#8): non-opt-in always falls back, opt-in uses native when available,
  native-present selects rust + frames match, opt-in/non-opt-in aliases share backend outcome.
- **Frame/golden parity** (#9–#10): framed bytes match golden for every case/payload, frame is a
  real mem3 header.
- **Environment isolation** (#11–#12): parent environment not polluted, subprocess does not
  inherit parent opt-in.

## 5. Conclusion

`tests/test_loader_pipeline_parity.py` (485 L / 18,049 B, tracked, clean, sha `ce94813c…`) contains
**12 test functions** (no parametrization), confirmed by `grep -c` (12) and a read-only
`pytest --collect-only` (12 collected, exit 0). All 12 names and their line numbers are listed in
§3. The set is the 12-test suite recorded as `12 passed` in the C6 evidence artifact. **0
discrepancies.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no test body or benchmark run.*