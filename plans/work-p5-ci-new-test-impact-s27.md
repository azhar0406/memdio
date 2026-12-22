# CI new-test impact audit (s27)

Target: `tests/test_ecc_decode_contract.py` (293 L, exists) against
`.github/workflows/parity.yml` (217 L). Read-only; no workflow edits.

## 1. How tests are selected in parity.yml

Selection is **explicit**, not directory-wide. The "Parity pytest" step
(`parity.yml:105-118`) runs:

```
pytest -q tests/test_native_python_byte_parity.py \
         tests/test_codec_parity_matrix.py \
         tests/test_codec_determinism.py \
         tests/test_loader_pipeline_parity.py \
         -k "not test_c6_1mib" \
         --junitxml="$PWD/junit.xml"
```

with `MEMDIO_PARITY_REQUIRE=1` and `MEMDIO_USE_RUST` from the matrix. There is
no `pytest tests/` invocation anywhere in the workflow. The only other pytest
calls are the native-required gate (`:153`, `:171`, `:188`), each pinned to
`tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5`.

## 2. Will the new test be collected?

**No.** `tests/test_ecc_decode_contract.py` is not named in any CI pytest
invocation, so it is not collected or run in CI. It does run when `pytest -q
tests/` is invoked locally (it matches `test_*.py`).

Note: PARITY.md §4 (L149-154) lists it as a claimed test target, and §2 exit
criteria (L183-187) do not name it. So the CI workflow is behind PARITY.md's
claimed set.

## 3. Artifact/result names and matrix cells

- Artifact names are `parity-failure-${{matrix.os}}-py…-rust…` (`:203`) and
  `junit-${{matrix.os}}-py…-rust…` (`:213`); they derive only from the matrix
  (os × python-version × rust, `:31-36`). Adding a test file changes neither.
- No matrix cell is test-specific; the `-k "not test_c6_1mib"` deselect filter
  (`:116`) is the only test-name-dependent element, and it does not match the
  new file.
- `junit.xml` and `pytest-logs/parity-pytest.log` are overwritten per run, not
  keyed by test file.

## 4. Pinned lists/commands that would need updating

Yes, one place: the explicit file list at `parity.yml:112-115`. To run the new
contract test in CI, add `tests/test_ecc_decode_contract.py` to it (keeping the
`-k` filter). Two further cautions from the repo:

- The tolerance guard `test_no_numeric_tolerance_predicates`
  (`tests/test_codec_parity_matrix.py:493-526`) scans only its own file and four
  named siblings; the contract test is not among them, so a tolerance predicate
  there would go undetected.
- The contract test's `native` fixture self-skips without the extension unless
  `MEMDIO_PARITY_REQUIRE=1` (`tests/test_ecc_decode_contract.py:43-44`,
  `tests/_parity_native.py`), which CI sets.

## Verdict

Not collected in CI today; explicit selection means adding it requires a one-line
edit to `parity.yml:112-115`. No artifact names or matrix cells are affected.
