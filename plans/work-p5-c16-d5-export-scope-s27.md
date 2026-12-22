# P5 C16 D5 — export-scope evidence (`encode_to_signal_py`, `mc3m_bytes_to_slots`, `mc3m_slots_to_bytes`)

Status: read-only evidence report (S27). No source, test or evidence files were edited; no
build and no git mutation was performed. Working tree inspected at `e1b9066` plus the
uncommitted (additive, ECC-only) diff to `memdio_rs/__init__.py`.

## 1. Question

The C16 evidence review heads D5 as: *"PyO3 exports (`encode_to_signal_py`,
`mc3m_bytes_to_slots`, `mc3m_slots_to_bytes`) not present in the Python fallback"*
(`plans/work-p5-c16-manual-review-s24.md:31`; same wording at
`plans/work-p5-c16-approval-status-s26.md:79`). Determine, from code, whether each name is a
PyO3 export or a Rust-internal helper, whether it is reachable from the shipped public Python
API (`memdio_rs`, `memdio_rs_native`, `memdio.core`), and whether the asymmetry is a shipped
divergence.

## 2. Registration evidence (Rust side)

| Name | Rust definition | PyO3 annotation | Registered in `#[pymodule]` | Python-visible? |
|---|---|---|---|---|
| `encode_to_signal_py` | `memdio-rs/src/lib.rs:669-672` (calls `encode_to_signal`, `lib.rs:81-84`) | `#[pyfunction]` at `lib.rs:669` | `lib.rs:717` (`wrap_pyfunction!`) | **Yes** in `memdio_rs_native` |
| `decode_from_signal_py` | `lib.rs:677-680` (calls `decode_from_signal`, `lib.rs:90-93`) | `#[pyfunction]` at `lib.rs:677` | `lib.rs:718` | **Yes** in `memdio_rs_native` |
| `mc3m_bytes_to_slots` | `memdio-rs/src/multichannel.rs:582` (`pub fn`, returns `Vec<[u8; 4]>`) | none | **absent** from `lib.rs:688-733` | **No** — not in any Python module |
| `mc3m_slots_to_bytes` | `multichannel.rs:600` (`pub fn`) | none | **absent** from `lib.rs:688-733` | **No** — not in any Python module |

Supporting facts:

- The module entry point is `#[pymodule] fn memdio_rs_native` (`memdio-rs/src/lib.rs:686-687`),
  matching `[lib] name = "memdio_rs_native"`, `crate-type = ["cdylib", "rlib"]`
  (`memdio-rs/Cargo.toml:14-15`).
- `multichannel.rs` contains **zero** `#[pyfunction]`/`wrap_pyfunction` occurrences
  (`grep -c pyfunction memdio-rs/src/multichannel.rs` → `0`). The only Python bindings for that
  module are the wrappers defined in `lib.rs:781-789` (`mc3m_encode_py`, `mc3m_decode_py`).
- The two slot helpers reach the crate root only as Rust API:
  `pub use multichannel::{ mc3m_bytes_to_slots, …, mc3m_slots_to_bytes, … }`
  (`lib.rs:41-45`). A `pub use` of a `pub fn` is a Rust re-export, not a PyO3 registration; the
  Python conversion machinery (`wrap_pyfunction!`) never sees them.
- `mc3m_encode_py` / `mc3m_decode_py` are PyO3 exports (`lib.rs:712-713`, defs `lib.rs:781-789`)
  and, like `encode_to_signal_py`, are native-only.

## 3. Consumer evidence (who actually uses each name)

### 3.1 `mc3m_bytes_to_slots` / `mc3m_slots_to_bytes` — Rust-internal

Used inside the crate by the DSP layer and by Rust unit tests, and by Rust integration tests:

- `memdio-rs/src/dsp.rs:35` (`use crate::multichannel::mc3m_bytes_to_slots;`), call at
  `dsp.rs:244`; also referenced in the DSP segment-count path `dsp.rs:438`.
- `memdio-rs/src/multichannel.rs:726-736` (crate unit test: slot split + header reassembly).
- `memdio-rs/tests/byte_parity.rs:24` (import) and `:546`, `:554` (S5 MC3M-slot golden
  assertions).
- `memdio-rs/tests/dsp_parity_and_ecc.rs:14` (import), `:50`, `:132` (Rust-vs-Rust DSP parity).

No Python file calls them. The only Python mention is a docstring in the golden generator that
*re-implements* the packing (`memdio-rs/tests/gen_parity_goldens.py:177-186`, name cited at
`:180`); it does not import the extension.

Python authority for the same bit-packing lives in private methods, not module-level API:
`MultiChannelEncoder._bytes_to_slots` (`memdio/core/multichannel.py:161`) and
`_slots_to_bytes` (`:180`), used at `:191`, `:292`, `:296`. They are underscore-private
instance methods; the module defines no module-level slot functions. `PARITY.md:16` maps the
Rust helpers to exactly those Python private methods, and `PARITY.md:32` (S5) names the Python
authority as `multichannel.py` L159-184 — i.e. the parity target is the class internals, not a
binding.

### 3.2 `encode_to_signal_py` / `decode_from_signal_py` — native export consumed by harness only

- Cross-language harness: `tests/test_rust_dsp_cross_language.py:395-397` ("Rust uses the newly
  exposed `encode_to_signal_py`/`decode_from_signal_py`"), uses at `:443`, `:464`, `:490`,
  `:507`, `:516`, `:518`, binding assertion at `:529-535`. That module's docstring explains it
  loads the compiled `.so` directly "because the project's `memdio_rs` Python package shadows
  the compiled `.so` … which is why the native extension was moved to the distinct
  `memdio_rs_native` package" (`tests/test_rust_dsp_cross_language.py:15-17`).
- Parity gate attribute list: `tests/_parity_native.py:50-64` (`CODEC_ATTRS` includes
  `encode_to_signal_py`, `decode_from_signal_py`).
- Benchmark harness: `memdio-rs/bench/run_bench.py:375-393` requires the pair and refuses to
  measure the storage codec under a Rust label unless the binding's module is
  `memdio_rs_native`.
- No shipped module imports them: `memdio/` contains no reference to `memdio_rs`,
  `memdio_rs_native`, `_loader` or `MEMDIO_USE_RUST` other than a comment
  (`memdio/core/encoder.py:240`). The production encode/decode path uses the Python class
  directly: `memdio/core/storage.py:436-437` (encode) and `:510-511` (decode).

### 3.3 Loader contract (the only Python-side consumer of the extension)

`memdio_rs/_loader.py:56-70` imports exactly `HEADER_MAGIC, HEADER_SIZE, SEGMENT_LENGTH,
SAMPLE_RATE, crc32, decode, ecc_decode, ecc_encode, extension_version, header_magic, encode,
zlib_compress, zlib_decompress`; the fallback branch binds the same list
(`_loader.py:88-100`). There is no `__getattr__` passthrough in `_loader.py` or in
`memdio_rs/__init__.py` (`grep __getattr__ __all__` → no match), so no additional native name
leaks into `memdio_rs` or `memdio_rs._loader`.

## 4. Reachability from the shipped public Python API

Live check, no build: the in-tree artifact `memdio-rs/target/debug/libmemdio_rs_native.so`
(mtime 2026-12-17 07:47, newer than `lib.rs`/`multichannel.rs` at 04:34) was loaded with
CPython 3.11 through `importlib.util.spec_from_file_location`.

Native module surface observed:

```
encode_to_signal_py True    decode_from_signal_py True
mc3m_bytes_to_slots False   mc3m_slots_to_bytes False
(mc3m_encode_py True, dsp_encode_py True, MultiChannelEncoder True, encode True)
```

Pure-Python `memdio_rs` surface observed (`.venv/bin/python`):

```
encode_to_signal_py False   decode_from_signal_py False
mc3m_bytes_to_slots False   mc3m_slots_to_bytes False
(mc3m_encode_py False, dsp_encode_py False, MultiChannelEncoder False, encode/decode True)
```

`memdio_rs_native` is not installed on this host (`importlib.util.find_spec` → `None`), so the
live native probe is the in-tree cdylib, not a site-packages wheel; that is the only evidence
limit here (no wheel build was run).

| Target | `encode_to_signal_py` | `mc3m_bytes_to_slots` | `mc3m_slots_to_bytes` |
|---|---|---|---|
| `memdio_rs` (shipped fallback package, `pyproject.toml:63-64`) | No (fallback public API list, `memdio_rs/__init__.py:11-25`) | No | No |
| `memdio_rs._loader` (opt-in loader) | No (`_loader.py:56-70`, `:88-100`) | No | No |
| `memdio_rs_native` (separate opt-in artifact, `Cargo.toml:14`, `lib.rs:686`) | **Yes** (`lib.rs:669`, `:717`) | No | No |
| `memdio.core` (production) | No such name; private `_bytes_to_slots`/`_slots_to_bytes` only (`multichannel.py:161,180`) | No | No |
| Rust crate API | n/a (internal `encode_to_signal`, `lib.rs:81`) | `pub fn`, `multichannel.rs:582` | `pub fn`, `multichannel.rs:600` |

Only the fallback package is part of the shipped wheel: `[tool.hatch.build.targets.wheel]
packages = ["memdio", "memdio_rs"]` (`pyproject.toml:63-64`); the native module is built
separately with maturin (`memdio-rs/README.md:31-35`) and is opt-in behind `MEMDIO_USE_RUST`
(`memdio_rs/_loader.py:24`).

## 5. Is the asymmetry a shipped divergence?

No shipped code path requires the names:

- `memdio` never imports the extension or the loader (§3.2), so no production call site can miss
  them.
- The loader's contract is the fixed list of §3.3; the fallback implements that list plus its
  own MEM3 codec, which is what the self-check exercises (`_loader.py:77`).
- The fallback's documented public API is explicit and excludes all three names
  (`memdio_rs/__init__.py:11-25`), and there is no `__all__`/`__getattr__` widening it.
- The Phase 5 exit criteria contain no export-surface parity requirement; criterion 7 is only
  "opt-out/fallback leg preserves parity", proven by
  `tests/test_codec_parity_matrix.py` + `tests/test_codec_determinism.py`
  (`plans/phase5-exit-criteria.md:11`). Those tests compare the fallback codec
  (`memdio_rs.zlib_compress/ecc_encode/crc32/encode`, e.g.
  `tests/test_codec_parity_matrix.py:254-265`, `:474-486`) and assert native presence from
  `CODEC_ATTRS` only (`tests/_parity_native.py:50-64`); nothing asserts fallback == native for
  the three names.
- `decisions.md` has no export-scope entry (only an unrelated macOS collation mention at
  `decisions.md:9`).

The only genuine defect found is **documentation over-claim**, and it is plausibly the origin of
the D5 wording: `memdio-rs/README.md:12-13` still says the PyO3 module is named `memdio_rs`
(stale pre-rename; the real name is `memdio_rs_native`, `Cargo.toml:14`, `lib.rs:686`), `:33`
says the wheel is `memdio_rs-*.whl`, and `:18` ("Same public API as the Rust extension") plus
`memdio_rs/__init__.py:8` ("exposes the same function names and constants") assert a surface
equality that the code does not have: the native module is a strict superset
(`mc3m_*`, `dsp_*`, `encode_to_signal_py`, `decode_from_signal_py`, `MultiChannelEncoder`,
`MC3M_*`, `DSP_*`, plus `*_py` aliases, `lib.rs:688-733`). Read literally against those README
lines, D5 looks like a divergence; read against the loader contract and the shipped wheel, it is
not.

## 6. Correction to the D5 heading

The D5 heading calls all three names "PyO3 exports". That is accurate only for
`encode_to_signal_py` (and `decode_from_signal_py`). `mc3m_bytes_to_slots` and
`mc3m_slots_to_bytes` are **not** PyO3 exports at all — `grep -c pyfunction
memdio-rs/src/multichannel.rs` is `0` and neither name appears in the `#[pymodule]` body
(`lib.rs:688-733`); the live native module probe confirms they are absent from the extension
(§4). The prior unblock-options note already states this split
(`plans/work-p5-c16-unblock-options-s26.md:173-176`); the manual-review finding
(`plans/work-p5-c16-manual-review-s24.md:31`) does not.

## 7. Recommendation

**One classification: harness-only / internal surface.** Not a shipped divergence.

Rationale, per name:

1. `mc3m_bytes_to_slots`, `mc3m_slots_to_bytes` — pure Rust-internal helpers (`pub fn`,
   `multichannel.rs:582,600`), used by `dsp.rs` and the Rust test suite, unreachable from
   Python in *either* implementation. Calling them "PyO3 exports" is factually wrong; their
   absence in the fallback is a category error, not a divergence.
2. `encode_to_signal_py` (with `decode_from_signal_py`) — a real PyO3 export
   (`lib.rs:669-672`, `:717-718`) whose only consumers are the parity harness and the
   benchmark harness (`tests/_parity_native.py:50-64`, `tests/test_rust_dsp_cross_language.py:395-397`,
   `memdio-rs/bench/run_bench.py:375-393`). It is outside the shipped wheel
   (`pyproject.toml:63-64`) and outside the loader contract (`_loader.py:56-70`), and the
   production path never loads the extension (`memdio/core/storage.py:436-437`, `:510-511`).

A scope *decision record* is still warranted, but for the documentation claim, not for a code
divergence: either (a) narrow `memdio-rs/README.md:12-13,18,33` to name `memdio_rs_native` and
to state that the fallback mirrors only the loader's codec subset, or (b) adopt "native module
is a superset; fallback mirrors the loader contract" as an explicit written scope decision and
fix the README/`__init__` wording to match. Until one of those is recorded, the D5 heading
should read "not a deviation — harness-only native export plus Rust-internal helpers; stale
README API-equality claim", not "UNDOCUMENTED-DEVIATION".

## 8. Evidence limits

- The compiled extension is not installed in the environment (`importlib.util.find_spec("memdio_rs_native")` → `None`);
  the live name check used the existing in-tree debug cdylib, verified newer than the sources,
  with no build. A wheel-level check would need the reviewer's own installed artifact.
- The pure-Python surface was probed with `.venv/bin/python` (system `python3` lacks numpy, which
  `memdio_rs/__init__.py:37` imports).
- No claim is made about whether a future release *should* ship a Python-visible MC3M slot API;
  this report only classifies what ships today.