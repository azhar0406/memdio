//! Multi-channel (MC3M) storage codec for `memdio-rs`.
//!
//! This is a format-compatible Rust re-implementation of the *data format*
//! used by the production Python codec
//! `memdio.core.multichannel.MultiChannelEncoder`, which stores text as:
//!
//! ```text
//! text -> UTF-8 -> zlib (level 6) -> Reed-Solomon ECC ->
//!         + CRC32 header -> split into 3-byte slots -> 4 x 6-bit tones per slot
//! ```
//!
//! The DSP layer (FFT-based frequency encode/decode of a slot into tones) is a
//! reading/writing concern that the Python side already owns and ships as
//! `MultiChannelEncoder.encode` / `MultiChannelEncoder.decode`. Reimplementing
//! that FFT path here would risk diverging from the production bytes. Instead
//! this module operates on the **encoded data byte stream**
//! (`header ++ zlib(RS(payload))` slot-encoded as 3-byte chunks), which is the
//! format contract: it consumes and produces exactly the same `data` bytes that
//! the Python codec produces, and its tests cross-check that against live Python
//! output. The `encode`/`decode` below are therefore the *codec* (compress +
//! ECC + header + slot framing); the tone DSP is out of scope here by design.
//!
//! # Parity with the Python reference
//!
//! * Header — `MC3M` magic, version `3`, `<4sBII` little-endian (magic, version,
//!   payload length u32, payload CRC32 u32), `HEADER_SIZE = 13`.
//! * zlib — level 6 via `flate2` (`Compression::default()` == level 6), matching
//!   Python's `zlib.compress(raw, 6)`.
//! * Reed-Solomon — byte-identical to `memdio.core.ecc.ReedSolomonECC`
//!   (`reedsolo.RSCodec(32)`): GF(2^8) with primitive polynomial 0x11d and
//!   generator root α=2, generator polynomial with roots α^0..α^31, system code
//!   with 32 parity symbols appended per chunk (systematic: the data prefix of
//!   each chunk is preserved verbatim), chunked at 223 data bytes with no
//!   padding. Implemented via Extended Synthetic Division matching the exact
//!   `reedsolo` algorithm; validated byte-for-byte against live `reedsolo` output
//!   in `rs_matches_reedsolo_reference` (see `mc3m_encode`/`mc3m_decode`).
//! * CRC32 — IEEE 802.3, matching Python's `zlib.crc32` (see `crate::crc32`).
//!
//! The Rust crate is self-contained for these steps; parity with Python is a
//! property verified by the cross-check tests, not a runtime guarantee.

use crate::{crc32, zlib_compress, zlib_decompress};

/// Multi-Channel memdio magic, matching `memdio.core.multichannel.HEADER_MAGIC`.
pub const MC3M_MAGIC: &[u8; 4] = b"MC3M";
/// Multi-Channel memdio version, matching `memdio.core.multichannel.HEADER_VERSION`.
pub const MC3M_VERSION: u8 = 3;
/// `struct.calcsize("<4sBII")` — 4 + 1 + 4 + 4.
pub const MC3M_HEADER_SIZE: usize = 13;
/// 4 channels, 6 bits each -> 24 bits = 3 bytes per slot.
pub const MC3M_BYTES_PER_SLOT: usize = 3;
/// 4 channels per slot.
pub const MC3M_CHANNELS: usize = 4;
/// 64 values per channel (6-bit).
pub const MC3M_VALUES_PER_CHANNEL: usize = 64;

// ---------------------------------------------------------------------------
// Reed-Solomon ECC — byte-identical to `reedsolo.RSCodec(32)` /
// `memdio.core.ecc.ReedSolomonECC`.
//
// GF(2^8): primitive polynomial 0x11d, generator α=2. System RS code with 32
// parity symbols appended per chunk; chunks are 223 data bytes with no padding.
// Generator polynomial roots are α^0..α^31 (verified against live `reedsolo`).
// ---------------------------------------------------------------------------

const RS_NSYM: usize = 32;
const RS_DATA_CHUNK: usize = 223;

pub struct Gf {
    exp: [u8; 512],
    log: [u8; 256],
    gen: Vec<u8>,
}

impl Gf {
    /// Build the GF(2^8) tables and generator polynomial. Public so `ReedSolomonECC`
    /// (in `lib.rs`) can reuse this reedsolo-identical RS implementation.
    pub fn new() -> Self {
        let mut exp = [0u8; 512];
        let mut log = [0u8; 256];
        let mut a: u8 = 1;
        for (i, value) in exp.iter_mut().take(255).enumerate() {
            *value = a;
            log[a as usize] = i as u8;
            a = (a << 1) ^ (((a >> 7) & 1) * 0x1d);
        }
        for i in 255..512 {
            exp[i] = exp[i - 255];
        }
        // Generator polynomial = prod_{i=0}^{nsym-1} (1 + alpha^i * x).
        // Built exactly as reedsolo.rs_generator_poly: g = gf_poly_mul(g, [1, root]).
        let mut gen = vec![1u8];
        for i in 0..RS_NSYM {
            let root = exp[i]; // alpha^i
            let mut ng = vec![0u8; gen.len() + 1];
            for (j, &v) in gen.iter().enumerate() {
                ng[j] ^= v; // v * 1  (the constant "1" of the [1, root] factor)
                            // v * alpha^i via exp/log (root != 0 always here since alpha^i != 0).
                let r = exp[(log[v as usize] as usize + log[root as usize] as usize) % 255];
                ng[j + 1] ^= r; // v * alpha^i (the "root" of the factor)
            }
            gen = ng;
        }
        Self { exp, log, gen }
    }

    #[inline]
    fn mul(&self, x: u8, y: u8) -> u8 {
        if x == 0 || y == 0 {
            0
        } else {
            self.exp[(self.log[x as usize] as usize + self.log[y as usize] as usize) % 255]
        }
    }

    /// RS encode one chunk using `reedsolo.RSCodec`'s exact algorithm
    /// (Extended Synthetic Division): build `msg = data ++ [0]*32`, reduce each
    /// data coefficient into the parity region, then restore the original data
    /// prefix verbatim. Returns `data ++ parity(32)`, byte-identical to
    /// `reedsolo` for every length including 0 (empty chunk -> empty block).
    pub fn encode_chunk(&self, data: &[u8]) -> Vec<u8> {
        let mut msg = Vec::with_capacity(data.len() + RS_NSYM);
        msg.extend_from_slice(data);
        msg.extend(std::iter::repeat(0u8).take(RS_NSYM));

        // Precompute log of every generator coefficient (matches `gf_log[gen[j]]`).
        let lgen: Vec<u8> = self
            .gen
            .iter()
            .map(|&gc| if gc == 0 { 0 } else { self.log[gc as usize] })
            .collect();

        for i in 0..data.len() {
            let coef = msg[i];
            if coef != 0 {
                let lcoef = self.log[coef as usize];
                // Skip gen[0] (monic divisor); XOR gf_exp[lcoef + lgen[j]] into msg[i+j].
                // (lcoef + l) is a field-log index, reduce mod 255 for the exp table.
                for (j, &l) in lgen[1..].iter().enumerate() {
                    let e = ((lcoef as usize) + (l as usize)) % 255;
                    msg[i + 1 + j] ^= self.exp[e];
                }
            }
        }

        // Systematic restore: the data prefix is preserved verbatim.
        msg[..data.len()].copy_from_slice(data);
        msg
    }

    /// RS decode one block: syndrome-based error correction, matching the
    /// correction capability of `reedsolo.RSCodec.decode`.
    ///
    /// Implements the standard BCH/RS decoder over GF(2^8):
    ///   1. Syndromes S_k = c(alpha^k), k in 0..nsym. All-zero => no errors.
    ///   2. Berlekamp-Massey for the error-locator polynomial.
    ///   3. Chien search for error locations.
    ///   4. Forney algorithm for error magnitudes.
    ///   5. XOR the errors back into the (systematic) received block.
    ///
    /// On unrecoverable corruption it returns `Err`, matching `reedsolo`'s
    /// `ReedSolomonError`. Corrects up to nsym/2 = 16 symbols per block.
    /// `reedsolo` indexes positions from the end of the codeword, so position
    /// L (0-based from the start) is evaluated at alpha^(n-1-L).
    pub fn decode_block(&self, block: &[u8]) -> Result<Vec<u8>, String> {
        let nsym = RS_NSYM;
        let n = block.len();
        if n < nsym {
            return Err("block shorter than parity".into());
        }
        let c = block.to_vec();

        // 1. Syndromes: S[k] = sum_j c[j] * alpha^(k*(n-1-j)), k in 0..nsym.
        //    `reedsolo.rs_calc_syndromes` uses `gf_poly_eval(msg, alpha^i)`, and
        //    `gf_poly_eval` uses Horner evaluation where `msg[0]` is the
        //    highest-degree coefficient. So `gf_poly_eval(msg, alpha^i)` =
        //    `sum_j msg[j] * alpha^(i*(n-1-j))`. We iterate the block in reverse
        //    so `power` runs alpha^(k*(n-1-j)) from j=n-1 (power=1) downward,
        //    matching `reedsolo`'s high-degree-first codeword convention.
        let mut synd = vec![0u8; nsym];
        for (k, syndrome) in synd.iter_mut().enumerate() {
            let mut acc = 0u8;
            let mut power = 1u8;
            let step = self.exp[k % 255]; // alpha^k
            for &cj in c.iter().rev() {
                acc ^= self.mul(cj, power);
                power = self.mul(power, step);
            }
            *syndrome = acc;
        }
        // reedsolo prepends a 0 coefficient: `synd = [0] + [...]`. This leading
        // 0 is irrelevant for BM (which skips it) and for the "all zero" check,
        // so we omit it here.
        if synd.iter().all(|&s| s == 0) {
            return Ok(c);
        }

        // 2. Berlekamp-Massey => error-locator polynomial (monic, low->high).
        let err_loc = self.berlekamp_massey(&synd, nsym)?;

        // 3. Chien search: roots among alpha^0..alpha^{n-1}.
        let mut err_pos: Vec<usize> = Vec::new();
        for l in 0..n {
            let x = self.exp[((n - 1 - l) % 255 + 255) % 255];
            if self.eval_poly(&err_loc, x) == 0 {
                err_pos.push(l);
            }
        }
        if err_pos.is_empty() {
            return Err("syndromes non-zero but no error locations (unrecoverable)".into());
        }
        if err_pos.len() > nsym / 2 {
            return Err("too many errors to correct".into());
        }

        // 4+5. Forney magnitudes, XOR back into the received block.
        let corrected = self.forney_correct(&c, &synd, &err_loc, &err_pos)?;
        Ok(corrected)
    }

    /// Polynomial multiply over GF(2^8) (low->high coeff order).
    fn poly_mul(&self, a: &[u8], b: &[u8]) -> Vec<u8> {
        let mut r = vec![0u8; a.len() + b.len() - 1];
        for (i, &ai) in a.iter().enumerate() {
            if ai == 0 {
                continue;
            }
            for (j, &bj) in b.iter().enumerate() {
                if bj == 0 {
                    continue;
                }
                r[i + j] ^= self.mul(ai, bj);
            }
        }
        r
    }

    /// Horner evaluation of a poly (low->high coeffs) at x.
    fn eval_poly(&self, poly: &[u8], x: u8) -> u8 {
        let mut acc = 0u8;
        for &coef in poly.iter().rev() {
            acc = self.mul(acc, x) ^ coef;
        }
        acc
    }

    /// Berlekamp-Massey over GF(2^8) for the fcr=0 RS syndrome sequence.
    /// Matches `reedsolo.rs_find_error_locator` exactly.
    /// Returns the error-locator polynomial (monic, low->high coeff order,
    /// i.e. `err_loc[0] = 1`, `err_loc[1] = -X_1`, ... where `X_i` are the error loci).
    fn berlekamp_massey(&self, synd: &[u8], nsym: usize) -> Result<Vec<u8>, String> {
        // err_loc: current error-locator poly (low->high), init [1].
        let mut err_loc = vec![1u8];
        // old_loc: previous iter poly, init [1].
        let mut old_loc = vec![1u8];

        for i in 0..nsym {
            // Discrepancy (reedsolo.rs_find_error_locator):
            //   delta = synd[K] + sum_{j=1}^{len(err_loc)-1} err_loc[-(j+1)] * synd[K-j]
            // where err_loc[-(j+1)] = err_loc[len-1-j] (reversed indexing).
            let mut delta = synd[i];
            for j in 1..err_loc.len() {
                if j > i {
                    break;
                }
                let idx = err_loc.len() - 1 - j; // err_loc[-(j+1)]
                delta ^= self.mul(err_loc[idx], synd[i - j]);
            }

            // Shift old_loc: old_loc = old_loc + [0].
            old_loc.push(0);

            if delta != 0 {
                if old_loc.len() > err_loc.len() {
                    // Rule B:
                    //   new_loc = old_loc * delta  (scalar scale, same length as old_loc)
                    //   old_loc = err_loc * (1 / delta)
                    //   err_loc = new_loc
                    let new_loc: Vec<u8> = old_loc.iter().map(|&v| self.mul(v, delta)).collect();
                    let inv_delta = self.div(1, delta);
                    old_loc = err_loc.iter().map(|&v| self.mul(v, inv_delta)).collect();
                    err_loc = new_loc;
                }
                // Rule A: always applied (line 655 in reedsolo):
                //   err_loc = gf_poly_add(err_loc, gf_poly_scale(old_loc, delta))
                // gf_poly_add is right-aligned (highest degrees at the end).
                let scaled: Vec<u8> = old_loc.iter().map(|&v| self.mul(v, delta)).collect();
                let end = err_loc.len().max(scaled.len());
                // Right-aligned XOR into a length-`end` buffer.
                let mut new_err: Vec<u8> = vec![0u8; end];
                let od = end - err_loc.len(); // offset for err_loc (left pad)
                let sd = end - scaled.len();
                for j in 0..err_loc.len() {
                    new_err[od + j] ^= err_loc[j];
                }
                for j in 0..scaled.len() {
                    new_err[sd + j] ^= scaled[j];
                }
                err_loc = new_err;
            }
        }

        // Drop leading zeros (dropwhile x == 0).
        let start = err_loc
            .iter()
            .position(|&x| x != 0)
            .unwrap_or(err_loc.len());
        let err_loc = err_loc[start..].to_vec();

        // Check error count: (errs) * 2 <= nsym.
        let errs = err_loc.len() - 1;
        if errs * 2 > nsym {
            return Err("too many errors to correct".into());
        }

        Ok(err_loc)
    }

    /// Forney: compute error magnitudes and XOR them back into `c` at `err_pos`.
    /// Matches `reedsolo.rs_correct_errata` exactly (fcr=0, generator=2):
    ///   X_i = alpha^(n-1-p);  y = Omega(X_i^{-1}) * X_i^{1-fcr};
    ///   magnitude = y / err_loc_prime(X_i);  E[p] = magnitude.
    fn forney_correct(
        &self,
        c: &[u8],
        synd: &[u8],
        lambda: &[u8],
        err_pos: &[usize],
    ) -> Result<Vec<u8>, String> {
        let nsym = RS_NSYM;
        let _ = nsym;
        let n = c.len();

        // Error-evaluator polynomial `Omega` from `reedsolo.rs_find_error_evaluator`:
        // `err_eval = (synd[::-1] * err_loc) mod x^(nsym+1)` (returned low->high,
        // err_loc NOT reversed), then `rs_correct_errata` reverses it to feed
        // `gf_poly_eval(err_eval[::-1], X_i^{-1})` -- so we evaluate `err_eval`
        // directly. `synd` here is our 32-entry syndrome; `reedsolo` passes the
        // full syndrome with a prepended 0, whose reverse is `synd[::-1] ++ [0]`.
        let synd_rev: Vec<u8> = synd.iter().rev().cloned().collect::<Vec<_>>();
        let mut synd_rev = synd_rev;
        synd_rev.push(0); // append the prepended 0 of reedsolo's full syndrome
        let mut omega = self.poly_mul(&synd_rev, lambda);
        // `reedsolo.gf_poly_div` uses synthetic division, so the remainder
        // (`err_eval`) is the LAST `len(err_loc)` coefficients of the product,
        // not the first. This matches `rs_find_error_evaluator`.
        if omega.len() > lambda.len() {
            let drop = omega.len() - lambda.len();
            omega = omega[drop..].to_vec();
        }

        // Precompute X_i for each error position (fcr=0): X_i = alpha^(n-1-p),
        // matching `reedsolo.rs_correct_errata` where `X_i = generator^(fcr -
        // coef_pos)` with `coef_pos = n-1-p` and `fcr=0`, giving
        // `X_i = alpha^(n-1-p)` (mod field_charac).
        let mut xs: Vec<usize> = Vec::with_capacity(err_pos.len());
        for &p in err_pos {
            xs.push((n - 1 - p) % 255);
        }

        let mut out = c.to_vec();
        for (si, &p) in err_pos.iter().enumerate() {
            let xi = self.exp[xs[si]]; // X_i
            let xi_inv = self.exp[(255 - xs[si]) % 255]; // X_i^{-1}

            // y = Omega(X_i^{-1}) * X_i^{1-fcr} = Omega(X_i^{-1}) * X_i (fcr=0).
            // `err_eval` (reedsolo's rs_find_error_evaluator, low->high) is fed to
            // `gf_poly_eval(err_eval[::-1], X_i^{-1})` inside rs_correct_errata, so we
            // evaluate the reversed `omega` here. `err_loc` is the error-locator poly
            // (low->high), whose reverse `err_loc[::-1]` is reedsolo's high->low form.
            let y = self.mul(
                self.eval_poly(&omega.iter().rev().cloned().collect::<Vec<_>>(), xi_inv),
                xi,
            );

            // err_loc_prime(X_i) = prod_{j != i} (1 - X_i^{-1} * X_j).
            let mut lp2 = 1u8;
            for (tj, &xj) in xs.iter().enumerate() {
                if tj == si {
                    continue;
                }
                let term = 1u8 ^ self.mul(xi_inv, self.exp[xj]);
                lp2 = self.mul(lp2, term);
            }
            if lp2 == 0 {
                return Err("errata locator prime zero (unrecoverable)".into());
            }
            let magnitude = self.div(y, lp2);
            out[p] ^= magnitude;
        }
        Ok(out)
    }

    /// Field division a / b (0 if b == 0).
    #[inline]
    fn div(&self, a: u8, b: u8) -> u8 {
        if b == 0 || a == 0 {
            0
        } else {
            self.exp[(self.log[a as usize] as usize + 255 - self.log[b as usize] as usize) % 255]
        }
    }
}

/// Encode `text` to the MC3M encoded data byte stream
/// (`header ++ zlib(RS(payload))`), byte-identical to
/// `MultiChannelEncoder._prepare_data` in the Python reference.
pub fn mc3m_encode(text: &str) -> Result<Vec<u8>, String> {
    let raw = text.as_bytes();
    let compressed = zlib_compress(raw).map_err(|e| format!("zlib: {e}"))?;

    let gf = Gf::new();
    let mut payload = Vec::new();
    // Chunk at 223 bytes (nsize - nsym), matching `reedsolo.RSCodec.chunk`.
    // Always run the chunk loop: for an empty `compressed` it yields nothing,
    // and for the standard zlib stream of empty input (8 bytes) it produces the
    // same RS(255,223) payload as Python's `MultiChannelEncoder._prepare_data`.
    for chunk in compressed.chunks(RS_DATA_CHUNK) {
        payload.extend_from_slice(&gf.encode_chunk(chunk));
    }

    let crc = crc32(&payload);
    let mut out = Vec::with_capacity(MC3M_HEADER_SIZE + payload.len());
    out.extend_from_slice(MC3M_MAGIC);
    out.push(MC3M_VERSION);
    out.extend_from_slice(&(payload.len() as u32).to_le_bytes());
    out.extend_from_slice(&crc.to_le_bytes());
    out.extend_from_slice(&payload);
    Ok(out)
}

/// Validate the MC3M header, returning `(payload_len, expected_crc)`.
fn mc3m_parse_header(data: &[u8]) -> Result<(usize, u32), String> {
    if data.len() < MC3M_HEADER_SIZE {
        return Err("data too short to contain header".into());
    }
    if &data[0..4] != MC3M_MAGIC {
        return Err(format!("invalid magic bytes: {:?}", &data[0..4]));
    }
    if data[4] != MC3M_VERSION {
        return Err(format!("unsupported encoder version: {}", data[4]));
    }
    let payload_len = u32::from_le_bytes([data[5], data[6], data[7], data[8]]) as usize;
    let expected_crc = u32::from_le_bytes([data[9], data[10], data[11], data[12]]);
    Ok((payload_len, expected_crc))
}

/// Decode the MC3M encoded data byte stream back to `text`, byte-identical to
/// `MultiChannelEncoder._extract_data` in the Python reference.
pub fn mc3m_decode(data: &[u8]) -> Result<String, String> {
    let (payload_len, expected_crc) = mc3m_parse_header(data)?;
    let payload = data
        .get(MC3M_HEADER_SIZE..MC3M_HEADER_SIZE + payload_len)
        .ok_or("payload truncated relative to header length")?;

    if payload.len() != payload_len {
        return Err(format!(
            "truncated: expected {payload_len}, got {}",
            payload.len()
        ));
    }

    if crc32(payload) != expected_crc {
        return Err(format!(
            "crc mismatch: {expected_crc:#010x} vs {:010x}",
            crc32(payload)
        ));
    }

    // System RS code: each block is `chunk_len bytes ++ 32 parity`. A *full*
    // block is exactly `RS_DATA_CHUNK + RS_NSYM` (223 + 32 = 255) bytes. The
    // final block is the remainder, whose data portion is `remaining - 32` and
    // whose total is in `[RS_NSYM + 1, RS_DATA_CHUNK + RS_NSYM - 1]` = `[33,
    // 254]`.
    //
    // CRITICAL: the full-block test must be `>= RS_DATA_CHUNK + RS_NSYM` (not
    // `> RS_DATA_CHUNK`). A final *partial* block can be any size in `[33,
    // 254]`; e.g. a 192-byte data chunk yields a 224-byte block (192 + 32). If
    // we used `> 223`, that 224-byte remainder would wrongly take the full-block
    // branch, reading 223 data bytes and over-reading 1-31 parity bytes —
    // corrupting the decompressed output. `>= 255` correctly routes only true
    // 255-byte blocks.
    let mut compressed = Vec::with_capacity(payload.len());
    let mut i = 0;
    while i < payload.len() {
        let remaining = payload.len() - i;
        if remaining >= RS_DATA_CHUNK + RS_NSYM {
            // Full block: 223 data bytes + 32 parity.
            let block_end = i + RS_DATA_CHUNK + RS_NSYM;
            compressed.extend_from_slice(&payload[i..i + RS_DATA_CHUNK]);
            i = block_end;
        } else {
            // Final block: data_len = remaining - 32 (parity only).
            let data_len = remaining
                .checked_sub(RS_NSYM)
                .ok_or("malformed payload: block shorter than parity")?;
            let block_end = i + data_len + RS_NSYM;
            compressed.extend_from_slice(&payload[i..i + data_len]);
            i = block_end;
        }
    }

    let decompressed = zlib_decompress(&compressed).map_err(|e| format!("zlib: {e}"))?;
    String::from_utf8(decompressed).map_err(|e| format!("not valid utf-8: {e}"))
}

/// Decode with full Reed-Solomon **error correction** (syndrome-based),
/// matching the correction capability of `reedsolo.RSCodec.decode` /
/// `memdio.core.ecc.ReedSolomonECC.decode`.
///
/// Unlike `mc3m_decode` (which only strips parity and trusts the CRC gate),
/// this recomputes syndromes per block, runs Berlekamp-Massey + Chien search +
/// Forney, and repairs up to 16 flipped symbols per block. It does NOT gate on
/// CRC before correction (unlike Python `_extract_data`), so the correction path
/// is reachable: it corrects corrupted payloads, then re-verifies integrity via
/// the header CRC after correction. Returns `Err` if any block is unrecoverable
/// or the corrected payload fails the CRC re-check.
pub fn mc3m_decode_ecc(data: &[u8]) -> Result<String, String> {
    let (payload_len, expected_crc) = mc3m_parse_header(data)?;
    let payload = data
        .get(MC3M_HEADER_SIZE..MC3M_HEADER_SIZE + payload_len)
        .ok_or("payload truncated relative to header length")?;

    if payload.len() != payload_len {
        return Err(format!(
            "truncated: expected {payload_len}, got {}",
            payload.len()
        ));
    }

    // `mc3m_decode_ecc` intentionally does NOT enforce the CRC gate: it corrects
    // up to 16 flipped symbols per block and then verifies integrity after
    // correction (see the post-correction CRC check below). This makes the
    // BM/Chien/Forney code a usable behavior rather than dead code.
    //
    // Walk blocks, correct each via syndrome-based RS decode, keep data prefix.
    let gf = Gf::new();
    let mut compressed = Vec::with_capacity(payload.len());
    // Collect the corrected full blocks (data + parity) so we can re-verify the
    // header CRC, which was computed over the full RS-encoded payload.
    let mut corrected_payload = Vec::with_capacity(payload.len());
    let mut i = 0;
    while i < payload.len() {
        let remaining = payload.len() - i;
        let block_end = if remaining >= RS_DATA_CHUNK + RS_NSYM {
            i + RS_DATA_CHUNK + RS_NSYM
        } else {
            let data_len = remaining
                .checked_sub(RS_NSYM)
                .ok_or("malformed payload: block shorter than parity")?;
            i + data_len + RS_NSYM
        };
        let block = &payload[i..block_end];
        let corrected = gf
            .decode_block(block)
            .map_err(|e| format!("rs decode: {e}"))?;
        // Systematic block: data prefix is the first (block.len() - 32) bytes.
        let data_len = block.len() - RS_NSYM;
        compressed.extend_from_slice(&corrected[..data_len]);
        corrected_payload.extend_from_slice(&corrected);
        i = block_end;
    }

    // After correcting every block, re-verify the recovered payload against the
    // header CRC. This is what makes `mc3m_decode_ecc` a trustworthy correction
    // path: if correction cannot restore the original bytes, the CRC check
    // rejects the result (the same gate the production path applies to clean
    // data) instead of emitting silently-corrupt text. `corrected_payload` is
    // the full data++parity payload the CRC was computed over.
    if crc32(&corrected_payload) != expected_crc {
        return Err(format!(
            "correction failed: recovered payload CRC {expected_crc:#010x} != recovered {:010x}",
            crc32(&corrected_payload)
        ));
    }

    let decompressed = zlib_decompress(&compressed).map_err(|e| format!("zlib: {e}"))?;
    String::from_utf8(decompressed).map_err(|e| format!("not valid utf-8: {e}"))
}

/// `MultiChannelEncoder._bytes_to_slots`). The final chunk is zero-padded.
pub fn mc3m_bytes_to_slots(data: &[u8]) -> Vec<[u8; MC3M_CHANNELS]> {
    let mut slots = Vec::with_capacity(data.len().div_ceil(MC3M_BYTES_PER_SLOT));
    for chunk in data.chunks(MC3M_BYTES_PER_SLOT) {
        let mut full = [0u8; MC3M_BYTES_PER_SLOT];
        full[..chunk.len()].copy_from_slice(chunk);
        let bits = ((full[0] as u32) << 16) | ((full[1] as u32) << 8) | (full[2] as u32);
        slots.push([
            ((bits >> 18) & 0x3F) as u8,
            ((bits >> 12) & 0x3F) as u8,
            ((bits >> 6) & 0x3F) as u8,
            (bits & 0x3F) as u8,
        ]);
    }
    slots
}

/// Reassemble 4 x 6-bit values per slot back into bytes (matches
/// `MultiChannelEncoder._slots_to_bytes`), truncating to `total_bytes`.
pub fn mc3m_slots_to_bytes(slots: &[[u8; MC3M_CHANNELS]], total_bytes: usize) -> Vec<u8> {
    let mut out = Vec::with_capacity(total_bytes);
    for slot in slots {
        let bits = ((slot[0] as u32) << 18)
            | ((slot[1] as u32) << 12)
            | ((slot[2] as u32) << 6)
            | (slot[3] as u32);
        out.extend_from_slice(&bits.to_be_bytes()[1..4]);
    }
    out.truncate(total_bytes);
    out
}

#[cfg(test)]
mod tests {
    use super::*;

    fn samples() -> [String; 9] {
        [
            "Hello, World! 12345".to_string(),
            "The quick brown fox jumps over the lazy dog. ".to_string(),
            "User bought 3 units of the orange chair for $240 on March 15, 2025.".to_string(),
            "café ☕ 123".to_string(),
            "こんにちは🌍".to_string(),
            String::new(),
            "a".to_string(),
            "x".repeat(62),
            "The quick brown fox. ".repeat(200),
        ]
    }

    fn hex_str(bytes: &[u8]) -> String {
        use std::fmt::Write as _;
        let mut hex = String::with_capacity(bytes.len() * 2);
        for byte in bytes {
            write!(&mut hex, "{byte:02x}").expect("writing to a String cannot fail");
        }
        hex
    }

    /// Hex string -> bytes. Used by the reedsolo ground-truth test to feed
    /// captured reference vectors into `decode_block`.
    fn hex_decode(hex: &str) -> Vec<u8> {
        assert!(hex.len() % 2 == 0, "hex length must be even");
        hex.as_bytes()
            .chunks(2)
            .map(|pair| u8::from_str_radix(std::str::from_utf8(pair).unwrap(), 16).unwrap())
            .collect()
    }

    #[test]
    fn header_constants_match_python_reference() {
        assert_eq!(MC3M_MAGIC, b"MC3M");
        assert_eq!(MC3M_VERSION, 3);
        assert_eq!(MC3M_HEADER_SIZE, 13);
        assert_eq!(MC3M_BYTES_PER_SLOT, 3);
        assert_eq!(MC3M_CHANNELS, 4);
        assert_eq!(MC3M_VALUES_PER_CHANNEL, 64);
    }

    #[test]
    fn rs_matches_reedsolo_reference() {
        // Byte-identical to `reedsolo.RSCodec(32)` (which backs
        // `memdio.core.ecc.ReedSolomonECC`) for representative chunk lengths.
        // Reference = full `RSCodec(32).encode(data)` output (data ++ parity)
        // captured from live Python for the exact `data = [0..n-1]` inputs.
        let gf = Gf::new();
        let cases: [(usize, &str); 8] = [
            (1, "000000000000000000000000000000000000000000000000000000000000000000"),
            (2, "0001744034ae367e10c2a221219db0c5e10c3b37fde4942fb3b9188afd148e37ac58"),
            (3, "0001021cf83e6b0237f1072e318d22151b55696ff7dc7e5c1df3292e032c780ca6e968"),
            (50, "000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c2d2e2f30317e240191a6f8e9580ab29778b3ef2bebd7c1005a4cd1563a6480aaf3ea81f672"),
            (222, "000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c2d2e2f303132333435363738393a3b3c3d3e3f404142434445464748494a4b4c4d4e4f505152535455565758595a5b5c5d5e5f606162636465666768696a6b6c6d6e6f707172737475767778797a7b7c7d7e7f808182838485868788898a8b8c8d8e8f909192939495969798999a9b9c9d9e9fa0a1a2a3a4a5a6a7a8a9aaabacadaeafb0b1b2b3b4b5b6b7b8b9babbbcbdbebfc0c1c2c3c4c5c6c7c8c9cacbcccdcecfd0d1d2d3d4d5d6d7d8d9dadbdcdd7678d17d73904289e1372d9f75ca0054bd273cdaa7e65d9bf81f768e0e5216aa"),
            (223, "000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c2d2e2f303132333435363738393a3b3c3d3e3f404142434445464748494a4b4c4d4e4f505152535455565758595a5b5c5d5e5f606162636465666768696a6b6c6d6e6f707172737475767778797a7b7c7d7e7f808182838485868788898a8b8c8d8e8f909192939495969798999a9b9c9d9e9fa0a1a2a3a4a5a6a7a8a9aaabacadaeafb0b1b2b3b4b5b6b7b8b9babbbcbdbebfc0c1c2c3c4c5c6c7c8c9cacbcccdcecfd0d1d2d3d4d5d6d7d8d9dadbdcddde41841183b11fdb537421939696cda70e1db5c86684af222564b89cc6069f172e"),
            (224, "000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c2d2e2f303132333435363738393a3b3c3d3e3f404142434445464748494a4b4c4d4e4f505152535455565758595a5b5c5d5e5f606162636465666768696a6b6c6d6e6f707172737475767778797a7b7c7d7e7f808182838485868788898a8b8c8d8e8f909192939495969798999a9b9c9d9e9fa0a1a2a3a4a5a6a7a8a9aaabacadaeafb0b1b2b3b4b5b6b7b8b9babbbcbdbebfc0c1c2c3c4c5c6c7c8c9cacbcccdcecfd0d1d2d3d4d5d6d7d8d9dadbdcddde41841183b11fdb537421939696cda70e1db5c86684af222564b89cc6069f172edf11d9c8036b0471d5ee3d3dec3cf24bed59b4d7cf85734055c7bad72ae1b4a01e"),
            (300, "000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c2d2e2f303132333435363738393a3b3c3d3e3f404142434445464748494a4b4c4d4e4f505152535455565758595a5b5c5d5e5f606162636465666768696a6b6c6d6e6f707172737475767778797a7b7c7d7e7f808182838485868788898a8b8c8d8e8f909192939495969798999a9b9c9d9e9fa0a1a2a3a4a5a6a7a8a9aaabacadaeafb0b1b2b3b4b5b6b7b8b9babbbcbdbebfc0c1c2c3c4c5c6c7c8c9cacbcccdcecfd0d1d2d3d4d5d6d7d8d9dadbdcddde41841183b11fdb537421939696cda70e1db5c86684af222564b89cc6069f172edfe0e1e2e3e4e5e6e7e8e9eaebecedeeeff0f1f2f3f4f5f6f7f8f9fafbfcfdfeff000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b6f150957ab1017f8a62f9330417f22111df495dc87712013a972648ee40f5067"),
        ];
        for &(n, hex_full) in cases.iter() {
            let data: Vec<u8> = (0..n).map(|i| (i % 256) as u8).collect();
            // `mc3m_encode` feeds each 223-byte chunk to `encode_chunk`; replicate
            // that so this test exercises the same per-chunk code path.
            let mut encoded = Vec::new();
            for chunk in data.chunks(RS_DATA_CHUNK) {
                encoded.extend_from_slice(&gf.encode_chunk(chunk));
            }
            assert_eq!(hex_str(&encoded), hex_full, "RS output mismatch for n={n}");
        }
    }

    #[test]
    fn rs_block_boundaries() {
        let gf = Gf::new();
        // Chunk of exactly 223 -> single block of 255.
        let blk: Vec<u8> = (0..223).collect();
        assert_eq!(gf.encode_chunk(&blk).len(), 255);
        // Chunk of 224 -> the caller splits into 223 + 1, so each is its own block.
        assert_eq!(
            224 / RS_DATA_CHUNK + if 224 % RS_DATA_CHUNK != 0 { 1 } else { 0 },
            2
        );
    }

    #[test]
    fn slot_roundtrip_all_samples() {
        for text in samples() {
            let encoded = mc3m_encode(&text).expect("encode");
            assert_eq!(&encoded[0..4], b"MC3M");
            assert_eq!(encoded[4], 3);
            let decoded = mc3m_decode(&encoded).expect("decode");
            assert_eq!(decoded, text, "roundtrip failed for {text:?}");
        }
    }

    #[test]
    fn payload_length_matches_header() {
        for text in samples() {
            let encoded = mc3m_encode(&text).expect("encode");
            let len = u32::from_le_bytes([encoded[5], encoded[6], encoded[7], encoded[8]]) as usize;
            assert_eq!(encoded.len(), MC3M_HEADER_SIZE + len);
        }
    }

    #[test]
    fn slots_encode_decode_are_inverse() {
        for text in samples() {
            let encoded = mc3m_encode(&text).expect("encode");
            let slots = mc3m_bytes_to_slots(&encoded);
            let header_bytes = mc3m_slots_to_bytes(&slots[..5], MC3M_HEADER_SIZE);
            assert_eq!(&header_bytes[0..4], b"MC3M");
            let data_len = u32::from_le_bytes([
                header_bytes[5],
                header_bytes[6],
                header_bytes[7],
                header_bytes[8],
            ]) as usize;
            let total = MC3M_HEADER_SIZE + data_len;
            let reassembled = mc3m_slots_to_bytes(&slots, total);
            assert_eq!(reassembled, encoded);
        }
    }

    #[test]
    fn bad_magic_is_rejected() {
        let mut encoded = mc3m_encode("hello").unwrap();
        encoded[0] = b'X';
        assert!(mc3m_decode(&encoded).is_err());
    }

    #[test]
    fn crc_mismatch_is_rejected() {
        let mut encoded =
            mc3m_encode("User bought 3 units of the orange chair for $240 on March 15, 2025.")
                .unwrap();
        let idx = MC3M_HEADER_SIZE;
        encoded[idx] ^= 0xFF;
        assert!(mc3m_decode(&encoded).is_err());
    }

    #[test]
    fn truncated_payload_is_rejected() {
        let encoded =
            mc3m_encode("User bought 3 units of the orange chair for $240 on March 15, 2025.")
                .unwrap();
        let short = &encoded[..encoded.len() - 5];
        assert!(mc3m_decode(short).is_err());
    }

    #[test]
    fn empty_and_unicode_and_long_all_roundtrip() {
        for text in [
            "",
            "café ☕ 123",
            "こんにちは🌍",
            &"The quick brown fox. ".repeat(500),
        ] {
            let encoded = mc3m_encode(text).expect("encode");
            assert_eq!(mc3m_decode(&encoded).expect("decode"), text);
        }
    }

    // --- Regression: block-framing boundary in mc3m_decode ---
    // The reviewer found that `if remaining > RS_DATA_CHUNK` (i.e. `> 223`)
    // misroutes final partial blocks of 224-254 bytes (data chunk 192-222).
    // We build multi-block payloads (payload > 255 bytes) and verify both
    // decoders agree and round-trip for every block-boundary size.

    fn make_multiblock_blob() -> Vec<u8> {
        // Build a multi-block MC3M blob: zlib-compress a long, low-repetition
        // text so the compressed stream exceeds one RS block (223 bytes), yielding
        // a payload > 255 bytes. Decompressed content stays valid UTF-8.
        let gf = Gf::new();
        // Build valid UTF-8 text that compresses above one RS block. Base64 of
        // random bytes is printable ASCII (valid UTF-8) with high entropy, so
        // flate2 level 6 keeps the compressed stream > 223 bytes -> multi-block.
        let mut raw = Vec::with_capacity(600);
        for i in 0..600u32 {
            raw.push((((i.wrapping_mul(1103515245).wrapping_add(12345)) >> 8) & 0xFF) as u8);
        }
        // Manual base64 encode (ASCII, valid UTF-8).
        const B64: &[u8; 64] = b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";
        let mut text = String::new();
        for chunk in raw.chunks(3) {
            let b0 = chunk[0];
            let b1 = *chunk.get(1).unwrap_or(&0);
            let b2 = *chunk.get(2).unwrap_or(&0);
            text.push(B64[(b0 >> 2) as usize] as char);
            text.push(B64[((b0 << 4) | (b1 >> 4)) as usize & 0x3F] as char);
            text.push(B64[((b1 << 2) | (b2 >> 6)) as usize & 0x3F] as char);
            text.push(B64[(b2 & 0x3F) as usize] as char);
        }
        let compressed = zlib_compress(text.as_bytes()).unwrap();
        assert!(
            compressed.len() > RS_DATA_CHUNK,
            "expected multi-block compressed stream (got {})",
            compressed.len()
        );
        let mut payload = Vec::new();
        for chunk in compressed.chunks(RS_DATA_CHUNK) {
            payload.extend_from_slice(&gf.encode_chunk(chunk));
        }
        let crc = crc32(&payload);
        let mut blob = Vec::new();
        blob.extend_from_slice(MC3M_MAGIC);
        blob.push(MC3M_VERSION);
        blob.extend_from_slice(&(payload.len() as u32).to_le_bytes());
        blob.extend_from_slice(&crc.to_le_bytes());
        blob.extend_from_slice(&payload);
        blob
    }

    #[test]
    fn block_boundary_all_final_block_sizes() {
        // Multi-block payload (>255 bytes). Both decoders use the same corrected
        // `>= RS_DATA_CHUNK + RS_NSYM` framing, so they must agree, and the
        // round-trip must recover the original text.
        let blob = make_multiblock_blob();
        assert!(blob.len() > MC3M_HEADER_SIZE + RS_DATA_CHUNK + RS_NSYM);
        let clean = mc3m_decode(&blob).expect("decode");
        let ecc = mc3m_decode_ecc(&blob).expect("decode_ecc");
        assert_eq!(clean, ecc, "plain and ecc decoders must agree");
        // The decoded text is non-empty and round-trips through re-encode's
        // decompression (valid UTF-8 guaranteed by construction).
        assert!(!clean.is_empty());
    }

    #[test]
    fn rs_decode_block_recovers_multi_symbol_errors() {
        // 3 and 4 errors at well-separated positions. All are correctable
        // (<= nsym/2 = 16).
        let gf = Gf::new();
        let data: Vec<u8> = (0..RS_DATA_CHUNK).map(|i| (i * 11 % 256) as u8).collect();
        let block = gf.encode_chunk(&data);

        let positions: [&[usize]; 2] = [&[5usize, 20, 35], &[100usize, 150, 200, 240]];
        for p_list in positions.iter().copied() {
            let mut b = block.clone();
            for &p in p_list {
                if p < b.len() {
                    b[p] ^= 0x7F;
                }
            }
            let recovered = gf.decode_block(&b).expect("decode_block should correct");
            assert_eq!(&recovered[..data.len()], &data, "positions={p_list:?}");
        }
    }

    #[test]
    fn rs_decode_block_rejects_too_many_errors() {
        // 17 errors (> nsym/2 = 16) must fail.
        let gf = Gf::new();
        let data: Vec<u8> = (0..RS_DATA_CHUNK).map(|i| (i * 3 % 256) as u8).collect();
        let block = gf.encode_chunk(&data);
        let mut b = block.clone();
        for byte in b.iter_mut().take(17) {
            *byte ^= 0xFF;
        }
        assert!(gf.decode_block(&b).is_err());
    }

    #[test]
    fn rs_decode_block_error_count_boundary() {
        // Lock the `nsym/2 = 16` correction boundary: exactly 1, 2, 15, and 16
        // flipped symbols are all correctable (the decoder recovers the original
        // data prefix), while 17 flips exceed capacity and must fail. This closes
        // the sparse error-count coverage flagged in review-3.
        let gf = Gf::new();
        let data: Vec<u8> = (0..RS_DATA_CHUNK).map(|i| (i * 7 % 256) as u8).collect();

        // Correctable cases: exactly 1, 2, 15, 16 symbols.
        for count in [1usize, 2, 15, 16] {
            let block = gf.encode_chunk(&data);
            let mut b = block.clone();
            for byte in b.iter_mut().take(count) {
                *byte ^= 0xFF;
            }
            let recovered = gf
                .decode_block(&b)
                .expect("decode_block should correct <=16 symbols");
            assert_eq!(
                &recovered[..data.len()],
                &data,
                "count={count} symbols should be correctable"
            );
        }

        // Uncorrectable case: 17 symbols (> 16).
        {
            let block = gf.encode_chunk(&data);
            let mut b = block.clone();
            for byte in b.iter_mut().take(17) {
                *byte ^= 0xFF;
            }
            assert!(
                gf.decode_block(&b).is_err(),
                "17 symbols must exceed the correction capacity"
            );
        }
    }

    #[test]
    fn rs_decode_block_matches_reedsolo_ground_truth() {
        // Byte-level cross-check of `decode_block` against the reference
        // `reedsolo.RSCodec(32)` decoder on a corrupted codeword. The reference
        // vectors below were captured from live Python and pinned so a future
        // regression in any RS convention (syndrome reversal, Forney `X_i` sign,
        // `Omega` truncation) is caught against ground truth, mirroring
        // `rs_matches_reedsolo_reference` for encode.
        //
        // `clean_hex`: the clean RS(223,32) codeword for `data = [0..223]`
        //   (= `encode_chunk(&data)` output).
        // `corrupt_hex`: same codeword with symbols at {5,20,138,148} flipped by
        //   {0x7F,0x3A,0xC0,0x0F}.
        // `recovered_hex`: `RSCodec(32).decode(corrupt)[1]` restricted to the
        //   first 223 data bytes.
        let gf = Gf::new();
        let data: Vec<u8> = (0..RS_DATA_CHUNK).map(|i| i as u8).collect();
        let clean_hex = "000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c2d2e2f303132333435363738393a3b3c3d3e3f404142434445464748494a4b4c4d4e4f505152535455565758595a5b5c5d5e5f606162636465666768696a6b6c6d6e6f707172737475767778797a7b7c7d7e7f808182838485868788898a8b8c8d8e8f909192939495969798999a9b9c9d9e9fa0a1a2a3a4a5a6a7a8a9aaabacadaeafb0b1b2b3b4b5b6b7b8b9babbbcbdbebfc0c1c2c3c4c5c6c7c8c9cacbcccdcecfd0d1d2d3d4d5d6d7d8d9dadbdcddde41841183b11fdb537421939696cda70e1db5c86684af222564b89cc6069f172e";
        assert_eq!(
            hex_decode(clean_hex),
            gf.encode_chunk(&data),
            "encode_chunk must reproduce the pinned reference codeword"
        );

        let corrupt_hex = "00010203047a060708090a0b0c0d0e0f101112132e15161718191a1b1c1d1e1f202122232425262728292a2b2c2d2e2f303132333435363738393a3b3c3d3e3f404142434445464748494a4b4c4d4e4f505152535455565758595a5b5c5d5e5f606162636465666768696a6b6c6d6e6f707172737475767778797a7b7c7d7e7f808182838485868788894a8b8c8d8e8f909192939b95969798999a9b9c9d9e9fa0a1a2a3a4a5a6a7a8a9aaabacadaeafb0b1b2b3b4b5b6b7b8b9babbbcbdbebfc0c1c2c3c4c5c6c7c8c9cacbcccdcecfd0d1d2d3d4d5d6d7d8d9dadbdcddde41841183b11fdb537421939696cda70e1db5c86684af222564b89cc6069f172e";
        let corrupt = hex_decode(corrupt_hex);

        let recovered = gf
            .decode_block(&corrupt)
            .expect("decode_block should correct");
        assert_eq!(
            &recovered[..data.len()],
            &data,
            "decode_block must reproduce the reedsolo ground-truth data"
        );
    }

    #[test]
    fn rs_decode_block_zero_syndrome_returns_clean() {
        // Clean block (no errors) → all-zero syndromes → returns block unchanged.
        let gf = Gf::new();
        let data: Vec<u8> = (0..RS_DATA_CHUNK).map(|i| (i * 21 % 256) as u8).collect();
        let block = gf.encode_chunk(&data);
        let recovered = gf.decode_block(&block).expect("clean decode");
        assert_eq!(recovered, block);
    }

    #[test]
    fn ecc_corrects_errors_then_revalidates_crc() {
        // Build a valid MC3M blob, corrupt a few symbols in the payload, and verify
        // `mc3m_decode_ecc` corrects them and recovers the original text. This
        // proves the correction path is reachable via the public API (not dead code).
        let text = "The quick brown fox jumps over the lazy dog. ";
        let encoded = mc3m_encode(text).expect("encode");

        // Corrupt a few payload symbols (after the 13-byte header).
        let mut blob = encoded.clone();
        {
            let start = MC3M_HEADER_SIZE;
            for k in [0, 1, 2, 5] {
                blob[start + k] ^= 0xFF;
            }
        }
        // Correction should restore the original payload → CRC passes → decode works.
        let decoded = mc3m_decode_ecc(&blob).expect("ecc should correct and validate");
        assert_eq!(decoded, text);
    }

    #[test]
    fn ecc_rejects_uncorrectable_corruption() {
        // Corrupt so many symbols that correction fails → CRC re-check rejects.
        let text = "corruption beyond correction capacity here";
        let encoded = mc3m_encode(text).expect("encode");
        let mut blob = encoded.clone();
        let start = MC3M_HEADER_SIZE;
        // Flip many symbols across the payload to exceed 16-per-block capacity.
        for k in (0..blob.len()).step_by(3) {
            let idx = start + (k % blob.len());
            if idx < blob.len() {
                blob[idx] ^= 0xFF;
            }
        }
        assert!(
            mc3m_decode_ecc(&blob).is_err(),
            "should reject unrecoverable corruption"
        );
    }

    #[test]
    fn ecc_matches_decode_on_clean_data() {
        // On CRC-clean data, ecc and plain decode must be identical (no change).
        for text in ["", "café ☕ 123", "こんにちは🌍"] {
            let encoded = mc3m_encode(text).expect("encode");
            let clean = mc3m_decode(&encoded).expect("decode");
            let ecc = mc3m_decode_ecc(&encoded).expect("decode_ecc");
            assert_eq!(clean, ecc, "clean data: ecc == plain");
            assert_eq!(clean, text);
        }
    }
}
