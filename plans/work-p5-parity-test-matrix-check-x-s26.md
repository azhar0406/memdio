# P5-PARITY-TEST-MATRIX-CHECK-X-S26 — claims in `plans/phase5-parity-test-matrix.md`

**Capture cutoff: 2026-12-17 17:05:19Z–17:10:00Z window.** Read-only run: only this report file was written. No
source/test/plan/review edits, no git mutations, no builds, no benchmarks, no CI dispatch. Repo `phase5-parity` @
`e1b90664…`; dirty tracked files: `memdio-issues.md`, `status.md`. Counts shift under concurrent authoring.

## 1. Target identity and review state

| Property | Value |
|---|---|
| Path | `plans/phase5-parity-test-matrix.md` |
| Size / lines | 8,086 B / 49 L (49 newlines, ends with a newline, no CRLF) |
| mtime / git | 2026-12-16 12:27:45Z; **tracked, worktree clean**; one commit only: `d85980d` "docs(phase4): record compose r4 appr…" (2026-12-12 13:36:05Z) — mtime is a later checkout touch, not authorship |
| Structure | 1 heading, **two tables**: rows 1–13 (`P-A1…P-A7`, `P-B1…P-B6`) and rows 14–21 (`P-C01…P-C08`); 25 `|` lines = 2 headers + 2 separators + 21 rows ✓ |
| Review | **UNREVIEWED** — no `review-…parity-test-matrix…` file exists. It is nonetheless an *input* to five Phase 5 reviews (`review-phase5-determinism-tests.md`, `review-phase5-exit-criteria.md`, `review-phase5-harness-chunks-r2-20261212.md`, `review-phase5-harness-citations.md`, `review-phase5-loader-tests.md`) and is pointed at by `plans/phase5-ci-cost-flake-analysis.md:534` |

## 2. §Sources block — plan anchors all resolve; the "all goldens live in the JSON" claim is half true

* `plans/phase5-rust-parity-plan.md` §1–§3 → **VERIFIED**: §1 `:52`, §2 `:141`, §3 `:205`. Surfaces **S1–S7** present
  (6/1/1/2/1/6/3 hits) and **N1–N5** present (8/2/1/1/4 hits). The code legend matches `plan:143–145` verbatim
  ("**B** byte equality (`==`); **R** byte-exact recovery in four legs (py→py, rs→rs, py→rs, rs→py); **D** determinism …;
  **G** golden equality; **S** structural"). The class list C0–C6 in the matrix's §2.1 prose reproduces the plan's
  C0–C6 table (`plan:150–158`) exactly, including "one 960-sample segment" and "1 MiB … byte layer only (§2.2 note)".
* Owner/drift-gate claim (`memdio-rs/tests/gen_parity_goldens.py`, `--check` is the drift gate, §3.4) → **VERIFIED**:
  `VECTORS_JSON = REPO_ROOT/tests/parity_vectors/codec_vectors.json` at `:72`, `--check` handled at `:618`, messages
  `"--check FAILED: regenerate with gen_parity_goldens.py (never edit goldens by hand)"` `:609` and
  `"--check OK: no drift"` `:613`; the file's own header `:10` names the JSON; `metadata.generator` = "gen_parity_goldens.py
  v2 (H1a-final, C0-C6 + bench)"; plan §3.4 "Golden vectors (R7)" exists at `:257`.
* "All golden hex/u32/f64 values live in `tests/parity_vectors/codec_vectors.json`" → **PARTLY FALSE**. The JSON exists
  with 4 top-level keys (`vectors`, `bench`, `signal_refs`, `metadata`) and 46 `vectors` entries, but **zero** entries
  carry an inline `SIGNAL` array: the f64 signal goldens live in the sidecar `tests/parity_vectors/signals.bin`
  (**829,440 B**, mtime 2026-12-16 12:49:58Z), addressed by `signal_refs` (2 records: `C1_B00` offset 0, `C1_BFF` offset
  414,720; 414,720 B / 51,840 samples each, sha256-pinned) and declared in `metadata.signal_sidecar` +
  `metadata.signals_sha256 3c2ad100d35d…`. Hex (FRAMED/HEADER/ZLIB/RS/MC3M_*) and the u32 CRC goldens are inside the
  JSON; the **f64** values are not.

## 3. The "Fixture key(s)" column does not match the shipped goldens — 0 of 51 named keys exist

Measured against `tests/parity_vectors/codec_vectors.json`: every key or pattern the matrix names — `s1_header_*`,
`s1_header_c1_00`, `n2_trunc12`, `s2_zlib_{0,1,223,224,300,1k,1mib}`, `s3_crc_*`, `s4_ecc_*`, `s4_corr_{nb}_{k}`,
`s4_corr_2_17`, `ecc_inputs_*`, `s5_slots_*`, `s5_frame_3byte`, `s6_mem3_*`, `s6_mc3m_*`, `rt_c*`, `mc3m_c2_*`,
`det_blobs_*`, `bench_seed`, `bench_order`, `codec_order` — is **absent** (0/51; prefix counts for `s4_corr_`, `n2_`,
`rt_c`, `det_blobs`, `s5_`, `s6_` are all **0**). The real key scheme is vector-class ids: `C0_EMPTY`;
`C1_{A,B00,BFF}`; `C2_{B222,B223,B224,B255,B446,B669,MC3M_A,MC3M_AB,MC3M_ABC,MC3M_ABCABC,MC3M_EMPTY,MC3M_X60,MC3M_Y63}`;
`C3_{RAND64,RAND4096}`; `C4_{ALLBYTE_X8,ALTERNATING,CORRUPT_400_{1,8,16,17},CORRUPT_800_{1,8,16,17},FF_RUN,FOUR_BLOCKS,MALFORMED_{BAD_MAGIC,BAD_VERSION,CRC_FLIP,LENGTH_OVERRUN,TRUNC12},TWO_BLOCKS,ZERO_RUN}`;
`C5_{CJK,COMBINING,EMBEDDED_NUL,EMOJI,MEMOIRE,RTL,U1F3B6}`; `C6_1MIB` (per-prefix counter: C4 19, C2 13, C5 7, C1 3, C3 2,
C0 1, C6 1). Semantics survive, names do not (`n2_trunc12` ↔ real `C4_MALFORMED_TRUNC12`).
* The three bench goldens row 13 needs **do** exist, but under `bench`, not `vectors`: `bench_seed` = `749717997`,
  `bench_order` = `['local', 'agent37', 'mac']`, `codec_order` = `{'1': ['python','rust'], '2': ['rust', …]}` (plus
  `bench_gate_hex`). The matrix names them with no section path, so a reader looking under `vectors` finds nothing.
* Row-count claims tied to the phantom keys cannot reproduce: row 6 says `s4_corr_{nb}_{k}` = "**(12 rows**)" while its
  own quantifier (∀k∈{1,8,16} × ∀nb∈{2,4}) yields **6**, and the shipped set has **8** corrupt vectors
  (`C4_CORRUPT_{400,800}×{1,8,16,17}`, i.e. 2 block counts × 4 k-values). Row 19 claims "`s4_corr_*`, `n2_*` **(17 rows)**";
  live count is **13** (8 corrupt + 5 malformed).

## 4. Every `file Lxxx` cite was exact when written; ~60 % have drifted since

I checked each cite twice: at `d85980d` (the tree the doc was written against) and at live HEAD.

| Cited anchor | Claimed | At `d85980d` | At HEAD | Verdict |
|---|---|---|---|---|
| `memdio_rs/__init__.py` `_build_header` | L196–198 | **L196** ✓ | L257 | capture-scoped (+61) |
| `_parse_header` | L200–209 | **L200** ✓ | L261 | capture-scoped (+61) |
| `zlib_compress`/`decompress` | L61–70 | **L61** ✓ (+1) | L62, L67 | drifted +1, still in range |
| `crc32` | L73–75 | **L73** ✓ | L74 | drifted +1, still in range |
| hand-rolled GF(2⁸) `encode` (prim 0x11d, roots α⁰…α³¹) | L145–178 | **L145** ✓ | L146 | drifted +1, still in range |
| hand-rolled `decode` | L162–178 | **L162** ✓ | L163 | drifted +1, still in range |
| `_encode_bytes` | L211–227 | **L211** ✓ | L272 | capture-scoped (+61) |
| `memdio_rs.encode` | L274 | **L274** ✓ | L344 | capture-scoped (+70) |
| `memdio/core/encoder.py` header mirror | L106–121 | struct.pack at **L120** ✓ | L186 | capture-scoped (+66) |
| `encoder.py` `_encode_bytes` mirror | L166–184 | `def encode` at **L166** ✓ | L233 | capture-scoped |
| `encoder.py` decode side (row 21) | L186 | **L186** = `def decode(self, signal…)` ✓ | L186 is now `header = struct.pack(…)`; decode moved to L233 | **anchor-drifted to different code** |
| `multichannel.py` header (v3) | L28–31 | **L29** ✓ | L31 | still in range |
| `_prepare_data` / slots | L70–95 / L159, L178 | **L70 / L159, L178** ✓ | L72 / L161, L180 | drifted +2, in range |
| `multichannel.py encode` | L186–207 | **L186** ✓ | L188 | drifted +2, in range |
| `memdio/core/ecc.py` `RSCodec(32)` import | L3 | **L3** `from reedsolo import RSCodec` ✓ | L3 | **still exact** |
| `lib.rs` `HEADER_MAGIC/VERSION/SIZE` | L222–224 | **L222, —, L224** ✓ | L224/225/226 | drifted +2, in range |
| `build_header` | L262 | **L262** ✓ | L279 | drifted +17 |
| zlib arm | L232–246 | **L232** ✓ | L234 | in range |
| `crc32` | L249–259 | **L249** ✓ | L251 | in range |
| RS `encode` / `impl` | L139 / impl L120 | **L139** / `impl ReedSolomonECC` at **L120** ✓ | L140 / L121 | drifted +1/+1 |
| `decode` | L158 | **L158** ✓ | L160 | drifted +2 |
| `encode_bytes` | L326 | **L326** ✓ | L349 | drifted +23 |
| `decode_bytes` | L350 | **L350** ✓ | L387 | drifted +37 |
| `encode(str)` (row 14) | L483 | **L483** ✓ | L519 | drifted +36 |
| `encode_to_signal` / `decode_from_signal` | L80 / L89 | **L80 / L89** ✓ | L81 / L90 | drifted +1 |
| `multichannel.rs` `Gf::encode_chunk` / `decode_block` | L121 / L165 | ✓ / ✓ | **L121 / L165** | **still exact** |
| `mc3m_bytes_to_slots` / `mc3m_slots_to_bytes` / `mc3m_encode` | L595 / L616 / L416 | ✓ ✓ ✓ | L582 / L600 / L408 | drifted −13 / −16 / −8 |
| `dsp.rs` `dsp_encode_bytes` | L172 | **L172** ✓ | L242 | capture-scoped (+70) |
| `tests/test_rust_dsp_cross_language.py` class `_PyMC` | L147 | ✓ | **L147** `class _PyMC:` | **still exact** |
| `run_repeats.py` `derive_seed` / `shuffle_cells` / `codec_order` | L171 / L181 / L161 | ✓ ✓ ✓ | **L171 / L181 / L161** | **still exact** |

File growth explains it: `memdio_rs/__init__.py` 312→382 L, `memdio/core/encoder.py` 223→297 L,
`memdio/core/multichannel.py` 288→297 L, `lib.rs` 868→981 L, `dsp.rs` 356→464 L, `multichannel.rs` 1023→1018 L
(the only shrink, hence the negative drifts). So the doc is **accurate for its own revision** and now carries
~15 stale anchors, of which two (the `encoder.py` L186 "decode side" cite and `dsp_encode_bytes` L172) land on
completely different code today.

## 5. Existence and uptake claims — all live, with two citation defects

* Present ✓: `tests/parity_vectors/codec_vectors.json`, `signals.bin`, `memdio-rs/tests/gen_parity_goldens.py`,
  `memdio-rs/tests/byte_parity.rs`, `tests/test_native_python_byte_parity.py`, `tests/test_loader_pipeline_parity.py`,
  `tests/test_codec_parity_matrix.py`, `tests/test_rust_dsp_cross_language.py`, `memdio-rs/bench/run_repeats.py`,
  `memdio-rs/src/{lib.rs,multichannel.rs,dsp.rs}`, `memdio/core/{encoder.py,multichannel.py,ecc.py}`, `deny.toml`, `PARITY.md`.
* **The cross-language half is implemented and self-labelled**: `tests/test_codec_parity_matrix.py` names all eight IDs
  (`P-C01`…`P-C08`, 2 mentions each; `:285  # P-C01 (row 14) — C0 empty`) and defines `test_p_c01_c0_empty` (`:287`),
  `test_p_c02_c1_single_byte`, `test_p_c03_c2_block_aligned`, `test_p_c04_c3_random`, `test_p_c05_c4_clean`,
  `test_p_c06_c4_corruption`, `test_p_c06_c4_malformed_rejected`, `test_p_c07_c5_unicode`, `test_p_c08_c6_1mib` (`:397`),
  plus `test_mc3m_framing_byte_identical`, `test_mem3_signal_normalization_pinned`, `test_no_numeric_tolerance_predicates`.
  `byte_parity.rs` has 22 `#[test]`s incl. `s1_headers_match_goldens_for_all_vectors`, `s2_zlib_streams_match_goldens`,
  `s4_rs_encoding_matches_goldens_for_zlib_outputs`, `s5_mc3m_{framed,slots}_match_goldens`,
  `s6_signal_c1_b00/c1_bff_matches_golden_full_comparison`, `s4_malformed_*` ×5 → rows 1–11, 19–20 correspond.
* **Defect**: the NIGHTLY block's node id `test_c6_1mib` does not exist — the real id is `test_p_c08_c6_1mib`, so the
  command as printed would collect nothing. The `pytest` quick-gate line names two files that both exist ✓.
* Signal-side coverage is narrower than the matrix implies: exactly **two** signal goldens exist (`C1_B00`, `C1_BFF`),
  so rows P-B3/P-B4's `s6_mem3_*`/`s6_mc3m_*` families (5 + 3 named) have no shipped counterparts.

## 6. Row 12's grep gate — its own commands, re-run today, pass

* `! grep -rn '_PyMC' tests/test_*parity*.py PARITY.md | grep -v DSP` → the 4 files matching `tests/test_*parity*.py`
  contain **no** `_PyMC`; the only hits are `PARITY.md:20` and `PARITY.md:46`, both of which mention "DSP" and are
  filtered → **0 lines**, gate holds. `_PyMC` really is confined to `tests/_parity_native.py` and
  `tests/test_rust_dsp_cross_language.py` (plus `__pycache__`), never a parity-suite authority.
* "no `pytest.approx` / `max_diff\s*<` / `1e-[0-9]` in any parity-suite file" → **0 hits** across the four parity test
  files, `byte_parity.rs` and `PARITY.md`; `test_no_numeric_tolerance_predicates()` enforces it mechanically.
* "every §1.1 register `file:line` resolves on disk" → all **13** register cites in plan §1.1 (`:54–73`) resolve; every
  range is inside its file's line count ✓ (`memdio_rs/__init__.py` 42–45/61–70/73–75/145–178/211–227,
  `encoder.py` 9–12/107/118/166–184, `ecc.py` 6–25, `multichannel.py` 28–31/186–207, cross-language test 163–171).

## 7. Internal inconsistencies (the doc's own arithmetic)

1. **Intro vs its own Class column**: "Rows 1–13 are the quick PR gate …; rows 14–21 run nightly/remotes ('slow')" —
   but rows 14–20 are each marked **quick** in the table, and the gate block puts them in the PR gate
   ("rows 14–21 minus 21-C6"). Only row 21 (`P-C08`) is "**slow (nightly only)**". The intro misdescribes 7 of its 8
   cross-language rows.
2. **"row7 (1 MiB) slow"** appears in the Class cells of rows 3 and 5, where "row7" means the 7th *input vector*, but
   table row 7 is `P-A7` "reject at 17", marked plain `quick` — the reference collides with the table's own numbering.
3. The quick cargo gate comment says "rows 1–13,**21**" while row 21 is simultaneously "slow (nightly only)" and listed
   under NIGHTLY/REMOTE — row 21 is claimed by both gates.
4. Arithmetic in row 6 (12 rows) vs its own quantifier (6) vs shipped (8); row 19 (17 rows) vs shipped 13.

## 8. Verdict

**Faithful to its own revision, stale in three specific ways, and structurally self-contradictory about what is slow.**
All plan anchors, the S1–S7/N1–N5/C0–C6/B-R-G-S-D vocabulary, the generator ownership and `--check` drift gate, every
code-existence claim, and both row-12 grep gates verify — and the cross-language rows are genuinely implemented with the
doc's own IDs as test names. The defects are: (1) the **entire "Fixture key(s)" column is fictional** — 0 of 51 named keys
exist because the shipped generator keys by vector class (`C4_CORRUPT_400_17`, not `s4_corr_2_17`), which also breaks the
"12 rows"/"17 rows" counts; (2) "all golden hex/u32/**f64** values live in `codec_vectors.json`" is false — the f64 signal
goldens are in the 829,440-byte `signals.bin` sidecar, and only two of them exist; (3) ~15 of 33 `file:line` anchors no
longer resolve to their symbol at HEAD (`encoder.py` L186 now points at header packing instead of `decode`,
`dsp_encode_bytes` moved 172→242), though **all** of them were exact at `d85980d`; and (4) the intro's slow/quick split
contradicts the doc's own Class column and gate block, and the printed nightly node id `test_c6_1mib` does not exist.
It remains **UNREVIEWED**. Practical fix: regenerate the fixture-key column from `codec_vectors.json`, state the
`signal_refs`/`signals.bin` indirection, re-anchor the drifted line numbers to `d85980d` (or convert them to symbol
names), and correct the intro and the `test_c6_1mib` node id.
