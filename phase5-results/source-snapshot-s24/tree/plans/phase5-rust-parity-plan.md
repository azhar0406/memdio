# Phase 5 — Rust/Python Parity Verification Plan (final)

**Status:** final, incorporates reviewer `b787f748` verdict CHANGES_REQUESTED on
`plans/review-phase5-parity-preflight-20261212.md`. Working copy:
`.cao-tasks/20261212-phase4/phase5-plan.md` (left untouched per task instruction).
**Author:** worker (DeepSeek V4.1 Flash 1017). **Date:** 2026-12-12.

**One-line claim this plan is designed to make defensible:** every Rust port
reproduces the Python reference **byte-for-byte wherever Python defines the format**;
the only non-byte surfaces are named, justified, and asserted as exact byte recovery,
never as numeric tolerance.

---

## 0. Authority, rule, and terminology

1. **Binding rule:** `rust-ai-tooling.md` **L6** — *"Rust code ports the Python
   reference in `memdio_rs/` — ports are parity-verified (byte-identical where the
   Python defines the format), never approximate."*
2. **Phase 5 exit:** `plans/phase-plan-r5.md` **L232** and **L241–250** — parity suite
   green in CI on all claimed targets; **zero divergent code paths shipped**; every
   deviation either fixed or covered by a recorded, user-approved exception in the
   decision register (`decisions.md`). There is no "approximate parity" category.
3. **Superseded material:** `plans/phase5-parity.md` "Approximate Parity Documentation"
   (**L1** banner, **L32**, **L136–162**, including its L145/L151 tolerance language) is
   historical and is not an input to any assertion here.
4. **Terminology used throughout:**
   - **byte-identical** — the two implementations emit equal `bytes` (or equal `f64`
     sample arrays where the sample array itself is the specified output). Asserted with
     `==`; no tolerance, no normalization, no platform baseline.
   - **byte-exact recovery** — decode returns the original payload bytes/text exactly
     (`==`), on both same-language and cross-language paths. Intermediate floats are not
     compared by value; only exact length/finiteness (and the documented MC3M peak bound).
   - **structural** — both sides agree on accept vs reject at the same stage; error text
     is not compared.
5. **Two Python codec families, two authorities (single authority per surface):**
   - **Family A — MEM3 single-channel (8-bit, 256 slots):** authority is
     **`memdio_rs/__init__.py`** (the fallback reference named by L6), with
     `memdio/core/encoder.py` (`BinaryEncoder`) as the production consumer that must be
     made byte-equal to it (OQ-2 / R3).
   - **Family B — MC3M 4-channel (6-bit, 64 slots):**
     `memdio/core/multichannel.py` (`MultiChannelEncoder`) is the **only** Python
     implementation that defines framing bytes. The `_PyMC` test fixture
     (`tests/test_rust_dsp_cross_language.py` **L163–171**) raises
     `NotImplementedError` in `_prepare_data` and is therefore **never** a format
     authority; it is a DSP-signal sub-reference only. The Rust docstring in
     `memdio-rs/src/multichannel.rs` **L44–47** already names
     `memdio.core.multichannel` — this plan makes the docs agree with it.

---

## 1. Scope — exact vs behaviour-equivalent

### 1.1 Format authority register (R1)

Every exported Rust symbol maps to **exactly one** Python `file:line` authority. A
grep guard in chunk P5-B fails if `_PyMC` is ever cited as a format authority or if a
listed row loses its authority.

| ID | Rust symbol (file) | Python authority (file:line) | Family |
|---|---|---|---|
| A1 | `HEADER_MAGIC`/`HEADER_VERSION`/`HEADER_SIZE`, `build_header`, `parse_header` (`memdio-rs/src/lib.rs` L222–307) | `memdio_rs/__init__.py` **L42–45** (`HEADER_MAGIC=b"MEM3"`, `VERSION=2`, `"<4sBII"`, size 13), `_build_header` **L196–198**, `_parse_header` **L200–209**; production mirror `memdio/core/encoder.py` **L9–12**, `_prepare_data` **L106–121** | A |
| A2 | `zlib_compress`, `zlib_decompress` (`lib.rs` L232–246) | `memdio_rs/__init__.py` **L61–70** (level 6 / `zlib.decompress`); `memdio/core/encoder.py` **L107** | A |
| A3 | `crc32` (`lib.rs` L249–259) | `memdio_rs/__init__.py` **L73–75** (`zlib.crc32 & 0xFFFFFFFF`); `memdio/core/encoder.py` **L118** | A |
| A4 | `ReedSolomonECC::encode/decode` (`lib.rs` L139–178) + `Gf::encode_chunk`/`decode_block` (`multichannel.rs` L151–260) | `memdio_rs/__init__.py` **L145–178** (hand-rolled GF(2⁸), prim 0x11d, roots α⁰…α³¹, chunk 223, no final padding) — and `memdio/core/ecc.py` **L6–25** (`reedsolo.RSCodec(32)`), which must be proven byte-equal (R2) | A |
| A5 | `encode`, `decode`, `encode_to_signal`, `decode_from_signal`, `encode_bytes`, `decode_bytes`, `decode_bytes_with_header` (`lib.rs` L326–359, L483–526) | `memdio_rs/__init__.py` **L211–227** (`_encode_bytes`, sin+Hann), **L274–303** (`encode`/`decode`), **L243–272** (`_decode_freq_hz`); production mirror `memdio/core/encoder.py` **L166–184** (encode incl. normalization L181–183), **L186–209** (decode) | A |
| A6 | `MultiChannelEncoder`, `mc3m_encode`, `mc3m_decode`, `mc3m_decode_ecc`, `mc3m_bytes_to_slots`, `mc3m_slots_to_bytes` (`multichannel.rs` L460–616) | `memdio/core/multichannel.py` **L28–31** (header), **L70–95** (`_prepare_data`), **L159–184** (`_bytes_to_slots`/`_slots_to_bytes`), **L186–207** (encode), **L209–288** (decode) | B |
| A7 | `dsp_encode_bytes`, `dsp_decode_bytes` (`dsp.rs` L197–255) | `memdio/core/multichannel.py` **L186–207** (encode-side tone/Hann/normalize) and **L209–288** (decode-side FFT) | B |
| B0 | (no Rust symbol — golden ordering/seed) | `memdio-rs/bench/run_repeats.py` `derive_seed` **L171–173**, `shuffle_cells` **L179–192**, `codec_order` **L160–163** | bench |

`_PyMC` (`tests/test_rust_dsp_cross_language.py` **L163–171**) appears only as a
DSP-signal cross-check; it must not be the source of any framing/header/ECC assertion.

### 1.2 Byte-identical surfaces (required; asserted with `==`)

| # | Surface | Python authority | Rust site | Why Python defines the bytes |
|---|---|---|---|---|
| S1 | MEM3 header `<4sBII` (magic, version, payload len, CRC32; LE) | `memdio_rs/__init__.py` L42–45/L196–198; mirror `memdio/core/encoder.py` L9–12/L106–121 | `lib.rs` L222–307 | `struct.pack` output is fully determined; it is the stored blob prefix |
| S2 | zlib stream, level 6 | `memdio_rs/__init__.py` L61–63; `encoder.py` L107 | `lib.rs` L232–237 | The compressed stream is stored inside ECC; its CRC sits in the header |
| S3 | CRC32 (IEEE 802.3) | `memdio_rs/__init__.py` L73–75 | `lib.rs` L249–259 | Header field and reject gate |
| S4 | RS(255,223): 223-byte chunks, 32 parity, systematic `data‖parity`, no final-chunk padding | `memdio_rs/__init__.py` L145–178; `memdio/core/ecc.py` L6–25 (must be proven equal) | `lib.rs` L139–178; `multichannel.rs` L151–260 | Parity bytes are stored; any difference corrupts a Python reader |
| S5 | MC3M frame `<4sBII` v3 + slot bit-packing: 3 bytes → 4×6-bit, big-endian, zero-pad final chunk | `memdio/core/multichannel.py` L28–31, L70–95, L159–184 | `multichannel.rs` L460–616 | The L2 wire format; slot tuples define the tones |
| S6 | **Encode-side signal** (MEM3 and MC3M): sin + Hann + normalization | `memdio_rs/__init__.py` L211–227; `encoder.py` L166–184 (normalize L181–183); `multichannel.py` L186–207 | `lib.rs` L326–344; `dsp.rs` L197–207 | Pure elementwise arithmetic, no FFT: the f64 sample array is fully specified output and is required bit-identical (R4); requires the normalization pin in §1.5 |
| S7 | ECC **correction output** for ≤16 symbol errors per 255-byte block | `memdio/core/ecc.py` L21–26; `memdio_rs/__init__.py` L162–178 | `Gf::decode_block` (`multichannel.rs` L165–260) | The corrected data bytes are returned payload bytes; equality is exact on those bytes |

### 1.3 Behaviour-equivalent surfaces (no byte claim; reason stated)

| # | Surface | Python authority | Rust site | Standard | Reason it cannot be byte-identical |
|---|---|---|---|---|---|
| N1 | **Decode-side** FFT magnitudes / peak bin | `memdio_rs/__init__.py` L243–272 (`np.fft.rfft`); `memdio/core/multichannel.py` L209–288 | `lib.rs` `segment_fft_magnitudes`/`decode_bytes` L350–440; `dsp.rs` L172–255 (radix-2 FFT) | byte-exact recovery of the original framed payload on both same-language and cross-language decode | Nothing serializes the magnitude array; pocketfft vs hand-rolled radix-2 differs by ULPs across numpy versions/platforms. Bit-identical magnitudes are not a spec and are not required |
| N2 | Reject semantics for malformed blobs (short header, bad magic, version, truncation, CRC mismatch) | `memdio/core/encoder.py` L123–164; `memdio_rs/__init__.py` L200–209 | `lib.rs` L278–307, `DecodeError` L528 | structural: same accept/reject at the same stage; when both accept, identical output bytes | Exception/`Err` text is not wire format |
| N3 | Loader opt-in / fallback selection | `memdio_rs/_loader.py` (backend, `fallback_reason`) | n/a (Python selects the module) | structural: backend identity and reason category; both paths produce the same framed bytes | Module selection is not a byte format |
| N4 | Throughput/latency | `memdio-rs/bench/run_bench.py` L289–335; `run_repeats.py` | same | Phase 4 statistics under `postfix-parity-v1` | Measured, not encoded |
| N5 | `_PyMC` DSP sub-reference | `tests/test_rust_dsp_cross_language.py` L163–171 | `dsp.rs` | byte-exact recovery only; never framing | Its `_prepare_data` raises `NotImplementedError`; it defines no framing bytes |

**Every non-byte cell in §2 carries the N-id reason and the exact acceptance predicate.
No cell is "approximately equal".**

### 1.4 Normalization pin (R3) — one MEM3 encode behaviour

The working material had a real, unflagged divergence:

- `memdio_rs/__init__.py` `_encode_bytes` **L211–227**: **no peak normalization**.
- `memdio/core/encoder.py` `BinaryEncoder.encode` **L181–183**: **normalizes** by peak.
- `memdio-rs/src/lib.rs` `encode_bytes` **L326–345**: **no normalization**, while its
  own docstring **L79** falsely claims *"Returns the normalized float64 signal"*.
- `memdio-rs/src/dsp.rs` `dsp_encode_bytes` **L197–207** (MC3M): normalizes.

**Decision (proposed, OQ-1): normalized everywhere.** Normalization is the production
behaviour and the MC3M behaviour; decode uses peak-bin lookup and is scale-invariant, so
normalizing does not change any recovered byte. Concrete alignment:

1. `memdio_rs/__init__.py` `_encode_bytes` gains peak normalization (guard `peak > 0`).
2. `memdio/core/encoder.py` keeps normalization; ECC becomes unconditional (OQ-9).
3. `memdio-rs/src/lib.rs` `encode_bytes` gains the same normalization and the L79
   docstring becomes true.

Until all three land, `test_mem3_signal_normalization_pinned` (P5-C) is red — that is
the acceptance condition, not a tolerance.

### 1.5 No RNG in any codec path — determinism replaces "seeding" (R6)

A sweep of `memdio_rs/`, `memdio/core/`, `memdio-rs/src/` finds no `random`/`seed`/
`rand`/`urandom` in any codec path (hits are test/comment text only). Therefore:

- All codecs are deterministic; the Phase 5 property is **same input → identical bytes
  across process invocations and hosts** (`tests/test_codec_determinism.py`, P5-D).
- A seed exists only in the Phase 4 benchmark harness (`run_repeats.py` L160–192).
  Its derivation and cell order remain a **golden** check (numeric/order equality), not
  a codec-parity claim. No Rust MT19937 port is attempted (OQ-5).

### 1.6 Python-internal divergence that must be fixed, not modelled

`memdio/core/encoder.py` **L111–116** (encode) and **L146–150** (decode) silently skip
ECC when `reedsolo` is missing, while `memdio.core.multichannel` fails loudly
(`multichannel.py` L78–92). That conditional changes the wire format and is a
**divergent shipped path**; OQ-9 requires removing it (P5-K).

---

## 2. Parity test matrix

**Assertion codes:** **B** byte equality (`==`); **R** byte-exact recovery in four legs
(py→py, rs→rs, py→rs, rs→py); **D** determinism (identical bytes from two fresh
processes, and across hosts per §3); **G** golden equality; **S** structural; **—** n/a.

**Input classes** (all vectors committed in `tests/parity_vectors/codec_vectors.json`;
"random" = fixed-seed generated vector committed as hex, never `os.urandom` in-test):

| ID | Class | Concrete vectors |
|---|---|---|
| C0 | empty | `b""`, `""` |
| C1 | 1 byte | `b"\x00"`, `b"\xff"`, `b"A"`, one-character text |
| C2 | block/segment-aligned | 222, 223, 224, 255, 446, 669 bytes; 3-byte MC3M slot-aligned frames; exactly one 960-sample segment |
| C3 | random | fixed-seed 64 B and 4 KiB high-entropy vectors |
| C4 | adversarial / reedsolo-heavy | all 256 byte values ×8; `0x00`/`0xFF` runs; 2–4 RS blocks; corruption of a clean framed blob at 1, 8, 16 (correctable) and 17 (uncorrectable) symbols in one block; truncated header (12 B), bad magic `b"MEM4"`, bad version `3`, length overrun, CRC flip |
| C5 | unicode | `"mémoire"`, CJK, emoji (4-byte UTF-8), combining marks, RTL, embedded `\x00` |
| C6 | large 1 MiB | 1 MiB deterministic bytes/text — byte layer only (§2.2 note) |

### 2.1 Matrix

| Input | encode (E) | decode (D) | roundtrip (R) | determinism / seed (D) |
|---|---|---|---|---|
| C0 | **B** framed payload; **B** signal array (now normalized) | **R** empty signal → `""`; N1 reason | **R** all four legs | **D** two subprocesses |
| C1 | **B** framed payload; **B** `memdio_rs.encode(t) == BinaryEncoder.encode(t) == native.encode(t)` (R3) | **R**; N1 | **R** incl. `0x00`/`0xFF` | **D** |
| C2 | **B** at 222/223/224/255/446/669; **B** MC3M framing vs `MultiChannelEncoder._prepare_data` (R8) | **R**; N1 | **R**; B for MC3M framing | **D** |
| C3 | **B** | **R**; N1 | **R** | **D** |
| C4 | **B** clean inputs; corrupted variants **S** | **B** for ≤16 errors/block corrected output; **S** at 17 and for malformed blobs (N2) | **R** clean path; **S** rejects | **D** |
| C5 | **B** UTF-8 chain | **R**; N1 | **R** | **D** |
| C6 | **B** byte layer only | **B** byte-layer decode (CRC/ECC/decompress) | **R** bytes | **D** byte layer |
| bench seed fixture | `derive_seed(gate.json)`: **G** | shuffled 10-cell order: **G** | re-shuffle same seed: **G** | `codec_order` parity: **G** |

**Cell predicates (exact):**

- **E**: compare `header ‖ zlib_utf8(text) ‖ RS-blocks` with `==`; separately compare the
  full `encode()` sample arrays with `==` for MEM3 (pure arithmetic, S6) and MC3M
  (`dsp_encode_bytes` vs `MultiChannelEncoder.encode`), after §1.4 lands. For C6, no
  signal is produced.
- **D**: feed both decoders the **same** committed signal; compare returned bytes/text
  with `==`. For C4 within capacity, decoded output must equal the *original* payload
  bytes exactly; at 17 or malformed, both must reject.
- **R**: four legs; every leg returns the original payload bytes/text exactly.
- **D (determinism)**: a fresh `python -c` subprocess twice produces identical
  `sha256` over the concatenation of (header bytes, zlib bytes, ECC bytes, framed bytes,
  MEM3 signal bytes, MC3M framing bytes); same hash on both remote hosts.
- **G**: byte/int equality against `tests/parity_vectors/codec_vectors.json`; no live
  numpy recomputation is the acceptance baseline (R7).

### 2.2 Large-input note

1 MiB at signal level is `≈1.05M payload bytes × 960 samples × 8 B ≈ 8 GB` per side.
C6 is therefore byte-layer only; the largest signal-level case is 64 KiB and runs in the
nightly job. This is a resource bound, not an approximation: the byte layer of C6 is
fully asserted.

### 2.3 Assertions explicitly declared meaningless (and excluded)

- Bit-identical decode **magnitude arrays** (N1): not a spec, unstable across numpy.
- `_PyMC`-sourced framing bytes (N5): `_prepare_data` raises `NotImplementedError`.
- Cross-host bit-identical **float decode**: cross-host acceptance is framed/decoded
  **bytes** plus roundtrip success; float sample arrays are compared only same-host.

---

## 3. Execution — CI, remotes, golden discipline

### 3.1 Local

```bash
cd memdio-rs
cargo test --locked --test byte_parity --test codec_roundtrip --test dsp_parity_and_ecc

python memdio-rs/tests/gen_parity_goldens.py --check
maturin build --release --interpreter "$(command -v python)"
python -m pip install --force-reinstall target/wheels/*.whl
MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=1 python -m pytest -q \
  tests/test_native_python_byte_parity.py tests/test_codec_parity_matrix.py \
  tests/test_codec_determinism.py tests/test_loader_pipeline_parity.py
MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 python -m pytest -q \
  tests/test_codec_parity_matrix.py tests/test_codec_determinism.py
```

### 3.2 CI, including the native-gate failure demo (R5)

New `.github/workflows/parity.yml` (P5-F): matrix
`os: [ubuntu-latest, macos-latest]` × `python-version: ["3.11","3.12","3.13","3.14"]`
× `MEMDIO_USE_RUST: ["0","1"]`. Steps: checkout → setup-python → install build deps →
`maturin build --release` in `memdio-rs` → install wheel → `cargo test --test byte_parity`
→ pytest parity files with `MEMDIO_PARITY_REQUIRE=1` → upload logs/junit on failure.
`.github/workflows/rust.yml` (L64–65 matrix, unchanged) gains one step running
`cargo test --test byte_parity` in the `cargo test` job. `ci.yml` is unchanged.

**Mandatory gate proof (R5):** the workflow contains a step that asserts the gate trips:

```bash
# intentional-red leg: no wheel installed in a scratch venv
python -m venv /tmp/parity-empty && /tmp/parity-empty/bin/pip install -e . --no-deps
MEMDIO_PARITY_REQUIRE=1 /tmp/parity-empty/bin/python -m pytest -q \
  tests/test_native_python_byte_parity.py; test $? -ne 0
```

The plan's evidence records one green run (wheel installed) and one intentional-red run
(absent `.so`) proving `native_required` fails rather than skips.

### 3.3 Remote hosts

| Host | OS | How | Constraint |
|---|---|---|---|
| Agent37 | Linux | clone → maturin build → install → §3.1 commands with `MEMDIO_PARITY_REQUIRE=1`; record evidence | existing instance only; creation/deletion not authorized |
| Mac Mini | macOS | same commands | read-only inspection unless a task explicitly authorizes a build (`plans/phase3-remote-runbook-mac.md`); needs written authorization (OQ-6) |

**Cross-host acceptance is byte-level (R7):** both hosts compare against the committed
`tests/parity_vectors/codec_vectors.json`; float decode arrays are not compared across
hosts. Each host record contains: host, OS, Python, `zlib.ZLIB_VERSION`, rustc, wheel
sha256, commit, per-file pass/fail, and the determinism hash from §2.1.

### 3.4 Golden vectors (R7)

Committed at `tests/parity_vectors/codec_vectors.json` (plus the generated
`memdio-rs/tests/parity_goldens.rs` for the dependency-free Rust test). Content: framed
bytes, header bytes, zlib bytes, CRC values, ECC blocks, MC3M frames/slots, seed and
order values, and metadata (`zlib_version`, `python_version`, `platform`). Generation:
`memdio-rs/tests/gen_parity_goldens.py`, deterministic, `--check` fails on drift.
A host that disagrees is a finding; regenerating to make it pass is prohibited.

### 3.5 What must not be approximated

1. S1–S7 are compared with `==` only; no per-platform baselines.
2. No tolerance predicate (`pytest.approx`, `max_diff <`, `1e-N`) may be an acceptance
   condition anywhere in the parity suite; CI greps for it (§5).
3. Missing native extension fails (never skips) under `MEMDIO_PARITY_REQUIRE=1`.
4. No conditional wire-format path (OQ-9).
5. No host-specific golden regeneration.
6. No Rust RNG reimplementation; codec determinism is asserted, bench order stays Python.

---

## 4. Task split — file-disjoint (14 chunks)

Wave 0 blocks the rest. Each chunk edits/creates exactly one hand-edited file; the two
generated fixtures are outputs of P5-0a and are never hand-edited elsewhere. No chunk
edits `Cargo.toml` (the Rust test `include!`s a generated const module, so no new
dependency). The normalization group (J→K→L) is sequenced but file-disjoint.

| ID | Wave | Owner file (one per chunk) | Deliverable | Depends on | Done when |
|---|---|---|---|---|---|
| P5-0a | 0 | `memdio-rs/tests/gen_parity_goldens.py` (new) | Emits `tests/parity_vectors/codec_vectors.json` and `memdio-rs/tests/parity_goldens.rs`: C0–C6 vectors, headers, zlib streams, CRCs, RS blocks, MC3M frames/slots, normalization-pinned signal vectors, bench seed/order, metadata. `--check` drift gate. | — | two generations byte-identical; `--check` exit 0 |
| P5-0b | 0 | `tests/_parity_native.py` (new) | Native-extension locator (same search as `test_rust_dsp_cross_language.py` L105–145), `require_native()` honoring `MEMDIO_PARITY_REQUIRE`, Python-reference import helper, signal-invariant helpers. | — | importing works; hard-fails under require flag when `.so` absent |
| P5-A | 1 | `memdio-rs/tests/byte_parity.rs` (new) | Rust S1–S6 against `parity_goldens.rs`: header, zlib, CRC32, RS blocks (0/1/222/223/224/300/445/446/669/1 MiB), MC3M frame/slots, normalization-pinned MEM3 signal; malformed cases at **S**. | 0a | `cargo test --test byte_parity` green at 1.79 |
| P5-B | 1 | `tests/test_native_python_byte_parity.py` (new) | Three-way Python/native byte parity (S1–S6) over C0–C6; **R1 guard** (`_PyMC` never cited as authority; registry rows have a live file:line), **R2** `test_ecc_reedsolo_equals_handrolled` for `{b"", 1B, 223B, 224B, 300B, 1000B, random}` and `ecc_encode(300) == 364` on both Python impls. | 0a, 0b | green; guard and R2 test present |
| P5-C | 1 | `tests/test_codec_parity_matrix.py` (new) | §2 matrix C0–C6; cross-language both directions; **R3** `test_mem3_signal_normalization_pinned` (`memdio_rs` == `BinaryEncoder` == native arrays); **R8** `test_mc3m_framing_byte_identical` vs `MultiChannelEncoder._prepare_data`; corruption 1/8/16/17. No tolerance. | 0a, 0b | all rows green; zero tolerance predicates |
| P5-D | 1 | `tests/test_codec_determinism.py` (new) | **R6**: encode/decode/ECC/MC3M in two fresh subprocesses → identical hashes; bench `derive_seed`/`shuffle_cells`/`codec_order` vs goldens. | 0a, 0b | green locally; same hash stub consumed by remotes |
| P5-E | 1 | `tests/test_loader_pipeline_parity.py` (new) | Loader contract matrix (`unset/0/1/true/yes/on/foo`) → backend/`using_rust`/`fallback_reason` structural; native vs fallback framed bytes identical to golden; no env leakage. | 0a, 0b | green with require flag |
| P5-F | 1 | `.github/workflows/parity.yml` (new) | §3.2 matrix, `MEMDIO_PARITY_REQUIRE=1`, cargo byte-parity step, native-gate intentional-red step, failure artifacts. | A–E names | valid workflow; demo red leg asserted non-zero |
| P5-G | 1 | `memdio-rs/tests/dsp_parity_and_ecc.rs` (edit) | Retire 1e-9 acceptance (**L92/L95**): keep the diff as printed diagnostic; acceptance becomes **R** and MC3M invariants. | 0a | no tolerance acceptance remains |
| P5-H | 1 | `tests/test_rust_dsp_cross_language.py` (edit) | Replace 1e-6 signal test (**L327–340**) with **R** both ways; keep metric as diagnostic; point MC3M framing tests at production `multichannel.py` (R8), `_PyMC` only for DSP. | 0b | file has no tolerance acceptance; no `_PyMC` framing |
| P5-I | 2 | `PARITY.md` (new) | Shipped scope: §1.2 vs §1.3 tables, authority register pointer, golden regeneration, `MEMDIO_PARITY_REQUIRE`, claimed targets, decision-register pointer. | A–H | names match tests exactly |
| P5-J | 2 | `memdio_rs/__init__.py` (edit) | §1.4 step 1: peak-normalize `_encode_bytes`, guard `peak > 0`; keep fallback otherwise byte-identical. | 0a (vectors) | signal arrays equal to `BinaryEncoder` and native |
| P5-K | 2 | `memdio/core/encoder.py` (edit) | §1.4 step 2 + OQ-9: keep normalization; make ECC unconditional (remove `ImportError` skip at L111–116/L146–150); import-required error is loud and typed. | — | no wire-format-conditional path; tests green |
| P5-L | 2 | `memdio-rs/src/lib.rs` (edit) | §1.4 step 3: normalize `encode_bytes` identically; correct the false docstring at L79. | — | `byte_parity` + normalization test green |

**Disjointness check:** the 14 owner files are distinct; generated outputs belong to
P5-0a. `P5-G`/`P5-H` are the only editors of their existing test files; `P5-J/K/L` each
own one source file.

---

## 5. Exit criteria — runnable commands

Each item is a command with an expected exit status. All run from the repo root unless
noted; `cd memdio-rs` where stated.

1. **Goldens stable**
   `python memdio-rs/tests/gen_parity_goldens.py --check` → exit 0.
2. **Rust byte parity at the pin**
   `(cd memdio-rs && cargo test --locked --test byte_parity)` → exit 0.
3. **Python byte parity + R1/R2 guards**
   `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` → exit 0.
4. **Full matrix incl. R3/R8**
   `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` → exit 0.
5. **Determinism (R6)**
   `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` → exit 0.
6. **Loader contract**
   `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` → exit 0.
7. **Opt-out leg**
   `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` → exit 0.
8. **Native gate trips (R5 red proof)**
   `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a venv
   without the wheel → non-zero; recorded alongside the green run.
9. **Zero tolerance in the parity suite (R4)**
   `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs`
   → exit 0 (no matches).
10. **No `_PyMC` framing authority (R1/R8)**
    `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` → exit 0.
11. **No conditional ECC wire path (OQ-9)**
    `! grep -n 'except ImportError' memdio/core/encoder.py` → exit 0.
12. **Rust verify loop at 1.79**
    `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` → exit 0.
13. **CI parity workflow green** on every buildable claimed target
    (Ubuntu + macOS × 3.11–3.14): `gh run list --workflow=parity.yml --limit 1` shows
    success; any unbuildable combo is a failed/blocked job, never a silently dropped one.
14. **Remote evidence present and matching**
    Agent37 (and, if authorized, Mac Mini) record contains determinism hash equal to CI's;
    `pytest` exit 0 on both.
15. **Phase 4 schema consistency**
    `python memdio-rs/bench/run_repeats.py aggregate ...` output has
    `accuracy.python.status == "PASS"`, `accuracy.rust.status == "PASS"`,
    `wrong_fraction_max == 0.0`, `decode_errors_total == 0`, `known_divergences == []`.
16. **Shipped doc consistent**
    `PARITY.md` lists exactly the test filenames that exist (`ls tests/test_*parity*.py`
    set-equality check via a small script); no "approximate parity" wording remains.
17. **Zero divergent code paths shipped**; any intentional deviation has an approved
    `decisions.md` entry (manual sign-off, recorded in the Phase 5 evidence file).

---

## 6. Response to review R1–R8

Each response states the concrete change made to this plan relative to the working copy
(`.cao-tasks/20261212-phase4/phase5-plan.md`) and where it lives now.

**R1 — single format authority per surface; `_PyMC` never authority.**
*Change:* new **§0 item 5** (two codec families, two authorities) and new **§1.1 format
authority register** mapping every exported Rust symbol (A1–A7, B0) to exactly one Python
`file:line`, with Family B pinned to `memdio/core/multichannel.py` and `_PyMC` explicitly
demoted to DSP sub-reference. Chunk **P5-B** now owns the grep guard, and exit criterion
**§5.10** enforces it. The Rust docstring `multichannel.rs` L44–47 is now the stated
truth, not a contradiction.

**R2 — prove the two Python ECC implementations byte-identical.**
*Change:* §1.2 **S4** now names both Python implementations and requires proof; **P5-B**
adds `test_ecc_reedsolo_equals_handrolled` for `{b"", 1B, 223B, 224B, 300B, 1000B,
random}` plus `ecc_encode(300) == 364` on both; the matrix **C2** exercises the 223/224
boundary. §1.1 **A4** records the shared parameters (prim 0x11d, roots α⁰…α³¹, chunk 223,
no final padding).

**R3 — resolve and pin the normalization divergence.**
*Change:* new **§1.4** documents the four-way divergence (fallback no-normalize,
`BinaryEncoder` normalize, `lib.rs` no-normalize + false docstring L79, `dsp.rs`
normalize), picks normalized as the single spec with justification, and assigns the three
alignment edits to file-disjoint chunks **P5-J/K/L** (sequenced). Acceptance is
`test_mem3_signal_normalization_pinned` in **P5-C**, and the matrix **C1** encode cell now
requires the three sample arrays to be equal with `==` (previously classified
behavioural — corrected).

**R4 — explicit byte-identical vs behaviour-equivalent split.**
*Change:* **§1.2** (seven byte-identical surfaces, S1–S7, now including the encode-side
signal as S6) and **§1.3** (five behaviour-equivalent surfaces N1–N5 with per-row
reasons and standards). Every matrix cell in **§2.1** carries a code and, for non-byte
cells, the N-id reason. The grep guard in **§5.9** enforces zero tolerance predicates.

**R5 — hard `native_required` gate with a failure demo.**
*Change:* **§3.2** adds the mandatory intentional-red command that must exit non-zero
when the `.so` is absent, alongside the green run; exit criterion **§5.8** records both.
`MEMDIO_PARITY_REQUIRE=1` semantics are defined in **§3.1** and implemented by **P5-F**;
**P5-F** implements the step in CI.

**R6 — determinism in place of the absent seeding spec.**
*Change:* new **§1.5** records that no codec path has an RNG and defines determinism
(same input → identical bytes across fresh processes and hosts). The matrix's fourth
column is now **determinism / seed**; **P5-D** owns
`tests/test_codec_determinism.py` (subprocess hash equality plus bench seed/order
goldens). Exit criterion **§5.5** runs it.

**R7 — committed golden byte vectors; byte-level cross-host acceptance.**
*Change:* **§3.4** fixes the path `tests/parity_vectors/codec_vectors.json` (+ generated
`parity_goldens.rs`), commits framed bytes/headers/zlib/CRC/ECC/MC3M frames/seed values
with metadata, and makes `--check` a drift gate. **§3.3** states cross-host acceptance is
byte-level (float decode arrays not compared across hosts). **P5-0a** owns generation;
exit criteria **§5.1**, **§5.14** enforce it, and **§5.13** requires the workflow to
consume the committed vectors.

**R8 — MC3M framing parity against production `multichannel.py`.**
*Change:* **§1.1 A6** and **§0 item 5** name `memdio/core/multichannel.py` as the framing
authority; **§1.3 N5** limits `_PyMC` to DSP bytes; **P5-C** owns
`test_mc3m_framing_byte_identical` against `MultiChannelEncoder._prepare_data`, and
**P5-H** rewires the existing cross-language tests accordingly. Exit **§5.10** guards
against `_PyMC` framing citations.

---

## 7. Open questions for the supervisor (each with a recommendation)

**OQ-1 — normalization direction (R3).** Normalize everywhere (production + MC3M) as in
§1.4. *Recommended: yes.* It is the production behaviour, decode is scale-invariant, and
it removes the false `lib.rs` L79 docstring. If instead the fallback's unnormalized
behaviour must win, the three edits reverse but the single-spec requirement stands.

**OQ-2 — what if the pinned normalization still yields last-ULP float differences
between numpy `sin` and Rust libm?** The requirement stands as exact equality. If a
target fails, fix by using one shared polynomial/series implementation for the signal
(so both sides compute the same bits). Only if that is infeasible, request a decision-
register exception that redefines S6 as byte-exact **decode** recovery. *Recommended:
fix with a shared implementation; do not weaken the claim silently.*

**OQ-3 — zlib backend.** `flate2 1.1.11` resolves to `zlib-rs` + `miniz_oxide`
(Cargo.lock L239–247) while CPython uses its own zlib. Byte-identity is required and
tested; a divergence is a defect (pin the zlib-compatible backend), not a tolerance.
*Recommended: test first; exception only if equality is provably impossible cross-platform.*

**OQ-4 — 1 MiB class.** Byte-layer only; signal-level cap 64 KiB nightly. *Recommended:
yes* (≈8 GB otherwise).

**OQ-5 — seed.** No codec RNG exists; bench ordering stays Python-defined and Rust
consumes it. *Recommended: yes; no MT19937 port.*

**OQ-6 — Mac Mini parity run.** Read-only unless authorized. *Recommended: CI + Agent37
now; Mac Mini only with written authorization, recorded as an open exit item until then.*

**OQ-7 — `phase5-parity.md` tolerance body (R1/R4 context).** Still carries L136–162
tolerance text under a banner. *Recommended: supervisor replaces the body with a pointer
to this plan; meantime this plan is the operative spec.*

**OQ-8 — removing the conditional ECC path (OQ-9 in the working copy).**
`memdio/core/encoder.py` L111–116/L146–150. *Recommended: remove now (P5-K); `reedsolo`
is already a hard dependency of MC3M.*

**OQ-9 — cross-host float decode.** Confirm it is not required. *Recommended: confirmed;
acceptance is framed bytes + roundtrip + determinism hash.*

---

## 8. Gaps this plan closes (from `phase5-harness-verify.md`)

1. No CI parity matrix → **P5-F** (§3.2).
2. No native-required gate → **§3.2**, **P5-0b**, exit §5.8.
3. Header byte-parity untested → **S1**, **P5-A/B**.
4. Tolerance assertions live (`dsp_parity_and_ecc.rs` L92/L95;
   `test_rust_dsp_cross_language.py` L327–340) → **P5-G/H**, exit §5.9.
5. Loader contract incomplete → **P5-E**.
6. No shipped parity doc; "approximate parity" wording → **P5-I**, OQ-7.
7. No seed/determinism spec → **§1.5**, **P5-D**.
8. MC3M authority inconsistent (`_PyMC` vs production) → **§1.1 A6**, **P5-B/C/H**.
9. Two Python ECC impls never proven equal → **R2**, **P5-B**.
10. Normalization divergence unflagged → **§1.4**, **P5-J/K/L**.
11. No committed golden vectors → **§3.4**, **P5-0a**.

---

## 9. Evidence and reporting

- This plan: `plans/phase5-rust-parity-plan.md`.
- Working copy (pre-review): `.cao-tasks/20261212-phase4/phase5-plan.md` (left intact).
- Implementation evidence lives under `.cao-tasks/20261212-phase4/`, cross-referenced
  from `PARITY.md` and the Phase 6 evidence index.
- Planning task creates only this file; no source edit, commit, or push.
