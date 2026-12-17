# REVIEW B4 — tests/test_loader_pipeline_parity.py (author 34abcdf8)

Date: 2026-12-12. Read-only review against `plans/phase5-parity-test-matrix.md`
P5-E and `decisions.md` ruling B + OQ-2/OQ-3 vote (v1797096661 → A: authorize H7+H8).

## Verdict: APPROVED (test file correct and complete; 1 row red for the right reason)

The file correctly implements the P5-E loader contract: all seven
`MEMDIO_USE_RUST` cases (unset/0/1/true/yes/on/foo), structural
`backend()`/`using_rust()`/`fallback_reason()`, golden framed-byte parity, and
per-case subprocess isolation with no env leakage and no skip path.

## Run result (real output)
```
$ MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py
.......F...                                                              [100%]
FAILED tests/test_loader_pipeline_parity.py::test_framed_bytes_match_golden_for_every_case_and_payload
1 failed, 10 passed in 11.76s
```
Failure detail (case `1`, text `"x"*500`):
```
case frame header: 4d454d33 0236 000000 357c5f69...   (body_len 0x36 = 54)
golden      header: 4d454d33 022e 000000 30acd6...     (body_len 0x2e = 46)
```
Body length differs by 8 bytes because the **native zlib output differs from
CPython zlib level-6**. This is the OQ-2/H7 gap, not a test defect.

## Root cause of the red row (product gap, not a test bug)
`memdio-rs/src/lib.rs::zlib_compress` uses `flate2::ZlibEncoder` with
`Compression::default()` (level 6) — but flate2's DEFLATE backend produces
different bytes than CPython's `zlib.compress(..., 6)` at the same level
("x"*500 → native 22 B vs Python 14 B). The golden reference is the
pure-Python `memdio_rs.zlib_compress` (= `zlib.compress(level=6)`), the wire
authority. H7 ("Cargo.toml zlib-compatible backend", authorized by vote
v1797096661 option A) must swap flate2's backend to a CPython-zlib-compatible
one (e.g. `flate2` + `zlib` feature / `libz-sys` / `zlib-rs`) so the framed
bytes are byte-identical. Until H7 lands, `test_framed_bytes_match_golden_for_every_case_and_payload`
is red *for the right reason* (it is detecting exactly the byte-parity
divergence it is meant to enforce). The 10 structural/leak tests are green.

## Contract coverage (all satisfied)
- 7 opt-in values via `_CASES` (unset→None, 0, 1, true, yes, on, foo). ✓
- Structural: `backend() ∈ {"rust","python-fallback"}`, `using_rust()` bool
  consistent with backend, `fallback_reason()` None iff rust else non-empty str. ✓
- Golden framed-byte parity (N3): active backend primitives reproduce the
  pure-Python golden frame. ✓ (correctly red until H7, above)
- No env leakage: `_clean_env` strips controlled keys; parent-pollution and
  subprocess-inheritance tests both pass. ✓
- No skip path: no `pytest.skip`; probe failures are asserted (rc==0, ok==True). ✓

## Non-blocking notes (do not block; record for later)
1. `_CASE_PROBE` hardcodes the header version as the literal `2` instead of a
   `HEADER_VERSION` symbol. The loader does not re-export `HEADER_VERSION`
   (only `HEADER_MAGIC`/`HEADER_SIZE`/etc.), so the case probe cannot reference
   it; the golden probe uses `ref.HEADER_VERSION`. If the version ever bumps,
   the case probe would silently emit v2 while the golden emits the new version.
   Recommend re-exporting `HEADER_VERSION` from `memdio_rs._loader` and using it
   in both probes.
2. Unlike R3's `test_mem3_signal_normalization_pinned`, this file has no
   docstring/comment marking the framed-byte row as "red until H7". Add one so
   the pre-H7 red state is self-documenting (matches the exit-criteria pattern).

Neither note is blocking: the test is correct, complete, and its single red row
is the correct enforcement of the byte-parity contract against the not-yet-landed
H7 zlib backend.
