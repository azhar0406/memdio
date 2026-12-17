# Review — Phase 5 test mapping refresh (developer 252f3df8)

**Verdict: APPROVED**

**Branch:** `phase5-parity` · **File reviewed:** `plans/phase5-test-mapping.md`
(uncommitted refresh, +67/−191 lines)

## Task

Refresh `plans/phase5-test-mapping.md` against the current `tests/` and
`memdio-rs/tests/` trees; remove stale snapshot outcomes and pending-file
claims; verify all mapped test paths exist.

## Checks performed

### 1. Mapped paths exist

All 15 distinct file paths cited in the mapping were resolved against the
working tree. Every one exists:

- `tests/test_native_python_byte_parity.py` ✓
- `tests/test_codec_determinism.py` ✓
- `tests/test_codec_parity_matrix.py` ✓
- `tests/test_loader_pipeline_parity.py` ✓
- `tests/test_parity_native_locator.py` ✓
- `tests/test_rust_dsp_cross_language.py` ✓
- `tests/_parity_native.py` (cited as `::require_native`) ✓
- `tests/parity_vectors/codec_vectors.json` ✓
- `tests/parity_vectors/signals.bin` ✓
- `memdio-rs/tests/byte_parity.rs` ✓
- `memdio-rs/tests/codec_roundtrip.rs` ✓
- `memdio-rs/tests/dsp_parity_and_ecc.rs` ✓
- `memdio-rs/tests/dsp_roundtrip.rs` ✓
- `memdio-rs/tests/gen_parity_goldens.py` ✓
- `memdio-rs/tests/parity_goldens.rs` ✓

No missing paths. No phantom files cited.

### 2. Python test function names

Every `test_*` name cited in the mapping tables was grepped against its
claimed owning file with `def <name>(`. All resolved:

- 11 names in `test_native_python_byte_parity.py` — all found.
- 4 names in `test_codec_determinism.py` — all found.
- P-C01–P-C08 (`test_p_c01_c0_empty` … `test_p_c08_c6_1mib`) plus
  `test_mc3m_framing_byte_identical`, `test_mem3_signal_normalization_pinned`,
  `test_no_numeric_tolerance_predicates` in `test_codec_parity_matrix.py` — all found.
- 11 names in `test_loader_pipeline_parity.py` — all found.
- 4 names in `test_parity_native_locator.py` — all found.
- 14 names in `test_rust_dsp_cross_language.py` — all found.

### 3. Rust test function names

Cited `byte_parity.rs::s2_zlib_streams_match_goldens`,
`::s4_rs_encoding_matches_goldens_for_zlib_outputs`,
`::crc32_computed_correctly_for_test_payloads`, and
`codec_roundtrip.rs::crc32_matches_python_empty_and_text` — all found as `fn`.
The five `codec_roundtrip.rs` functions listed on line 44
(`full_pipeline_roundtrip`, `crc32_matches_python_empty_and_text`,
`zlib_roundtrip`, `ecc_roundtrip_chunked`, `header_size_constant`) and
`dsp_roundtrip.rs::rust_encode_decode_roundtrip` — all found.

### 4. Golden vector count

The mapping states "46 generated vectors". `codec_vectors.json` contains
exactly 46 entries in `vectors`. The two `SIGNAL_REF` vectors are `C1_B00`
and `C1_BFF`, consistent with the "small C1 byte vectors only" claim.

### 5. Stale-outcome removal

The diff removes 191 lines of prior snapshot content (pass/fail counts,
pending-file claims, outcome tables) and replaces them with 67 lines that
describe coverage roles without asserting run-specific results. The closing
"Current scope note" explicitly states outcomes are not asserted and CI
status must be read from recorded workflow runs. This matches the task's
stale-removal objective.

### 6. Scope of change

`git status` shows only `plans/phase5-test-mapping.md` modified by this task
(plus unrelated pre-existing changes to `status.md` and test files not
touched by this task). The developer's claim "no other files changed by
this task" is consistent with the diff.

## Blockers

None.

## Notes (non-blocking)

- The mapping cites `dsp_parity_and_ecc.rs` and `dsp_roundtrip.rs` with
  prose descriptions rather than enumerated function names (lines 45–46).
  This is acceptable for a mapping doc; the files exist and the descriptions
  are accurate to their contents.
- Line 17 notes the `1e-10` in DSP parabolic interpolation is a divide-by-zero
  guard, not a byte-parity tolerance. This is consistent with
  `test_no_numeric_tolerance_predicates` scoping (criterion 9).

## Conclusion

The refresh is accurate, complete, and consistent with the current tree. No
stale claims remain. Approving.
