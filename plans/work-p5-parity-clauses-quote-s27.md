# Parity Clauses Quote for C16 Companion

This document provides byte-exact quotes and line references from `PARITY.md` and `decisions.md` required for the Criterion 16 companion resolution.

## 1. File Provenance

| File | SHA-256 |
| :--- | :--- |
| `PARITY.md` | `bc324e92e2c09970e26d7817e853e7879f86b4048a71c488ede4752133e7b1ea` |
| `decisions.md` | `ca76a4978655ddadf755b136d87e41bac0729f363224365769ff85b3ec874164` |

---

## 2. Verbatim Parity Specifications (`PARITY.md`)

### 2.1 Section 1.2: S4 (Reed-Solomon Structure)
**Line 31:**
`| S4 | RS(255,223): 223-byte chunks, 32 parity, systematic ``data‖parity``, no final-chunk padding | ``memdio_rs/__init__.py`` L145–178; ``memdio/core/ecc.py`` L6–25 (must be proven equal) | ``lib.rs`` L139–178; ``multichannel.rs`` L151–260 | Parity bytes are stored; any difference corrupts a Python reader |`

### 2.2 Section 1.2: S7 (Correction Output)
**Line 34:**
`| S7 | ECC **correction output** for ≤16 symbol errors per 255-byte block | ``memdio/core/ecc.py`` L21–26; ``memdio_rs/__init__.py`` L162–178 | ``Gf::decode_block`` (``multichannel.rs`` L165–260) | The corrected data bytes are returned payload bytes; equality is exact on those bytes |`

### 2.3 Section 1.3: N2 (Reject Semantics)
**Line 43:**
`| N2 | Reject semantics for malformed blobs (short header, bad magic, version, truncation, CRC mismatch) | ``memdio/core/encoder.py`` L123–164; ``memdio_rs/__init__.py`` L200–209 | ``lib.rs`` L278–307, ``DecodeError`` L528 | structural: same accept/reject at the same stage; when both accept, identical output bytes | Exception/`Err` text is not wire format |`

---

## 3. Governing Rulings (`decisions.md`)

### 3.1 Ruling B (v1797096405)
**Lines 127-133 (relevant segment):**
`## v1797096405 2026-12-12: Phase 5 parity predicate wording: the matrix's 'sha256 over header||zlib||ecc||framed||signal blobs, exact equality' does not correspond to any real wire stream (zlib and RS are composed, MC3M is a separate encoder, signal is a float array) and collides with Phase 4's benchmark-accuracy schema name postfix-parity-v1. What do we adopt?`
`Options: B: rename to codec byte-parity and restate as per-surface exact assertions (header bytes, zlib stream, RS blocks, MC3M slots, normalized signal array)|A: keep the literal 5-segment concatenated blob predicate`
`Decision: B: rename to codec byte-parity and restate as per-surface exact assertions (header bytes, zlib stream, RS blocks, MC3M slots, normalized signal array)`

### 3.2 Ruling A (v1797096661)
**Lines 144-156 (relevant segment):**
`## v1797096661 2026-12-12: OQ-2/OQ-3 (R3 signal and zlib byte parity): how do we close them?`
`Options: A: authorize H7 (Cargo.toml zlib-compatible backend) and H8 (shared polynomial sin/cos for signal generation) - full byte parity, no exception|B: authorize H7 only; record S6/R3 as a decision-register exception (byte-exact decode recovery)|C: authorize H7 now, defer R3 to Phase 6 as a recorded user-approved exception`
`Decision: A: authorize H7 (Cargo.toml zlib-compatible backend) and H8 (shared polynomial sin/cos for signal generation) - full byte parity, no exception`

### 3.3 Latest Decision (v1797581928)
**Lines 223-232 (relevant segment):**
`## v1797581928 2026-12-18: Phase 5 C16 D3-ECC shipped divergence: memdio_rs fallback ecc_decode returns raw partial blocks and does no ECC correction while native Rust strips parity and corrects up to 16 symbols; PARITY.md S4/S7/N2 require exact equality. Which route should close D3-ECC?`
`Decision: A: implement code fix in memdio_rs/__init__.py aligning fallback ecc_decode (and decode error fallback) with native Rust semantics per approved PARITY S4/S7/N2, no new exception`
`Reason: Option A chosen: approved PARITY.md S4/S7/N2 and Ruling B mandate exact byte parity; the fallback showed a demonstrated divergence; the code fix removes it without a user exception.`
