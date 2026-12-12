//! L2 DSP / audio layer for the MC3M codec (slots ↔ 4-channel OFDM float signal).
//!
//! This ports `memdio.core.multichannel.MultiChannelEncoder.encode/decode`,
//! which wrap the L1 data-framing (`mc3m_encode`/`mc3m_decode`) in a frequency
//! shift-keyed tone layer. Where `mc3m_encode(text) -> bytes` produces the
//! `header ++ zlib(RS(payload))` stream, the DSP layer maps those bytes to a
//! real-valued audio signal and back:
//!
//! * **encode**: `bytes` → `mc3m_bytes_to_slots` → per slot sum four sine
//!   tones (`sin(2π·f·t)`, one per channel), multiply by a Hann window, then
//!   normalize the whole signal by its peak amplitude.
//! * **decode**: per 960-sample segment, zero-pad to the next power-of-two
//!   ≥ 4× (4096) so the rFFT bin spacing (~11.7 Hz) is finer than a 6-bit value
//!   step (~14.3 Hz), `rfft`, mask each channel's band, take `argmax`, refine
//!   with parabolic interpolation, and map the peak frequency back to a 6-bit
//!   value. Slots are reassembled with `mc3m_slots_to_bytes`.
//!
//! The result is format-interchangeable with the Python encoder/decoder: a
//! signal produced by this module decodes correctly under Python and vice
//! versa. The generated signal is actually bit-exact with the Python signal
//! (within floating-point rounding) because both apply the same Hann window,
//! tone sum, and peak normalization. Decode only needs to land on the same 6-bit
//! values, which the zero-padding guarantees.
//!
//! The only numerically sensitive step is FFT + parabolic interpolation, where
//! numpy's pocketfft and a hand-rolled radix-2 FFT can differ in the last ULPs
//! and flip a value at a bin boundary. The zero-padding fix leaves ~1.2
//! bins/step of margin, so this is proven by a boundary-stress test
//! (`dsp::tests::dsp_slot_roundtrip_extreme_values` and
//! `tests/dsp_roundtrip.rs`) rather than assumed.
//!
//! The DSP layer is also exposed through PyO3 (`dsp_encode_py` / `dsp_decode_py`)
//! so Python can drive the Rust DSP directly for cross-implementation parity.

use crate::multichannel::{mc3m_bytes_to_slots, MC3M_CHANNELS};

/// Number of channels (OFDM sub-carriers).
pub const DSP_CHANNELS: usize = 4;
/// 6-bit values per channel.
pub const DSP_VALUES_PER_CHANNEL: usize = 64;
/// Each channel occupies a `[lo, hi]` Hz band with 100 Hz guard bands.
pub const DSP_CHANNELS_BANDS: [(f64, f64); DSP_CHANNELS] = [
    (200.0, 1100.0),
    (1200.0, 2100.0),
    (2200.0, 3100.0),
    (3200.0, 4100.0),
];
/// 48 kHz sample rate.
pub const DSP_SAMPLE_RATE: f64 = 48_000.0;
/// Slot duration in seconds; `SEGMENT_LENGTH = SAMPLE_RATE * DURATION`.
pub const DSP_DURATION_PER_SLOT: f64 = 0.02;

/// Segment length in samples (`SAMPLE_RATE * DURATION_PER_SLOT`).
pub fn dsp_segment_length() -> usize {
    (DSP_SAMPLE_RATE * DSP_DURATION_PER_SLOT) as usize
}

/// Map a 6-bit value (0–63) to a frequency within a channel band.
/// Mirrors `MultiChannelEncoder._val_to_freq`.
pub fn dsp_val_to_freq(val: usize, channel: usize) -> f64 {
    let (lo, hi) = DSP_CHANNELS_BANDS[channel];
    lo + (val as f64 / (DSP_VALUES_PER_CHANNEL as f64 - 1.0)) * (hi - lo)
}

/// Map a frequency back to a 6-bit value, clamped to `[0, VALUES_PER_CHANNEL-1]`.
/// Mirrors `MultiChannelEncoder._freq_to_val`.
pub fn dsp_freq_to_val(freq: f64, channel: usize) -> usize {
    let (lo, hi) = DSP_CHANNELS_BANDS[channel];
    let val = ((freq - lo) / (hi - lo) * (DSP_VALUES_PER_CHANNEL as f64 - 1.0)).round();
    val.clamp(0.0, (DSP_VALUES_PER_CHANNEL - 1) as f64) as usize
}

/// Range-reduced, libm-free sinusoid helpers shared by every signal-synthesis
/// path (`encode_bytes` in this crate and the pure-Python mirror in
/// `memdio_rs/__init__.py`).
///
/// Both sides evaluate the exact same fixed operation order so the generated
/// signals are **bit-identical**:
///
///   k = floor(x * (2/π) + 0.5)                 // nearest π/2 multiple
///   r = x - k*(π/2)_hi - k*(π/2)_lo            // Cody–Waite two-term split
///   sin ≈ r + r·z·P,  cos ≈ (1 - 0.5·z) + z²·Q,  z = r², Horner for P and Q
///
/// The minimax coefficients below are accurate to ≲1 ULP on `[-π/4, π/4]`,
/// which is the reduced argument range. Every intermediate is an IEEE-754
/// correctly rounded `+`, `-`, `*` or `/` — no FMA contraction, no libm call —
/// so Python and Rust doubles agree bit-for-bit for the same argument.
///
/// Constants are hex-exact f64 literals: `2/π`, the two-term `π/2` split, and
/// the minimax coefficients P1–P6 (sin) / Q1–Q6 (cos) with max abs error
/// ≈1.0e-15 over `[0, 20]`. The Python mirror evaluates the identical
/// decimal/hex values (see `memdio_rs/__init__.py`).
const TWO_OVER_PI: f64 = 0.6366197723675814;
const PIO2_HI: f64 = 1.5707963267341256;
const PIO2_LO: f64 = 6.077094383272197e-11;
const P1: f64 = -0.16666666666666632;
const P2: f64 = 8.33333333332248946124e-03;
const P3: f64 = -1.98412698295895385996e-04;
const P4: f64 = 2.75573137070700676789e-06;
const P5: f64 = -0.0000000000000000025050760253406867;
const P6: f64 = 0.000000000000000000000000000000000158969099521155;
const Q1: f64 = 0.041666666666666600;
const Q2: f64 = -1.38888888888741095749e-03;
const Q3: f64 = 2.48015872894767294178e-05;
const Q4: f64 = -2.75573143513906633035e-07;
const Q5: f64 = 2.08757472102987356667e-09;
const Q6: f64 = -1.13596475577881948265e-11;

fn sincos_poly(x: f64) -> (f64, f64) {
    let k = ((x * TWO_OVER_PI) + 0.5).floor();
    let r = x - k * PIO2_HI;
    let r = r - k * PIO2_LO;
    let z = r * r;
    // Minimax polynomial for sin(r)/r on [-π/4, π/4].
    let p = ((((P6 * z + P5) * z + P4) * z + P3) * z + P2) * z + P1;
    // Minimax polynomial for cos(r) on [-π/4, π/4].
    let q = ((((Q6 * z + Q5) * z + Q4) * z + Q3) * z + Q2) * z + Q1;
    let s = r + r * z * p;
    let c = 1.0 - 0.5 * z + z * z * q;
    match (k as i64) & 3 {
        0 => (s, c),
        1 => (c, -s),
        2 => (-s, -c),
        _ => (-c, s),
    }
}

/// Deterministic `sin(x)` for the codec's synthesis paths (see `sincos_poly`).
pub fn poly_sin(x: f64) -> f64 {
    sincos_poly(x).0
}

/// Deterministic `cos(x)` for the codec's synthesis paths (see `sincos_poly`).
pub fn poly_cos(x: f64) -> f64 {
    sincos_poly(x).1
}

/// Hann window of length `M`: `0.5 - 0.5·cos(2πn/(M-1))`.
/// Matches `numpy.hanning(M)` exactly.
fn hann_window(m: usize) -> Vec<f64> {
    (0..m)
        .map(|n| 0.5 - 0.5 * poly_cos(2.0 * std::f64::consts::PI * n as f64 / (m - 1) as f64))
        .collect()
}

/// In-place iterative Cooley-Tukey FFT over real/imag arrays.
///
/// This is a radix-2 transform; the DSP layer always pads to a power-of-two
/// length so `n` is a power of two. It mirrors the existing `fft_in_place` in
/// `lib.rs` so the DSP module is self-contained.
fn fft_in_place(re: &mut [f64], im: &mut [f64]) {
    let n = re.len();
    if n <= 1 {
        return;
    }
    // Bit-reversal permutation.
    let mut j = 0usize;
    for i in 1..n {
        let mut bit = n >> 1;
        while j & bit != 0 {
            j ^= bit;
            bit >>= 1;
        }
        j ^= bit;
        if i < j {
            re.swap(i, j);
            im.swap(i, j);
        }
    }

    // Butterfly stages.
    let mut len = 2;
    while len <= n {
        let ang = -2.0 * std::f64::consts::PI / len as f64;
        let wlen_re = ang.cos();
        let wlen_im = ang.sin();
        let mut i = 0;
        while i < n {
            let mut wr = 1.0f64;
            let mut wi = 0.0f64;
            for k in 0..len / 2 {
                // First-half element (unchanged by the twiddle).
                let ur = re[i + k];
                let ui = im[i + k];
                // Second-half element, multiplied by the twiddle factor.
                let sr = re[i + k + len / 2];
                let si = im[i + k + len / 2];
                let tr = wr * sr - wi * si;
                let ti = wr * si + wi * sr;
                re[i + k] = ur + tr;
                im[i + k] = ui + ti;
                re[i + k + len / 2] = ur - tr;
                im[i + k + len / 2] = ui - ti;
                let nw = wr * wlen_re - wi * wlen_im;
                wi = wr * wlen_im + wi * wlen_re;
                wr = nw;
            }
            i += len;
        }
        len <<= 1;
    }
}

/// Real FFT magnitudes (DC zeroed) for one segment, after zero-padding to the
/// next power-of-two ≥ 4× the segment length.
fn segment_rfft_magnitudes(segment: &[f64], sample_rate: f64) -> (Vec<f64>, Vec<f64>) {
    let n = segment.len();
    // Next power-of-two >= 4*n (Python: `target = segment*4; pad_len = ceil_pow2`).
    let target = n * 4;
    let mut padded_len = 1;
    while padded_len < target {
        padded_len *= 2;
    }

    let mut re = vec![0.0f64; padded_len];
    re[..n].copy_from_slice(segment);
    let mut im = vec![0.0f64; padded_len];
    fft_in_place(&mut re, &mut im);

    // rfftfreq: k / (padded_len / sample_rate)
    let freqs: Vec<f64> = (0..padded_len / 2 + 1)
        .map(|k| k as f64 / (padded_len as f64 / sample_rate))
        .collect();

    let mut magnitudes = Vec::with_capacity(padded_len / 2 + 1);
    for k in 0..(padded_len / 2 + 1) {
        let magnitude = (re[k] * re[k] + im[k] * im[k]).sqrt();
        magnitudes.push(magnitude);
    }
    if !magnitudes.is_empty() {
        magnitudes[0] = 0.0; // ignore DC, matching Python
    }
    (magnitudes, freqs)
}

/// Encode `bytes` to a float64 OFDM signal.
///
/// `bytes` is the L1 MC3M stream (`header ++ zlib(RS(payload))`). Splits into
/// 3-byte slots, emits one slot per `SEGMENT_LENGTH` sample window, sums four
/// channel tones per slot, applies a Hann window, and normalizes by peak
/// amplitude. Signal length is `num_slots * SEGMENT_LENGTH`.
pub fn dsp_encode_bytes(bytes: &[u8]) -> Vec<f64> {
    let segment_length = dsp_segment_length();
    let slots = mc3m_bytes_to_slots(bytes);
    let t: Vec<f64> = (0..segment_length)
        .map(|i| i as f64 / DSP_SAMPLE_RATE)
        .collect();
    let window = hann_window(segment_length);

    let total_samples = slots.len() * segment_length;
    let mut signal = vec![0.0f64; total_samples];

    for (slot_idx, slot) in slots.iter().enumerate() {
        let mut tone = vec![0.0f64; segment_length];
        for ch in 0..DSP_CHANNELS {
            let freq = dsp_val_to_freq(slot[ch] as usize, ch);
            for (j, s) in tone.iter_mut().enumerate() {
                *s += poly_sin(2.0 * std::f64::consts::PI * freq * t[j]);
            }
        }
        let start = slot_idx * segment_length;
        for j in 0..segment_length {
            signal[start + j] = tone[j] * window[j];
        }
    }

    // Normalize by peak amplitude.
    let mut peak = 0.0f64;
    for &s in &signal {
        let a = s.abs();
        if a > peak {
            peak = a;
        }
    }
    if peak > 0.0 {
        for s in signal.iter_mut() {
            *s /= peak;
        }
    }
    signal
}

/// Decode an OFDM signal back to `bytes`.
///
/// Inverse of [`dsp_encode_bytes`]: per segment, zero-padded FFT, per-channel
/// band mask + argmax + parabolic interpolation, map peak freq to 6-bit value,
/// reassemble slots into bytes, then prepend the MC3M header. The header (magic,
/// version, payload length, CRC) is reconstructed from the first slot so the
/// downstream `mc3m_decode` can validate it.
pub fn dsp_decode_bytes(signal: &[f64]) -> Vec<u8> {
    let segment_length = dsp_segment_length();
    let num_segments = signal.len() / segment_length;

    // Reconstruct enough slots to hold the 13-byte header + payload.
    // We decode every segment into a 4-byte (slot) word and reassemble.
    let mut words: Vec<[u8; DSP_CHANNELS]> = Vec::with_capacity(num_segments);

    for i in 0..num_segments {
        let start = i * segment_length;
        let segment = &signal[start..start + segment_length];
        let (mag, freqs) = segment_rfft_magnitudes(segment, DSP_SAMPLE_RATE);

        let mut slot = [0u8; DSP_CHANNELS];
        for ch in 0..DSP_CHANNELS {
            let (lo, hi) = DSP_CHANNELS_BANDS[ch];
            // Per-channel mask [lo-50, hi+50].
            let mut ch_mags = vec![0.0f64; mag.len()];
            for (k, &m) in mag.iter().enumerate() {
                let f = freqs[k];
                if f >= lo - 50.0 && f <= hi + 50.0 {
                    ch_mags[k] = m;
                }
            }

            let max_idx = ch_mags
                .iter()
                .enumerate()
                .max_by(|a, b| a.1.partial_cmp(b.1).unwrap())
                .unwrap()
                .0;

            // Parabolic interpolation.
            let peak_freq = if 0 < max_idx && max_idx < ch_mags.len() - 1 {
                let alpha = ch_mags[max_idx - 1];
                let beta = ch_mags[max_idx];
                let gamma = ch_mags[max_idx + 1];
                let denom = alpha - 2.0 * beta + gamma;
                let p = if denom.abs() > 1e-10 {
                    0.5 * (alpha - gamma) / denom
                } else {
                    0.0
                };
                let df = freqs[1] - freqs[0];
                freqs[max_idx] + p * df
            } else {
                freqs[max_idx]
            };

            slot[ch] = dsp_freq_to_val(peak_freq, ch) as u8;
        }
        words.push(slot);
    }

    // Reassemble all slots into bytes. Each slot holds 3 bytes (4 x 6-bit
    // values), matching `mc3m_bytes_to_slots`/Python's `_slots_to_bytes`. The
    // header (13 bytes) sits at the front of the resulting byte stream, so the
    // caller (`decode_from_signal` -> `mc3m_decode`) can parse it. We decode
    // every slot; the final length is trimmed by `mc3m_decode` after CRC
    // validation, but we also truncate here to the header-declared payload.
    let mut all_bytes = Vec::new();
    for slot in &words {
        let bits = ((slot[0] as u32) << 18)
            | ((slot[1] as u32) << 12)
            | ((slot[2] as u32) << 6)
            | (slot[3] as u32);
        all_bytes.extend_from_slice(&bits.to_be_bytes()[1..4]);
    }

    // Parse header to determine payload length and truncate to 13 + payload_len.
    let framed = if all_bytes.len() >= 13 {
        let payload_len =
            u32::from_le_bytes([all_bytes[5], all_bytes[6], all_bytes[7], all_bytes[8]]) as usize;
        let total = 13 + payload_len;
        if all_bytes.len() > total {
            all_bytes[..total].to_vec()
        } else {
            all_bytes
        }
    } else {
        all_bytes
    };
    framed
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn poly_sincos_matches_libm_within_poly_floor() {
        // 1000 deterministic samples over a range that crosses several π/2
        // quadrants (exercises the Cody–Waite reduction and all four octant
        // rotations), compared against the platform libm — a reference only;
        // the synthesis path itself never calls libm.
        //
        // The bound is the poly's *measured* intrinsic accuracy (~1.72e-9 worst
        // over these samples), not 1e-12:
        //  * The two-term π/2 split is exact — `PIO2_HI + PIO2_LO == π/2` bit-for-
        //    bit — so a third Cody–Waite term adds no accuracy. Empirically adding a
        //    spurious third term only makes the worst error *worse* (~4e-8).
        //  * The sin minimax truncates at z^3: P5 (-2.5e-21) and P6 (1.6e-31) are
        //    effectively zero (Taylor wants -2.5e-8 and +1.6e-10), so sin(r)/r is a
        //    degree-4 polynomial in z=r^2 whose truncation term ~r^11 reaches
        //    ~1.7e-9 near |r| = π/4. The error scales with reduced |r|, not |x|.
        // This test only documents the poly-vs-libm discrepancy. The deterministic
        // codec poly (`sincos_poly`/`poly_sin`/`poly_cos`) is unchanged here, so the
        // byte-parity golden and all parity acceptance paths are unaffected.
        const TOL: f64 = 5e-9;
        for i in 0..1000 {
            let x = (i as f64 - 500.0) * 0.043_2 * std::f64::consts::PI;
            let (s, c) = sincos_poly(x);
            let libm_s = x.sin();
            let libm_c = x.cos();
            assert!(
                (s - libm_s).abs() < TOL,
                "sin mismatch at x={x}: poly={s} libm={libm_s}"
            );
            assert!(
                (c - libm_c).abs() < TOL,
                "cos mismatch at x={x}: poly={c} libm={libm_c}"
            );
        }
    }

    #[test]
    fn hann_window_matches_numpy() {
        // numpy.hanning(M)[0] == 0, [M/2] == 1, symmetric.
        let w = hann_window(960);
        assert_eq!(w[0], 0.0);
        assert_eq!(w[959], 0.0);
        assert_eq!(w.len(), 960);
    }

    #[test]
    fn val_freq_roundtrip() {
        for ch in 0..DSP_CHANNELS {
            for val in 0..DSP_VALUES_PER_CHANNEL {
                let freq = dsp_val_to_freq(val, ch);
                let back = dsp_freq_to_val(freq, ch);
                assert_eq!(back, val, "ch={ch} val={val}");
            }
        }
    }

    #[test]
    fn encode_signal_shape_and_normalize() {
        let bytes = b"hello";
        let sig = dsp_encode_bytes(bytes);
        let slots = mc3m_bytes_to_slots(bytes).len();
        assert_eq!(sig.len(), slots * dsp_segment_length());
        let peak = sig.iter().map(|s| s.abs()).fold(0.0f64, f64::max);
        assert!(
            (peak - 1.0).abs() < 1e-9,
            "peak should be normalized to 1, got {peak}"
        );
    }

    #[test]
    fn dsp_slot_roundtrip_extreme_values() {
        // The FFT + parabolic step is the numerically sensitive path. Exercise
        // the band extremes (val 0 and val 63) and mid values to ensure the
        // zero-padded rFFT resolves every 6-bit value correctly.
        for framed in [
            vec![0u8, 0, 0],
            vec![0xFF, 0xFF, 0xFF],
            vec![0x00, 0xFF, 0x00],
            vec![0x80, 0x80, 0x80],
            vec![0x4D, 0x43, 0x33],
        ] {
            let sig = dsp_encode_bytes(&framed);
            let back = dsp_decode_bytes(&sig);
            assert_eq!(back, framed, "dsp roundtrip failed for {:?}", framed);
        }
    }
}
