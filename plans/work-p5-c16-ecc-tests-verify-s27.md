# P5-C16-ECC-TESTS-VERIFY-S27 — read-only verification of `work-p5-c16-ecc-tests-s27.md`

**Capture: 2026-12-18T09:20:19Z.** Read-only: only this report written; no source/test/evidence/doc
edit, no Git mutation, no commit. Verification pytest runs used `-p no:cacheprovider` and temp
`--basetemp`/`PYTHONPYCACHEPREFIX`/`TMPDIR` paths, so no repo artifacts were written. Repo
`/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 0. Bottom line

The report is **substantially accurate and reproducible**; one factual discrepancy was found: its
"git status dirty set unchanged" enumeration omits `PARITY.md`, which is also modified (mtime 09:11Z,
one minute before the report). Everything else — hashes, sizes, line counts, test inventory, pytest
counts, no-tolerance, and gating conventions — reproduces exactly.

## 1. Identity checks

| Item | Report claims | Live verified | Result |
|---|---|---|---|
| `tests/test_ecc_decode_contract.py` sha256 | `2c1127cc5bfeffc2382e96f1ba8572e6736c8ba35cb07981c2f2112eb8ff22dd` | same | **MATCH** |
| test file size / lines | 11,579 B / 293 | 11,579 B / 293 (`wc -lc`) | **MATCH** |
| test file Git state | new untracked | `?? tests/test_ecc_decode_contract.py` | **MATCH** |
| `memdio_rs/__init__.py` sha256 | `79db5302d717408522ef5eb175b138a88ba2541740e6dc330f806a0a784e6ee4` | same | **MATCH** |
| reedsolo version | 1.7.0 | `importlib.metadata.version('reedsolo')` → 1.7.0 | **MATCH** |
| collected test count | 42 | `.pytest_cache/v/cache/nodeids` has 42 node IDs for this file; AST shows 12 `test_*` functions with parametrization | **MATCH** |

## 2. Test-list check (report §2 vs live file)

All 12 functions and their parameter counts match the report:

| Report item | Test(s) | Params | Verified |
|---|---|---:|---|
| (a) roundtrip ladder | `test_roundtrip_ladder_matches_native` | 16 | `ROUNDTRIP_LENGTHS` = 16 values (0,1,15,31,32,33,100,222,223,224,254,255,256,446,447,500); asserts encode equality, own decode, and both cross-decodes |
| (a′) reedsolo | `test_reedsolo_full_block_agreement`, `test_reedsolo_rejects_17_symbol_errors` | 1+1 | full-block encode equality + ≤16-error correction; `ReedSolomonError` on 17; `importorskip` at L118/L130; docstring documents short-chunk padding difference |
| (b) full 255-B block | `test_full_block_correctable_both_sides` (4), `test_full_block_17_symbol_errors_reject_both_sides` (1), `test_full_block_40_errors_accept_reject_agreement` (1) | 6 | 1 data / 1 parity / 10 / 16 parity corrected; `pytest.raises(ValueError)` both sides for 17; outcome-tuple equality for 40 |
| (c) partial 100→132 B block | `test_partial_block_correctable_both_sides` (3), `test_partial_block_unrepairable_verbatim_prefix_both_sides` (1) | 4 | asserts `len(encoded)==132`; 1 data/1 parity/16 mixed corrected; 20 errors → `damaged[:100]` verbatim on both sides |
| (d) raw ≤32 B | `test_raw_short_input_dropped_both_sides` | 5 | lengths 0,1,16,31,32 → `b""` both sides |
| (e) full frame | `test_frame_roundtrip_signal_parity` (5), `test_frame_repairable_last_block_corruption` (2), `test_frame_unrepairable_last_block_agreement` (2) | 9 | 5 texts incl. empty/unicode/1,600-char; signals bit-identical + cross-decode; 2 parity flips with rebuilt CRC; 25 flips → both `None` |

Sum 16+2+6+4+5+9 = **42**, matching the report and the collected node IDs.

## 3. Pytest commands/results (re-run under this audit)

| Recorded command | Report result | Independent re-run | Result |
|---|---|---|---|
| `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_ecc_decode_contract.py` | 42 passed, exit 0 | `42 passed in 4.95s` (plus the known pytest-asyncio deprecation warning) | **MATCH** |
| `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest --collect-only -q tests/test_ecc_decode_contract.py` | 42 collected | 42 node IDs in cache; 12 functions parametrized to 42 | **MATCH** |
| 8 baseline files + new file, same flag | `5 failed, 143 passed, 1 skipped in 34.81s`, exit 1 | `5 failed, 143 passed, 1 skipped in 31.63s`; the same 5 `test_rust_loader_optin.py` `KeyError: 'memdio_rs._loader'` failures | **MATCH** (counts; time varies run-to-run) |
| +42 attribution | 143 = 101 baseline + 42 | `work-p5-postfix-parity-run-s27.txt` run 1b = `5 failed, 101 passed, 1 skipped`; 101+42=143 | **MATCH** |

## 4. Conventions

* **No tolerance:** the file has zero matches for `pytest.approx`, `max_diff`, `1e-<digit>`, `abs(...) <`, or `rel=`. All assertions are exact `==`/`is None`/exception-class checks. `outcome()` pins the exception **class** `ValueError`, consistent with PARITY.md N2 and the report's §4 note. **Conforms.**
* **Gating:** `from tests._parity_native import require_native` at L33 and `@pytest.fixture() native` at L43–45, the same idiom as `tests/test_native_python_byte_parity.py`. `tests/_parity_native.py` implements R5: with `MEMDIO_PARITY_REQUIRE` truthy, a missing/broken extension raises `NativeExtensionRequired` (hard fail); without it, `pytest.skip`. reedsolo comparisons self-skip via `pytest.importorskip`. **Conforms.**
* **Set equality:** the report says the not-`test_*parity*` filename keeps this file out of C15's doc set. C15's actual check filters PARITY.md's listed tests through `fnmatch('tests/test_*parity*.py')`, so a non-parity-named listing is ignored — the claim holds, and the `PARITY.md` edit does not break C15. **Conforms.**

## 5. Discrepancies

1. **Dirty-set enumeration is incomplete (only real discrepancy).** Report header: "Only change: NEW untracked test file. No other source or test file touched (`git status` dirty set unchanged: `decisions.md`, `memdio-issues.md`, `memdio-rs/README.md`, `memdio_rs/__init__.py`, `plans/phase5-exception-ledger.md`, `status.md` …)." Live `git diff --name-only` additionally shows **`PARITY.md`** (modified 2026-12-18 09:11Z, one line added to §4: `- tests/test_ecc_decode_contract.py`), i.e. seven modified tracked files at the report's 09:12Z capture, not six. The "no other source or test file" part is technically true (PARITY.md is a doc), but the explicit dirty-set list is factually wrong; the added line is also consistent with the same work, so this may simply be a concurrent/companion edit the report author did not record.
2. **No saved raw log for the 9-file run.** The report cites `5 failed, 143 passed … in 34.81s` but no stored output of that exact run was found; the independently re-run counts match, and the 8-file baseline log plus +42 arithmetic corroborate it. This is a provenance gap, not a result mismatch.
3. **Minor, non-discrepancy:** run times differ (4.95s / 31.63s here vs 34.81s recorded); timing is not a stable assertion.

## 6. Conclusion

`plans/work-p5-c16-ecc-tests-s27.md` is verified on all substantive points: file identity, 12-function/42-case inventory, recorded pytest results, live module hash, no tolerance, and R5 gating. The single correction needed is the dirty-set enumeration (add `PARITY.md`); no test or source edit is required. C16 remains PENDING/uncommitted/unreviewed as the report itself states. No file was modified and no Git-mutating action was taken.
