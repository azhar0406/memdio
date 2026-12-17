# Phase 5 normalization audit — signal producers, normalizers, comparators

Scope: every place a signal is **produced**, **normalized**, or **compared** across
the three MEM3 implementations and the MC3M DSP path, after task H5b. English only.

## 1. Signal producers (post-H5b state)

### 1.1 MEM3 byte-tone path (one tone per header||payload byte)

| # | Producer | Language | Normalization formula |
|---|---|---|---|
| P1 | `memdio/core/encoder.py` `BinaryEncoder.encode` (L170–186) | Python/numpy | `peak = np.max(np.abs(signal))`; `signal = signal / peak` if `peak > 0`; numpy float64 vectorized division |
| P2 | `memdio_rs/__init__.py` `_encode_bytes` (L211–232) | Python/numpy (fallback backend) | identical formula: `peak = float(np.max(np.abs(signal)))`, guard `peak > 0`, `signal / peak`; `.tolist()` output |
| P3 | `memdio-rs/src/lib.rs` `encode_bytes` (L334–357) | Rust | `let peak = signal.iter().fold(0.0f64, \|m, &s\| m.max(s.abs()))`; per-element `*s /= peak` when `peak > 0.0` |

All three share: `sin(2π·f·t) · hann(j)`, `t = j/SAMPLE_RATE`,
`hann(j) = 0.5 − 0.5·cos(2π·j/(n−1))` (numpy `np.hanning` matches the Rust
closed form), `f = MIN_FREQ + byte/255·(MAX_FREQ−MIN_FREQ)`.

The Rust `encode(text)` (lib.rs L505) is header→`encode_bytes`, so P3 covers the
full-text path; Python `memdio_rs.encode` likewise delegates to `_encode_bytes`.

### 1.2 MC3M OFDM path (4 channels × 64 values per 960-sample slot)

| # | Producer | Language | Normalization formula |
|---|---|---|---|
| P4 | `memdio/core/multichannel.py` `encode` (L186–206) | Python/numpy | `peak = np.max(np.abs(signal))`, guard, `/ peak` |
| P5 | `memdio-rs/src/dsp.rs` `dsp_encode_bytes` (L175–215) | Rust | scalar loop `if a > peak { peak = a }`, guard, per-element `/= peak` |
| P6 | `tests/test_rust_dsp_cross_language.py` `_PyMC.encode` (L190–206) | test-only Python reference | `peak = np.max(np.abs(sig))`, guard, `/ peak` — mirrors P4/P5 |

`encode_to_signal` (lib.rs L80) = `mc3m_encode` → `dsp_encode_bytes`, i.e. P5.

## 2. Comparators

| # | Comparator | Predicate | File |
|---|---|---|---|
| K1 | `memdio_rs.encode(text)` vs `BinaryEncoder.encode(text).tolist()` | **exact list equality** (`==`), no tolerance | `tests/test_codec_parity_matrix.py::test_mem3_signal_normalization_pinned` (L487) |
| K2 | `memdio_rs.encode(text)` vs Rust `encode(text)` | **exact list equality** (L490) — currently red, see §4 |
| K3 | peak pin | `max(abs(v)) == 1.0` exactly (L493) | same test |
| K4 | py MC3M signal vs Rust `dsp_encode_bytes` | `np.max(np.abs(py_sig − rust_sig)) < 1e-6` (tolerance, allowed — DSP sub-reference, N5) | `tests/test_rust_dsp_cross_language.py` L338 |
| K5 | full MC3M signal parity | `< 1e-6` (L476) | same file |
| K6 | Rust-internal DSP parity | sample-for-sample vs reconstructed reference, `max_diff < 1e-9`; normalized peak `≈1.0` within `1e-9` | `memdio-rs/tests/dsp_parity_and_ecc.rs` L62–95 |
| K7 | byte-layer recovery | framed/recovered bytes exact `==` in all four legs (py↔py, rs↔rs, py↔rs, rs↔py) | matrix + cross-language tests |

Note: K1 compares `BinaryEncoder.encode(...)` (numpy array) to Python lists —
`numpy` implements elementwise `==` against lists and returns an array, so the
assert evaluates truthiness of the whole-array equality; it works but is a
fragile comparison shape. Post-H5b `test_mem3_signal_normalization_pinned` is
**K1 green, K2 red** (float ULP, §4).

## 3. Exact normalization formula agreed for all producers

```
peak = max(|s[i]|) over the whole signal          # one global peak, per encode call
if peak > 0: s[i] ← s[i] / peak for every i       # guard: zero/empty signal untouched
```

This is P1–P6 verbatim. Decode is scale-invariant (peak-bin lookup +
parabolic interpolation; a constant factor cancels in argmax), so
normalization never changes a recovered byte — only the emitted float array.

## 4. Remaining float-ordering / rounding hazards (byte equality of signals)

Even with identical formulas, **exact float equality across implementations**
(K2/K3-style) can fail. Enumerated hazards:

1. **Sine evaluation**: numpy's vectorized `np.sin` may use different libm/SIMD
   paths (SLEEF/MKL vs macOS libm) than Rust's `f64::sin`. ULP-level differences
   compound through the window multiply. *Observed*: K2 fails at index 9,
   `0.0008689024926202853` (py) vs `0.0008689024926202298` (rust) — a
   last-bit difference in `sin`/`cos` evaluation, not in normalization.
2. **Cosine (Hann window)**: Python `np.hanning` vs Rust closed form
   `0.5 − 0.5·cos(2πj/(n−1))` — algebraically identical, but the fused
   multiply-add / reassociation inside libm can flip the last bit. Same root
   cause as (1) and hits every sample.
3. **Peak reduction order**: `np.max` uses SIMD pairwise reduction; Rust `fold`
   is sequential. For **max** of absolute values both are exact (max is not
   associative-sensitive — same result bit-for-bit), so this hazard is benign,
   but it must remain a pure `max(|x|)`, never a sum or mean.
4. **Division rounding**: `x / peak` — same IEEE-754 divide on both sides once
   `peak` bits match. Because `peak` is one exact sample value (a max), the
   dividend/divisor bits agree and division is correctly rounded on both
   platforms → per-element results agree **iff** the pre-normalization samples
   agree. So all remaining risk is upstream of normalization (hazards 1–2).
5. **`np.arange` vs Rust `(0..n).map`**: both compute `j as f64 / rate`
   correctly-rounded → identical. Benign.
6. **Value-clamping in decode** (`round().clamp(0,255)` / `max(0,min(255,…))`):
   both clamp identically; decode parity is preserved by the ½-bin margin, so
   ULP noise in the signal cannot flip a byte for well-formed inputs.
7. **Tone accumulation (MC3M)**: P4/P6 accumulate 4 sines into one tone in numpy
   (sequential elementwise adds), P5 does the same loop order in Rust — same
   associativity, but each `sin` call is again libm-dependent (hazard 1).
   That is why K4/K5 legitimately use `1e-6` tolerance while the byte layer
   (K7) stays exact.

**Conclusion for the plan**: after H5b all six producers apply the *same*
formula, and byte recovery is exact everywhere. Exact *signal-array* equality
between numpy and Rust (K2, OQ-2 "no tolerance") is achievable only if the
Hann/sine evaluation is made bit-identical (e.g. precomputed shared window
tables committed as vectors, or argument-reduced polynomial sin/cos ported to
both sides). Otherwise the signal-level pin must be relaxed to
`max|Δ| ≤ 1 ULP`-style structural predicate or restated per the adopted
"codec byte-parity, per-surface assertions" wording (vote v1797096405 →
option B): header bytes, zlib stream, RS blocks, MC3M slots, and
normalized-signal shape/peak — with byte recovery exact.
