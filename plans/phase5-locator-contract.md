# Phase 5 — Native-locator contract (QA, no source changes)

Specs the exact contract of the **shared** locator `tests/_parity_native.py`
(Phase 5 chunk H1b) so the H2/H3/H4 parity tests can rely on a single,
deterministic definition of: what counts as the native extension, in what order
it is found, how `MEMDIO_PARITY_REQUIRE` is parsed, what `require_native()`
does on each failure class, and the exact error messages. Then lists the gaps
between this shared locator and the pre-existing
`tests/test_rust_dsp_cross_language.py` fixture that H2/H3/H4 tests must not
silently re-diverge from.

English only. No source changes in this file.

## 0. Source of truth

| Symbol | Defn (tests/_parity_native.py) |
|---|---|
| `PARITY_REQUIRE_ENV` | L67 `= "MEMDIO_PARITY_REQUIRE"` |
| `_TRUTHY` | L68 `= ("1", "true", "yes", "on")` |
| `NEW_EXT_PKG` | L44 `= "memdio_rs_native"` |
| `REQUIRED_ATTRS` | L49 `= ("dsp_encode_py", "dsp_decode_py")` |
| `CODEC_ATTRS` | L50–64 (HEADER_MAGIC, HEADER_SIZE, SAMPLE_RATE, SEGMENT_LENGTH, crc32, zlib_compress, zlib_decompress, ecc_encode, ecc_decode, encode, decode, encode_to_signal_py, decode_from_signal_py) |
| `REPO_ROOT` | L38 `Path(__file__).resolve().parent.parent` |
| `MEMDIO_RS_DIR` | L39 `REPO_ROOT / "memdio-rs"` |
| `NativeExtensionRequired` | L71 class `NativeExtensionRequired(RuntimeError)` |

The unit tests that pin this contract are in
`tests/test_parity_native_locator.py` (4 tests, all green by construction).

## 1. Candidate search order (`_iter_candidates`, L84–107)

The locator returns **only** renamed `memdio_rs_native` artifacts. A lingering
pre-rename `memdio_rs` `.so` is **intentionally not a candidate** (would be a
false "interop verified" against the wrong extension, H1b docstring L10–12).

Candidate roots, in the exact order yielded:

1. **Repo venv site-packages** (L92):
   `REPO_ROOT/.venv/lib/python*/site-packages/memdio_rs_native/memdio_rs_native.cpython-*.so`
2. **uv-managed Python site-packages** (L93):
   `~/.local/share/uv/python/*/lib/python*/site-packages/memdio_rs_native/memdio_rs_native.cpython-*.so`
3. **Freshly built wheels** (L94):
   `MEMDIO_RS_DIR/target/wheels/*/memdio_rs_native/memdio_rs_native.cpython-*.so`

Within the venv/uv roots, root #1 is yielded before root #2 (the `installed()`
list comprehension at L97–101 concatenates `glob(venv)` + `glob(uv)` before the
wheel list is appended at L107). All paths are stringified via `str(p)` on
`pathlib.Path`.

## 2. `find_extension()` selection rule (L110–122)

- Filters to `os.path.isfile(c)` only (L117): non-existent / directory paths are
  dropped.
- **Newest mtime wins**: sorts candidates by `os.path.getmtime` descending
  (L119), de-duplicates, then takes `max(..., key=os.path.getmtime)` (L122).
  Ties broken by filesystem order unchanged after the sort (stable).
- Returns `None` when no renamed build exists anywhere (L122 `if seen else None`).
- Private alias `_find_extension = find_extension` (L126) mirrors the
  cross-language suite's internal name — callers in H2/H3/H4 may import either
  name; identical object.

## 3. `MEMDIO_PARITY_REQUIRE` parsing (`parity_required`, L79–81)

```
return os.environ.get("MEMDIO_PARITY_REQUIRE", "").strip().lower() in ("1","true","yes","on")
```

Exact truth table (pinned by `test_parity_required_truth_values`,
tests/test_parity_native_locator.py L10–28):

| Env value | Result |
|---|---|
| unset / `None` | `False` |
| `""` | `False` |
| `"0"` | `False` |
| `"1"` | `True` |
| `"true"` / `"TRUE"` / `" True "` | `True` (case- + space-insensitive) |
| `"yes"` / `"YES"` | `True` |
| `"on"` / `"ON"` | `True` |
| `"foo"` / any other string | `False` |

Same vocabulary as `MEMDIO_USE_RUST` in `memdio_rs/_loader.py` (docstring
L14–16). No other env var is consulted by this locator.

## 4. `load_native()` (L129–164)

Deterministic, no env side effects. Order of checks:

1. `so is None` → `so = find_extension()` (L138–139).
2. `so is None` → **raise `NativeExtensionRequired`** with message
   L141–144:
   ```
   compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified
   ```
3. Base-name guard (L149–154): `os.path.basename(so).split(".", 1)[0]` compared
   to `NEW_EXT_PKG`. Mismatch → **raise `NativeExtensionRequired`** with message
   L151–153:
   ```
   extension path <so> is not the renamed 'memdio_rs_native' artifact (found '<base_pkg>'); refusing to test a stale .so
   ```
4. Module load via `importlib.util.spec_from_file_location(base_pkg, so)` +
   `module_from_spec` + `exec_module` (L156–158). Any exception raised here
   (e.g. `ImportError` from a broken wheel, `FileNotFoundError`, etc.)
   **propagates as-is** — never converted to `NativeExtensionRequired`, never
   skipped. This is the "wheel-less / corrupt wheel" path (see test
   `test_wheel_less_import_failure_is_never_skipped`, locator L53–62).
5. `REQUIRED_ATTRS` presence check (L159–163): missing → **raise
   `RuntimeError`** with message L161–163:
   ```
   extension <so> does not expose the DSP bindings <missing list> (rebuild with maturin)
   ```
   `REQUIRED_ATTRS` is `("dsp_encode_py", "dsp_decode_py")` — only the two DSP
   bindings are hard-require at load time. `CODEC_ATTRS` (L50–64) is **not**
   checked here; consumers assert them separately.
6. Returns the module on success.

## 5. `require_native()` — gate semantics (L167–186)

The **only** skip-vs-fail decision point. Mirror of plan §3.5 rule 3 (R5).

```python
try:
    return load_native()
except NativeExtensionRequired as exc:
    if parity_required():
        raise                  # hard fail (R5 intentional-red leg)
    pytest.skip(str(exc))       # clear skip, same text as the raise above
# any other exception propagates (broken build = error, not absence)
```

Behaviour matrix (the H2/H3/H4 tests may rely on all of these):

| Condition | Flag set truthy | Flag unset / falsy |
|---|---|---|
| `.so` absent (`find_extension → None`) | raises `NativeExtensionRequired` (msg L141–144) | `pytest.skip(str(exc))` with same msg |
| `.so` present but stale basename | raises `NativeExtensionRequired` (msg L151–153) | `pytest.skip(str(exc))` with same msg |
| `.so` present, `exec_module` raises (broken wheel, ImportError, …) | **propagates as-is** (not converted) | **propagates as-is** (not converted) |
| `.so` present, DSP bindings missing | **propagates `RuntimeError`** (msg L161–163) | **propagates `RuntimeError`** (msg L161–163) |
| Success | returns module | returns module |

Key invariants:
- **Importing `_parity_native` is side-effect-free** (docstring L21–24). The
  gate runs only when `require_native()` is called. `python -c 'import
  tests._parity_native'` succeeds on any host, built or not.
- The R5 "intentional red leg" (wheel-less host with flag set) must **exit
  non-zero via raise, never via skip** — the `pytest.skip` path is skipped by
  `if parity_required(): raise` (L182–183).
- A **present-but-broken** extension always fails loudly; the skip path is
  reachable only when the extension is **absent** or has a **stale basename**.

## 6. Reference-loaders and signal helpers (surface for H2/H3/H4 import)

| Symbol | Defn | Notes |
|---|---|---|
| `python_reference()` | L189 `importlib.import_module("memdio_rs")` | Family A authority per plan §0.5: pure-Python `memdio_rs` package. Distinct namespace from `memdio_rs_native`. |
| `binary_encoder_class()` | L199 `from memdio.core.encoder import BinaryEncoder` | Production `BinaryEncoder` consumer. |
| `multichannel_encoder_class()` | L206 `from memdio.core.multichannel import MultiChannelEncoder` | **MC3M framing authority per plan §0.5 / N5**: `MultiChannelEncoder` (production, `memdio/core/multichannel.py`). The cross-language suite's `_PyMC` (L147–252 of that file) is a **DSP sub-reference only** and **never defines framing bytes** — H2/H3/H4 must target `multichannel_encoder_class()` for any framing assert (R8/N5, R1 guard). |
| `assert_finite(signal)` | L225 | Every sample finite; raises `AssertionError("signal sample <i> is not finite: <s!r>")`. |
| `assert_segment_multiple(signal, segment_length)` | L234 | `n == 0 % seg` or `seg <= 0` → `AssertionError("signal length <n> is not a multiple of segment length <seg>")`. Structural, not a tolerance. |
| `assert_normalized_peak(signal)` | L243 | peak==0 → all samples must be 0.0 else `AssertionError("zero-peak signal contains non-zero samples")`; else peak must be exactly 1.0 else `AssertionError("normalized signal peak is <peak!r>, expected exactly 1.0")`. |

These three helpers are the **structural** signal invariants that complement
H5a's byte-exact recovery acceptance (per Ruling B, the 5-segment blob
predicate is void).

## 7. Gaps vs `tests/test_rust_dsp_cross_language.py` (H2/H3/H4 must not re-diverge)

Pre-existing suite: `REPO_ROOT` L32, `_iter_candidates` L62–86, `_find_extension`
L89–102, `rust()` module fixture L105–139.

| # | Aspect | Cross-language suite | Shared `_parity_native` | Gap / H2–H4 implication |
|---|---|---|---|---|
| G1 | Skip-vs-fail gate | None — `rust()` fixture calls `pytest.skip` unconditionally (L113–117, L125–128) | `require_native()` raises `NativeExtensionRequired` when flag set; skips only when flag unset | H2/H3/H4 must use `tests._parity_native.require_native()`, **not** the old fixture, to inherit `MEMDIO_PARITY_REQUIRE` semantics. The old fixture cannot honour R5. |
| G2 | Env var vocabulary | Not consulted | `MEMDIO_PARITY_REQUIRE` with `_TRUTHY = ("1","true","yes","on")` | New behaviour; old suite is flag-blind. H2/H3/H4 tests must not assume absence of the flag flips behaviour. |
| G3 | Error type on absence | `pytest.skip` | `NativeExtensionRequired(RuntimeError)` raised or skipped | Catch `NativeExtensionRequired` (subclass of `RuntimeError`) in test-fixture code when testing the red leg; do not catch plain `Exception` expecting skip. |
| G4 | Required bindings | Fixture asserts `dsp_encode_py` and `dsp_decode_py` (L136) | `REQUIRED_ATTRS = ("dsp_encode_py","dsp_decode_py")` (L49) | Same two bindings. `CODEC_ATTRS` (L50–64) is **not** asserted by `load_native`; H2/H3/H4 that need the codec surface must own their own `hasattr` checks or assert at test time. |
| G5 | Loading mechanism | `spec_from_file_location(base_pkg, so)` + `exec_module` (L133–135) | Identical (L156–158) | No gap. |
| G6 | Base-name guard | `base_pkg = os.path.basename(so).split(".", 1)[0]; if base_pkg != NEW_EXT_PKG: pytest.skip(…)` (L123–128) | Same string compare but **raises** `NativeExtensionRequired` (L149–154); the skip-vs-raise decision is deferred to `require_native` (L181) | Semantics: old suite silently skips on a stale .so; new locator raises (when flag set) or skips (when flag unset). H2/H3/H4 must expect a **raise** in the RED leg. |
| G7 | Candidate order | venv → uv → wheel (L62–86) | venv → uv → wheel (L84–107) | No gap. |
| G8 | Selection rule | `max(seen, key=os.path.getmtime)` (L102) | Identical (L122) | No gap. |
| G9 | Module name / PyInit symbol | Uses `base_pkg` as the module name (L132) | Identical (L149, L156) | No gap. |
| G10 | DSP-only scope | Tests scope L2 DSP + full-pipeline signal; the Python tests span both `dsp_encode_py`/`dsp_decode_py` and `encode_to_signal_py`/`decode_from_signal_py` | Locator's `REQUIRED_ATTRS` checks only the DSP pair; code surface (`CODEC_ATTRS`) is left to consumers | H2/H3/H4 that need the signal-surface functions should `assert hasattr(mod, "encode_to_signal_py")` etc. explicitly, or assert `CODEC_ATTRS` wholesale at the test's top. Do **not** assume `load_native` validated them. |

### Recommended H2/H3/H4 call pattern

```python
# Test fixture / module scope (NOT inside a test body).
from tests import _parity_native as nat
native = nat.require_native()          # raises on RED leg, skips on un-built host
     # pin the full codec surface before use (locator only checks REQUIRED_ATTRS):
for attr in nat.CODEC_ATTRS:
    assert hasattr(native, attr), f"{attr} missing from {native.__file__!r} (rebuild with maturin)"
py_ref = nat.python_reference()        # memdio_rs
enc_cls = nat.binary_encoder_class()   # BinaryEncoder
mc_cls  = nat.multichannel_encoder_class()  # MultiChannelEncoder — framing authority
# signal surface (structural, pair with H5a byte-exact acceptance):
nat.assert_finite(sig); nat.assert_segment_multiple(sig, nat.SEGMENT_LENGTH); nat.assert_normalized_peak(sig)
```

Replace `tests/test_rust_dsp_cross_language.rust` fixture use with `nat.require_native()`
in all new H2/H3/H4 tests so the R5 red-leg behaviour is inherited by default.
The `CODEC_ATTRS` loop above closes gap G4/G10.

## 8. Red-leg acceptance criterion (R5)

`MEMDIO_PARITY_REQUIRE=1` on a wheel-less host → the parity test module's
import/collection calls `require_native()` (e.g. at module top, or inside the
top-level fixture) → `load_native()` raises `NativeExtensionRequired` →
`parity_required()` returns `True` → the raise propagates → **pytest exits
non-zero** with the message from L141–144. A wheel-less host must **never**
report "skipped" under the flag (this is what `test_require_native_fails_when_native_is_absent_and_required`,
tests/test_parity_native_locator.py L31–39, pins against the real locator's
`load_native` swapped with a stub that raises).