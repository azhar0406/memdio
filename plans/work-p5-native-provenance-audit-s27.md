# Native Extension Provenance Audit

This document records the audit of the native extension binary installed in the current virtual environment and its relationship to the source code and final snapshot.

## 1. Installed Binary Identification

- **Path:** `.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`
- **SHA256:** `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`
- **Size:** 9,188,200 bytes
- **Modification Time:** 2026-12-17 07:47:33 UTC

## 2. Comparison with Reference Snapshot

- **Manifest Reference SHA256:** `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`
- **Result:** **MATCH**. The installed binary is identical to the reference recorded in `phase5-results/source-snapshot-final-s24/manifest.json`.

## 3. Source Code Analysis

### 3.1 Working Tree vs. Snapshot
- **Comparison:** `memdio-rs/src` compared against `phase5-results/source-snapshot-final-s24/tree/memdio-rs/src`.
- **Result:** **NO DIFFERENCES**. The working tree is identical to the final snapshot.

### 3.2 Source Modification Times
The following source files in the working tree were checked:

| File | Modification Time (UTC) |
| :--- | :--- |
| `memdio-rs/src/dsp.rs` | 2026-12-17 04:08:59 |
| `memdio-rs/src/lib.rs` | 2026-12-17 04:34:57 |
| `memdio-rs/src/multichannel.rs` | 2026-12-17 04:34:57 |

**Build Sequence Analysis:**
The native extension binary (`.so`) has a modification time of **2026-12-17 07:47:33 UTC**, which is **after** the modification times of all source files in the `src/` directory. The binary correctly represents the state of the source at the time of build.

---

## 4. Conclusion and Recommendations

### 4.1 Rebuild Necessity
The binary is currently in sync with the source. However, to resolve the control-flow divergence documented in **D3** (specifically the logic in `ReedSolomonECC::decode`), a change to the Rust source in `lib.rs` is required. 

Consequently, a **fresh `maturin develop --locked` rebuild will be absolutely necessary** after the `memdio_rs` fix is applied to ensure the native logic is updated to match the corrected specification.

### 4.2 Verification Status
There are currently **no tests** in the codebase (including `tests/test_rust_extension.py`) that programmatically prove the installed `.so` matches the current source via checksum, version tag, or binary signature. Verification relies entirely on manual provenance auditing.
