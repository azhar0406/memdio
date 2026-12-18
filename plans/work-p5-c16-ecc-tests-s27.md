# work-p5-c16-ecc-tests-s27 — ECC decode contract tests (C16 reissue)

**Date:** 2026-12-18 · **Tree:** `phase5-parity` @ `e1b9066` + uncommitted fixes.
No git commit/push, no benchmark. Only change: NEW untracked test file. No other
source or test file touched (`git status` dirty set unchanged: `decisions.md`,
`memdio-issues.md`, `memdio-rs/README.md`, `memdio_rs/__init__.py`,
`plans/phase5-exception-ledger.md`, `status.md` — all pre-existing sibling work).

## 1. Deliverable

- **File:** `tests/test_ecc_decode_contract.py` (NOT `test_*parity*`-named, so it
  does not join the PARITY.md §set-equality doc set)
- **sha256:** `2c1127cc5bfeffc2382e96f1ba8572e6736c8ba35cb07981c2f2112eb8ff22dd`
- **Size:** 11,579 B · 293 lines · 42 collected tests
- **Live reference verified first:** `memdio_rs/__init__.py` sha256
  `79db5302d717408522ef5eb175b138a88ba2541740e6dc330f806a0a784e6ee4` (the ECC fix).

## 2. Contract coverage (task items a–e → tests)

| Item | Tests |
|---|---|
| (a) roundtrip ladder 0,1,15,31,32,33,100,222,223,224,254,255,256,446,447,500 | `test_roundtrip_ladder_matches_native` (16 params): `memdio_rs.ecc_encode == memdio_rs_native.ecc_encode`; both decodes restore original; cross-decode of the other side's bytes too |
| (a′) reedsolo cross-check (available: **1.7.0**) | `test_reedsolo_full_block_agreement` (full-block encode byte-equality + ≤16-error correction; short-chunk padding difference documented in the test docstring), `test_reedsolo_rejects_17_symbol_errors` (`ReedSolomonError`) |
| (b) full 255-B block: 1 data / 1 / 10 / 16 parity corrected; 17 → ValueError both; 40 → agreement | `test_full_block_correctable_both_sides` (4 params), `test_full_block_17_symbol_errors_reject_both_sides`, `test_full_block_40_errors_accept_reject_agreement` (outcome-tuple equality; deterministic miscorrection branch, hash-independent contract) |
| (c) partial trailing block (100-B msg → 132-B block, no padding): 1 data / 1 parity / 16 corrected; 20 → verbatim strip | `test_partial_block_correctable_both_sides` (3 params), `test_partial_block_unrepairable_verbatim_prefix_both_sides` (both sides == `damaged[:100]`, corruption left visible for CRC/zlib) |
| (d) raw ≤32 B inputs (0,1,16,31,32) → `b""` both sides | `test_raw_short_input_dropped_both_sides` (5 params) |
| (e) full-frame parity + CRC-valid frame with corrupted final RS block | `test_frame_roundtrip_signal_parity` (5 texts incl. "", unicode, multi-block 1600-char low-entropy text; signals bit-identical; cross-decode), `test_frame_repairable_last_block_corruption` (2 parity bytes flipped, header CRC rebuilt over corrupted payload → both return text), `test_frame_unrepairable_last_block_agreement` (25 flips in final block → both return `None`, live-verified) |

Gate: `from tests._parity_native import require_native` per existing convention;
with `MEMDIO_PARITY_REQUIRE=1` a missing extension hard-fails (R5), otherwise
skips. reedsolo tests self-skip via `pytest.importorskip`.

## 3. Commands and results

```
MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_ecc_decode_contract.py
→ 42 passed, exit 0   (run with --basetemp=/home/node/tmp/opencode/pytest-basetemp-s27;
  the stale /home/node/tmp/pytest-of-root uid-ownership issue documented in
  plans/work-p5-postfix-parity-run-s27.txt affects any pytest run on this host,
  not this test file)
MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest --collect-only -q tests/test_ecc_decode_contract.py
→ 42 tests collected
```

Full parity suite status (8 baseline files + the new contract file, same
`MEMDIO_PARITY_REQUIRE=1` command as `plans/work-p5-postfix-parity-run-s27.txt`
RE-RUN A + new file):

```
5 failed, 143 passed, 1 skipped in 34.81s        (pytest exit 1)
```

- 143 passed vs 101 in the pre-existing baseline (`plans/work-p5-postfix-parity-run-s27.txt`
  run 1b) = **exactly +42** — the new file contributes 42/42 green.
- The 5 failures are the known **pre-existing** `tests/test_rust_loader_optin.py`
  `KeyError: 'memdio_rs._loader'` failures (proven at unmodified HEAD blobs in
  `/home/node/tmp/opencode/c16-head-check`, see
  `plans/work-p5-postfix-parity-run-s27.txt` ROOT CAUSE section). No new failures.

## 4. Notes

- This closes the `tests/test_ecc_decode_contract.py` item of
  `plans/work-p5-c16-postfix-recipe-s27.md` (its "contract test not yet on disk"
  note is now stale); the recipe's post-**commit** verification steps still apply.
- Exception-text non-contract per PARITY.md N2 (L43): tests pin the exception
  **class** (`ValueError`) and the accept/reject stage only.
- C16 remains PENDING overall: the fix and these tests are uncommitted and
  unreviewed; review/approval is the supervisor's call.
