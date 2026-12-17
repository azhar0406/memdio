# Phase 5 Parity — Pre-flight Boundary Review (P4-RV-PHASE5)

**Verdict: CHANGES_REQUESTED — the Phase 5 docs are INSUFFICIENT.** The
parity approach is directionally correct and `phase5-harness-verify.md` is a
strong coverage sweep, but the docs leave the *definition* of parity under-specified
in four places that would let a false "parity verified" claim slip through CI and
the two remote hosts. Required additions below (R1–R8), each with an acceptance test.

**Reviewer:** reviewer agent (pre-emptive; no code written). **Date:** 2026-12-12.
**Scope:** `rust-ai-tooling.md` L6; `plans/phase5-parity.md`;
`plans/phase5-harness-verify.md`; `plans/phase-plan-r5.md` Phase 5 row;
codec surfaces `memdio_rs/`, `memdio/core/{encoder,ecc,multichannel}.py`,
`memdio-rs/src/{lib,dsp,multichannel}.rs`.

---

## 1. Does the existing material define byte-identical parity, or silently allow tolerance?

**The binding rule is byte-identical, but the detail file still documents tolerance, and the sweep itself keeps two tolerance assertions.**

- `rust-ai-tooling.md` **L6** (the binding rule):
  > "**Parity rule:** Rust code ports the Python reference in `memdio_rs/` — ports are parity-verified (byte-identical where the Python defines the format), never approximate."
- `plans/phase-plan-r5.md` **L232** restates it as binding and adds the correct corollary: *"a port either matches the Python reference's outputs byte-for-byte where Python defines the format, or it is a defect to fix — and any intentional, justified deviation can exist only as a recorded, user-approved exception."*
- `plans/phase5-harness-verify.md` **L22–24** defines parity as *"reproduces … byte-for-byte where the Python package defines the on-the-wire format."* This is the correct, non-tolerance framing.

**BUT** the tolerance language survives in two places, exactly the kind of "silent allowance" the rule forbids:

1. `plans/phase5-parity.md` **L136–162** ("Approximate Parity Documentation") still contains
   > L145: "**Expected Tolerance**: 1e-9 absolute error for signal reconstruction",
   > L151: "**Tolerance**: 1e-12 relative error for frequency calculations".
   It is flagged SUPERSEDED by its own **L1** banner and by `phase-plan-r5.md` **L248**, but the file's body still *reads* as a permitted-tolerance spec. A P-task reading the detail file first (the exact hazard `phase-plan-r5.md` NB4 warns about) will see tolerances as normative. The banner does not remove them; it only annotates them.
2. The live tolerance assertions the harness sweep itself enumerates as violations remain in the codebase: `memdio-rs/tests/dsp_parity_and_ecc.rs` (via `phase5-harness-verify.md` **L60**, `max_diff < 1e-9`) and `tests/test_rust_dsp_cross_language.py` **L338/L471** (`np.max(|py−rust|) < 1e-6`). The sweep correctly calls these "PARITY VIOLATIONS" (**L125–131**) and routes them to §4.2/§5, but as of this review they are still present and unresolved.

**Conclusion for Q1:** the *rule* is byte-identical and the sweep is honest about the gap, but the material has **not yet eliminated tolerance from the detail file or the code**, so it cannot yet support a "parity verified, never approximate" claim.

---

## 2. Which Python formats are specifications, and which have no Python-defined bytes?

Two distinct Python codec *families* exist, and this is the single biggest un-resolved ambiguity in the material:

- **Family A — MEM3 single-channel (8-bit, 256 slots):** `memdio_rs/__init__.py` (the fallback) and `memdio/core/encoder.py` `BinaryEncoder`. Rust: `memdio-rs/src/lib.rs` (`encode`/`decode`/`encode_bytes`/`decode_bytes`).
- **Family B — MC3M 4-channel (6-bit, 64 slots):** `memdio/core/multichannel.py` `MultiChannelEncoder`. Rust: `memdio-rs/src/multichannel.rs` (`mc3m_encode`/`mc3m_decode`) + `memdio-rs/src/dsp.rs` (`dsp_encode_bytes`/`dsp_decode_bytes`).

`phase5-harness-verify.md` **L32–36** declares `memdio_rs` (fallback) the "format authority" for Family A, but for Family B it names the **test fixture** `_PyMC` (`tests/test_rust_dsp_cross_language.py` **L147**) as the Python reference and labels production `memdio/core/multichannel.py` "core-engine, not native parity" (**L92**). Yet the Rust `multichannel.rs` **L44–47** documents its constants as *"matching `memdio.core.multichannel.HEADER_MAGIC`"*. The authority is therefore **inconsistent between the Rust source and the harness doc**.

### 2a. Specifications (Python defines the bytes — byte-identical parity is required and achievable)

| Surface | Python authority (file:line) | Notes |
|---|---|---|
| MEM3 header / wire format | `memdio_rs/__init__.py` **L42–45** (`HEADER_MAGIC=b"MEM3"`, `HEADER_VERSION=2`, `HEADER_FORMAT="<4sBII"`, `HEADER_SIZE=13`); mirrored `memdio/core/encoder.py` **L9–12** | `struct.pack` output is fully byte-determined |
| MC3M header / wire format | `memdio/core/multichannel.py` **L28–31** (`MC3M`, version 3, `<4sBII`, size 13) | fully byte-determined |
| Container / framing | `memdio_rs/__init__.py` **L274–280** (`encode`: `header(13) ++ ecc(zlib(text))`); `memdio/core/multichannel.py` **L70–95** | header+payload layout is byte-determined |
| Error correction (ECC) | `memdio_rs/__init__.py` **L145–159** (`ecc_encode`, hand-rolled GF(2^8), prim 0x11d, canonical roots α⁰…α³¹, chunked at 223, no final-chunk padding) **and** `memdio/core/ecc.py` **L6–25** (reedsolo `RSCodec(32)`) | parity bytes are deterministic. **Unverified** that the two Python impls agree byte-for-byte (see R2) |
| zlib + CRC32 | `memdio_rs/__init__.py` **L61–63** (level 6), **L73–75** (`zlib.crc32 & 0xFFFFFFFF`) | `zlib`/`crc32` define exact bytes |
| MC3M slot bit-packing | `memdio/core/multichannel.py` **L159–184** (`_bytes_to_slots`/`_slots_to_bytes`: 3 bytes → 4×6-bit, big-endian, zero-pad last chunk) | the byte<->slot mapping is fully specified |
| Encode-side signal (sin + Hann) | `memdio_rs/__init__.py` **L211–227**; `memdio/core/encoder.py` **L166–184**; `memdio/core/multichannel.py` **L186–207** | **pure arithmetic, no FFT** → bit-identical f64 is achievable and SHOULD be required. But see the normalization divergence below |

### 2b. No Python-defined bytes (behaviour-equivalence is the only possible standard)

| Surface | Why no bytes exist |
|---|---|
| **Decode-side FFT magnitudes** | `memdio_rs/__init__.py` **L243–269** and `memdio/core/multichannel.py` **L209–288** use `np.fft.rfft` → magnitudes → argmax → parabolic interpolation. The intermediate magnitudes are never serialized; only the *recovered* framed bytes are observable. Behaviour-equivalence (recover the same framed bytes) is the standard; bit-identical magnitudes across numpy backends/platforms is not a spec. |
| **MC3M DSP framing reference** | `tests/test_rust_dsp_cross_language.py` **L163–171**: `_PyMC._prepare_data` is `raise NotImplementedError` — the "reference" **cannot produce framing bytes at all**. Only its DSP `encode`/`decode` (signal↔slots) is implemented. Framing bytes must come from production `memdio/core/multichannel.py`, which the harness doc currently excludes. |
| **Seeding / RNG** | **None exists.** A sweep of `memdio_rs/`, `memdio/core/`, `memdio-rs/src/` finds no `random`/`seed`/`rand`/`urandom` in any codec path (the only hits are test/comment text). All codecs are deterministic. So "seeding parity" is vacuously satisfied — but its *absence* is the thing that should be pinned with a determinism test (R6). |

### 2c. A latent byte-parity divergence the material never flags (normalization)

The encode-side signal is **not** a single authority. Peak normalization differs:

- `memdio_rs/__init__.py` `_encode_bytes` (**L211–227**): **no peak normalization** (returns raw `sin·Hann`).
- `memdio/core/encoder.py` `BinaryEncoder.encode` (**L181–183**): **normalizes** `signal = signal / peak`.
- `memdio-rs/src/lib.rs` `encode_bytes` (**L326–345**): **no normalization** (matches the fallback), yet its own docstring **L79** says *"Returns the normalized float64 signal"* — a false self-description.
- `memdio-rs/src/dsp.rs` `dsp_encode_bytes` (**L197–207**): **normalizes** (matches `multichannel.py`).

So for the **same MEM3 text**, `memdio_rs.encode(t)` (fallback, and Rust `encode`) and `memdio/core/encoder.BinaryEncoder(t).encode()` produce **different signal bytes** (one normalized, one not). Any test `py.encode(t) == native.encode(t)` is meaningful only if "py" is pinned to the fallback. The harness doc's `test_encode_signal_bytes_identical` (**L172**) never states which `py`, and this divergence is unmentioned anywhere.

---

## 3. Which parity tests would be impossible or meaningless?

1. **Bit-identical decode-magnitude arrays (numpy vs Rust FFT).** `memdio_rs/__init__.py` **L250** and `memdio/core/multichannel.py` **L244** use `np.fft.rfft` (pocketfft, platform/version-dependent), while `memdio-rs/src/lib.rs` `segment_fft_magnitudes` and `dsp.rs` use a hand-rolled radix-2 FFT. Requiring bit-identical intermediate magnitudes is not a spec (nothing serializes them) and is likely unsatisfiable across numpy versions — **meaningless**. (The *encode* side is different: it is pure `sin`/`cos`/`+`/`*` and CAN be bit-identical.)
2. **`py.encode(t).tolist() == native.encode(t).tolist()` without naming `py`.** As shown in §2c, the fallback and `BinaryEncoder` disagree on normalization. The test is **ambiguous**, not well-defined, until the authority is pinned.
3. **Cross-language MC3M framing parity against `_PyMC`.** `_PyMC._prepare_data` raises `NotImplementedError` (`tests/test_rust_dsp_cross_language.py` **L171**), so no framing bytes can be produced there — **impossible** as written. Must use `memdio/core/multichannel.py`.
4. **Cross-host bit-identical float decode on the two remote hosts.** The two hosts run different Python/numpy (per `phase-plan-r5.md` **L66**: macOS 3.13, Ubuntu 3.14) and potentially different FFT backends. Requiring bit-identical *float* decode across hosts is not stable and would produce flaky CI. The meaningful cross-host claim is **framed-bytes byte-identical + round-trip success**, not float bit-identity (see R7).
5. **Seeding parity.** No RNG exists in any codec (verified); a seeding-parity test is **meaningless** — replace with a determinism assertion (R6).

---

## 4. What must the Phase 5 plan add so "parity verified" is testable in CI and on both remote hosts?

Each addition has a concrete acceptance test.

**R1 — Declare a single format authority per surface, in one place.**
The authority for Family A is `memdio_rs/__init__.py`; for Family B it must be `memdio/core/multichannel.py` (not the `_PyMC` fixture). Fix the Rust docstring `memdio-rs/src/multichannel.rs` L44 vs the harness doc L36 contradiction.
*Acceptance:* a table in the plan mapping every exported Rust symbol → exactly one Python `file:line` authority; a grep test that `_PyMC` is never cited as a "format authority".

**R2 — Prove the two Python ECC impls are byte-identical, or pick one.**
`memdio_rs` hand-rolled RS (roots α⁰…α³¹, prim 0x11d) and `memdio/core/ecc.py` reedsolo `RSCodec(32)` (fcr=0, generator=2, prim 0x11d) *should* agree (same generator roots; reedsolo does not pad the final chunk — confirmed `rs_encode_msg`), but this is **never asserted**. `phase5-harness-verify.md` **L111–115** calls them "different" without testing equality.
*Acceptance:* `test_ecc_reedsolo_equals_handrolled` asserting `ecc.encode(d) == memdio_rs.ecc_encode(d)` for `d ∈ {b"", 1B, 223B, 224B, 300B, 1000B, random}`, and `ecc_encode(300) == 364` on both.

**R3 — Resolve and pin the normalization divergence (§2c).**
Choose one behaviour for the MEM3 encode signal (normalized or not) as the single spec, align `memdio_rs/__init__.py`, `memdio/core/encoder.py`, and `memdio-rs/src/lib.rs`, and fix the false docstring `lib.rs` **L79**.
*Acceptance:* `test_mem3_signal_normalization_pinned` — `memdio_rs.encode(t).tolist() == BinaryEncoder().encode(t).tolist() == native.encode(t).tolist()` for a fixed `t` (or a recorded exception if a deviation is user-approved).

**R4 — Split the parity surface explicitly: "byte-identical required" vs "behaviour-equivalent + recorded exception".**
Byte-identical: header, framing, ECC, zlib, CRC32, MC3M slot bit-packing, and the encode-side sin+Hann signal. Behaviour-equivalent (float/ULP): decode-side FFT magnitudes — but only with a decision-register entry per `phase-plan-r5.md` L232, not "approximate parity" documentation.
*Acceptance:* a two-column table in the plan; CI asserts the byte-identical set with `==` and has **zero** `1e-*`/`max_diff`/`tolerance` assertions anywhere in the parity suite (grep-guarded).

**R5 — Close the skip-only masking with a hard `native_required` gate.**
As already drafted (`phase5-harness-verify.md` **L207–213**), but make it a *checklist item with an explicit failure demo*, not just a proposal.
*Acceptance:* in CI, `pytest -m native_required` **fails** (non-zero exit) when the `.so` is absent; the plan records one green run and one intentional-red run proving the gate trips.

**R6 — Add a determinism test in place of the absent seeding spec.**
Because no RNG exists (verified §2b), the property that stands in for "seeding" is determinism: same input → identical bytes across process invocations and hosts.
*Acceptance:* `test_codec_deterministic_across_processes` — encode/decode in a fresh subprocess twice (and on both remote hosts via the runbook) and assert byte-identity, including `ecc_encode`, `mc3m_encode`, `encode`, and header bytes.

**R7 — Commit golden byte vectors; define cross-host acceptance as byte-level, not float-level.**
To make "parity verified" reproducible on CI and the two hosts against *frozen* artifacts (immune to numpy-version drift), commit a small corpus of `input → expected bytes` (framed bytes, ECC bytes, header bytes, CRC values) and have CI + both hosts compare against it. Cross-host float decode is **not** required to be bit-identical (only round-trip + framed bytes).
*Acceptance:* a committed `tests/parity_vectors/*.json`; the parity suite loads and compares against it rather than against a live numpy re-computation; the Phase 4/Phase 3 remote runbooks (`phase4-runbook-*.md`, `phase3-remote-runbook-*.md`) gain a step "run `pytest tests/test_*_parity_*.py` and diff against golden vectors".

**R8 — Wire the MC3M framing parity to production `multichannel.py`, not `_PyMC`.**
`phase5-harness-verify.md` **L36** and gap list must point the MC3M *framing* reference at `memdio/core/multichannel.MultiChannelEncoder`, and use `_PyMC` only for the DSP-signal sub-test.
*Acceptance:* `test_mc3m_framing_byte_identical` — `MultiChannelEncoder()._prepare_data(t)` == the Rust `mc3m_encode` framing bytes for the sample text set (not just the `_PyMC` DSP signal).

---

## Verdict

**INSUFFICIENT (CHANGES_REQUESTED).** The parity *rule* is correctly byte-identical
(`rust-ai-tooling.md` L6, `phase-plan-r5.md` L232) and `phase5-harness-verify.md`
honestly enumerates 10 gaps, but the material cannot yet support a defensible
"parity verified" claim because: (a) the detail file still documents tolerances
(`phase5-parity.md` L136–162), (b) the format authority for MC3M is inconsistent
between Rust source and harness doc, (c) the two Python ECC impls are never proven
byte-identical, (d) a real normalization divergence between the fallback and
production `BinaryEncoder` is unflagged, and (e) there is no golden-vector or
determinism mechanism to make the claim reproducible on CI and the two remote
hosts. Address **R1–R8**; each has a concrete acceptance test above.
