# Phase 5 — Rust/Python parity test matrix (concrete, checkable)

From `plans/phase5-rust-parity-plan.md` §1–§3 (surfaces S1–S7 / N1–N5, vectors C0–C6,
codes: **B** byte-equal, **R** four-leg recovery, **G** golden, **S** structural,
**D** determinism). Rows 1–13 are the **quick PR gate** (<5 min local); rows 14–21 run
nightly/remotes ("slow"). All golden hex/u32/f64 values live in
`tests/parity_vectors/codec_vectors.json` (owner `memdio-rs/tests/gen_parity_goldens.py`,
`--check` is the drift gate, §3.4). "random" = fixed-seed vectors committed as hex.

| ID | Behaviour pinned | Python ref | Rust ref | Exact assertion | Fixture key(s) | Class |
|----|------------------|-----------|----------|-----------------|----------------|-------|
| P-A1 (row1) | S1 header bytes | `memdio_rs/__init__.py` L196–198 `_build_header`; mirror `memdio/core/encoder.py` L106–121 | `lib.rs` `HEADER_MAGIC/VERSION/SIZE` L222–224, `build_header` L262 | `build_header(&payload) == concat(b"MEM3", [2u8], payload.len().to_le_bytes(), crc32(payload).to_le_bytes())` and `== goldens`; `HEADER_SIZE == 13` | `s1_header_{empty,c1_ff,c2_223,c3_4kib}` | quick |
| P-A2 (row2) | S1 parse + reject | `_parse_header` L200–209 | `lib.rs` parse arm (same file) | `parse_header(h) == Ok((b"MEM3",2,len,crc))`; 12-byte input → `Err` | `s1_header_c1_00`, `n2_trunc12` | quick |
| P-A3 (row3) | S2 zlib level-6 stream | `zlib_compress`/`decompress` L61–70 | `lib.rs` L232–246 | ∀`n∈{0,1,223,224,300,1024}`: `compress(&z_in[n]) == goldens`; `decompress(&goldens) == z_in[n]`; 1 MiB vector identical to golden | `s2_zlib_{0,1,223,224,300,1k,1mib}` | rows 1–6 quick; row7 (1 MiB) slow |
| P-A4 (row4) | S3 CRC32 | `crc32` L73–75 | `lib.rs` L249–259 | ∀`n∈{0,1,223,300,1k,rand64}`: `crc32(&c_in[n]) as u32 == goldens[n]` (IEEE 802.3, u32) | `s3_crc_{0,1,223,300,1k,rand64}` | quick |
| P-A5 (row5) | S4 RS(255,223) encode | hand-rolled GF(2⁸) `encode` L145–178 (prim 0x11d, roots α⁰…α³¹, chunk 223, no final padding) | `lib.rs` `encode` L139 (impl at L120); `multichannel.rs` `Gf::encode_chunk` L121 | `encode(&v)==goldens`; sizes: empty→0B, 1B→33B block, 223B→255B, 224B→255+33B (8B tail unpadded), 1 MiB block layout | `s4_ecc_{empty,1,223,224,300,1k,1mib}` | quick ≤1k; row7 (1 MiB) slow |
| P-A6 (row6) | S7 correct ≤16/block | hand-rolled `decode` L162–178 | `lib.rs` `decode` L158; `multichannel.rs` `decode_block` L165 | ∀`k∈{1,8,16}` × ∀`nb∈{2,4}`: `decode(&flip(block0, goldens[corr_key], k)) == original` (exact) | `s4_corr_{nb}_{k}` (12 rows) | quick |
| P-A7 (row7) | reject at 17 | same | same | `decode(&flip(block0, …,17)).is_err()` | `s4_corr_2_17` | quick |
| P-B1 (row8) | both ECC impls byte-equal | hand-rolled L145–178 vs `memdio/core/ecc.py` `RSCodec(32)` (import L3) | n/a | ∀`n∈{empty,1,223,224,300,1k,rand64}`: `handrolled.encode(x)==codec.encode(x)`; `len(ecc_encode(b300))==364` both sides | `ecc_inputs_{n}` (hex) | quick |
| P-B2 (row9) | S5 MC3M frame/slots | `memdio/core/multichannel.py` header L28–31 (v3), `_prepare_data` L70–95, slots L159/L178 | `multichannel.rs` `mc3m_bytes_to_slots` L595, `mc3m_slots_to_bytes` L616, `mc3m_encode` L416 | ∀`t∈{1B,3B,4B,rand64}`: `mc3m_bytes_to_slots(&payload)==goldens`; `mc3m_encode("A")==goldens` (3-byte frame, 4×6-bit BE, zero-pad) | `s5_slots_{1,3,4,rand}`, `s5_frame_3byte` | quick |
| P-B3 (row10) | S6 MEM3 signal bits | `_encode_bytes` L211–227 (sin+Hann; normalized post P5-J, guard `peak>0`); mirror `encoder.py` L166–184 | `lib.rs` `encode_bytes` L326, `encode_to_signal` L80 | ∀ payload≤64 KiB: `encode_bytes(&sig)==goldens` (bit-exact f64 `==`); empty→zeros | `s6_mem3_{empty,c1,c2_224,c3_rand64,c6_64kib}` | quick |
| P-B4 (row11) | S6 MC3M signal bits | `multichannel.py` `encode` L186–207 | `dsp.rs` `dsp_encode_bytes` L172 | ∀`t∈{"A","hémoire",CJK,emoji,64KiB text}`: `dsp_encode_bytes(bytes) as array == encoder.encode(t)` element-equal | `s6_mc3m_{1,c5_emoji,c6_64kib}` | quick |
| P-B5 (row12) | R1 guard (pure) | `_PyMC` never an authority (`tests/test_rust_dsp_cross_language.py` class L147) | — | `! grep -rn '_PyMC' tests/test_*parity*.py PARITY.md \| grep -v DSP`; every §1.1 register `file:line` resolves on disk; no `pytest.approx\|max_diff\s*<\|1e-[0-9]` in any parity-suite file | — | quick |
| P-B6 (row13) | determinism + bench goldens (D) | `memdio_rs/__init__.py` (encode path); bench `memdio-rs/bench/run_repeats.py` `derive_seed` L171, `shuffle_cells` L181, `codec_order` L161 | `lib.rs` encode/decode entry points | (1) two fresh `python3 -c` subprocesses on C1/C2/C3 fixtures → identical `sha256` over `header‖zlib‖ecc‖framed‖signal` blobs (D, §2.1 predicate); (2) `derive_seed(gate_bytes) == goldens[bench_seed]`; `shuffle_cells(cells, seed) == goldens[bench_order]`; `codec_order(round) == goldens[codec_order]` (G, no live numpy, §3.4) | `bench_seed`, `bench_order`, `codec_order`, `det_blobs_{c1,c2,c3}` | quick |

**Cross-language matrix (§2.1, file `tests/test_codec_parity_matrix.py`, P5-C):** one row
per plan row — payload class: C0 `{b"", ""}` · C1 `{b"\x00", b"\xff", b"A", "A"}` ·
C2 `{222,223,224,255,446,669 B; MC3M 3B frame; 960-sample segment}` · C3 `{rand64, rand4k}` ·
C4 `{256 vals ×8; 0x00/0xFF runs; corrupted ×P-A6 keys; malformed ×row2 keys}` · C5 unicode ·
C6 1 MiB — with exactly:

| ID | Class | python (exact call) | rust (exact call) | Assertion | Fixtures | Class |
|----|-------|--------------------|-------------------|-----------|----------|-------|
| P-C01 (row14) | C0 | `memdio_rs.encode("")` (L274) | `lib.rs` `encode("")` (L483) | `py == rs == goldens` **and** both `decode(encode("")) == ""` | `rt_c0` | quick |
| P-C02 (row15) | C1 | same, `t ∈ {b"\x00".decode("latin-1"), "\xff", "A", ""}` | same | `== goldens` + RT exact (`decode(...) == payload` all four legs: py→py, rs→rs, py→rs via `decode_from_signal` L89, rs→py) | `rt_c1` | quick |
| P-C03 (row16) | C2 | `memdio_rs.encode_bytes(sig)` | `lib.rs` `encode_bytes` / `mc3m_encode` | ∀ length in set: framed blob `== goldens`; signal `==` (§2.1 predicate E); MC3M framing == `MultiChannelEncoder._prepare_data` bytes; RT exact | `rt_c2_*`, `mc3m_c2_*` | quick ≤669B |
| P-C04 (row17) | C3 | `memdio_rs.encode_bytes(rand64/rand4k)` | same | framed+signal `== goldens`; RT exact | `rt_c3_*` | quick ≤4 KiB |
| P-C05 (row18) | C4-clean | `memdio_rs.encode_bytes(v)` | same | ∀ clean C4 vector: `== goldens`; RT exact | `rt_c4_*` | quick |
| P-C06 (row19) | C4-corrupt | Python decode raises | `decode_bytes(signal)` (L350) | ∀ corrupt golden: if k≤16 both return original (`== original`, S7); k=17 → `decode_bytes` returns `Err`, Python raises (S, same stage); ∀ malformed key: same accept/reject stage, identical output bytes where both accept (N2) | `s4_corr_*`, `n2_*` (17 rows) | quick |
| P-C07 (row20) | C5 | `memdio_rs.encode(t)` UTF-8 chain | same | ∀ unicode vector: framed `== goldens`; RT exact (bytes and text) | `rt_c5_*` | quick |
| P-C08 (row21) | C6 | `memdio_rs.encode_bytes(p)`; decode side `encoder.py` L186 | same | 1 MiB payload: framed bytes `== goldens` only; RT at byte layer (`decode` bytes == payload); **no signal-level comparison, no cross-host float compare (§2.2/N1/N2)** | `rt_c6_1mib` | **slow (nightly only)** |

```text
PR-GATE (quick):  cargo test --locked --test byte_parity        # rows 1–13,21 (pure-Rust, incl. stripped tolerances)
                  python memdio-rs/tests/gen_parity_goldens.py --check   # fixture drift gate (§3.4)
                  MEMDIO_PARITY_REQUIRE=1 python -m pytest -q tests/test_native_python_byte_parity.py tests/test_codec_parity_matrix.py   # rows 14–21 minus 21-C6
                  (CI-only) wheel-less venv: MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py → exit≠0   # §3.2 R5 red leg, needs venv → CI not PR-quick
NIGHTLY/REMOTE:   pytest ... :: test_c6_1mib ; D2 cross-host sha256 on ubuntu+macos × 3.11–3.14 (§3.2/§3.3)
```
