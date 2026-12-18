# REVIEW - work-p5-harness-verify-check-x-fix-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only verification at HEAD `e1b9066` (`phase5-parity`). Only this review/check file was
written. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `git rev-parse`, `grep -n/-P`, and `sed` against the
live tracked files.

## Assignment

Verify the claims in `plans/phase5-harness-verify.md` and record a verdict/facts here. The prior
review (`review-work-p5-harness-verify-check-x-s26.md`) found the assigned deliverable itself was
missing; this report is that deliverable.

## 1. Target-file identity (confirmed present)

| Property | Value |
|---|---|
| Path | `plans/phase5-harness-verify.md` |
| Size (bytes) | 19,343 |
| Lines (`wc -l`) | 269 |
| SHA-256 | `28da416268ad61ab88f3f37aedaf2934f57348ea6d806e89db794d8c1b54898a` |
| Git blob | `cc8306fbe0667e43de93067afbbeac29d5d0701e` |
| Tracked / clean | yes / only ` M memdio-issues.md` + ` M status.md` (pre-existing baseline) |

The review's stated size (19,343 B) and "present" status are **correct**.

## 2. Headings (all present)

§1 "How the parity surface is wired", §2 "Existing parity test inventory" (2a Rust / 2b Python),
§3 "Coverage-gap analysis", §4 "Concrete harness design" (§4.1–4.6), §5 "Deviation handling",
§6 "Verification approach", §7 "Summary of gaps → deliverables". All seven section headings exist.

## 3. Claim vs live-reality findings

`OK` = claim matches live file. `MIN` = real fact, line number off by 1–6. `BAD` = wrong range or
wrong file. `FAB` = symbol/file does not exist.

### 3a. Reference documents — mostly OK

| Document/citation | Claim | Live reality | Verdict |
|---|---|---|---|
| `rust-ai-tooling.md` L6 | never-approximate parity rule | L6 = "ports are parity-verified … never approximate." | OK |
| `phase-plan-r4.md` L218–232 | Phase 5 section (binding rule) | Phase 5 header at L220; binding rule quoted verbatim. | OK |
| `phase-plan-r4.md` L236 | Phase-5 exit acceptance item | L236 = `- [ ] Parity suite green in CI on all claimed targets.` | OK |
| `phase5-parity.md` L1 | SUPERSEDED banner | L1 = "> **SUPERSEDED (2026-12-11).** … parity must NEVER be approximate." | OK |
| `phase5-parity.md` L136–162 | "Approximate Parity Documentation" (1e-9/1e-12) | L138 heading "### 5. Approximate Parity Documentation" with 1e-9/1e-12 tolerances. | OK |
| `phase5-parity.md` L32 | part of approximate-parity design | L32 = "Full Codec Round-Trip Matrix" (a coverage item, not the approximate-parity section). | MIN |
| `phase-plan-r4.md` L66 | "matrix caveat" (macOS 3.13 / Ubuntu 3.14, no cp314 macOS) | L66 is blank; caveat is at **L67–69** (Rust CI row). | MIN |

### 3b. Python reference `memdio_rs/__init__.py` (382 L) — OK values, MIN lines

| Claim | Live reality | Verdict |
|---|---|---|
| `HEADER_FORMAT="<4sBII"`, `HEADER_SIZE=13` (L44–45) | `HEADER_FORMAT` at **L45**; `HEADER_SIZE=13` at **L46** (L44 is `HEADER_VERSION=2`). | MIN |
| `SAMPLE_RATE=48000`, `SEGMENT_LENGTH=960` (L47–56) | `SAMPLE_RATE` L47; `SEGMENT_LENGTH` (960) L49. | OK |
| `RS_DATA_SIZE=223`, `RS_NSYM=32` (L55–56) | `RS_DATA_SIZE` L56; `RS_NSYM=32` at **L57**. | MIN |
| "4 bands, 64 vals/ch" in `__init__.py` L47–56 | **Not present.** `__init__.py` has no "bands"/"vals/ch"; `DSP_VALUES_PER_CHANNEL=64` / `DSP_CHANNELS=4` live in `memdio-rs/src/dsp.rs` L38–39, not in the Python file. | BAD |

### 3c. `memdio_rs/_loader.py` (117 L) — EXACT

`_USE_RUST` L24, `_codec_selfcheck` L29, native import (`from memdio_rs_native`) L56, fallback
import (`importlib.import_module("memdio_rs")`) L86. All **correct and exact.**

### 3d. `memdio-rs/src/lib.rs` (981 L) — real symbols, several wrong ranges

| Claim | Live reality | Verdict |
|---|---|---|
| `memdio-rs/Cargo.toml` L10 `[lib] name` | `[lib] name = "memdio_rs_native"` at **L14** (L10 is `license = "MIT"`). | MIN |
| `HEADER_SIZE=13` (L224) | `pub const HEADER_SIZE` at **L226** (L224 is `HEADER_MAGIC`). | MIN |
| `ReedSolomonECC` (L108–202) | `pub struct ReedSolomonECC` at **L109**. | MIN |
| `dsp_encode_py`/`dsp_decode_py` (L617–625) | functions at **L654/661**; L617–625 is `extension_version()`. | BAD |
| `lib.rs` L683–684 | `#[pymodule] fn memdio_rs_native` at **L686–687** (L683–684 are comments). | MIN |
| FFT tests (L785–857) | `fft_impulse_is_flat` L823, `fft_tone_peaks_at_bin` L842 inside; **`fft_matches_dft` at L884** (beyond 857). | BAD |

### 3e. `memdio-rs/src/dsp.rs` (464 L) — one BAD range

| Claim | Live reality | Verdict |
|---|---|---|
| DSP tests `hann_window_matches_numpy` etc. (L309–340) | `hann_window_matches_numpy` L415, `val_freq_roundtrip` L424, `encode_signal_shape_and_normalize` L435, `dsp_slot_roundtrip_extreme_values` L448 — all **outside** L309–340. | BAD |
| `dsp_val_to_freq` (L55) | `pub fn dsp_val_to_freq` at **L60**. | MIN |
| `DSP_SAMPLE_RATE=48000`, `DSP_CHANNELS_BANDS` (L38–49) | L38–49 contains them. | OK |

### 3f. Rust integration tests — systematic line drift + two FABRICATED files

| Claim | Live reality | Verdict |
|---|---|---|
| `codec_roundtrip.rs`: L3/15–19/22/30/40 | `full_pipeline_roundtrip` **L6**, `crc32_matches_python_empty_and_text` **L22**, `zlib_roundtrip` **L29**, `ecc_roundtrip_chunked` **L37**, `header_size_constant` **L47**. (all shifted ~7–14 lines) | BAD |
| `dsp_roundtrip.rs` `rust_encode_decode_roundtrip` (L15) | at **L16**. | MIN |
| `dsp_parity_and_ecc.rs`: L69–93, L95, L137–152, L156, L188, L198, L222, L240 | real tests but shifted: `rust_dsp_signal_matches_reference_math` **L82**, `reference_signal_decodes_back_with_rust_dsp` **L121**, `dsp_full_pipeline_boundary_text` **L172**, `single_byte_corruption_detect_vs_correct` **L227**, etc. | BAD |
| `multichannel.rs` mc3m_encode/decode/decode_ecc (L416/460/530) | at **L408/450/518**. | MIN |
| `multichannel.rs` tests (L664–1011) incl. `header_constants_match_python_reference` | real; `header_constants_match_python_reference` at **L651** (just before 664). | MIN |
| `_rs_ref.rs` `rs_self_inverse` (L1–22) | **File does not exist** in tracked source; `rs_self_inverse` undefined. | FAB |
| `_dbg2.rs` `dbg_freq` (L3) | **File does not exist** in tracked source; `dbg_freq` undefined. | FAB |

### 3g. Python tests — OK

`test_rust_extension.py` L94 `assert len(encoded) == 364` (364 invariant) — **real** (comment at
L91, assert at L94; the doc's "L93–94" is tight but the assertion is at L94). `test_rust_loader_optin.py`
**L73** and **L138** `@pytest.mark.skipif(not _native_available() …)` skip — **real**;
`_reload_loader` at **L44–65**; test bodies **L74–96**. `test_rust_dsp_cross_language.py`: `rust`
fixture **L106**, `_PyMC` **L147**, `test_python_encode_rust_decode` **L302**,
`test_rust_encode_python_decode` **L315**, truncation docstring **L245–246** — all **real**.

### 3h. CI — gap #7 confirmed real

`/github/workflows/ci.yml` exists but its matrix is only `python-version: ["3.11","3.12","3.13"]`
— **no `MEMDIO_USE_RUST` axis, no parity job, no `native_required`**. The claimed parity matrix is
indeed unimplemented. Gap #7 valid.

## 4. CRITICAL — DSP "tolerance violation" claim is a misrepresentation

The document's headline defect (gap #5, §2a "APPROXIMATE (violation)", §5, §2b "signal tolerance
1e-6") asserts two tests assert *approximate* parity:

- **`dsp_parity_and_ecc.rs` L93 (`max_diff < 1e-9`):** False. The test (`rust_dsp_signal_matches_reference_math`,
  L82–111) computes `max_diff` **only as a printed diagnostic** (L106) and then asserts
  `assert_eq!(ref_decoded, rust_decoded)` — **byte-exact recovery**. The inline comment states
  verbatim: *"Acceptance is byte-exact RECOVERY, never a raw-sample tolerance."* No `1e-9` appears
  anywhere in the file. The test does **not** assert approximate parity.
- **`test_rust_dsp_cross_language.py` L327–338 (`np.max(|py−rust|) < 1e-6`):** False. L327 is
  `test_rust_and_python_dsp_recover_byte_exact`; its docstring states verbatim *"Until H8 lands we
  do NOT add a tolerance … The raw diff is printed for diagnostic only."* There is **no `1e-6`
  assertion** anywhere in the file.

**Both cited "tolerance assertions" do not exist.** The tests assert byte-exact recovery and
explicitly *refuse* tolerances. Therefore gap #5 ("DSP tolerance violations (rule breach)") and the
entire §5 "Deviation handling" analysis are premised on evidence that does not match the cited lines.
This is the single most important accuracy defect in the document.

Note: the ULP gap the document is reacting to is *real* (numpy rfft vs hand-rolled FFT; the
`max_diff` diagnostic is genuinely printed) — but the tests **print** it, never **assert** it. The
document mischaracterizes a printed diagnostic as a tolerance assertion.

## 5. Enumerated required fixes

1. **Remove fabricated entries.** Delete `_rs_ref.rs` (`rs_self_inverse`) and `_dbg2.rs` (`dbg_freq`)
   from §2a — neither file exists and neither symbol is defined. Replace with the real
   `memdio-rs/tests/` inventory (`byte_parity.rs`, `parity_goldens.rs` are present but uncited).
2. **Correct the DSP tolerance claims (§2a, §2b, §5).** State that `dsp_parity_and_ecc.rs` and
   `test_rust_dsp_cross_language.py` assert **byte-exact recovery** and explicitly avoid tolerances
   (cite the two verbatim comment/docstring lines). Do **not** assert `1e-9`/`1e-6` tolerance
   assertions. Reframe gap #5: the actual residual is a ULP-level diagnostic (H8 shared-polynomial
   target), not a shipped approximate-parity assertion.
3. **Fix wrong line ranges** in §2a/§2b tables: `codec_roundtrip.rs` (L6/22/29/37/47),
   `dsp_roundtrip.rs` (L16), `dsp_parity_and_ecc.rs` (L82/121/172/…), `dsp.rs` DSP tests (L415–448,
   not L309–340), `lib.rs` `dsp_encode_py`/`dsp_decode_py` (L654/661), `lib.rs` FFT (L884 for
   `fft_matches_dft`).
4. **Fix minor line drift**: `__init__.py` `HEADER_SIZE` L46 / `RS_NSYM` L57 / `HEADER_FORMAT` L45;
   `lib.rs` `HEADER_SIZE` L226 / `ReedSolomonECC` L109; `Cargo.toml` `[lib] name` L14; `dsp.rs`
   `dsp_val_to_freq` L60; `multichannel.rs` mc3m L408/450/518; `phase5-parity.md` L32 and
   `phase-plan-r4.md` caveat at L67–69.
5. **Python-reference table row ("4 bands, 64 vals/ch")** — the DSP band/value constants live in
   `memdio-rs/src/dsp.rs` L38–40, not in `memdio_rs/__init__.py` L47–56. Attribute them to the
   Rust file.

## 6. What is accurate (preserve)

The structural coverage findings are sound: missing text-over-signal cross-language byte parity
(gap #1), missing native-vs-Python ECC byte parity (gap #2), missing zlib/CRC32 and header
byte parity (gaps #3–4), no combined full-pipeline cross-language round-trip (gap #6), skip-only
masking at L73/L138 (gap #8), no CI matrix / native_required (gap #7, #10). The harness design
proposals (§4.1–4.6) and the verification approach (§6) are reasonable. `rust-ai-tooling.md` L6,
`phase-plan-r4.md` Phase 5, and `phase5-parity.md` SUPERSEDED banner + approximate-parity section
are all correctly cited.

## 7. Conclusion

`plans/phase5-harness-verify.md` exists at the correct size (19,343 B / 269 L) and its coverage
gaps are largely legitimate. However it contains **fabricated Rust test files/functions**
(`_rs_ref.rs`/`_dbg2.rs`), **systematic line-number drift** across the Rust test inventory, and —
most seriously — a **misrepresentation of the DSP parity tests** as asserting approximate-parity
tolerances (`1e-9`/`1e-6`) when the live code asserts **byte-exact recovery** and explicitly rejects
tolerances. These must be corrected (items 1–5 above) before the document can stand.
