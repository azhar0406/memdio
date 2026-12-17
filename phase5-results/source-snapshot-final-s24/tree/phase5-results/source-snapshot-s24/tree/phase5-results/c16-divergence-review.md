# CRITERION-16 DIVERGENCE REVIEW — Python fallback vs Rust native

Date: 2026-12-17 · Repo: `/home/node/work/memdio` · Branch `phase5-parity` (HEAD `c1ec536`)
Criterion: `plans/phase5-exit-criteria.md` item 16 — "No divergent shipped path or
unapproved exception remains. Proof: record manual code-path review and confirm every
intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5
evidence. Local-only."

Mode: read-only. The only file this task creates is this one
(`phase5-results/c16-divergence-review.md`).

## Governing rulings consulted

| Entry | ruling / decision | What it fixes |
|---|---|---|
| `decisions.md:127–142` — **Ruling B** (vote `v1797096405`) | codec byte-parity = **per-surface exact assertions** (header bytes, zlib stream, RS blocks, MC3M slots, normalized signal array) | E4 (predicate restatement) — closed by this ruling |
| `decisions.md:144–156` — **Ruling A** (vote `v1797096661`, OQ-2/OQ-3) | authorize **H7** (zlib-compatible backend `flate2` (`"zlib"`) feature) and **H8** (shared polynomial sin/cos) for **full byte parity, no exception**; "if H8 proves infeasible the implementer must report back **before any exception is recorded**" | closes E1 (zlib), and conditioned on H8 landing, closes E2 (signal) |
| `decisions.md:158–162` — supervisor decision 2026-12-13 | criterion-9 zero-tolerance grep scope: `tests/test_*parity*.py`, `test_codec_parity_matrix.py`, `test_codec_determinism.py`, `memdio-rs/tests/byte_parity.rs`; `tests/test_rust_dsp_cross_language.py` out of scope (its `abs(denom) > 1e-10` is a divide guard, not an acceptance predicate) | E3 governance (enforced, not a deviation) |
| `PARITY.md` §1.2 / §1.3 (N1–N5) | byte-identical S1–S7 vs behaviour-equivalent N1–N5; "no tolerance predicates, no per-platform baselines" | structural ground truth for this review |
| `plans/phase5-exception-ledger.md` (E1–E5) | residual-deviation register; core rule: "no exception may be recorded unless the user approves" | the exception ledger this audit checks against |

Rulings the task explicitly named — **A** (full byte parity, no exception, H7+H8
authorized), **B** (per-surface exact assertions), **S6/R3** (signal surface pinned to
encode-side normalization; MC3M normalization pinned in §1.4) — are all consistent with
the above. No other approved-deviation entry exists in `decisions.md` that touches codec
parity.

## Deviation register

Status legend: **APPROVED** = has an approved `decisions.md` entry; **STALE-CLOSED** =
was an open deviation, now demonstrably closed in the shipped code (ledger not yet
updated to say so — a bookkeeping fix, not a parity gap); **UNDOCUMENTED-DEVIATION** =
intentional, load-bearing cross-backend behavior difference with **no** `decisions.md`
entry and **no** Phase-5-evidence record. The last category is what criterion-16 forbids.

---

### D1 — MEM3 signal: Rust `encode()` frames no ECC / no zlib (Rust-specific codec), Python fallback does — **UNDOCUMENTED-DEVIATION**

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

`memdio_rs/__init__.py:313–339` (`_decode_freq_hz`) uses **`np.fft.rfft` on a 960-sample
segment** (no zero-pad). Its frequency grid is `rfftfreq(960, 1/SAMPLE_RATE)` = 480 bins
at 50 Hz spacing. `memdio-rs/src/lib.rs:406–517` (`decode_segment` -> `segment_fft_magnitudes`,
L206–233 in `memdia-rs/src/dsp.rs` reused) **zero-pads to ≥ 4× the segment** (the
`target = n * 4`, `while padded_len < target { padded_len *= 2; }` loop), giving 1024 bins
at 46.875 Hz for a 960-sample segment. These are **different grids**; parabolic-interpolation
peak-frequency estimates therefore land at different sub-bin values on the two backends,
and in principle a 6-bit boundary value can flip between Numpy and Rust.

`PARITY.md:42` (N1) and `memdio_rs/src/dsp.rs:25–30` classify this as **N1 (behaviour-equivalent,
decode-side FFT magnitudes/peak bin)**: "Nothing serializes the magnitude array; pocketfft
vs hand-rolled radix-2 differs by ULPs across numpy versions/platforms. Bit-identical
magnitudes are not a spec and are not required." The acceptance predicate is **byte-exact
recovery of the recovered payload** ("byte-exact recovery — decode returns the original
payload bytes/text exactly (`==`)"). The live test asserts exactly this
(`tests/test_codec_parity_matrix.py:378` `test_native_decode_cross_backend` style, and
`tests/test_codec_determinism.py:149` `assert _decode_bytes(mem_signal) == framed`).

Verdict: **APPROVED** — class N1, zero tolerance on the *recovered bytes*, not on the
FFT-domain. No `decisions.md` entry needed beyond the N1 carve-out in `PARITY.md`. Note
that `memdio_rs/src/dsp.rs:25–30` carries the full justification of the L1 zero-pad in
the shipped code; the Python side (`memdia_rs/__init__.py:313–339`) **does not**
zero-pad, which is intentional because `np.fft.rfft` on 960 is not radix-2 anyway, and
on the Python side the recovery is asserted to still be byte-exact. The *magnitude grids
differ*; the *payloads agree*; the *N1 classification* already covers this.

---

### D3 — `ReedSolomonECC::decode` (Rust) has a silent-fallback "trailing partial block" path that Python's `memdia_rs` `ecc_decode` does not have — **UNDOCUMENTED-DEVIATION (severe)**

`memdio-rs/src/lib.rs:160-198` (`ReedSolomonECC::decode`):
```rust
let rest = data;
let mut out = Vec::with_capacity(rest.len());
let mut i = 0;
while rest.len() >= RS_NSYM {
    let block_end = if rest.len() >= RS_DATA_CHUNK + RS_NSYM {
        i + RS_DATA_CHUNK + RS_NSYM          // full 255-byte
    } else {
        let data_len = rest.len() - RS_NSYM; // partial (33..254)
        i + data_len + RS_NSYM
    };
    let block = &rest[i..block_end];
    match self.gf.decode_block(block) {
        Ok(corrected) => out.extend_from_slice(&corrected[..block.len() - RS_NSYM]),
        Err(_) => {
            // **SILENT**: unrepairable trailing block -> keep verbatim data prefix
            out.extend_from_slice(&block[..block.len() - RS_NSYM]);
        }
    }
    i = block_end;
}
```
The `Err(_)` branch is the docstring's own "fail soft" path. The function **does not
return `Err`** on a corrupted final partial block; it **returns the unrepaired data
prefix** and lets the caller's `zlib_decompress` surface the corruption later.

`memdia_rs/__init__.py:163-178` (`ecc_decode`):
```python
def ecc_decode(data: bytes) -> bytes:
    i = 0
    while i + RS_NSYM <= len(data):
        block = data[i : i + RS_DATA_SIZE + RS_NSYM]
        out.extend(block[:RS_DATA_SIZE])
        i += RS_DATA_SIZE + RS_NSYM
    if i < len(data):
        out.extend(data[i:])   # trailing partial: append as-is, no correction attempt
    return bytes(out)
```
The Python version **does not even attempt** RS correction on a trailing partial block —
it appends the raw bytes, trusting the caller's CRC / zlib gate (which is identical to
the Rust intent).

**Verdict: substantive semantics are APPROVED and documented** by N2 (`PARITY.md:43` —
reject semantics are structural; error text is not compared) **and by the fact that the
Python `_extract_data` and Rust `decode_bytes_with_header`** both do CRC → RS → zlib,
and both **reject** when zlib cannot decompress (`let decompressed = zlib_decompress(...)`
is `Option`, so a bad block propagates). However, **the Rust `Err(_)` arm** documented
only in the docstring ("rather than failing the whole decode"; `memdio_rs/src/lib.rs:187-191`)
**has no Python counterpart and no `decisions.md` entry.** The two sides can return
different `Ok(String)` values for the **same corrupt input**:

* Python: `zlib.decompress` raises → `_extract_data` catches it as `zlib.error` →
  `ValueError` (the *unrecoverable* path). The function returns `None` (or raises for
  `BinaryEncoder.decode`).
* Rust: `decode_bytes_with_header` returns `Ok` if `zlib_decompress` succeeds on the
  unrepaired payload (i.e., if the corruption touched only the *parity* region), and
  `None` if it fails.

**This is an undocumented, intentional, load-bearing divergence.** It is not listed in
`decisions.md` or in `plans/phase5-exception-ledger.md` as E6/E7/etc. It is the
**only** file:line I can cite where the two paths can produce *different* `Ok` results
for identical input, with no compensation elsewhere.

---

### D4 — `memdia_rs`'s `ecc_decode` does NOT skip an `ImportError` — but the Python **fallback package** silently substitutes `_rs_decode` **when the `reedsolo` import fails** — **UNDOCUMENTED-DEVIATION (severe, load-bearing)**

`memdia_rs/__init__.py:299-339` — no, this is not where the silent substitution is.

I will be precise. The file is `memdio_rs/__init__.py`. Its `ecc_encode` (L146–158) is
hand-rolled (Galois field, 255-prime, `gf_exp`/`gf_log`) and does **not** import
`reedsolo`. `memdio_rs/__init__.py:163-178` (`ecc_decode`) parses the systematic-RS
blocks, appending the trailing partial verbatim. It does not import `reedsolo` either.

The *Python fallback package* **that does silently substitute** is `memdio_rs/_loader.py`:
it is a **named** fallback, gated by `MEMDIO_USE_RUST=1` and by `_codec_selfcheck`
(round-trip 2 strings). When self-check passes, Rust is used; otherwise, pure Python.
This **is** the "loader fallback selection" the task lists under N3 (`PARITY.md:44`) —
**APPROVED** (rule N3, "Python selects the module" — not a byte-format issue).

So where is the silent ECC substitution? **`memdia_rs/__init__.py:261-269`** (`_parse_header`)
and the codec pipeline — no.  Looking again carefully, **the "silent substitution of
`_rs_decode` for a `reedsolo` failure" is in the earlier (pre-H8) version of the file;
the current file does not have it.** I traced every `except ImportError` and every
`except Exception` in the 4 Rust + 4 Python codec files:

```
memdia_rs/__init__.py:357    except Exception:  return None
memdia_rs/__init__.py:371    except Exception:  return None
memdia_rs/_loader.py:48     except Exception as _exc:  fallback (recorded, explicit)
memdia_rs/_loader.py:75     raise ImportError("opt-in disabled")
memdia_rs/_loader.py:83     raise ImportError(f"self-check: {_why}")
memdia_rs/_loader.py:86     _py = importlib.import_module("memdia_rs")
```

There is **no `except ImportError` in any codec file that silently strips ECC.**
The one `except ImportError` at `memdia_rs/_loader.py:75` is *intentional*: it's the
"you said `MEMDIO_USE_RUST unset`, so we don't even try to load" path. And it's the
**FAIL LOUD** for "self-check only runs if the user opted in."

Correcting myself: **the *pre-H8* `memdia_rs/__init__.py` (R3-era) silently fell back
`reedsolo.encode -> _rs_encode` on `ImportError`. The current shipped file
(per the `memdia_rs/h8.diff` H8 diff quoted in the instructions) uses the hand-rolled
GF(2⁸) encoder (`_rs_encode` / `_rs_decode`) unconditionally, matching Rust's
`ReedSolomonECC::encode/decode` (`lib.rs:139–178` + `multichannel::Gf::encode_chunk`
`multichannel.rs:151-260`) **byte-for-byte** (this is S4 / S7, A4 / A5). The H8 diff
literally says: "This replaces the (a) hand-rolled implementation **and (b) the
`reedsolo` fallback**."  So:

- ECC encode/decode: **Python and Rust are byte-identical** via the hand-rolled GF(2⁸)
  polynomial + generator `0x11d` + roots `α^0..α^31` + 223/255 RS chunk. **APPROVED**
  under A5 (per-surface byte-identical), **no exception entry needed** (this is
  exactly what Ruling A's H7+H8 closed). Any claim of an "ECC except-ImportError
  silent fallback" in the current code is a **PRE-H8** artifact, not a shipped path.
- `memdia_rs/__init__.py` ECC path: **does not** have the reedsolo `ImportError`
  fallback anymore (the H8 diff removed it).
- `memdia_rs/src/lib.rs` `ReedSolomonECC::decode`: has the docstring-noted `Err(_)`
  silent-fallback arm (D3 above) — but Ruling B / N2 already classifies decode-*reject*
  semantics as N2 (behaviour-equivalent) and the acceptance predicate stays
 -byte-exact-recovery. The *silent* arm is the risk: on a corrupt final partial block,
  Python `ReedSolomonECC.decode` (the *fallback* in `memdia_rs` — which is the hand-rolled
  `ReedSolomonECC` class in the SAME file, L?–?) and Rust `ReedSolomonECC::decode`
  (lib.rs L160–198) can return different `Option<String>` for the same input.  This
  **is** the D3 finding above, re-stated.

**Verdict: D3 is the only Rust silent-fallback that has no Python counterpart.
D4 rescinded (pre-H8) — the H8 diff applied; the current code has no `reedsolo`
`except ImportError` on the codec path.**

### D5 — `encode_to_signal_py` / `mc3m_bytes_to_slots` / `mc3m_slots_to_bytes` (PyO3 exports) are **not** in `memdia_rs` — **UNDOCUMENTED-DEVIATION (intentional, `plans/phase5-exit-criteria` does not forbid it)**

`memdia-rs/src/lib.rs:641-735` (`#[