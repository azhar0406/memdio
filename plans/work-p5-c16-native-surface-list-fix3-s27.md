# P5-C16-NATIVE-SURFACE-LIST-FIX3-S27 — Native surface enumeration, third fix pass

**Task:** apply the three required changes from
`plans/review-work-p5-c16-native-surface-list-fix2-s27.md` (CHANGES_REQUESTED).
**Mode:** READ-ONLY. Only this report was written; no source, plan, decision or evidence file
edited; no Git mutation; no benchmark. Live `.venv/bin/python` `dir()` probes re-run in this
session at `/home/node/work/memdio`, branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (capture 2026-12-18).

Live probe output this session (verbatim summary line):

```
counts native=36 fallback=53 shared=13 native-only=23 fallback-only=40
memdio non-dunder: 0 []
NATIVE_ONLY EXACT-MATCH vs review list: True
fallback-only split public=17 internal=23
'memdio_rs' in dir(memdio_rs): False
'memdio_rs_native' in dir(memdio_rs): False
```

Reproduced live: native **36** / fallback **53** / shared **13** / native-only **23** /
fallback-only 40 (non-dunder predicate `not (a.startswith('__') and a.endswith('__'))`).
Surfaces probed: native = installed package `.venv/lib/python3.11/site-packages/memdio_rs_native/__init__.py`;
fallback = working-tree `memdio_rs/__init__.py` (pure-Python backend active; extension not
imported into it, so `'memdio_rs_native' in dir(memdio_rs)` is `False`).

## 1. RC2 — corrected, executable §1 probe (counts unchanged)

The fix2 §1 probe (`plans/work-p5-c16-native-surface-list-fix2-s27.md:9`) iterated `a` but
tested undefined `name` (`NameError` when run). Corrected form, used for every count below and
identical to fix2's own executable probes at `:134`/`:139`:

```python
import memdio_rs, memdio_rs_native
nd = lambda mod: sorted(a for a in dir(mod) if not (a.startswith('__') and a.endswith('__')))
native = nd(memdio_rs_native)          # 36
fb     = nd(memdio_rs)                 # 53
shared      = set(native) & set(fb)    # 13
native_only = set(native) - set(fb)    # 23
fallback_only = set(fb) - set(native)  # 40
```

`memdio` itself probes to **0** non-dunder attributes (Namespace-only). Arithmetic holds:
`13 + 23 = 36`, `13 + 40 = 53`, `17 + 23 = 40` (fallback-only = 17 public + 23 single-underscore
internals; the fix2 §2 split matched the review exactly and stands unchanged).

## 2. RC1 — restored native-only enumeration (23 names) with real export provenance

The live native-only set is exactly the verified enumeration at
`plans/work-p5-c16-native-surface-list-s27.md:27-41`; this session's probe printed
`NATIVE_ONLY EXACT-MATCH vs review list: True`. Binding provenance is the actual
`#[pymodule]` block `memdio-rs/src/lib.rs:686-733` (fn signature `:686-687`, exports
`:688-732`, `Ok(())` `:733`) — export lines, not Rust declaration sites:

| # | Name | Bound at `memdio-rs/src/lib.rs` | Binding form |
|---|---|---|---|
| 1 | `DecodeError` | `:688` | `m.add_class::<DecodeError>()` |
| 2 | `zlib_compress_py` | `:689` | `m.add_function(wrap_pyfunction!…)` |
| 3 | `zlib_decompress_py` | `:690` | `m.add_function(wrap_pyfunction!…)` |
| 4 | `crc32_py` | `:691` | `m.add_function(wrap_pyfunction!…)` |
| 5 | `encode_py` | `:692` | `m.add_function(wrap_pyfunction!…)` |
| 6 | `decode_py` | `:693` | `m.add_function(wrap_pyfunction!…)` |
| 7 | `ecc_encode_py` | `:694` | `m.add_function(wrap_pyfunction!…)` |
| 8 | `ecc_decode_py` | `:695` | `m.add_function(wrap_pyfunction!…)` |
| 9 | `mc3m_encode_py` | `:712` | `m.add_function(wrap_pyfunction!…)` |
| 10 | `mc3m_decode_py` | `:713` | `m.add_function(wrap_pyfunction!…)` |
| 11 | `encode_to_signal_py` | `:717` | `m.add_function(wrap_pyfunction!…)` |
| 12 | `decode_from_signal_py` | `:718` | `m.add_function(wrap_pyfunction!…)` |
| 13 | `dsp_encode_py` | `:720` | `m.add_function(wrap_pyfunction!…)` |
| 14 | `dsp_decode_py` | `:721` | `m.add_function(wrap_pyfunction!…)` |
| 15 | `dsp_sample_rate` | `:722` | `m.add_function(wrap_pyfunction!…)` |
| 16 | `dsp_segment_length_py` | `:723` | `m.add_function(wrap_pyfunction!…)` |
| 17 | `DSP_SAMPLE_RATE` | `:724` | `m.add("DSP_SAMPLE_RATE", …)` |
| 18 | `DSP_SEGMENT_LENGTH` | `:725` | `m.add("DSP_SEGMENT_LENGTH", dsp_segment_length())` |
| 19 | `MultiChannelEncoder` | `:726` | `m.add_class::<MultiChannelEncoder>()` |
| 20 | `MC3M_MAGIC` | `:727` | `m.add("MC3M_MAGIC", …)` |
| 21 | `MC3M_VERSION` | `:728` | `m.add("MC3M_VERSION", …)` |
| 22 | `MC3M_HEADER_SIZE` | `:729` | `m.add("MC3M_HEADER_SIZE", …)` |
| 23 | `memdio_rs_native` | not a `#[pymodule]` export | import-bound submodule attribute: the installed `memdio_rs_native/__init__.py` does `from .memdio_rs_native import *`, so the compiled submodule binds its own name on the package; live probe `'memdio_rs_native' in dir(memdio_rs) → False` confirms it is fallback-absent, hence native-only |

22 names are export lines inside `lib.rs:686-733`; the 23rd (`memdio_rs_native`) is the
extension submodule attribute, consistent with `plans/work-p5-c16-native-surface-list-s27.md:39`
and its "all 23 accounted for" conclusion at `:41`.

**What fix2's §3 list actually contained** (`plans/work-p5-c16-native-surface-list-fix2-s27.md:40-68`):
23 unique names, **zero** of them native-only — the 13 shared names (already listed at `:88`),
3 fallback-only names (`HEADER_FORMAT`, `HEADER_VERSION`, `zlib` — present in `dir(memdio_rs)`),
and 7 Rust-internal names absent from both Python surfaces (`ReedSolomonECC`, `CodecError`,
`encode_bytes`, `decode_bytes`, `decode_bytes_with_header`, `Gf`, `dsp_segment_length`,
correctly catalogued in fix2's own §7 at `:117-123`). The cited line numbers were Rust
declaration sites, not the `m.add*` export lines; §3 is superseded by the table above.

## 3. RC3 — old 41-count explanation: retracted, not substantiated

The claim that the old fallback-only count of 41 came from "inclusion of `memdio_rs` itself"
(`plans/work-p5-c16-native-surface-list-fix2-s27.md:81`, already flagged in the preceding
review) fails live verification, re-run this session: `'memdio_rs' in dir(memdio_rs)` is
**False** — no such self-attribute exists on the fallback surface. The explanation is therefore
**removed**: the 41 figure stands recorded as an artifact of the superseded report whose delta
to the live 40 is not reproducible on the current surface, and no replacement cause is asserted
(none is probe-evidenced). Retained and re-verified arithmetic: fallback-only 40 = 17 public +
23 internal, `13 + 40 = 53`, `13 + 23 = 36`.

## 4. Verification record

* Probe interpreter: `.venv/bin/python` (Python 3.11) from the repo root, fallback backend
  active; native package resolved to `.venv/lib/python3.11/site-packages/memdio_rs_native/`.
* Counts: native 36, fallback 53, `memdio` 0, shared 13, native-only 23, fallback-only 40 —
  all reproduced, matching the review's fresh probes.
* Shared 13 (re-probed live, loader contract intact): `HEADER_MAGIC`, `HEADER_SIZE`,
  `SAMPLE_RATE`, `SEGMENT_LENGTH`, `crc32`, `decode`, `ecc_decode`, `ecc_encode`, `encode`,
  `extension_version`, `header_magic`, `zlib_compress`, `zlib_decompress`.
* `git status` tracked set unchanged before/after this report; probe run touched only gitignored
  `__pycache__`. No git mutation. C16 remains PENDING overall (uncommitted; review is the
  supervisor's call).
