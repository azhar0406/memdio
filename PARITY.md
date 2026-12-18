# memdio — Rust/Python Parity Specification

This document defines the exact byte-identical guarantees and acceptance criteria for the memdio Rust implementation.

## §1.1 Format Authority Register

Every exported Rust symbol maps to **exactly one** Python `file:line` authority.

| ID | Rust symbol (file) | Python authority (file:line) | Family |
|---|---|---|---|
| A1 | `HEADER_MAGIC`/`HEADER_VERSION`/`HEADER_SIZE`, `build_header`, `parse_header` (`memdio-rs/src/lib.rs` L222–307) | `memdio_rs/__init__.py` **L42–45** (`HEADER_MAGIC=b"MEM3"`, `VERSION=2`, `"<4sBII"`, size 13), `_build_header` **L196–198**, `_parse_header` **L200–209**; production mirror `memdio/core/encoder.py` **L9–12**, `_prepare_data` **L106–121** | A |
| A2 | `zlib_compress`, `zlib_decompress` (`lib.rs` L232–246) | `memdio_rs/__init__.py` **L61–70** (level 6 / `zlib.decompress`); `memdio/core/encoder.py` **L107** | A |
| A3 | `crc32` (`lib.rs` L249–259) | `memdio_rs/__init__.py` **L73–75** (`zlib.crc32 & 0xFFFFFFFF`); `memdio/core/encoder.py` **L118** | A |
| A4 | `ReedSolomonECC::encode/decode` (`lib.rs` L139–178) + `Gf::encode_chunk`/`decode_block` (`multichannel.rs` L151–260) | `memdio_rs/__init__.py` **L145–178** (hand-rolled GF(2⁸), prim 0x11d, roots α⁰…α³¹, chunk 223, no final padding) — and `memdio/core/ecc.py` **L6–25** (`reedsolo.RSCodec(32)`), which must be proven byte-equal | A |
| A5 | `encode`, `decode`, `encode_to_signal`, `decode_from_signal`, `encode_bytes`, `decode_bytes`, `decode_bytes_with_header` (`lib.rs` L326–359, L483–526) | `memdio_rs/__init__.py` **L211–227** (`_encode_bytes`, sin+Hann), **L274–303** (`encode`/`decode`), **L243–272** (`_decode_freq_hz`); production mirror `memdio/core/encoder.py` **L166–184** (encode incl. normalization L181–183), **L186–209** (decode) | A |
| A6 | `MultiChannelEncoder`, `mc3m_encode`, `mc3m_decode`, `mc3m_decode_ecc`, `mc3m_bytes_to_slots`, `mc3m_slots_to_bytes` (`multichannel.rs` L460–616) | `memdio/core/multichannel.py` **L28–31** (header), **L70–95** (`_prepare_data`), **L159–184** (`_bytes_to_slots`/`_slots_to_bytes`), **L186–207** (encode), **L209–288** (decode) | B |
| A7 | `dsp_encode_bytes`, `dsp_decode_bytes` (`dsp.rs` L197–255) | `memdio/core/multichannel.py` **L186–207** (encode-side tone/Hann/normalize) and **L209–288** (decode-side FFT) | B |
| B0 | (no Rust symbol — golden ordering/seed) | `memdio-rs/bench/run_repeats.py` `derive_seed` **L171–173**, `shuffle_cells` **L179–192**, `codec_order` **L160–163** | bench |

`_PyMC` (`tests/test_rust_dsp_cross_language.py` **L163–171**) appears only as a DSP-signal cross-check; it must not be the source of any framing/header/ECC assertion.

Full authority register details are in `plans/phase5-rust-parity-plan.md` **§1.1**.

## §1.2 Byte-Identical Surfaces (S1–S7)

| # | Surface | Python authority | Rust site | Why Python defines the bytes |
|---|---|---|---|---|
| S1 | MEM3 header `<4sBII` (magic, version, payload len, CRC32; LE) | `memdio_rs/__init__.py` L42–45/L196–198; mirror `memdio/core/encoder.py` L9–12/L106–121 | `lib.rs` L222–307 | `struct.pack` output is fully determined; it is the stored blob prefix |
| S2 | zlib stream, level 6 | `memdio_rs/__init__.py` L61–63; `encoder.py` L107 | `lib.rs` L232–237 | The compressed stream is stored inside ECC; its CRC sits in the header |
| S3 | CRC32 (IEEE 802.3) | `memdio_rs/__init__.py` L73–75 | `lib.rs` L249–259 | Header field and reject gate |
| S4 | RS(255,223): 223-byte chunks, 32 parity, systematic `data‖parity`, no final-chunk padding | `memdio_rs/__init__.py` L145–178; `memdio/core/ecc.py` L6–25 (must be proven equal) | `lib.rs` L139–178; `multichannel.rs` L151–260 | Parity bytes are stored; any difference corrupts a Python reader |
| S5 | MC3M frame `<4sBII` v3 + slot bit-packing: 3 bytes → 4×6-bit, big-endian, zero-pad final chunk | `memdio/core/multichannel.py` L28–31, L70–95, L159–184 | `multichannel.rs` L460–616 | The L2 wire format; slot tuples define the tones |
| S6 | **Encode-side signal** (MEM3 and MC3M): sin + Hann + normalization | `memdio_rs/__init__.py` L211–227; `encoder.py` L166–184 (normalize L181–183); `multichannel.py` L186–207 | `lib.rs` L326–344; `dsp.rs` L197–207 | Pure elementwise arithmetic, no FFT: the f64 sample array is fully specified output and is required bit-identical (R4); requires the normalization pin (§1.4) |
| S7 | ECC **correction output** for ≤16 symbol errors per 255-byte block | `memdio/core/ecc.py` L21–26; `memdio_rs/__init__.py` L162–178 | `Gf::decode_block` (`multichannel.rs` L165–260) | The corrected data bytes are returned payload bytes; equality is exact on those bytes |

Every S1–S7 comparison uses exact `==` equality; there are no tolerance predicates, no per-platform baselines, and no tolerance-based assertions.

## §1.3 Behaviour-Equivalent Surfaces (N1–N5)

| # | Surface | Python authority | Rust site | Standard | Reason it cannot be byte-identical |
|---|---|---|---|---|---|
| N1 | **Decode-side** FFT magnitudes / peak bin | `memdio_rs/__init__.py` L243–272 (`np.fft.rfft`); `memdio/core/multichannel.py` L209–288 | `lib.rs` `segment_fft_magnitudes`/`decode_bytes` L350–440; `dsp.rs` L172–255 (radix-2 FFT) | byte-exact recovery of the original framed payload on both same-language and cross-language decode | Nothing serializes the magnitude array; pocketfft vs hand-rolled radix-2 differs by ULPs across numpy versions/platforms. Bit-identical magnitudes are not a spec and are not required |
| N2 | Reject semantics for malformed blobs (short header, bad magic, version, truncation, CRC mismatch) | `memdio/core/encoder.py` L123–164; `memdio_rs/__init__.py` L200–209 | `lib.rs` L278–307, `DecodeError` L528 | structural: same accept/reject at the same stage; when both accept, identical output bytes | Exception/`Err` text is not wire format |
| N3 | Loader opt-in / fallback selection | `memdio_rs/_loader.py` (backend, `fallback_reason`) | n/a (Python selects the module) | structural: backend identity and reason category; both paths produce the same framed bytes | Module selection is not a byte format |
| N4 | Throughput/latency | `memdio-rs/bench/run_bench.py` L289–335; `run_repeats.py` | same | Phase 4 statistics under `postfix-parity-v1` | Measured, not encoded |
| N5 | `_PyMC` DSP sub-reference | `tests/test_rust_dsp_cross_language.py` L163–171 | `dsp.rs` | byte-exact recovery only; never framing | Its `_prepare_data` raises `NotImplementedError`; it defines no framing bytes |

Every non-byte cell in the parity matrix carries the N-id reason and the exact acceptance predicate. No cell uses tolerance-based acceptance.

## §1.4 Normalization Pin

Normalization is pinned to the behavior described in `memdio/core/encoder.py` L181–183 (normalized-to-unit range) and `memdio/core/multichannel.py` L186–207 (normalized-to-unit range). The implementation must align to ensure S6 (encode-side signal) parity.

For detailed normalization divergence resolution, see `plans/phase5-rust-parity-plan.md` **§1.4**.

## §1.5 Determinism

No codec path uses random number generation. Therefore all codecs are deterministic: same input → identical bytes across process invocations and hosts.

The seed and ordering defined in `memdio-rs/bench/run_repeats.py` (L160–192) are a golden check for benchmarks, not a codec-parity claim.

Determinism is tested by `tests/test_codec_determinism.py`.

## §2 Golden Vectors and Regeneration Rule

### §2.1 Golden Vectors (real layout)

Three committed artifacts, all generated by `memdio-rs/tests/gen_parity_goldens.py`
(never hand-edited):

1. `tests/parity_vectors/codec_vectors.json` — the golden book. Top-level keys:
   - `vectors` — 46 vector ids spanning C0–C6 (`C0_EMPTY`, `C1_A`/`C1_B00`/`C1_BFF`,
     `C2_B222…B669`, `C2_MC3M_*`, `C3_RAND64`/`C3_RAND4096`, `C4_*` clean/corruption/
     malformed probes, `C5_*` unicode, `C6_1MIB`). Per-vector byte surfaces (hex):
     `HEADER` (13-byte MEM3 header **including CRC32**), `ZLIB` (CPython zlib level-6
     stream), `RS` (RS(255,223) block over the compressed bytes), `FRAMED`
     (`HEADER ++ RS`); text vectors additionally carry `MC3M_FRAMED` and `MC3M_SLOTS`
     (3-byte chunks → four 6-bit values, zero-padded final chunk). Corruption probes
     pin `RS_CLEAN`, `RS_CORRUPTED`, `CORRECTED_EXPECTED` (1/8/16 correctable; 17
     recorded for the reject assertions).
   - `signal_refs` — signal pins for the small C1 byte vectors only (`C1_B00`,
     `C1_BFF`): each entry is `{offset, length, samples, sha256}` into the binary
     sidecar. The vector carries a `SIGNAL_REF` key naming its entry.
   - `bench` — `bench_gate_hex`, `bench_seed`, `bench_order`, `codec_order`
     (golden ordering values; no codec RNG).
   - `metadata` — `generator`, `platform`, `python_version`, `zlib_version`,
     `signal_sidecar` (path to `signals.bin`), and `signals_sha256` (SHA256 of the
     whole sidecar).
2. `tests/parity_vectors/signals.bin` — binary sidecar holding the peak-normalized
   float64 signal samples, **little-endian f64**, concatenated per `signal_refs`
   entry. Signals are referenced by `offset`/`length` (+ per-entry `sha256`), never
   hex-inlined in the JSON.
3. `memdio-rs/tests/parity_goldens.rs` — generated Rust constants for the
   dependency-free byte-parity test: `pub const GOLDEN_<SURFACE>_<ID>: &[u8]` plus
   `GOLDEN_<SURFACE>_<ID>_SHA256: &str`; the sidecar is consumed via
   `pub const SIGNALS_BIN: &[u8] = include_bytes!(…)` with
   `GOLDEN_SIGNAL_<ID>_OFFSET`/`_LEN`/`_SAMPLES`/`_SHA256` constants.

**C6 (1 MiB) has no signal golden.** `C6_1MIB` pins the byte layer only
(`HEADER`/`ZLIB`/`RS`/`FRAMED`); a 1 MiB signal pin would be ≈8 GB per side
(plan §2.2 / OQ-4). C2–C6 likewise keep byte-layer goldens; their signal arrays are
compared live by the tests. Signal goldens are pinned only for the small C1 byte
vectors.

### §2.2 Golden Regeneration Rule

Generation script: `memdio-rs/tests/gen_parity_goldens.py`, deterministic (two
consecutive runs produce byte-identical outputs).

**Critical rule:** Running the generator with `--check` regenerates in memory and
diffs **all three committed artifacts** — `codec_vectors.json`, `parity_goldens.rs`,
and the `signals.bin` bytes — printing `DRIFT: <file>` and exiting 1 on any
mismatch or hand edit; exit 0 prints `--check OK: no drift`. A host that disagrees
is a finding; regenerating golden vectors to make a host pass is **prohibited**.

## §3 PARITY_REQUIRE Enforcement

### §3.1 MEMDIO_PARITY_REQUIRE

When `MEMDIO_PARITY_REQUIRE=1` is set:

- Parity tests must run with the native Rust extension available.
- If the native extension is not available, tests fail hard (not skipped) via `require_native()`.
- This is enforced by `tests/_parity_native.py`.

### §3.2 CI Gate

The `.github/workflows/parity.yml` workflow includes a mandatory gate step proving that `MEMDIO_PARITY_REQUIRE=1` fails when the `.so` is absent:

```bash
# intentional-red leg: no wheel installed in a scratch venv
python -m venv /tmp/parity-empty
/tmp/parity-empty/bin/pip install pytest
/tmp/parity-empty/bin/pip install -e . --no-deps
set +e
MEMDIO_PARITY_REQUIRE=1 /tmp/parity-empty/bin/python -m pytest -q \
  tests/test_native_python_byte_parity.py
rc=$?
set -e
test "$rc" -ne 0
```

Evidence must include one green run (wheel installed) and one intentional-red run (absent `.so`) proving `native_required` fails rather than skips.

## §4 Claimed Test Targets

The following test files define the parity test suite:

- `tests/test_native_python_byte_parity.py`
- `tests/test_codec_determinism.py`
- `tests/test_codec_parity_matrix.py`
- `tests/test_loader_pipeline_parity.py`
- `tests/test_parity_native_locator.py`
- `tests/test_ecc_decode_contract.py`

## §5 Evidence and Decision Register

### §5.1 Decision Register

All parity exceptions, waivers, or divergence approvals must be recorded in the decision register: `decisions.md`. There is no tolerance-based parity category.

Governing rulings (both in `decisions.md`):

- **Ruling B** (vote `v1797096405`): codec parity is **per-surface exact assertions**
  (header bytes, zlib stream, RS blocks, MC3M slots, normalized signal array) — not a
  concatenated multi-segment blob predicate. This is the §1.2/§1.3 structure above.
- **Ruling A** (vote `v1797096661`, OQ-2/OQ-3): **H7** (zlib-compatible backend) and
  **H8** (shared polynomial sin/cos) are authorized for **full byte parity, no
  exception**. S2 and S6 byte identity is required, not waived; if H8 proves
  infeasible the implementer must report back before any exception is recorded.

### §5.2 Acceptance Evidence

Parity acceptance requires:

1. Green CI on all claimed targets:
   - OS: `ubuntu-latest`, `macos-latest`
   - Python versions: `3.11`, `3.12`, `3.13`, `3.14`
   - `MEMDIO_USE_RUST`: `0`, `1`

2. Exit criteria (from `plans/phase5-rust-parity-plan.md` **§5**):
   - `cargo test --test byte_parity` → exit 0
   - `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` → exit 0
   - `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` → exit 0
   - `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` → exit 0
   - `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` → exit 0
   - `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` → exit 0

3. Zero tolerance predicates remain in any test source (grep guard enforces this).

4. Golden vector check passes: `python memdio-rs/tests/gen_parity_goldens.py --check` → exit 0.

## §6 Terminology

- **byte-identical** — the two implementations emit equal `bytes` (or equal `f64` sample arrays where the sample array itself is the specified output). Asserted with `==`; no tolerance, no normalization, no platform baseline.
- **byte-exact recovery** — decode returns the original payload bytes/text exactly (`==`), on both same-language and cross-language paths. Intermediate floats are not compared by value; only exact length/finiteness (and the documented MC3M peak bound).
- **structural** — both sides agree on accept vs reject at the same stage; error text is not compared.

## §7 Superseded Material

The historical document `plans/phase5-parity.md` (including its tolerance language) is superseded by this specification and is not an input to any assertion here.

---

For full technical details, implementation tasks, and exit criteria, see `plans/phase5-rust-parity-plan.md`.
