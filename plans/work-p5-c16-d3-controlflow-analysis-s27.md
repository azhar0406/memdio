# C16 D3 Control-Flow Analysis: ReedSolomonECC Decoding

This document provides an independent corrected analysis of the control-flow for Reed-Solomon decoding in the Rust (`memdio-rs`) and Python (`memdio_rs`) implementations, specifically focusing on deviation D3.

## 1. Provenance and Anchors

All analysis is anchored to the following HEAD blobs:
- **Rust:** `git show HEAD:memdio-rs/src/lib.rs`
- **Python:** `git show HEAD:memdio_rs/__init__.py`

Working-tree check: No concurrent fixes were identified that would alter the logic of `ReedSolomonECC::decode` or `ecc_decode`.

---

## 2. Rust Control Flow (`memdio-rs`)

### 2.1 `ReedSolomonECC::decode`
The Rust implementation uses a `while` loop that processes the data in chunks.

- **Loop Condition:** `while rest.len() > self.nsym` (where `self.nsym` = 32).
- **Full Block (Size $\ge$ 255):**
    - Extracts exactly 255 bytes.
    - Calls `self.gf.decode_block(block)`.
    - If `Ok`: Keeps the first 223 bytes.
    - If `Err`: Returns `std::io::Result::Err` immediately (propagates error).
- **Partial Block ($33 \le \text{Size} < 255$):**
    - Treats the entire remaining buffer as one block.
    - Calls `self.gf.decode_block(block)`.
    - If `Ok`: Keeps `block.len() - 32` bytes.
    - If `Err`: Keeps `block.len() - 32` bytes **verbatim** (does not fail).
    - Terminates loop (`break`).
- **Remainder (Size $\le$ 32):**
    - The loop condition `rest.len() > 32` is not met.
    - The remaining bytes are **dropped**.

### 2.2 `decode_bytes_with_header`
1. **Header Parsing:** Extracts `payload_len` and `expected_crc`.
2. **CRC Verification:** Checks `crc32(payload) == expected_crc`. If failure, returns `None` immediately. **CRC is checked before ECC.**
3. **ECC Decoding:** Calls `ReedSolomonECC::decode(payload)`.
    - Result is `unwrap_or_else(|_| payload.to_vec())`. If the RS decoder fails (due to a full-block unrepairable error), it falls back to the original payload.
4. **Zlib Decompression:** Calls `zlib_decompress(&compressed).ok()?`.
5. **UTF-8 Conversion:** `String::from_utf8(decompressed).ok()`.

---

## 3. Python Control Flow (`memdio_rs`)

### 3.1 `ecc_decode`
The Python implementation does **not** perform any actual Reed-Solomon error correction; it only performs systematic slicing.

- **Loop Condition:** `while i + 32 <= len(data)`.
- **Block Processing (Full or Partial $\ge 32$):**
    - Slices `block = data[i : i + 255]`.
    - Keeps `block[:223]` (first 223 bytes).
    - Increments `i` by 255.
- **Remainder (Size $< 32$):**
    - If `i < len(data)`, the remaining bytes are kept verbatim.

### 3.2 `decode`
1. **Frequency Decoding:** `_decode_bytes(signal)`.
2. **Header Parsing:** Extracts `data_len` and `expected_crc`.
3. **CRC Verification:** Checks `crc32(payload) == expected_crc`. If failure, returns `None`. **CRC is checked before ECC.**
4. **ECC Decoding:** Calls `ecc_decode(payload)`.
5. **Zlib Decompression:** `zlib.decompress(payload).decode("utf-8")` wrapped in a `try...except` block.

---

## 4. Comparative Analysis Matrix

Assuming `NSYM = 32` and `DATA_SIZE = 223`.

| Input Block Size | Rust Outcome | Python Outcome | Divergence |
| :--- | :--- | :--- | :--- |
| **Full ($\ge 255$)** | Corrects errors $\to$ keeps 223 bytes. | Slices $\to$ keeps first 223 bytes. | **High** (Correction vs No Correction) |
| **Partial ($33..254$)** | Corrects errors $\to$ keeps $\text{len} - 32$ bytes. | Slices $\to$ keeps first 223 (or all if $\text{len} < 223$) bytes. | **Severe** (Length calculation differ) |
| **Remainder ($\le 32$)** | Drops all bytes. | Keeps all bytes. | **Severe** (Dropped vs Kept) |
| **Err Propagation** | Full block failure $\to$ fallback to verbatim. | No internal ECC error possible. | **Moderate** |
| **Zlib Placement** | After ECC $\to$ fail on bad data. | After ECC $\to$ fail on bad data. | None (Consistent) |
| **CRC Order** | CRC checked $\to$ ECC decoded. | CRC checked $\to$ ECC decoded. | None (Consistent) |

### Example of Partial Block Divergence
Input payload size = 100 bytes.
- **Rust:** $\text{len} = 100$. $32 < 100 < 255$. Returns $100 - 32 = 68$ bytes.
- **Python:** $\text{len} = 100$. $0 + 32 \le 100$. Returns `block[:223]`, which is 100 bytes.
**Result:** Rust and Python produce payloads of different lengths (68 vs 100), ensuring different zlib outcomes.

---

## 5. Experimental Validation and Risks

### 5.1 Validation Attempt
A live same-input run was attempted but deemed **not feasible** due to:
1. **Environment:** Missing `numpy` in the execution environment prevented the use of the `memdio_rs` Python package.
2. **Constraints:** "Read-only" restriction prevented the creation of a Rust test harness or binary to exercise `ReedSolomonECC::decode` with specific corrupt partial blocks.

### 5.2 Predicted Outcomes (Risks)
Since no live benchmark was performed, the following are listed as **unproven risks**:

- **RS-Correction Divergence:** If a frame contains a corrupt partial block that is repairable by the Rust GF implementation, Rust will produce corrected data, while Python will produce corrupted data.
- **Length Mismatch:** Any frame with a trailing block in the range $[32, 254)$ will result in different payload lengths being passed to zlib between Rust and Python.
- **Remainder Loss:** Frames with trailing bytes $\le 32$ will have those bytes discarded by Rust but preserved by Python.
