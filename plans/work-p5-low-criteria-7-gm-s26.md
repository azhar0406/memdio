# P5-LOW-CRITERIA-7-GM-S26 — Exact Text of Criterion 7

## Task
Print criterion 7 exact text from `plans/phase5-exit-criteria.md` with line number.
Read-only task; only this report file was written.

## Source
- File: `plans/phase5-exit-criteria.md`
- `wc -l` = 29; raw `splitlines()` = 30 entries (includes empty trailing element after final newline)
- Branch `phase5-parity`, HEAD `e1b9066` (per session state)

## Locating criterion 7
Criterion 7 is anchored by the marker `^7\.` at line 11 (grep -n output: `11:7. **Opt-out/fallback leg preserves parity.** ...`).
Line 11 is the only line beginning with `7.`.

## Criterion 7 (exact text)
Line 11 (1-based), exactly 197 bytes excluding trailing newline / 198 bytes including it, pure ASCII (all bytes < 128):

```text
7. **Opt-out/fallback leg preserves parity.** Proof: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exits 0. **Local-only.**
```

- Byte count: 197 B excluded (`b'7. **Opt-out/fallback leg preserves parity.** Proof: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exits 0. **Local-only.**'`)
- Sha256: `dca7a0f62bce364b6accd78e17bf3986694b7c1c2767681da0fedf1611e6d79d` (excluded) / `9fe5b35db1aab3bcb97b915ea8af232b0ef6a32f9e9fa0aff4bb08376a0df807` (included)
- Non-ASCII bytes: none

## Neighboring lines
- Line 10 (line before criterion 7): criterion 6 — `6. **Loader contract passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0. **Local-only.**` (135 B excluded)
- Line 12 (line after criterion 7): criterion 8 — `8. **Native-required gate fails when native extension is absent.** Proof: run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run. **Local-only.**` (292 B excluded)

## Method
1. `grep -n "^7\." plans/phase5-exit-criteria.md` → `11:7. **Opt-out/fallback leg preserves parity.** ...`
2. Python `splitlines()` index 10 (0-based) = line 11; byte count and ASCII check applied
3. Neighbors read via `sed -n '10,12p'` / `python3` to confirm L10/L12 are criteria 6 and 8
4. Sha256 computed over the exact byte slice (excluded and included)

## Notes
- This is an existence/metadata/line-content check, not criterion certification.
- No source edits, no git mutations, no benchmarks performed.
