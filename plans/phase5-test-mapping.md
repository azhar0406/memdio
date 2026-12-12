# Phase 5 — Parity test ↔ requirement mapping (M1, verified rewrite)

Maps all **21 parity-matrix rows** plus **S1–S7, G, R1–R8** to exact `file::function`.
Sources of truth: `plans/phase5-parity-test-matrix.md` (21-row table),
`plans/phase5-rust-parity-plan.md` (§1.2 surfaces, §2.2 large-input, §3.1 local gate,
§6 R1–R8), `.cao-tasks/20261212-phase5/h1-h6-checklist.md` (chunk contracts).
Every function name below was verified against the file on disk (2026-12-12 ~23:15);
absent files are marked `pending <chunk>` and **no function name is invented** for them.

Governing rulings (`decisions.md`):
- **B** (v1797096405, L127–142): per-surface exact `==` assertions (header, zlib stream,
  RS blocks, MC3M slots, normalized signal array); zero tolerance.
- **A** (v1797096661, L144–156): authorize **H7** (Cargo.toml zlib-compatible backend)
  and **H8** (shared polynomial sin/cos) — full byte parity, no exception.

Legend: **Q** quick (local PR gate) · **S** slow · **N** nightly/remote/CI.
Status: ✅ green · ⚠️ present-but-red · ⏳ pending (file absent) · 🥇 golden-pending.
Chunk names are the harness sub-chunks (H1a/H1b/H2/H3a/H3b/H4a/H4b/H5a/H5b/H6a/H6b/H7/H8).

## File inventory (verified on disk)

| File | Chunk | Present? |
|---|---|---|
| `memdio-rs/tests/gen_parity_goldens.py` | H1a | ❌ pending H1a |
| `tests/parity_vectors/codec_vectors.json` | H1a (generated) | ❌ pending H1a |
| `memdio-rs/tests/parity_goldens.rs` | H1a (generated) | ❌ pending H1a |
| `tests/_parity_native.py` | H1b | ✅ |
| `memdio-rs/tests/byte_parity.rs` | H2 | ❌ pending H2 (in flight) |
| `tests/test_native_python_byte_parity.py` | H3a | ❌ pending H3a |
| `tests/test_codec_determinism.py` | H3b | ✅ 4/4 green |
| `tests/test_parity_native_locator.py` | H3b-followup | ✅ 11/11 cases green (4 functions) |
| `tests/test_codec_parity_matrix.py` | H4a | ✅ 7 green / 5 red |
| `tests/test_loader_pipeline_parity.py` | H4b | ✅ 10 green / 1 red |
| `memdio-rs/tests/dsp_parity_and_ecc.rs` | H5a (edit) | ✅ present, **1e-9 acceptance still at L92/L95** |
| `tests/test_rust_dsp_cross_language.py` | H5a (edit) | ✅ 42/42 cases green (14 functions), **1e-6 acceptance still at L338/L471** |
| `memdio_rs/__init__.py`, `memdio/core/encoder.py`, `memdio-rs/src/lib.rs` | H5b | ✅ normalization pin + unconditional ECC landed |
| `.github/workflows/parity.yml` | H6a | ✅ present (untracked); R5 red leg wired |
| `.github/workflows/rust.yml` | H6a | ✅ exactly one added `cargo test --locked --test byte_parity` step (rust-test job) |
| `PARITY.md` | H6b | ✅ verified 7/7 checks |
| `memdio-rs/Cargo.toml` | H7 | ❌ unchanged (`flate2 = "1.1.11"`, L30) — pending H7 |
| `memdio-rs/src/dsp.rs` + `memdio_rs/__init__.py` (signal synthesis) | H8 | ⚠️ in flight: `dsp.rs` has `sincos_poly`/`poly_sin`/`poly_cos` (mid-edit, crate does not compile at snapshot); `__init__.py` still `np.sin` (L225) |

## The 21 matrix rows

Rows 1–13 = P-A1…P-A7, P-B1…P-B6 (quick PR gate); rows 14–21 = P-C01…P-C08.
"Oracle anchor" = the live production-Python assertion that stands in until the
pending owner lands; it is a helper or an existing test, never an invented name.

| Row | ID | Behaviour | Surface | Exact test file::function (verified) | Q/S/N | Status / closing chunk |
|---|---|---|---|---|---|---|
| 1 | P-A1 | MEM3 header bytes | S1 | `byte_parity.rs` ⏳ pending H2; `test_native_python_byte_parity.py` ⏳ pending H3a. Oracle anchor: `test_codec_parity_matrix.py::_assert_rust_byte_layers` (helper, called by P-C01…C08) | Q | ⏳ |
| 2 | P-A2 | header parse + reject 12 B | S1/S | same owners ⏳ pending H2 / H3a; oracle anchor as row 1 | Q | ⏳ |
| 3 | P-A3 | zlib level-6 stream | S2 | ⏳ pending H2 / H3a. Live: `test_codec_parity_matrix.py::test_p_c05_c4_clean` ⚠️, `::test_p_c08_c6_1mib` ⚠️; Rust-internal `memdio-rs/tests/codec_roundtrip.rs::zlib_roundtrip` ✅ | Q (1 MiB leg S) | ⚠️ → **H7** |
| 4 | P-A4 | CRC32 u32 | S3 | ⏳ pending H2 / H3a. Oracle anchor: `test_codec_parity_matrix.py::_assert_rust_byte_layers` (CRC leg); `codec_roundtrip.rs::crc32_matches_python_empty_and_text` ✅ | Q | ⏳ |
| 5 | P-A5 | RS(255,223) encode | S4 | ⏳ pending H2 / H3a. Live: `test_codec_parity_matrix.py::test_p_c05_c4_clean` ⚠️ (RS leg inside `_assert_rust_byte_layers`); `codec_roundtrip.rs::ecc_roundtrip_chunked` ✅; Python–Python `test_codec_determinism.py::test_ecc_reedsolo_equals_handrolled` ✅ | Q (1 MiB leg S) | ⏳ / ⚠️ → **H7** |
| 6 | P-A6 | correct ≤16/block | S7 | ⏳ pending H2 / H3a. Live: `test_codec_parity_matrix.py::test_p_c06_c4_corruption` ✅ (1/8/16 exact); `dsp_parity_and_ecc.rs::single_byte_corruption_detect_vs_correct`, `::double_corruption_detect_vs_correct`, `::clean_payload_both_decode` ✅ | Q | ✅ (partial) |
| 7 | P-A7 | reject at 17 | S7/S | `test_codec_parity_matrix.py::test_p_c06_c4_corruption` (k=17 both reject) + `::test_p_c06_c4_malformed_rejected` ✅; ⏳ pending H2 / H3a for the Rust/three-way legs | Q | ✅ |
| 8 | P-B1 | two Python ECC impls equal (**R2**) | S4 | `test_codec_determinism.py::test_ecc_reedsolo_equals_handrolled` ✅ + `::test_native_ecc_matches_both_python_implementations` ✅ (re-homed from H3a contract); canonical home `test_native_python_byte_parity.py::test_ecc_reedsolo_equals_handrolled` ⏳ pending H3a | Q | ✅ |
| 9 | P-B2 | MC3M frame/slots (**R8**) | S5 | ⏳ pending H2 / H3a. Live: `test_codec_parity_matrix.py::test_mc3m_framing_byte_identical` ⚠️ (vs production `MultiChannelEncoder._prepare_data`); `test_rust_dsp_cross_language.py::test_full_mc3m_python_encode_rust_decode`, `::test_full_mc3m_rust_encode_python_decode`, `::test_full_mc3m_long_multiblock_roundtrip`, `::test_full_mc3m_native_binding_verified` ✅ | Q | ⚠️ → **H7** |
| 10 | P-B3 | MEM3 signal bits (**R3**) | S6 | `test_codec_parity_matrix.py::test_mem3_signal_normalization_pinned` ⚠️ (Python–Python exact since H5b; native last-ULP, `"A"` idx 9 Δ5.55e-17); `dsp_parity_and_ecc.rs::rust_dsp_signal_matches_reference_math` (1e-9 acceptance, H5a pending); ⏳ pending H3a | Q | ⚠️ → **H8** |
| 11 | P-B4 | MC3M signal bits | S6 | `dsp_parity_and_ecc.rs::rust_dsp_signal_matches_reference_math`, `::reference_signal_decodes_back_with_rust_dsp`, `::dsp_full_pipeline_boundary_text`, `::dsp_full_pipeline_stress_many_slots`; `test_rust_dsp_cross_language.py::test_full_mc3m_signal_agreement_within_tolerance` (1e-6 acceptance → H5a must replace with exact recovery); `dsp_roundtrip.rs::rust_encode_decode_roundtrip` | Q | ✅ but tolerance-based → **H5a** |
| 12 | P-B5 | R1 authority guard | R1 | `test_codec_parity_matrix.py::test_no_numeric_tolerance_predicates` ✅ (scans the 4 parity modules + `byte_parity.rs` when present); registry/_PyMC guard ⏳ pending H3a; `_PyMC` still framing authority in `test_rust_dsp_cross_language.py` (L307–357) → H5a | Q | ⏳ / ✅ (partial) |
| 13 | P-B6 | determinism + bench order (**D/G**) | D/G | `test_codec_determinism.py::test_codec_fresh_processes_have_identical_sha256` ✅; `::test_bench_ordering_matches_h1_goldens` ✅ — pins **inline constants** today (seed `749717997`, cells `["local","agent37","mac"]`, `codec_order(1)==["python","rust"]`, `(2)==["rust","python"]`); golden-book cross-check 🥇 pending H1a (values must match) | Q | ✅ / 🥇 |
| 14 | P-C01 | C0 empty | B/R | `test_codec_parity_matrix.py::test_p_c01_c0_empty` | Q | ✅ (golden 🥇) |
| 15 | P-C02 | C1 single byte | B/R | `::test_p_c02_c1_single_byte` | Q | ✅ (golden 🥇) |
| 16 | P-C03 | C2 block/segment | B/R | `::test_p_c03_c2_block_aligned` — byte loops pass; required MC3M cell fails (framing 66 vs 57 B) | Q ≤669 B | ⚠️ → **H7** |
| 17 | P-C04 | C3 random | B/R | `::test_p_c04_c3_random` | Q ≤4 KiB | ✅ (golden 🥇) |
| 18 | P-C05 | C4 clean | B/R | `::test_p_c05_c4_clean` — zlib stream differs (296 vs 308 B etc.) | Q | ⚠️ → **H7** |
| 19 | P-C06 | C4 corrupt + malformed | S7/S/N2 | `::test_p_c06_c4_corruption` + `::test_p_c06_c4_malformed_rejected` | Q | ✅ |
| 20 | P-C07 | C5 unicode | B/R | `::test_p_c07_c5_unicode` | Q | ✅ (golden 🥇) |
| 21 | P-C08 | C6 1 MiB | B | `::test_p_c08_c6_1mib` — byte-layer only (4396 vs 4393 B); no signal compare (§2.2) | Q as landed (byte layer); matrix doc labels **N** — see gap 8 | ⚠️ → **H7** |

Row tally: **21**. Quick gate per plan §3.1: `cargo test --locked --test byte_parity
--test codec_roundtrip --test dsp_parity_and_ecc`; `gen_parity_goldens.py --check`;
`MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=1 pytest` the four parity modules; opt-out
leg `MEMDIO_USE_RUST=0` matrix+determinism. Nightly/remote: signal-level ≤64 KiB,
cross-host determinism hash (§3.2/§3.3), CI matrix (crit 13).

## Surfaces S1–S7 (plan §1.2)

| Surface | Rows | Current pin(s) | Status |
|---|---|---|---|
| S1 MEM3 header `<4sBII>` | 1–2 | matrix oracle `_header`/`_assert_rust_byte_layers`; ⏳ H2/H3a | ⏳ |
| S2 zlib level-6 stream | 3 | matrix `test_p_c05_c4_clean`, `test_p_c08_c6_1mib`, `test_p_c03_c2_block_aligned`, `test_mc3m_framing_byte_identical`; loader `test_framed_bytes_match_golden_for_every_case_and_payload` | ⚠️ ×5 → **H7** |
| S3 CRC32 | 4 | matrix `_assert_rust_byte_layers` CRC leg; `codec_roundtrip.rs::crc32_matches_python_empty_and_text`; ⏳ H2/H3a | ✅ oracle / ⏳ |
| S4 RS(255,223) blocks | 5, 8 | determinism R2 pair ✅; matrix RS leg ⚠️ (zlib-composed frame); ⏳ H2/H3a | ✅ R2 / ⏳ |
| S5 MC3M frame/slots | 9 | matrix `test_mc3m_framing_byte_identical` ⚠️; cross_language MC3M roundtrips ✅; ⏳ H2/H3a | ⚠️ → **H7** |
| S6 encode-side signal | 10–11 | matrix `test_mem3_signal_normalization_pinned` ⚠️ (native ULP); DSP tests tolerance-based (H5a); ⏳ H1a signal goldens | ⚠️ → **H8** (+H5a) |
| S7 ECC correction ≤16 | 6–7, 19 | matrix `test_p_c06_c4_corruption` ✅; `dsp_parity_and_ecc.rs` corruption trio ✅; ⏳ H2/H3a | ✅ |

## G — golden discipline (R7, plan §3.4)

All three H1a artifacts absent: generator, `codec_vectors.json`, `parity_goldens.rs`.
Verified behavior of the consumers today:
- `test_codec_parity_matrix.py::_load_goldens()` returns `None` when the book is absent;
  `_require_golden_framed(book, prefix, framed)` **returns early iff `book is None`**;
  once the book exists, a missing pin is a **failure, never a skip** (plan-name lookup
  first, then exact-byte membership anywhere in the book).
- `test_loader_pipeline_parity.py::_golden_frames()` (L180) computes its golden from the
  **live pure-Python oracle** in a subprocess — independent of the H1 book.
- `test_codec_determinism.py::test_bench_ordering_matches_h1_goldens` pins inline
  constants (row 13); H1a must emit the same values under `bench_seed`/`bench_order`/`codec_order`.
- Goldens are generated from **production Python (CPython zlib 1.2.12)**; they will
  reproduce the OQ-3 reds in `byte_parity.rs` until H7 lands. Regenerating to make a
  host pass is prohibited.

## R1–R8 guards (plan §6)

| Guard | Meaning | Exact pin | Status |
|---|---|---|---|
| R1 | single format authority; `_PyMC` never authority; register `file:line` live | registry guard ⏳ pending H3a; tolerance grep `test_codec_parity_matrix.py::test_no_numeric_tolerance_predicates` ✅; `_PyMC` framing remains in cross_language → H5a | ⏳/✅ partial |
| R2 | two Python ECC impls byte-identical; `ecc_encode(300)==364` | `test_codec_determinism.py::test_ecc_reedsolo_equals_handrolled` + `::test_native_ecc_matches_both_python_implementations` ✅; canonical home ⏳ H3a | ✅ |
| R3 | normalization pin `memdio_rs == BinaryEncoder == native` | `test_codec_parity_matrix.py::test_mem3_signal_normalization_pinned` | ⚠️ → **H8** |
| R4 | zero tolerance acceptance in the parity suite | guard test ✅ on the 4 parity modules; **but** cross_language L338/L471 (1e-6) and `dsp_parity_and_ecc.rs` L92/L95 (1e-9) still accept with tolerance | ⚠️ → **H5a** |
| R5 | hard native gate + failure demo | `tests/_parity_native.py::require_native` ✅; `test_parity_native_locator.py` 4 functions / 11 cases ✅ (`test_parity_required_truth_values`, `test_require_native_fails_when_native_is_absent_and_required`, `test_require_native_skips_when_absent_and_not_required`, `test_wheel_less_import_failure_is_never_skipped`); CI red leg in `parity.yml` ✅ wired but **false-passes until H3a** (target file absent → pytest usage error, not the gate) | ✅ gate / ⚠️ demo |
| R6 | fresh-process determinism hashes | `test_codec_determinism.py::test_codec_fresh_processes_have_identical_sha256` ✅ | ✅ |
| R7 | committed goldens; byte-level cross-host; `--check` drift gate | ⏳ pending H1a (all three artifacts absent) | ⏳ |
| R8 | MC3M framing vs production `multichannel.py` | `test_codec_parity_matrix.py::test_mc3m_framing_byte_identical` | ⚠️ → **H7** |

## Suite coverage beyond the 21 rows

**Loader contract (P5-E / H4b, exit crit 6)** — `tests/test_loader_pipeline_parity.py`,
10 ✅ / 1 ⚠️: `test_backend_identity_is_contractual`, `test_using_rust_consistent_with_backend`,
`test_fallback_reason_matches_mode`, `test_non_opt_in_values_always_fallback`,
`test_opt_in_values_use_native_when_available`, `test_opt_in_aliases_share_backend_outcome`,
`test_non_opt_in_aliases_share_backend_outcome`, `test_frame_is_a_real_mem3_header`,
`test_parent_environment_is_not_polluted`, `test_subprocess_does_not_inherit_parent_opt_in` ✅;
`test_framed_bytes_match_golden_for_every_case_and_payload` ⚠️ (native frame body 54 vs 46 B
for `"x"*500`, opt-in case) → **H7**.

**DSP cross-language (P5-H / H5a pending)** — `tests/test_rust_dsp_cross_language.py`,
14 functions / 42 cases, all green **under tolerance acceptance**:
`test_python_encode_rust_decode`, `test_rust_encode_python_decode`,
`test_rust_and_python_signals_match_within_tolerance` (def L327, assert L338 `<1e-6`),
`test_Unicode_and_longer_payloads_interoperate`, `test_FFT_boundary_values_roundtrip`,
the four `test_full_mc3m_*` roundtrip/binding tests, `test_full_mc3m_signal_agreement_within_tolerance`
(def L449, assert L471 `<1e-6`), `test_full_mc3m_long_multiblock_roundtrip`,
`test_locator_selects_new_native_when_present`, `test_locator_skips_old_only_no_false_pass`,
`test_locator_new_beats_old`, `test_rust_fixture_skips_when_no_new_extension`.
H5a must: replace both 1e-6 acceptances with exact recovery (diagnostic only), retarget
MC3M framing to production `multichannel.py`, keep `_PyMC` for DSP only.

**Rust DSP/roundtrip** — `dsp_parity_and_ecc.rs` (8 tests, names in rows 6/10/11;
1e-9 acceptance L92/L95 → H5a), `codec_roundtrip.rs` (5: `full_pipeline_roundtrip`,
`crc32_matches_python_empty_and_text`, `zlib_roundtrip`, `ecc_roundtrip_chunked`,
`header_size_constant`), `dsp_roundtrip.rs` (1: `rust_encode_decode_roundtrip`).
At the 23:11 snapshot the crate **did not compile** (H8 mid-edit hex-float literals in
`dsp.rs`) — transient, re-run after H8 reports.

## Gaps and closing chunks

1. `byte_parity.rs` absent → **H2** (in flight; may use a TEMPORARY inline table, must
   switch to `include!` of `parity_goldens.rs` once H1a lands).
2. `test_native_python_byte_parity.py` absent → **H3a** (also unblocks CI green leg and
   makes the R5 red leg meaningful; exit crit 3/8).
3. Golden generator + book + Rust include absent → **H1a** (exit crit 1; activates the
   matrix golden-pinning leg; bench-order values must equal row 13's inline constants).
4. S2 zlib divergence: 5 live reds (matrix rows 16/18/21 + R8 row 9, loader framed-bytes)
   → **H7** (Cargo.toml unchanged at snapshot). Wheel rebuild required after H7.
5. S6 MEM3 native last-ULP: 1 live red (row 10) → **H8** (in flight). Risk: H8 owns only
   `dsp.rs` + `memdio_rs/__init__.py`, but `memdio/core/encoder.py` L182 also synthesizes
   with `np.sin`; if it is not covered, the currently-exact Python–Python half of R3
   regresses. Escalated in `plans/phase5-red-inventory.md` §7 R1.
6. **H5a not landed**: 1e-6 acceptance (cross_language L338/L471) + `_PyMC` framing;
   1e-9 acceptance (`dsp_parity_and_ecc.rs` L92/L95). R4 is not satisfied suite-wide
   until H5a lands; land H5a before/with H8 so the polynomial signal is not judged
   against the old 1e-9 acceptance.
7. R5 CI red leg false-pass until H3a (see R5 row).
8. Row 21 class discrepancy: matrix doc labels P-C08 "slow (nightly only)", but the
   landed H4a test runs the 1 MiB **byte layer** in the quick suite (~1 s), which plan
   §2.2 permits ("the byte layer of C6 is fully asserted"; only the signal level is
   capped at 64 KiB nightly). Flagged for supervisor reconciliation; no test change.

## Verified snapshot (2026-12-12 23:11, this session)

`MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q` over matrix+determinism+loader+
locator+cross_language → **6 failed, 74 passed** (matrix 7/12, determinism 4/4, loader
10/11, locator 11/11, cross_language 42/42). Opt-out leg (`MEMDIO_USE_RUST=0`,
matrix+determinism) → **5 failed, 11 passed** (same five matrix reds; the matrix native
fixture ignores the loader opt-in). Full red causes and closure proofs:
`plans/phase5-red-inventory.md`.

## Proof

```
$ ls -l plans/phase5-test-mapping.md
-rw-r--r--@ 1 azhar  staff  17795 12 Dec 23:18 plans/phase5-test-mapping.md
$ awk '/^\| [0-9]+ \| P-/{c++} END{print "matrix rows:", c}' plans/phase5-test-mapping.md
matrix rows: 21
$ grep -c '^| S[1-7] ' plans/phase5-test-mapping.md   # surfaces table
7
$ grep -c '^| R[1-8] ' plans/phase5-test-mapping.md   # guards table
8
```

Mapped items: **21 rows + 7 surfaces + G + 8 guards = 37**, plus loader (11 functions),
locator (4), cross_language (14), Rust DSP/roundtrip (14) coverage.