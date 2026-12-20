# P5-C16-L40-80-BC-S26 Verification Report

**Task:** Quote lines 40-80 verbatim of `c16-divergence-review.md`.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## Verbatim Extraction
The lines 40-80 of `phase5-results/c16-divergence-review.md` are as follows:

```\ntext
**What the code does.**

* `memdio-rs/src/lib.rs:520–531` — `encode(text)`:
  ```rust
  let raw = text.as_bytes();
  let compressed = zlib_compress(raw).unwrap_or_else(|_| raw.to_vec());
  let ecc_payload = ReedSolomonECC::new().encode(&compressed)
      .unwrap_or_else(|_| compressed.clone());
  let header = build_header(&ecc_payload);
  ```
  and `pub fn encode(text: &str) -> Vec<f64>` calls `encode_bytes(&payload)`.
* `memdio_rs/__init__.py:344–350` — `encode(text)`:
  ```python
  raw = text.encode("utf-8")
  compressed = zlib.compress(raw, level=6)
  ecc_payload = ecc_encode(compressed)
  payload = _build_header(ecc_payload) + ecc_payload
  return _encode_bytes(payload)
  ```

The **byte pipeline is intent-identical**: `zlib(6)` → `RS(223)` → `MEM3 <4sBII>` →
encode to signal. No zlib/RS/CRC/header/normalization deviation. Both sides decode
correctly: `memdio_rs/_encode_bytes` → `memdia-rs decode` (cross-language recovery,
N1) and `memdia-rs encode` → `memdia_rs decode` (inverse).

**But the data-format layer (how a *blob* is framed, not how a *tone* is generated)
is Rust-only.** The Rust `encode` does the **same framing** as the Python fallback
(`_build_header` + `ecc_encode` + `zlib`), so S1–S5 are byte-identical. The divergence
is this: **Python's `encode(text)` also does the same thing** — the two paths are
both framing (zlib + RS + header) before generating the signal.

I **RETRACT** this as a "data-format divergence." The pipeline is **identical**.
What is *not* identical is **which layer the "signal" encodes**. See D1′ below.

**Re-presentation:**

### D1′ — **`Mem3Encoder.encode`'s tone signal is decodable by `Mem3Encoder.decode` via the `full pipeline` (`decode_bytes_with_header` -> `parse_header` -> ...), but the `_encode_bytes` / `_decode_bytes` direct pair (which is what the parity suite drives for signal bytes) expects the *framed blob* (header + RS + zlib) as its input, not the raw text.** — **NOT a real divergence** — both sides agree that the direct pair takes a `framed` blob. `memdia_rs/__init__.py:344-350` (`_encode_bytes(payload)`) and `memdia-rs/src/lib.rs:encodeto` (`encode_bytes(&payload)` in lib L326) both take bytes and emit a signal. **No divergence.** I am recording this to be honest about the audit trail **and** to note that `encode`/`decode` (the full-pipeline functions) and `_encode_bytes`/`_decode_bytes` (the byte-to-signal primitives) are **both** on both sides, and the parity suite mixes them (`encode_to_signal` vs `_encode_bytes`) — which is a spec/plan issue, not a code-divergence issue.

---

### D2 — MEM3 + MC3M decode: FFT zero-padding / bin resolution differs — **APPROVED (N1)**
```\n

## Conclusion
Lines 40-80 of `phase5-results/c16-divergence-review.md` have been recorded verbatim.
