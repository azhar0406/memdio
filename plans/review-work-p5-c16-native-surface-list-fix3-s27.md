# Review — P5 C16 native surface list fix3 (s27)

**Verdict: APPROVED**

Reviewed `plans/work-p5-c16-native-surface-list-fix3-s27.md` against live probes. Read-only review; no other file modified.

## Live evidence (this session, `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`, branch `phase5-parity`)

Re-ran the probe with `.venv/bin/python` and the non-dunder predicate `not (a.startswith('__') and a.endswith('__'))`:

```
counts native=36 fallback=53 shared=13 native-only=23 fallback-only=40
memdio non-dunder: 0
fallback-only split public=17 internal=23
'memdio_rs' in dir(memdio_rs): False
'memdio_rs_native' in dir(memdio_rs): False
```

All claimed counts at `plans/work-p5-c16-native-surface-list-fix3-s27.md:13-22` and `:43-45` reproduced exactly (36/53/13/23/40, memdio 0, split 17+23).

## Native-only names and provenance

Live native-only set (23) matches `:49-83` exactly:
`DSP_SAMPLE_RATE, DSP_SEGMENT_LENGTH, DecodeError, MC3M_HEADER_SIZE, MC3M_MAGIC, MC3M_VERSION, MultiChannelEncoder, crc32_py, decode_from_signal_py, decode_py, dsp_decode_py, dsp_encode_py, dsp_sample_rate, dsp_segment_length_py, ecc_decode_py, ecc_encode_py, encode_py, encode_to_signal_py, mc3m_decode_py, mc3m_encode_py, memdio_rs_native, zlib_compress_py, zlib_decompress_py`

Anchors verified against `memdio-rs/src/lib.rs:686-733`: `#[pymodule]`/fn at `:686-687`, exports at `:688-732`, `Ok(())` at `:733`. Each table row's line matches the export: e.g. `DecodeError :688` (`m.add_class`), `zlib_compress_py :689`, `mc3m_encode_py :712`, `dsp_sample_rate :722`, `DSP_SAMPLE_RATE :724`, `MultiChannelEncoder :726`, `MC3M_HEADER_SIZE :729`. The 23rd name `memdio_rs_native` is correctly the import-bound submodule attribute: the installed `memdio_rs_native/__init__.py` does `from .memdio_rs_native import *`, and it is fallback-absent.

## Executable probe

The §1 probe (`:33-41`) is executable as written and returns `36 53 13 23 40` (verified by running it verbatim). The fix2 bug (`name` vs `a` at fix2 `:9`) is gone.

## Every CHANGES_REQUESTED item from fix2 review resolved

1. **RC1 native-only enumeration + provenance** (fix2 review `:9`): resolved. §2 (`:47-91`) restores the verified 23-name set and uses real `m.add*` export lines, not Rust declaration sites. Old §3 contents (shared 13, fallback-only `HEADER_FORMAT`/`HEADER_VERSION`/`zlib`, Rust-internal 7) are explicitly acknowledged and superseded at `:85-91`.
2. **RC2 executable §1 probe** (fix2 review `:11`): resolved. Probe at `:33-41` runs cleanly (see above).
3. **RC3 old-41 explanation** (fix2 review `:13`): resolved. §3 (`:93-102`) retracts the "inclusion of `memdio_rs` itself" claim, backed by live `'memdio_rs' in dir(memdio_rs) == False`, and asserts no unproven replacement cause. The verified 40/53 arithmetic is retained.

Minor, non-blocking: `plans/work-p5-c16-native-surface-list-s27.md:41` still says "All 23 are accounted for by `lib.rs:688-729`" while the fix3 report correctly widens the range to `:688-732` for the export block; the fix3 report's range is the accurate one.

Note: working tree has unrelated pre-existing modifications (e.g. `PARITY.md`, `decisions.md`); this review touched none of them.
