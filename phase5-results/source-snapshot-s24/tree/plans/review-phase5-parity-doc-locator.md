# REVIEW — Item 2: PARITY.md + tests/_parity_native.py (consolidated)

Date: 2026-12-12. Read-only review against matrix S1–S7/N1–N5 and the H1b locator contract.

## Verdict: APPROVED

### PARITY.md
- **S1–S7 present** (§1.2): S1 header `<4sBII`, S2 zlib level-6, S3 CRC32, S4 RS(255,223),
  S5 MC3M frame/slots, S6 encode-side signal (sin+Hann+normalize), S7 ECC correction ≤16.
- **N1–N5 present** (§1.3): N1 decode FFT, N2 reject semantics, N3 loader opt-in,
  N4 throughput, N5 `_PyMC` DSP-only. Each carries file:line authority + reason.
- **Four exact test filenames** (§4 "Claimed Test Targets"): test_native_python_byte_parity.py,
  test_codec_determinism.py, test_codec_parity_matrix.py, test_loader_pipeline_parity.py —
  exactly four, no extras, set-equal to the H6 explicit set.
- **Zero approximate wording** (grep "approx" = 0). The word "tolerance" appears only in
  negations ("no tolerance predicates", "zero tolerance", "no tolerance-based …");
  L143 explicitly supersedes the historical tolerance language. No tolerance acceptance.
- **Golden drift rule** (§2.2): `--check` fails on drift; regeneration to make a host pass
  is "prohibited".
- **decisions.md pointer** (§5.1): all exceptions/waivers recorded there; "no tolerance-based
  parity category".

### tests/_parity_native.py (locator contract)
- **MEMDIO_PARITY_REQUIRE truth table** via `parity_required()` =
  `os.environ.get(...).strip().lower() in _TRUTHY` where `_TRUTHY = ("1","true","yes","on")`:
  unset→F, "0"→F, "1"→T, "true"→T, "yes"→T, "on"→T, "foo"→F — exact match to the required set.
- **require_native hard-fail**: flag set → raises `NativeExtensionRequired` (never skips);
  flag unset → `pytest.skip`; any other exception (broken wheel `ImportError`, missing
  bindings `RuntimeError`) always propagates. Pinned by tests/test_parity_native_locator.py
  (11 passed).
- **Candidate order** (`_iter_candidates`): repo `.venv` site-packages → uv site-packages →
  `target/wheels/*/`; newest-mtime wins in `find_extension`; stale pre-rename `memdio_rs`
  .so intentionally excluded.

No blocking items. Both files are internally consistent and match the matrix + ruling B
(per-surface exact assertions, zero tolerance) and the locator contract.
