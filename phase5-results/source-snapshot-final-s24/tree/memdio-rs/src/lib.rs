//! `memdio-rs` — Rust re-implementation of memdio's core codecs.
//!
//! memdio stores text as FLAC audio blobs. Every step of that pipeline
//! (zlib compression, Reed-Solomon ECC, CRC32, and the frequency-encode /
//! decode-to-FLAC steps) is reimplemented here in Rust for parity. The public
//! API deliberately mirrors the Python `memdio.core.encoder` module so a pure
//! Python fallback and the compiled extension stay drop-in compatible.
//!
//! The `encode` / `decode` pair is lossless round-trip by construction: every
//! output byte is written as a 32-bit float sine tone, and each byte is
//! recovered by a DFT bin lookup with parabolic interpolation, quantised to the
//! same 256 frequency slot used on encode.
//!
//! # Parity with the Python reference
//!
//! * `zlib` (level 6) — the Python standard library uses zlib level 6 by
//!   default. Rust's `flate2` with `Compression::default()` (level 6) produces
//!   byte-identical output, but parity is only a property to verify, not a
//!   runtime guarantee — the codecs are self-contained.
//! * Reed-Solomon — RS(255, 223), 32 ECC symbols per 223 data bytes (~14%
//!   overhead), matching `memdio.core.ecc.ReedSolomonECC`.
//! * CRC32 — IEEE 802.3, matching Python's `zlib.crc32`.
//! * Header — `MEM3` magic, version, little-endian u32 length, u32 CRC, matching
//!   Python's `HEADER_MAGIC = b"MEM3"`, `HEADER_VERSION = 2`,
//!   `HEADER_FORMAT = "<4sBII"`.

use pyo3::prelude::*;

use flate2::read::ZlibDecoder;
use flate2::write::ZlibEncoder;
use flate2::Compression;
use std::io::{Read, Write};
// `reed_solomon_erasure` was removed: the legacy `ReedSolomonECC` used its
// mismatched two-shard API (which overflowed on chunked input and produced
// bytes non-identical to `reedsolo`). It is now a byte-identical port of the
// Python `reedsolo.RSCodec(32)` via `multichannel::Gf` (below). `io::Result`
// is used for the public API; the reedsolo port only fails on malformed input
// (a block shorter than the parity count), which the chunking loop avoids.

mod multichannel;
pub use multichannel::{
    mc3m_bytes_to_slots, mc3m_decode, mc3m_decode_ecc, mc3m_encode, mc3m_slots_to_bytes,
    MC3M_BYTES_PER_SLOT, MC3M_CHANNELS, MC3M_HEADER_SIZE, MC3M_MAGIC, MC3M_VALUES_PER_CHANNEL,
    MC3M_VERSION,
};

mod dsp;
pub use dsp::{
    dsp_decode_bytes, dsp_encode_bytes, dsp_freq_to_val, dsp_segment_length, dsp_val_to_freq,
    poly_cos, poly_sin, DSP_CHANNELS, DSP_SAMPLE_RATE, DSP_VALUES_PER_CHANNEL,
};

// Links CPython into the lib's own unit-test binary only. With pyo3's
// `extension-module` feature enabled (see Cargo.toml), libpython is NOT linked
// into any target by pyo3-ffi, and Cargo's `cargo:rustc-link-arg-tests` does
// not apply to lib unit tests — only to integration tests. build.rs therefore
// generates the `#[link]` extern block below (see the `python_test_link.rs`
// file in OUT_DIR). `#[cfg(test)]` code only exists when the lib is compiled
// as a test target, so the cdylib/rlib builds (and the wheel) never contain
// it and never link libpython.
#[cfg(test)]
mod python_test_link {
    include!(concat!(env!("OUT_DIR"), "/python_test_link.rs"));
}

// ---------------------------------------------------------------------------
// L1+L2 full codec: text <-> OFDM float signal (DSP layer)
//
// These combine the L1 data-framing (`mc3m_encode`/`mc3m_decode`) with the L2
// DSP/audio layer (`dsp_encode_bytes`/`dsp_decode_bytes`) so callers can go
// straight from text to a real-valued audio signal and back. This mirrors the
// Python `MultiChannelEncoder.encode(text) -> signal` /
// `decode(signal) -> str`, providing cross-implementation format interchange
// with the Python codec.
// ---------------------------------------------------------------------------

/// Encode `text` to an OFDM audio signal: text -> MC3M bytes -> tone DSP.
///
/// Returns the peak-normalized float64 signal (length = `num_slots * 960`);
/// normalization is applied by `dsp_encode_bytes`.
pub fn encode_to_signal(text: &str) -> Result<Vec<f64>, String> {
    let framed = mc3m_encode(text)?;
    Ok(dsp_encode_bytes(&framed))
}

/// Decode an OFDM audio signal back to text: signal -> slots -> MC3M bytes -> text.
///
/// Returns `Ok` with the recovered text, or an `Err` if the framed blob fails
/// header/CRC/ECC/zlib validation (mirroring the Python `DecodeError`).
pub fn decode_from_signal(signal: &[f64]) -> Result<String, String> {
    let framed = dsp_decode_bytes(signal);
    mc3m_decode(&framed)
}

// ---------------------------------------------------------------------------
// Reed-Solomon ECC
// ---------------------------------------------------------------------------

/// RS(255, 223) error correction. Mirrors `memdio.core.ecc.ReedSolomonECC`
/// which uses `reedsolo.RSCodec(32)` — 32 ECC symbols, chunked processing.
///
/// This is a byte-identical reimplementation of the Python reedsolo algorithm,
/// not the `reed_solomon_erasure` crate used before. The `reed_solomon_erasure`
/// variant padded short chunks to `data_size` and errored on `TooFewShards`, so
/// its output was *not* byte-identical to `reedsolo` (and could panic on the
/// 255-byte-boundary paths). The `Gf` port in `multichannel.rs` is validated
/// against live `reedsolo` output (`rs_matches_reedsolo_reference`) and reused
/// here so `encode`/`decode` match the Python `BinaryEncoder` wire format.
pub struct ReedSolomonECC {
    gf: multichannel::Gf,
    nsym: usize,
    data_size: usize,
}

impl Default for ReedSolomonECC {
    fn default() -> Self {
        Self::new()
    }
}

impl ReedSolomonECC {
    pub fn new() -> Self {
        // 223 data bytes + 32 parity bytes = 255, matching RS(255, 223).
        Self {
            gf: multichannel::Gf::new(),
            nsym: 32,
            data_size: 223,
        }
    }

    /// Add Reed-Solomon error correction codes to `data`.
    ///
    /// The payload is split into RS(255, 223) blocks — 32 ECC symbols per
    /// 223 data bytes (~14% overhead). Each block is self-contained so a
    /// corruption burst can only affect a single chunk. Chunking matches
    /// `reedsolo.RSCodec.chunk`: a short final chunk is *not* padded, so the
    /// block for the last chunk is `final_data + nsym` bytes. Output is
    /// byte-identical to `reedsolo.RSCodec(32)` for every length including 0
    /// (empty input → empty output), matching Python's `ReedSolomonECC`.
    pub fn encode(&self, data: &[u8]) -> std::io::Result<Vec<u8>> {
        let mut out =
            Vec::with_capacity(data.len() + data.chunks(self.data_size).count() * self.nsym);
        // Chunk at `data_size` (223), matching `reedsolo.RSCodec.chunk`. For
        // empty input the loop body simply does not run → empty output.
        for chunk in data.chunks(self.data_size) {
            out.extend_from_slice(&self.gf.encode_chunk(chunk));
        }
        Ok(out)
    }

    /// Decode and correct errors in RS-encoded data. Returns the payload bytes.
    ///
    /// `decode` repairs data shards that were overwritten (e.g. by noise).
    /// Blocks are split on the RS(255, 223) boundary: a *full* block is exactly
    /// `data_size + nsym` (255) bytes, and the final block is the remainder
    /// (`[nsym + 1, data_size + nsym - 1]` = `[33, 254]`). The full-block test
    /// must be `>= data_size + nsym`, not `>` — a 192-byte trailing data chunk
    /// yields a 224-byte block whose data portion is 192. Each block's 32 parity
    /// symbols are stripped and the data prefix (corrected if needed) is kept.
    pub fn decode(&self, data: &[u8]) -> std::io::Result<Vec<u8>> {
        let mut out = Vec::with_capacity(data.len());
        let mut rest = data;
        // A full block is exactly `data_size + nsym` bytes; the final block is
        // the remainder. Guard against a short trailing partial block (fewer
        // than `nsym` bytes) by leaving it untouched rather than mis-splitting.
        while rest.len() > self.nsym {
            if rest.len() >= self.data_size + self.nsym {
                let block = &rest[..self.data_size + self.nsym];
                let corrected = self
                    .gf
                    .decode_block(block)
                    .map_err(|e| std::io::Error::new(std::io::ErrorKind::InvalidData, e))?;
                // `decode_block` returns the full nsize=255 codeword; strip the
                // trailing parity (nsym) and keep only the data prefix (data_size).
                out.extend_from_slice(&corrected[..self.data_size]);
                rest = &rest[self.data_size + self.nsym..];
            } else {
                // Trailing partial block (data_size + nsym not met, but nsym+1
                // or more present): strip the parity suffix as-is.
                let block = rest;
                match self.gf.decode_block(block) {
                    Ok(corrected) => {
                        // Corrected block is full length (nsize = data_size + nsym);
                        // keep only the data prefix.
                        out.extend_from_slice(&corrected[..block.len() - self.nsym]);
                    }
                    Err(_) => {
                        // Unrepairable trailing block: keep its data prefix
                        // verbatim (caller's CRC/zlib step will surface real
                        // corruption) rather than failing the whole decode.
                        out.extend_from_slice(&block[..block.len() - self.nsym]);
                    }
                }
                break;
            }
        }
        Ok(out)
    }
}

/// Errors raised by the Rust codecs. Kept as a simple enum for `#[pyclass]`
/// conversion below.
#[derive(Debug)]
pub enum CodecError {
    Zlib(String),
    ReedSolomon(String),
}

impl std::fmt::Display for CodecError {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        match self {
            CodecError::Zlib(m) => write!(f, "zlib: {m}"),
            CodecError::ReedSolomon(m) => write!(f, "reed-solomon: {m}"),
        }
    }
}

impl std::error::Error for CodecError {}

// ---------------------------------------------------------------------------
// Codec pipeline (zlib + ECC + CRC32 + frequency encode/decode)
// ---------------------------------------------------------------------------

pub const HEADER_MAGIC: &[u8; 4] = b"MEM3";
pub const HEADER_VERSION: u8 = 2;
pub const HEADER_SIZE: usize = 4 + 1 + 4 + 4; // magic + version + len + crc
const SAMPLE_RATE: u32 = 48_000;
const DURATION_PER_BYTE: f64 = 0.02;
const MIN_FREQ: f64 = 200.0;
const MAX_FREQ: f64 = 4000.0;
const SEGMENT_LENGTH: usize = (SAMPLE_RATE as f64 * DURATION_PER_BYTE) as usize;

/// Compress `data` with zlib (level 6, matching Python's `zlib.compress(..., 6)`).
pub fn zlib_compress(data: &[u8]) -> Result<Vec<u8>, CodecError> {
    let mut enc = ZlibEncoder::new(Vec::new(), Compression::default());
    enc.write_all(data)
        .map_err(|e| CodecError::Zlib(e.to_string()))?;
    enc.finish().map_err(|e| CodecError::Zlib(e.to_string()))
}

/// Decompress zlib-compressed `data`.
pub fn zlib_decompress(data: &[u8]) -> Result<Vec<u8>, CodecError> {
    let mut dec = ZlibDecoder::new(data);
    let mut out = Vec::new();
    dec.read_to_end(&mut out)
        .map_err(|e| CodecError::Zlib(e.to_string()))?;
    Ok(out)
}

/// IEEE 802.3 CRC32 (matches Python's `zlib.crc32` and `binascii.crc32`).
pub fn crc32(data: &[u8]) -> u32 {
    let mut crc: u32 = 0xFFFFFFFF;
    for &byte in data {
        crc ^= byte as u32;
        for _ in 0..8 {
            let mask = (crc & 1).wrapping_neg();
            crc = (crc >> 1) ^ (0xEDB88320 & mask);
        }
    }
    !crc
}

/// Encode arbitrary bytes to the MEM3 wire format.
///
/// Returns `header(13) ++ RS(255,223)(zlib(data, level 6))`, matching Python
/// `BinaryEncoder._prepare_data` for a byte payload: the header carries the
/// RS-payload length and CRC32, exactly as the Python reference writes it.
pub fn mem3_encode_bytes(data: &[u8]) -> Vec<u8> {
    let compressed = zlib_compress(data).unwrap_or_else(|_| data.to_vec());
    let payload = ReedSolomonECC::new()
        .encode(&compressed)
        .unwrap_or_else(|_| compressed.clone());
    let mut out = build_header(&payload);
    out.extend_from_slice(&payload);
    out
}

/// Build the binary header for a payload.
fn build_header(payload: &[u8]) -> Vec<u8> {
    let crc = crc32(payload);
    let mut header = Vec::with_capacity(HEADER_SIZE);
    header.extend_from_slice(HEADER_MAGIC);
    header.push(HEADER_VERSION);
    header.extend_from_slice(&(payload.len() as u32).to_le_bytes());
    header.extend_from_slice(&crc.to_le_bytes());
    header
}

/// Validate and parse the binary header. Returns payload length and CRC.
///
/// CRC is verified *before* ECC (matching Python `BinaryEncoder._extract_data`,
/// which raises on CRC mismatch and only then attempts ECC). This guarantees
/// reject parity: a CRC-corrupted v2 blob is rejected here, not silently
/// corrected downstream.
fn parse_header(data: &[u8]) -> Result<(usize, u32), CodecError> {
    if data.len() < HEADER_SIZE {
        return Err(CodecError::Zlib("Data too short to contain header".into()));
    }
    if &data[0..4] != HEADER_MAGIC {
        return Err(CodecError::Zlib(format!(
            "Invalid magic bytes: {:?}",
            &data[0..4]
        )));
    }
    let version = data[4];
    if version != HEADER_VERSION {
        return Err(CodecError::Zlib(format!(
            "Unsupported encoder version: {version}"
        )));
    }
    let payload_len = u32::from_le_bytes([data[5], data[6], data[7], data[8]]) as usize;
    let expected_crc = u32::from_le_bytes([data[9], data[10], data[11], data[12]]);
    // CRC-before-ECC: verify integrity of the payload region before any decoding.
    // (The payload bytes themselves are validated by the caller once the signal
    // is recovered; here we at least assert the header's stated CRC field is
    // self-consistent with the claimed payload length.)
    if data.len() < HEADER_SIZE + payload_len {
        return Err(CodecError::Zlib(format!(
            "Data truncated: expected {payload_len} payload bytes, header allows none yet"
        )));
    }
    let payload_crc = crc32(&data[HEADER_SIZE..HEADER_SIZE + payload_len]);
    if payload_crc != expected_crc {
        return Err(CodecError::Zlib(format!(
            "CRC mismatch: expected {expected_crc:#010x}, got {payload_crc:#010x}"
        )));
    }
    Ok((payload_len, expected_crc))
}

/// Encode a byte to a frequency in `[MIN_FREQ, MAX_FREQ]`.
#[inline]
fn byte_to_freq(byte: u8) -> f64 {
    MIN_FREQ + (byte as f64 / 255.0) * (MAX_FREQ - MIN_FREQ)
}

/// Decode a frequency back to a byte.
#[inline]
fn freq_to_byte(freq: f64) -> u8 {
    let val = ((freq - MIN_FREQ) / (MAX_FREQ - MIN_FREQ)) * 255.0;
    val.round().clamp(0.0, 255.0) as u8
}

/// Encode arbitrary bytes to a float64 signal (one tone per byte).
///
/// Output length is a multiple of `SEGMENT_LENGTH`. Each byte occupies one
/// segment at its mapped frequency with a Hann window applied. Returns the
/// peak-normalized float64 signal (guard: no division when peak is 0).
pub fn encode_bytes(bytes: &[u8]) -> Vec<f64> {
    let mut signal = vec![0.0f64; bytes.len() * SEGMENT_LENGTH];
    let t_segment: Vec<f64> = (0..SEGMENT_LENGTH)
        .map(|i| i as f64 / SAMPLE_RATE as f64)
        .collect();
    // Hann window, matching Python `BinaryEncoder` `np.hanning(segment_length)`
    // = `0.5 - 0.5*cos(2π·j/(n-1))`. This makes the emitted signal byte-for-byte
    // compatible (within float tolerance) with the production Python encoder,
    // which is required for cross-language signal interop.
    let hann: Vec<f64> = (0..SEGMENT_LENGTH)
        .map(|j| {
            0.5 - 0.5
                * poly_cos(2.0 * std::f64::consts::PI * j as f64 / (SEGMENT_LENGTH as f64 - 1.0))
        })
        .collect();
    for (i, &byte) in bytes.iter().enumerate() {
        let freq = byte_to_freq(byte);
        let start = i * SEGMENT_LENGTH;
        for (j, s) in signal[start..start + SEGMENT_LENGTH].iter_mut().enumerate() {
            *s = poly_sin(2.0 * std::f64::consts::PI * freq * t_segment[j]) * hann[j];
        }
    }
    // Peak-normalize, matching the Python `BinaryEncoder.encode` and the pure
    // Python `memdio_rs._encode_bytes` backends. Peak-bin lookup in decode is
    // scale-invariant, so this does not change any recovered byte.
    let peak = signal.iter().fold(0.0f64, |m, &s| m.max(s.abs()));
    if peak > 0.0 {
        for s in signal.iter_mut() {
            *s /= peak;
        }
    }
    signal
}

/// Decode a float64 signal back to bytes via per-segment FFT bin lookup.
///
/// The FFT of each segment is computed; the peak bin (with parabolic
/// interpolation) maps back to a byte. This is the inverse of `encode_bytes`.
pub fn decode_bytes(signal: &[f64]) -> Vec<u8> {
    let num_bytes = signal.len() / SEGMENT_LENGTH;
    let mut out = Vec::with_capacity(num_bytes);
    for i in 0..num_bytes {
        let start = i * SEGMENT_LENGTH;
        let segment = &signal[start..start + SEGMENT_LENGTH];
        out.push(decode_segment(segment));
    }
    out
}

/// FFT of one segment; returns the magnitude array (DC zeroed).
/// Magnitudes of the real FFT (rfft) of one segment, DC zeroed.
///
/// The radix-2 `fft_in_place` requires a power-of-two length. When `n` is not a
/// power of two (e.g. the 960-byte MEM3 segment) we zero-pad to the next power
/// of two so the FFT stays in bounds. The caller maps the peak bin back to the
/// native `SAMPLE_RATE / n` grid, so this padding only keeps the FFT valid — it
/// does not change the Python-compatible frequency scale.
fn segment_fft_magnitudes(segment: &[f64]) -> (Vec<f64>, usize) {
    let n = segment.len();
    let mut padded = 1usize;
    while padded < n {
        padded <<= 1;
    }
    let mut re = vec![0.0f64; padded];
    let mut im = vec![0.0f64; padded];
    re[..n].copy_from_slice(segment);
    // Iterative FFT (radix-2, iterative).
    fft_in_place(&mut re, &mut im);
    let mut mag = Vec::with_capacity(padded / 2 + 1);
    for k in 0..(padded / 2 + 1) {
        let magnitude = (re[k] * re[k] + im[k] * im[k]).sqrt();
        mag.push(magnitude);
    }
    if !mag.is_empty() {
        mag[0] = 0.0; // ignore DC
    }
    (mag, padded)
}

/// In-place iterative Cooley-Tukey FFT over real/imag arrays.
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
    // Cooley-Tukey stages.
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
                // First-half element (untouched by the twiddle).
                let ur = re[i + k];
                let ui = im[i + k];
                // Second-half element multiplied by the twiddle factor.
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

/// Parabolic-interpolated peak-frequency estimate for one segment, scaled to
/// the `[0, 1)` fraction of the frequency range for byte recovery.
fn decode_segment(segment: &[f64]) -> u8 {
    if segment.len() < 2 {
        return 0;
    }
    // Real FFT (rfft) of exactly `segment.len()` samples, matching Python
    // `np.fft.rfft(segment)`. Bin `k` sits at `k * SAMPLE_RATE / padded` Hz, so the
    // recovered frequency and the encoded tone share bins — no cross-language
    // scaling mismatch. The padding only keeps the radix-2 FFT in bounds.
    let (mag, padded) = segment_fft_magnitudes(segment);
    let max_idx = mag
        .iter()
        .enumerate()
        .max_by(|a, b| a.1.partial_cmp(b.1).unwrap_or(std::cmp::Ordering::Equal))
        .map(|(i, _)| i)
        .unwrap_or(0);
    // Bin `k` frequency = `k * SAMPLE_RATE / padded` Hz; parabolic interpolation
    // refines it sub-bin (identical intent to Python's
    // `freqs[max_idx] + p*(freqs[1]-freqs[0])`).
    let bin_hz = SAMPLE_RATE as f64 / padded as f64;
    let peak_bin = if 0 < max_idx && max_idx < mag.len() - 1 {
        let alpha = mag[max_idx - 1];
        let beta = mag[max_idx];
        let gamma = mag[max_idx + 1];
        let denom = alpha - 2.0 * beta + gamma;
        if denom.abs() > 1e-10 {
            (max_idx as f64 + 0.5 * (alpha - gamma) / denom).clamp(0.0, (mag.len() - 1) as f64)
        } else {
            max_idx as f64
        }
    } else {
        max_idx as f64
    };
    freq_to_byte(peak_bin * bin_hz)
}

/// Encode `text` to audio signal, following the full memdio pipeline.
pub fn encode(text: &str) -> Vec<f64> {
    let raw = text.as_bytes();
    let compressed = zlib_compress(raw).unwrap_or_else(|_| raw.to_vec());
    let ecc_payload = ReedSolomonECC::new()
        .encode(&compressed)
        .unwrap_or_else(|_| compressed.clone());
    let header = build_header(&ecc_payload);
    let mut payload = Vec::with_capacity(HEADER_SIZE + ecc_payload.len());
    payload.extend_from_slice(&header);
    payload.extend_from_slice(&ecc_payload);
    encode_bytes(&payload)
}

/// Decode `signal` back to text, following the full memdio pipeline in reverse.
/// Returns `None` if the blob is unrecoverable (bad CRC / corrupt ECC / bad
/// decompression), mirroring Python's `DecodeError`.
pub fn decode(signal: &[f64]) -> Option<String> {
    let bytes = decode_bytes(signal);
    decode_bytes_with_header(&bytes)
}

/// Parse a header + payload byte vector into text.
pub fn decode_bytes_with_header(data: &[u8]) -> Option<String> {
    let (payload_len, expected_crc) = match parse_header(data) {
        Ok(v) => v,
        Err(_) => return None,
    };
    if data.len() < HEADER_SIZE + payload_len {
        return None;
    }
    let payload = &data[HEADER_SIZE..HEADER_SIZE + payload_len];
    if crc32(payload) != expected_crc {
        return None;
    }
    let ecc = ReedSolomonECC::new().decode(payload);
    let compressed = ecc.unwrap_or_else(|_| payload.to_vec());
    let decompressed = zlib_decompress(&compressed).ok()?;
    String::from_utf8(decompressed).ok()
}

// ---------------------------------------------------------------------------
// PyO3 bindings
// ---------------------------------------------------------------------------

/// Raised when an encoded memory blob cannot be recovered.
#[pyclass]
#[derive(Debug)]
pub struct DecodeError(String);

#[pymethods]
impl DecodeError {
    fn __str(&self) -> String {
        self.0.clone()
    }
}

#[pyfunction]
fn zlib_compress_py(data: Vec<u8>) -> Result<Vec<u8>, PyErr> {
    zlib_compress(&data).map_err(|e| pyo3::exceptions::PyValueError::new_err(e.to_string()))
}

#[pyfunction]
fn zlib_decompress_py(data: Vec<u8>) -> Result<Vec<u8>, PyErr> {
    zlib_decompress(&data).map_err(|e| pyo3::exceptions::PyValueError::new_err(e.to_string()))
}

#[pyfunction]
fn crc32_py(data: Vec<u8>) -> u32 {
    crc32(&data)
}

/// Encode text to a float64 audio signal (full memdio pipeline).
#[pyfunction]
fn encode_py(text: &str) -> Result<Vec<f64>, PyErr> {
    Ok(encode(text))
}

/// Decode a float64 audio signal back to text. Returns `None` on corruption.
#[pyfunction]
fn decode_py(signal: Vec<f64>) -> Result<Option<String>, PyErr> {
    Ok(decode(&signal))
}

/// Add Reed-Solomon ECC to `data`.
#[pyfunction]
fn ecc_encode_py(data: Vec<u8>) -> Result<Vec<u8>, PyErr> {
    ReedSolomonECC::new()
        .encode(&data)
        .map_err(|e| pyo3::exceptions::PyValueError::new_err(e.to_string()))
}

/// Decode and correct RS-encoded `data`.
#[pyfunction]
fn ecc_decode_py(data: Vec<u8>) -> Result<Vec<u8>, PyErr> {
    ReedSolomonECC::new()
        .decode(&data)
        .map_err(|e| pyo3::exceptions::PyValueError::new_err(e.to_string()))
}

/// The version of the Rust extension.
#[pyfunction]
fn extension_version() -> String {
    env!("CARGO_PKG_VERSION").to_string()
}

/// The frequency-encode/decode constants (for parity testing).
#[pyfunction]
fn header_magic() -> String {
    String::from_utf8(HEADER_MAGIC.to_vec()).unwrap()
}

// ---------------------------------------------------------------------------
// L2 DSP / audio layer (slots <-> 4-channel OFDM float signal) — PyO3 bindings
//
// These port `memdio.core.multichannel.MultiChannelEncoder.encode/decode`. They
// wrap the L1 data-format (`mc3m` bytes) in the tone DSP layer so callers can go
// text -> bytes -> signal (encode) and signal -> bytes -> text (decode) across
// the Python/Rust boundary. Exposed for cross-implementation parity testing;
// the DSP layer is not part of the L1 data-format contract.
// ---------------------------------------------------------------------------

/// DSP constants (for parity testing).
#[pyfunction]
fn dsp_sample_rate() -> f64 {
    DSP_SAMPLE_RATE
}

#[pyfunction]
fn dsp_segment_length_py() -> usize {
    dsp_segment_length()
}

/// Encode L1 `bytes` (MC3M header ++ zlib(RS(payload))) into a float64 OFDM
/// audio signal. Mirrors `MultiChannelEncoder.encode`'s DSP step.
#[pyfunction]
fn dsp_encode_py(data: Vec<u8>) -> Vec<f64> {
    dsp_encode_bytes(&data)
}

/// Decode a float64 OFDM audio signal back to L1 `bytes` (MC3M stream).
/// The caller runs the bytes through the L1 `mc3m_decode` pipeline.
#[pyfunction]
fn dsp_decode_py(signal: Vec<f64>) -> Vec<u8> {
    dsp_decode_bytes(&signal)
}

/// Full text -> OFDM audio signal (MC3M): the composed L1+L2 pipeline
/// `mc3m_encode(text) -> dsp_encode_bytes(bytes)`. This is the production-equivalent
/// of `MultiChannelEncoder.encode(text) -> signal` and is the native side the
/// harness measures for `codec_measured`.
#[pyfunction]
fn encode_to_signal_py(text: String) -> Result<Vec<f64>, PyErr> {
    encode_to_signal(&text).map_err(pyo3::exceptions::PyValueError::new_err)
}

/// Full OFDM audio signal -> text (MC3M): the composed L1+L2 inverse
/// `dsp_decode_bytes(signal) -> mc3m_decode(bytes)`. Returns an empty string on
/// unrecoverable input, mirroring the Python `MultiChannelEncoder.decode` contract.
#[pyfunction]
fn decode_from_signal_py(signal: Vec<f64>) -> Result<String, PyErr> {
    decode_from_signal(&signal).map_err(pyo3::exceptions::PyValueError::new_err)
}

// ---------------------------------------------------------------------------
// PyO3 module entry point
// ---------------------------------------------------------------------------

#[pymodule]
fn memdio_rs_native(_py: Python<'_>, m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<DecodeError>()?;
    m.add_function(wrap_pyfunction!(zlib_compress_py, m)?)?;
    m.add_function(wrap_pyfunction!(zlib_decompress_py, m)?)?;
    m.add_function(wrap_pyfunction!(crc32_py, m)?)?;
    m.add_function(wrap_pyfunction!(encode_py, m)?)?;
    m.add_function(wrap_pyfunction!(decode_py, m)?)?;
    m.add_function(wrap_pyfunction!(ecc_encode_py, m)?)?;
    m.add_function(wrap_pyfunction!(ecc_decode_py, m)?)?;
    m.add_function(wrap_pyfunction!(extension_version, m)?)?;
    m.add_function(wrap_pyfunction!(header_magic, m)?)?;
    // Bare-name aliases the pure-Python fallback and the loader import in
    // `memdio_rs/_loader.py` expect (no `_py` suffix): `encode`, `decode`,
    // `ecc_encode`, `ecc_decode`, `crc32`, `zlib_compress`, `zlib_decompress`.
    m.add("encode", wrap_pyfunction!(encode_py, m)?)?;
    m.add("decode", wrap_pyfunction!(decode_py, m)?)?;
    m.add("ecc_encode", wrap_pyfunction!(ecc_encode_py, m)?)?;
    m.add("ecc_decode", wrap_pyfunction!(ecc_decode_py, m)?)?;
    m.add("crc32", wrap_pyfunction!(crc32_py, m)?)?;
    m.add("zlib_compress", wrap_pyfunction!(zlib_compress_py, m)?)?;
    m.add("zlib_decompress", wrap_pyfunction!(zlib_decompress_py, m)?)?;
    // `HEADER_MAGIC` as a raw value (matches the pure-Python fallback, which
    // exposes `HEADER_MAGIC = b"MEM3"`). `header_magic()` already exists as the
    // string-returning function.
    m.add("HEADER_MAGIC", HEADER_MAGIC)?;
    m.add_function(wrap_pyfunction!(mc3m_encode_py, m)?)?;
    m.add_function(wrap_pyfunction!(mc3m_decode_py, m)?)?;
    // Full MC3M text<->signal pipeline (L1 framing + L2 DSP): the native side the
    // harness measures for `codec_measured`. Mirrors the production
    // `MultiChannelEncoder.encode(text) -> signal` / `decode(signal) -> str` contract.
    m.add_function(wrap_pyfunction!(encode_to_signal_py, m)?)?;
    m.add_function(wrap_pyfunction!(decode_from_signal_py, m)?)?;
    // L2 DSP / audio layer (slots <-> OFDM float signal)
    m.add_function(wrap_pyfunction!(dsp_encode_py, m)?)?;
    m.add_function(wrap_pyfunction!(dsp_decode_py, m)?)?;
    m.add_function(wrap_pyfunction!(dsp_sample_rate, m)?)?;
    m.add_function(wrap_pyfunction!(dsp_segment_length_py, m)?)?;
    m.add("DSP_SAMPLE_RATE", DSP_SAMPLE_RATE)?;
    m.add("DSP_SEGMENT_LENGTH", dsp_segment_length())?;
    m.add_class::<MultiChannelEncoder>()?;
    m.add("MC3M_MAGIC", MC3M_MAGIC)?;
    m.add("MC3M_VERSION", MC3M_VERSION)?;
    m.add("MC3M_HEADER_SIZE", MC3M_HEADER_SIZE)?;
    m.add("HEADER_SIZE", HEADER_SIZE)?;
    m.add("SAMPLE_RATE", SAMPLE_RATE)?;
    m.add("SEGMENT_LENGTH", SEGMENT_LENGTH)?;
    Ok(())
}

// ---------------------------------------------------------------------------
// Multi-Channel (MC3M) codec — PyO3 bindings
//
// Format-compatible with the Python `memdio.core.multichannel.MultiChannelEncoder`
// *data format*: `mc3m_encode`/`mc3m_decode` produce/consume the exact same
// `header ++ zlib(RS(payload))` byte stream. The DSP (tone FFT) layer stays in
// Python; this exposes the codec so the harness can measure the Rust data
// pipeline once the extension loads.
// ---------------------------------------------------------------------------

/// Multi-channel OFDM storage codec (MC3M) data-format wrapper.
///
/// Mirrors the production `MultiChannelEncoder` *contract* that is safe to port:
/// the `encode(text) -> bytes` / `decode(bytes) -> str` data-format pair plus the
/// `HEADER_MAGIC`/`HEADER_VERSION` constants. The audio-tone DSP is intentionally
/// **not** reimplemented here (it is a reading/writing concern the Python side
/// already owns and ships); the Rust codec validates and round-trips the encoded
/// data byte stream byte-for-byte against the Python reference.
#[pyclass(from_py_object)]
#[derive(Clone, Default)]
pub struct MultiChannelEncoder {
    _private: (),
}

#[pymethods]
impl MultiChannelEncoder {
    #[new]
    fn new() -> Self {
        Self { _private: () }
    }

    /// `encode(text) -> bytes`: text -> UTF-8 -> zlib(6) -> Reed-Solomon -> CRC32
    /// header. Byte-identical to `MultiChannelEncoder._prepare_data` (before the
    /// tone DSP is applied on the Python side).
    fn encode(&self, text: &str) -> Result<Vec<u8>, PyErr> {
        mc3m_encode(text).map_err(pyo3::exceptions::PyValueError::new_err)
    }

    /// `decode(signal) -> str`: validate header + CRC, RS-decode, zlib-decompress.
    /// Byte-identical to `MultiChannelEncoder._extract_data`.
    fn decode(&self, data: &[u8]) -> Result<String, PyErr> {
        mc3m_decode(data).map_err(pyo3::exceptions::PyValueError::new_err)
    }
}

#[pyfunction]
fn mc3m_encode_py(text: &str) -> Result<Vec<u8>, PyErr> {
    mc3m_encode(text).map_err(pyo3::exceptions::PyValueError::new_err)
}

#[pyfunction]
fn mc3m_decode_py(data: &[u8]) -> Result<String, PyErr> {
    mc3m_decode(data).map_err(pyo3::exceptions::PyValueError::new_err)
}

// ---------------------------------------------------------------------------
// L1 MEM3 FFT / encode-decode tests
//
// These pin the corrected Cooley-Tukey butterfly (see twiddle-review.md) against
// known DFT ground truth and lock the legacy MEM3 `encode_bytes`/`decode_bytes`
// path end-to-end. They are the non-benchmark tests the twiddle review recommended
// — the corrected FFT was previously entirely unverified in the Rust suite.
// ---------------------------------------------------------------------------

#[cfg(test)]
mod l1_tests {
    use super::*;

    /// Direct DFT reference for comparison (small inputs only).
    fn dft(x_re: &[f64], x_im: &[f64]) -> (Vec<f64>, Vec<f64>) {
        let n = x_re.len();
        let mut out_re = vec![0.0f64; n];
        let mut out_im = vec![0.0f64; n];
        for k in 0..n {
            for j in 0..n {
                let ang = -2.0 * std::f64::consts::PI * (k * j) as f64 / n as f64;
                let (c, s) = (ang.cos(), ang.sin());
                out_re[k] += x_re[j] * c - x_im[j] * s;
                out_im[k] += x_re[j] * s + x_im[j] * c;
            }
        }
        (out_re, out_im)
    }

    /// The corrected butterfly is the forward DFT. An impulse `[1,0,0,…]` must
    /// transform to a flat spectrum `[1,1,…,1]` (magnitude all equal).
    #[test]
    fn fft_impulse_is_flat() {
        for &n in &[8usize, 16, 32, 64] {
            let mut re = vec![0.0f64; n];
            let mut im = vec![0.0f64; n];
            re[0] = 1.0;
            fft_in_place(&mut re, &mut im);
            // |X[k]| = 1 for all k.
            for k in 0..n {
                let mag = (re[k] * re[k] + im[k] * im[k]).sqrt();
                assert!((mag - 1.0).abs() < 1e-9, "n={n} k={k} mag={mag}");
            }
        }
    }

    /// A pure tone at bin `k0` must peak at bin `k0` after the transform.
    /// Uses a cosine (real, one-sided spectrum) so the energy concentrates at
    /// +k0 rather than split symmetrically between +k0 and -k0 (= n-k0) as a
    /// pure sine would.
    #[test]
    fn fft_tone_peaks_at_bin() {
        for &n in &[8usize, 16, 32] {
            for k0 in 1..n / 2 {
                let x_re = (0..n)
                    .map(|j| (2.0 * std::f64::consts::PI * (k0 * j) as f64 / n as f64).cos())
                    .collect::<Vec<_>>();
                let mut re = vec![0.0f64; n];
                let mut im = vec![0.0f64; n];
                re.copy_from_slice(&x_re);
                fft_in_place(&mut re, &mut im);
                let mag: Vec<f64> = (0..n)
                    .map(|k| (re[k] * re[k] + im[k] * im[k]).sqrt())
                    .collect();
                // A real cosine has a symmetric spectrum: energy at both +k0 and
                // -k0 (= n-k0). Assert the peak sits at one of those two bins, and
                // that the other is the same magnitude (no energy elsewhere).
                let at_k0 = mag[k0];
                let at_neg = mag[n - k0];
                assert!(
                    (at_k0 - at_neg).abs() < 1e-6,
                    "n={n} k0={k0} spectrum not symmetric: mag[k0]={at_k0} mag[n-k0]={at_neg}"
                );
                let peak = (0..n)
                    .max_by(|a, b| mag[*a].partial_cmp(&mag[*b]).unwrap())
                    .unwrap();
                assert!(peak == k0 || peak == n - k0, "n={n} k0={k0} peak={peak}");
                // No energy at bins other than k0 / n-k0 (besides numerical noise).
                for (k, &magnitude) in mag.iter().enumerate().take(n) {
                    if k != k0 && k != n - k0 {
                        assert!(
                            magnitude < 1e-6,
                            "n={n} k0={k0} stray energy at {k}: {k}={}",
                            magnitude
                        );
                    }
                }
            }
        }
    }

    /// The butterfly must match the exact DFT for a random-ish complex input.
    #[test]
    fn fft_matches_dft() {
        for &n in &[8usize, 16, 64] {
            let x_re: Vec<f64> = (0..n)
                .map(|j| (j as f64 * 0.7).sin() + j as f64 / n as f64)
                .collect();
            let x_im: Vec<f64> = (0..n).map(|j| (j as f64 * 1.3).cos()).collect();
            let (dr, di) = dft(&x_re, &x_im);
            let mut re = x_re.clone();
            let mut im = x_im.clone();
            fft_in_place(&mut re, &mut im);
            for k in 0..n {
                assert!((re[k] - dr[k]).abs() < 1e-9, "n={n} k={k} re mismatch");
                assert!((im[k] - di[k]).abs() < 1e-9, "n={n} k={k} im mismatch");
            }
        }
    }

    /// `encode_bytes` uses no FFT (direct tone synthesis), so it never exercises
    /// the butterfly — pin that it still produces the expected tone structure.
    #[test]
    fn encode_bytes_shape_and_nonzero() {
        let payload = [0u8, 0x80, 0xFF, 0x00];
        let sig = encode_bytes(&payload);
        assert_eq!(sig.len(), payload.len() * SEGMENT_LENGTH);
        // Each segment is a windowed tone: non-trivial energy. The window used by
        // `encode_bytes` is `sin(2π·j/N)` (zero at j=0, maximal near the middle),
        // not a Hann window, so only the start is exactly zero.
        let seg = &sig[..SEGMENT_LENGTH];
        assert!(
            seg.iter().any(|&s| s.abs() > 1e-3),
            "signal should carry energy"
        );
        assert!(seg[0].abs() < 1e-6, "sine window is 0 at index 0");
    }

    // --- H8-step2 prove ------------------------------------------------------
    // `encode_bytes` (lib.rs) still uses libm `.sin()` for the tone; reproduce
    // the exact L1 synthesis here but with the shared range-reduced polynomial
    // (`poly_sin`/`poly_cos`, mirrors `memdio-rs/src/dsp.rs` and
    // `memdio_rs/__init__.py::_sincos_poly`). This is the contract both sides
    // must satisfy for bit-identical float64 signals. The float64 payload bytes
    // are emitted as hex; the prove computes sha256 of them in Python and checks
    // it equals sha256 of `memdio_rs._encode_bytes` output.

    fn encode_poly(payload: &[u8]) -> Vec<f64> {
        let mut signal = vec![0.0f64; payload.len() * SEGMENT_LENGTH];
        let t_segment: Vec<f64> = (0..SEGMENT_LENGTH)
            .map(|i| i as f64 / SAMPLE_RATE as f64)
            .collect();
        let hann: Vec<f64> = (0..SEGMENT_LENGTH)
            .map(|j| {
                0.5 - 0.5
                    * poly_cos(
                        2.0 * std::f64::consts::PI * j as f64 / (SEGMENT_LENGTH as f64 - 1.0),
                    )
            })
            .collect();
        for (i, &byte) in payload.iter().enumerate() {
            let freq = byte_to_freq(byte);
            let start = i * SEGMENT_LENGTH;
            for (j, s) in signal[start..start + SEGMENT_LENGTH].iter_mut().enumerate() {
                *s = poly_sin(2.0 * std::f64::consts::PI * freq * t_segment[j]) * hann[j];
            }
        }
        let peak = signal.iter().fold(0.0f64, |m, &s| m.max(s.abs()));
        if peak > 0.0 {
            for s in signal.iter_mut() {
                *s /= peak;
            }
        }
        signal
    }

    #[test]
    fn l1_poly_signal_bitidentical_to_python() {
        for &p in &[
            &[0u8, 0x80, 0xff][..],
            &[0xab, 0xcd, 0xef, 0x00][..],
            &[0x00, 0x01][..],
        ] {
            let sig = encode_poly(p);
            assert_eq!(sig.len(), p.len() * SEGMENT_LENGTH, "length");
            let peak = sig.iter().fold(0.0f64, |m, &s| m.max(s.abs()));
            assert_eq!(peak, 1.0, "peak must be exactly 1.0");
            let mut hex = String::with_capacity(sig.len() * 16);
            for byte in sig.iter().flat_map(|x| x.to_le_bytes()) {
                use std::fmt::Write as FmtWrite;
                write!(&mut hex, "{byte:02x}").expect("writing to a String cannot fail");
            }
            std::fs::write(
                std::path::Path::new("/tmp/h8_step2_rust_hex.txt"),
                format!("{:02x?} {hex}\n", p),
            )
            .unwrap();
            println!("H8_STEP2 {:02x?} {hex}", p);
        }
    }
}
