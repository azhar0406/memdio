# Phase 5 — Harness Verification Report (REVISED s26-fix)

> Corrects the 5 items enumerated in `plans/work-p5-harness-verify-check-x-fix-s26.md` §5.
> See the revision log at the end for the full change summary. All corrected citations
> re-verified live in the sources on 2026-12-18.

**Task:** D-9 PHASE 5 HARNESS VERIFY · Read-only parity-coverage sweep.
**Author:** worker (terminal `aacc2d57`). **Date:** 2026-12-12.
**Output file:** `plans/phase5-harness-verify.md`.

> **Read alongside the binding rules.** `plans/phase-plan-r4.md` **L218–232** defines
> Phase 5 ("Rust/Python parity hardening") and its exit criteria — *"parity suite green in
> CI on all claimed targets; **zero divergent code paths shipped**; every deviation either
> fixed or covered by a recorded user-approved exception."* The binding parity rule lives in
> `rust-ai-tooling.md` **L6**: *"ports are parity-verified (byte-identical where the Python
> defines the format), **never approximate**."*
> `plans/phase5-parity.md` is the Phase 5 **detail file**, but its *"Approximate Parity
> Documentation"* design (**L136–162**; the **L32** item is "Full Codec Round-Trip Matrix" — a coverage item, *not*
> the approximate-parity section) is explicitly **SUPERSEDED** by the
> never-approximate rule (its own **L1** banner, and `phase-plan-r4.md` **L236**). Every item
> below is judged against **exact** parity, not the superseded tolerances.

---

## 1. How the parity surface is wired ("parity" is well-defined)

Parity here means: the compiled `memdio_rs_native` Rust extension reproduces the
pure-Python `memdio_rs` fallback **byte-for-byte** where the Python package defines the
on-the-wire format. The Python package `memdio_rs` (`memdio_rs/__init__.py`) is the format
authority; `memdio_rs/_loader.py` is the single import point that activates Rust only on
`MEMDIO_USE_RUST` opt-in and self-checks the native codec before using it.

| Symbol | Python reference (format authority) | Rust native extension |
|---|---|---|
| Package / import | `memdio_rs` (`memdio_rs/__init__.py`) | `memdio_rs_native` (`memdio-rs/Cargo.toml` **L14** `[lib] name`; built from `memdio-rs/`) |
| Loader / opt-in | `memdio_rs/_loader.py` (`_USE_RUST` **L24**, self-check **L29**, native import **L56**, fallback **L86**) | activated only when `MEMDIO_USE_RUST` ∈ {`1`,`true`,`yes`,`on`} (L24) |
| Header | `HEADER_FORMAT="<4sBII"`, `HEADER_SIZE=13` (`memdio_rs/__init__.py` **L45** `HEADER_FORMAT` / **L46** `HEADER_SIZE`) | `HEADER_SIZE=13` (`memdio-rs/src/lib.rs` **L226**) |
| DSP constants | `SAMPLE_RATE=48000` (**L48**), `SEGMENT_LENGTH=960` (**L50**) (`memdio_rs/__init__.py`) | `DSP_SAMPLE_RATE=48000`, `dsp_segment_length`, and the **4 bands / 64 vals-ch** figures — Rust constants `DSP_CHANNELS=4` (**L38**) / `DSP_VALUES_PER_CHANNEL=64` (**L40**) in `memdio-rs/src/dsp.rs` **L38–40**; *not present in `__init__.py`* (fix 5) |
| ECC | `RS_DATA_SIZE=223`, `RS_NSYM=32` (`memdio_rs/__init__.py` **L56** `RS_DATA_SIZE` / **L57** `RS_NSYM`) | `ReedSolomonECC` (`memdio-rs/src/lib.rs` **L109**) |
| DSP layer | `dsp_encode_bytes`/`dsp_decode_bytes` semantics | `memdio-rs/src/dsp.rs` **L172/220**; PyO3 `dsp_encode_py`/`dsp_decode_py` (`lib.rs` **L654/661**) |
| MC3M framing | — (Python reference lives in the cross-language test's `_PyMC`, `tests/test_rust_dsp_cross_language.py` **L147**) | `mc3m_encode`/`mc3m_decode`/`mc3m_decode_ecc` (`memdio-rs/src/multichannel.rs` **L408/450/518**) |

**Key wiring fact for the harness:** the DSP functions are NOT exported as `#[pyfunction]`
in `src/dsp.rs` (no `#[pyo3]` there). They are re-wrapped in `lib.rs` as
`dsp_encode_py`/`dsp_decode_py` (`lib.rs` **L654/661**). So a Python parity test
talks to the native DSP via `memdio_rs_native.dsp_encode_bytes(...)` /
`dsp_decode_py(...)` — see the fixture in the existing cross-language test.

---

## 2. Existing parity test inventory (what already exists)

### 2a. Rust side — `memdio-rs/`

**Integration tests (`memdio-rs/tests/`):**

| File | Test | Lines | What it proves | Parity type |
|---|---|---|---|---|
| `codec_roundtrip.rs` | `full_pipeline_roundtrip` | L6 | Rust `encode`/`decode` text roundtrip | self-consistency |
| `codec_roundtrip.rs` | `crc32_matches_python_empty_and_text` | L22 | `crc32(b"")==0`, `crc32(b"MEM3")==0xC46C4089` (**hardcoded Python `zlib.crc32` values**) | **Python-reference** |
| `codec_roundtrip.rs` | `zlib_roundtrip` | L29 | zlib compress/decompress | self-consistency |
| `codec_roundtrip.rs` | `ecc_roundtrip_chunked` | L37 | RS encode→decode payload recovery | self-consistency |
| `codec_roundtrip.rs` | `header_size_constant` | L47 | `HEADER_SIZE==13` | Python-reference (const) |
| `dsp_roundtrip.rs` | `rust_encode_decode_roundtrip` | L16 | `encode_to_signal`/`decode_from_signal` roundtrip, unicode/empty/200× | self-consistency |
| `dsp_parity_and_ecc.rs` | `parity_ref::rust_dsp_signal_matches_reference_math` | **L82–111** | Reconstructs Python `MultiChannelEncoder` math in Rust; `max_diff` computed L97, **printed as a diagnostic only** (L106); comment L104–105: "Acceptance is byte-exact RECOVERY, never a raw-sample tolerance"; asserts byte-exact recovery (L111) | **EXACT recovery (compliant)** |
| `dsp_parity_and_ecc.rs` | `parity_ref::reference_signal_decodes_back_with_rust_dsp` | L121 | Reference signal decodes back to source slots | self-consistency |
| `dsp_parity_and_ecc.rs` | `boundary::dsp_full_pipeline_boundary_text` | L172 | text→signal→text for edge inputs | self-consistency |
| `dsp_parity_and_ecc.rs` | `boundary::dsp_full_pipeline_stress_many_slots` | L184 | long-string DSP roundtrip | self-consistency |
| `dsp_parity_and_ecc.rs` | `crc_vs_ecc::clean_payload_both_decode` | L217 | `mc3m_decode`+`mc3m_decode_ecc` agree on clean | self-consistency |
| `dsp_parity_and_ecc.rs` | `crc_vs_ecc::single_byte_corruption_detect_vs_correct` | L227 | CRC-first rejects, ECC corrects (1 flip) | self-consistency |
| `dsp_parity_and_ecc.rs` | `crc_vs_ecc::dsp_path_aligns_with_crc_first_detecting` | L251 | DSP layer is the detecting path, roundtrips losslessly | self-consistency |
| `dsp_parity_and_ecc.rs` | `crc_vs_ecc::double_corruption_detect_vs_correct` | L268 | 2 flips recoverable under RS(255,223) | self-consistency |
| `byte_parity.rs` | golden-replay harness — `include!("parity_goldens.rs")`; `mem3_vectors()` L68, `mc3m_vectors()` L307, `vector_by_id` L406 | L1–406+ | replays generated `MEM3`/`MC3M` golden vectors (generated by `gen_parity_goldens.py`) | **Python-reference (goldens)** |
| `parity_goldens.rs` | generated golden data (H1a per-surface, ruling B) | L1 | data input to `byte_parity.rs` | **Python-reference (goldens)** |

**Corrected (fix 1):** the earlier version of this table cited `_rs_ref.rs` (`rs_self_inverse`)
and `_dbg2.rs` (`dbg_freq`) — **neither file exists and neither symbol is defined anywhere in
`memdio-rs/`**. Full `memdio-rs/tests/` inventory (live): `byte_parity.rs`, `codec_roundtrip.rs`,
`dsp_parity_and_ecc.rs`, `dsp_roundtrip.rs`, `gen_parity_goldens.py`, `parity_goldens.rs`.

**Inline unit tests (`src/`):**

- `src/dsp.rs` **L415–448**: `hann_window_matches_numpy`, `val_freq_roundtrip`,
  `encode_signal_shape_and_normalize`, `dsp_slot_roundtrip_extreme_values`. (DSP-math unit
  tests — self-consistency only.)
- `src/multichannel.rs` **L664–1011**: 19 tests incl. `header_constants_match_python_reference`,
  `rs_matches_reedsolo_reference`, `rs_decode_block_matches_reedsolo_ground_truth`,
  `ecc_corrects_errors_then_revalidates_crc`, `ecc_rejects_uncorrectable_corruption`. (RS vs the
  Python `reedsolo` reference — good.)
- `src/lib.rs` **L823–884** (`fft_impulse_is_flat` L823, `fft_tone_peaks_at_bin` L842, `fft_matches_dft` **L884**): `fft_impulse_is_flat`, `fft_tone_peaks_at_bin`, `fft_matches_dft`,
  `encode_bytes_shape_and_nonzero`. (FFT self-consistency.)

### 2b. Python side — `memdio/tests/`

| File | Coverage | Lines | Parity type |
|---|---|---|---|
| `test_rust_extension.py` | Header consts (`MEM3`,`13`), `crc32` matches `zlib.crc32`, zlib roundtrip, ECC invariants incl. **364** at L93–94, `cross_codec_byte_agreement` n=0..500, full pipeline | L35–122 | **pure-Python reference** (uses `memdio_rs` fallback, **not** native) |
| `test_rust_loader_optin.py` | Loader contract: `backend()`, `using_rust()`, `fallback_reason()`, opt-in/default/fallback, native+fallback coexist, graceful skip | L1–172 | loader contract |
| `test_rust_loader_selfcheck.py` | `_codec_selfcheck` accepts/rejects, `fallback_reason` matches backend | L1–58 | loader contract |
| `test_rust_dsp_cross_language.py` | `rust` fixture loads native (L105–145); `_PyMC` numpy reference (L147–253); **Py→Rust** byte-fidelity (L302), **Rust→Py** byte-fidelity (L315); **byte-exact recovery tests** `test_rust_and_python_dsp_recover_byte_exact` (L327; docstring L332–333: "signal-array byte-exactness is the H8 (shared polynomial) target. Until H8 lands we do NOT add a tolerance") + `test_full_mc3m_recovers_production_frame_byte_exact` (L469; docstring L475–476: same rule); unicode/long (L341) | L1–352+ | **cross-language DSP (partial)** |
| `test_ecc.py` | `memdio.core.ecc.ReedSolomonECC` (reedsolo-based): round_trip, error_correction, large_data | L1–25 | **different** ecc impl (`memdio.core`), not native parity |
| `test_multichannel.py` | `memdio.core.multichannel.MultiChannelEncoder` roundtrips | — | core-engine, not native parity |
| `test_encoder.py` | `SimpleEncoder`/`BinaryEncoder` roundtrips | — | core-engine, not native parity |
| `test_bridge.py` | confidence-poster bridge | — | **NOT codec parity** (out of scope) |
| `conftest.py` | `storage` fixture only | L7 | no native/parity fixtures |

---

## 3. Coverage-gap analysis (what is missing)

Ranked by severity. Every gap is measured against the **exact-parity** rule (r4 L220–232),
*not* the superseded tolerances in `phase5-parity.md` **L138–162**.

1. **NO Python↔Rust byte-exact parity for the top-level `encode`/`decode` (text-over-signal) path.**
   The only cross-language test (`test_rust_dsp_cross_language.py`) exercises the **DSP layer**
   (`dsp_encode_bytes`/`dsp_decode_bytes` on MC3M framed bytes) at **L302/L315**. It does **not**
   drive the full `memdio_rs.encode(text)→signal→decode` pipeline across languages. Missing:
   `native.decode(py.encode(text)) == text` and `py.decode(native.encode(text)) == text`, **and**
   a byte-exact comparison `py.encode(text) == native.encode(text)` (deterministic FFT ⇒ must match).

2. **NO Python↔Rust byte-exact ECC parity.** `test_ecc.py` tests only `memdio.core.ecc`
   (reedsolo-based, a *different* implementation). `test_rust_extension.py` asserts the **364**
   invariant on the **pure-Python** fallback (`L93–94`) — never against `memdio_rs_native.ecc_encode`.
   Missing: `native.ecc_encode(data) == py.ecc_encode(data)` and `native.ecc_decode == py.ecc_decode`
   for the RS(255,223) chunked layout.

3. **NO Python↔Rust zlib / CRC32 byte-parity assertion.** Rust `crc32` is pinned only to two
   hardcoded Python values (`codec_roundtrip.rs` **L19**); no test compares
   `native.crc32(x) == py.crc32(x)` across many inputs, and no test asserts
   `native.zlib_compress(x) == py.zlib_compress(x)` byte-for-byte.

4. **NO header-serialization byte-parity.** `HEADER_FORMAT="<4sBII"` (magic+version+len+crc) is
   only implicitly covered. Missing: native and Python emit **byte-identical** headers.

5. **The DSP residual is a ULP-level DIAGNOSTIC (H8 shared-polynomial target), not shipped
   approximate parity** *(reframed per fix 2)*. `dsp_parity_and_ecc.rs` **L104–105** comments:
   "Acceptance is byte-exact RECOVERY, never a raw-sample tolerance" — `max_diff` is computed (L97)
   and **only printed as a diagnostic** (L106), while L111 asserts `assert_eq!(ref_decoded,
   rust_decoded)` byte-exact recovery. `test_rust_dsp_cross_language.py` **L332–333** docstring:
   "signal-array byte-exactness is the H8 (shared polynomial) target. Until H8 lands we do NOT add
   a tolerance. Instead we pin the wire-format guarantee —". The "L93 / `max_diff < 1e-9`" and
   "L338 / `np.max(|py−rust|) < 1e-6`" assertions cited by the earlier version **do not exist**
   (no `1e-9`/`1e-6` appears in either file), so there is no rule breach to defect-file or except
   against under r4 **L220–232**. The formulas in `dsp.rs` `dsp_val_to_freq` (**L60**) and the
   test's `_PyMC` reference (**L177–237**) are the *same* sin/Hann/normalize math, so byte-identical
   signals under H8 are achievable and should be tried first.

6. **No Python↔Rust full-pipeline (text→signal→text, RS+zlib+header+DSP combined) parity.**
   The pieces exist separately; the combined cross-language round-trip through the RS+zlib
   header does not.

7. **No CI matrix** combining Python version × `MEMDIO_USE_RUST` across claimed targets.
   `phase5-parity.md` **L111–136** proposed a `.github/workflows/ci.yml` matrix — **never
   implemented**. r4 Phase-5 exit requires "parity suite green in CI on all claimed targets."

8. **Skip-only masking.** `test_rust_dsp_cross_language.py` **L113** and
   `test_rust_loader_optin.py` **L73/L138** skip when the `.so` is absent. In CI where the
   extension is expected, parity tests must **fail**, not skip — otherwise "zero divergent code
   paths shipped" is not actually enforced.

9. **No DSP truncation-byte pin.** `test_rust_dsp_cross_language.py` **L245–251** documents that
   `dsp_decode_bytes` truncates to `13 + payload_len`. No test pins the **exact** truncated bytes
   for `payload_len % 3 ∈ {0,1,2}`.

10. **Suite collection health.** r4 notes the full pytest suite has collection errors in CI; the
    harness must ensure new parity tests **collect cleanly** (see `conftest.py` **L7** — only a
    `storage` fixture exists today, no native gate).

---

## 4. Concrete harness design (files to add, cases to include)

### 4.1 NEW — `memdio/tests/test_native_python_byte_parity.py`
**The core cross-implementation byte-exact parity test.** Gate on native extension present; in CI
use a `native_required` marker so absence **fails** (see §4.5). Uses the same load pattern as the
existing `rust` fixture in `test_rust_dsp_cross_language.py` **L105–145** (import `memdio_rs_native`,
assert it is the renamed package, skip/fail cleanly if absent).

```
test_ecc_encode_byte_identical        # native.ecc_encode(data) == py.ecc_encode(data); native.ecc_decode == py.ecc_decode; for data in [b"", 1B, 223B, 224B, 446B, 500B, 1000B, random]
test_ecc_decode_matches_reference     # native.ecc_decode(encoded) == py.ecc_decode(encoded) (decoded payload bytes)
test_crc32_byte_identical             # native.crc32(x) == py.crc32(x) == zlib.crc32(x) for [], MEM3, 255B, 510B, random
test_zlib_byte_identical              # native.zlib_compress(x) == py.zlib_compress(x); decompress equal; for short/long/duplicate/random
test_header_bytes_identical           # native header (first 13 bytes of encode) == py header ("<4sBII") byte-for-byte
test_text_over_signal_py_to_rust      # sig = py.encode(t); assert native.decode(sig) == t  (and bytes(sig) stable)
test_text_over_signal_rust_to_py      # sig = native.encode(t); assert py.decode(sig) == t
test_encode_signal_bytes_identical    # for deterministic texts: py.encode(t).tolist() == native.encode(t).tolist()  (strongest claim)
```
Texts: `"", "A", "café ☕ 123", "こんにちは🌍", "a"*200, long sentence`. (Mirror the sample set in
`test_rust_dsp_cross_language.py` **L301** / `dsp_roundtrip.rs` **L3–13**.)

### 4.2 NEW — `memdio/tests/test_dsp_parity_exact.py`
**Replaces the approximate DSP claims with byte-exact DSP parity.**
```
test_dsp_encode_bytes_bytes_identical   # native.dsp_encode_bytes(framed) == reference_dsp_encode_bytes(framed)  (exact f64 list equality; reference = the _PyMC math at test_rust_dsp_cross_language.py L174–207)
test_dsp_roundtrip_cross_language_exact # py_encode → native_decode, native_encode → py_decode, framed bytes byte-equal (like L302/L315 but assert ==, not tolerance)
test_dsp_decode_truncation_bytes        # payload_len%3 ∈ {0,1,2}: pin exact truncated output bytes (documented at L245–251)
test_dsp_full_pipeline_byte_identical   # text→framed→signal→framed→text across languages, byte-exact framed stream
```
If native DSP genuinely diverges at ULP (numpy rfft vs hand-rolled FFT), the *first* fix is to
align the algorithm so the output is byte-identical; only then, and only with a decision-register
entry, may a tolerance be allowed.

### 4.3 EXTEND — `memdio/tests/test_rust_loader_optin.py`
Loader-contract completeness (r4 Phase-5 work: `MEMDIO_USE_RUST=1`, `backend()`, `fallback_reason()`):
```
test_optin_value_matrix            # {"1","true","yes","on"} → rust; {"0","false","no","","2","foo"} → python-fallback (extend existing L74–96)
test_env_reset_between_cases       # MEMDIO_USE_RUST does not leak across tests (loader reloaded under monkeypatch env, cf. _reload_loader L44–65)
test_fallback_reason_message_content # reason text encodes the true cause (opt-in disabled / missing ext / self-check fail)
```

### 4.4 EXTEND — `memdio/tests/test_rust_extension.py`
Add the **native** comparison beside the existing pure-Python checks (the file currently tests
only the fallback, L35–122):
```
test_native_ecc_agrees_with_reference   # if native present: native.ecc_encode == py.ecc_encode, native.ecc_decode == py.ecc_decode (extends the 364 invariant at L93–94)
test_native_crc_agrees_with_reference   # native.crc32 == py.crc32 (extends L45–49)
```
These make the existing reference assertions *cross-implementation* rather than reference-only.

### 4.5 NEW — CI gate + conftest native marker
- `conftest.py`: add a `native_extension_present` fixture/marker factory (currently only `storage`, **L7**) and a `native_required` autouse marker so parity tests **fail** (not skip) when the
  extension is expected in CI.
- `.github/workflows/ci.yml`: add a `parity` job (implements `phase5-parity.md` **L111–136**):
  matrix `python-version: ["3.11","3.12","3.13"]` × `MEMDIO_USE_RUST: ["0","1"]`; build the wheel
  via maturin (`memdio-rs`, `Cargo.toml` **L14**); install; run `pytest tests/test_*_parity_*.py`
  with `native_required`. Note the matrix caveat in r4 **L67–69** (the *What is actually done* table — its Rust CI row records only macOS 3.13 + Ubuntu 3.14 were
  actually exercised; no cp314 macOS wheel) — the new job must cover all claimed targets.

### 4.6 NEW — `memdio/tests/test_native_loader_pipeline.py`
End-to-end through the **loader** (ties §4.3 loader contract to byte parity):
```
test_loader_encode_uses_native        # MEMDIO_USE_RUST=1 → loader.encode is native (module.startswith memdio_rs_native); roundtrips
test_loader_native_vs_python_output   # native-path encode == python-path encode byte-exact (same input → same signal)
```

---

## 5. Deviation handling (the approximate-parity question)

The DSP FFT/parabolic path (`dsp.rs` **L172–255**) is the numerically sensitive step — but **zero**
approximate assertions currently exist: the "L93 (1e-9)" and "L338 (1e-6)" cited by the earlier
version do not exist in the live files, which assert **byte-exact recovery** and explicitly reject
tolerances (comment L104–105; docstring L332–333 — see gap #5). The residual ULP-level `max_diff`
is a printed **diagnostic** toward the H8 shared-polynomial target. Per the binding rule (r4
**L220–232**, `rust-ai-tooling.md` **L6**) the resolution order is:

1. **Make it byte-exact** — the Python reference math (`_PyMC` at `test_rust_dsp_cross_language.py`
   **L177–237**) and the Rust math (`dsp.rs` `dsp_val_to_freq` **L60**, Hann+normalize in the
   `parity_ref` module **L58–77**) use identical formulas, so aligning the implementation to the
   reference should yield byte-identical signals. The new §4.2 tests enforce this.
2. If genuine ULP non-determinism remains (numpy rfft vs hand-rolled radix FFT), the deviation is
   an **intentional, justified deviation** and must be recorded as a **user-approved exception** in
   `decisions.md` (the decision register) — *not* documented as "approximate parity"
   (`phase5-parity.md` **L138–162** is superseded).

---

## 6. Verification approach (how to prove the harness works)

1. Build the native extension locally and confirm the new `test_native_python_byte_parity.py` /
   `test_dsp_parity_exact.py` **collect and pass** with `MEMDIO_USE_RUST=1` (local pytest is the
   only execution allowed here; no remote hosts, no benchmarking).
2. Confirm the same tests **fail** under a pure-Python install (`MEMDIO_USE_RUST` unset, no
   `.so`) via the `native_required` gate — proving skip-only masking is closed (gap #8).
3. Run the full parity file set together (`pytest tests/test_*_parity_*.py`) and confirm no
   collection errors (gap #10).
4. Cross-check each new assertion against the cited reference line so the harness is reproducible
   from this document alone.

---

## 7. Summary of gaps → deliverables

| Gap | Deliverable |
|---|---|
| 1 text-over-signal cross-language parity | §4.1 `test_native_python_byte_parity.py` |
| 2 ECC native-vs-py byte parity | §4.1 + §4.4 |
| 3 zlib/CRC32 native-vs-py byte parity | §4.1 + §4.4 |
| 4 header byte parity | §4.1 |
| 5 DSP ULP diagnostic / H8 shared-polynomial target (no shipped tolerance assertion) | §4.2 exact + §5 deviation path |
| 6 full combined pipeline parity | §4.1/§4.2 |
| 7 CI matrix | §4.5 |
| 8 skip-only masking | §4.1/§4.5 `native_required` |
| 9 DSP truncation bytes | §4.2 |
| 10 suite collection | §4.5 conftest |

---

## Revision log (fix-s26) — changes applied per `plans/work-p5-harness-verify-check-x-fix-s26.md` §5

1. **Fabricated entries removed (§2a).** `_rs_ref.rs` (`rs_self_inverse`) and `_dbg2.rs` (`dbg_freq`)
   deleted — neither file exists (`ls` fails) and neither symbol is defined anywhere in `memdio-rs/`
   (`grep` empty). Replaced with the real `memdio-rs/tests/` inventory (live `ls`):
   `byte_parity.rs` (golden-replay harness; `mem3_vectors()` L68, `mc3m_vectors()` L307),
   `parity_goldens.rs` (generated goldens), `codec_roundtrip.rs`, `dsp_roundtrip.rs`,
   `dsp_parity_and_ecc.rs`, `gen_parity_goldens.py`.
2. **DSP tolerance claims corrected (§2a, §2b, §3 gap 5, §5, §7).** No `1e-9`/`1e-6` tolerance
   assertions exist in `dsp_parity_and_ecc.rs` or `test_rust_dsp_cross_language.py` (grep count 0).
   Both assert byte-exact recovery and explicitly reject tolerances — verbatim comment
   `dsp_parity_and_ecc.rs` **L104–105**: *"Acceptance is byte-exact RECOVERY, never a raw-sample
   tolerance"* (`max_diff` printed only as diagnostic, L106; `assert_eq!` L111) and verbatim
   docstring `test_rust_dsp_cross_language.py` **L332–333**: *"signal-array byte-exactness is the
   H8 (shared polynomial) target. Until H8 lands we do NOT add a tolerance. Instead we pin the
   wire-format guarantee —"*. Gap #5 reframed as a ULP-level diagnostic (H8 shared-polynomial
   target), not a shipped approximate-parity assertion.
3. **Line ranges fixed (§2a/§2b).** Live-verified: `codec_roundtrip.rs` fn lines **L6/L22/L29/L37/L47**;
   `dsp_roundtrip.rs` **L16**; `dsp_parity_and_ecc.rs` **L82/L121/L172/L184/L217/L227/L251/L268**;
   `dsp.rs` DSP tests **L415–448** (not L309–340); `lib.rs` `dsp_encode_py`/`dsp_decode_py`
   **L654/L661** (L617–625 is `extension_version()`); FFT block **L823–884** with `fft_matches_dft`
   at **L884**.
4. **Minor drift fixed.** `__init__.py` `HEADER_FORMAT` **L45** / `HEADER_SIZE` **L46** /
   `RS_DATA_SIZE` **L56** / `RS_NSYM` **L57**; `lib.rs` `HEADER_SIZE` **L226** / `ReedSolomonECC`
   **L109**; `Cargo.toml` `[lib] name` **L14** (both occurrences); `dsp_val_to_freq` **L60**;
   `multichannel.rs` mc3m **L408/L450/L518**; `phase5-parity.md` **L32** relabelled as the
   "Full Codec Round-Trip Matrix" coverage item (not the approximate-parity section, which is
   L136–162); r4 matrix caveat now cited at **L67–69** (the *What is actually done* table; its
   Rust CI row records the macOS-3.13/Ubuntu-3.14-only wheel legs). Bonus live correction:
   `SAMPLE_RATE` is at **L48** and `SEGMENT_LENGTH` at **L50** (the check report's L47/L49 are one
   line off; verified by direct `sed`/`grep`).
5. **DSP band/value constants re-attributed.** `DSP_CHANNELS=4` / `DSP_VALUES_PER_CHANNEL=64`
   live in `memdio-rs/src/dsp.rs` **L38–40**, not `memdio_rs/__init__.py` (which contains no
   bands/vals-per-channel constants); §1 table row updated.

Preserved unchanged (check report §6): structural coverage gaps #1–#4, #6–#10; harness design
proposals §4.1–§4.6; verification approach §6; binding-rule framing (r4 L218–232,
`rust-ai-tooling.md` L6).
