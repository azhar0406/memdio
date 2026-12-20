# Review — C16 native surface list (s27)

**Verdict: CHANGES_REQUESTED**

Reviewed: `plans/work-p5-c16-native-surface-list-s27.md` (read-only enumeration of the
`memdio_rs_native`, `memdio_rs` and `memdio` surfaces). Counts for native and shared and
the loader-contract conclusion reproduce. One count is internally inconsistent.

## Required changes

1. **Fallback-only is 40, not 41 (with the stated method).** §1 reports
   `fallback-only: 41` and §4 lists 41 names, but the list starts with `memdio_rs`
   (line 45: "Pure-Python internals …" is followed by `_GF_EXP` etc.), i.e. it counts the
   module's own name `memdio_rs`, which is not a `dir()` attribute of the module.
   Live, excluding dunders: shared 13, native-only 23, fallback-only **40** (fallback total
   = 53 = 13 + 40). The only way to get 41 is to include `__version__` (a dunder) or the
   module name. State the method (non-dunder attributes) and use 40, or say explicitly that
   `__version__` is included as a 41st name. The line `13 + 41 = 53` at §6 is then wrong
   (13 + 41 = 54); with 40 it is correct.

## Verified

- `memdio_rs_native` has 36 non-dunder names = 13 shared + 23 native-only; each native-only
  name is declared at `lib.rs:688-729` (`m.add*` calls), and no native name is undeclared.
  `memdio`/`memdio.core` are namespace-only (`memdio/__init__.py` has only `__version__`,
  `memdio/core/__init__.py` is empty).
- The 13 shared names are exactly `memdio_rs/_loader.py:56-70`/`:88-100`, so the loader
  contract holds on both backends.
- §5 Rust-internal list (`ReedSolomonECC:109`, `CodecError:204`, `encode_bytes:349`,
  `decode_bytes:387`, `decode_bytes_with_header:541`, `Gf` multichannel.rs:69,
  `dsp_segment_length` dsp.rs:54) is correct and absent from both Python surfaces.
