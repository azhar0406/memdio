# Phase 5 — Red-Test Inventory (QA snapshot, no source changes)

Snapshot: **2026-12-12 23:11 local** (Python legs run 23:11:13; Rust attempt 23:11:48).
Method: read the four tasked reports (`h4a-report.md`, `h4a-report2.md`, `h3b-report.md`,
`h4b-report.md`) plus `h4a-fixes.md`, `h6b-report.md`, `locator-tests-report.md`,
`decisions.md` (rulings B and A), `plans/phase5-rust-parity-plan.md`,
`.cao-tasks/20261212-phase5/h1-h6-checklist.md` and `exit-criteria-checklist.md`;
then re-ran the suite live to verify every claim. No repository source file was changed.

Environment: `.venv` Python **3.14.6**, CPython **zlib 1.2.12**, installed
`memdio_rs_native` 0.1.0 wheel built/installed **22:56–22:58** (pre-H8 tree).
All Python runs use `MEMDIO_PARITY_REQUIRE=1` (never-skip gate).

**Tree is in flux:** H8 is actively editing `memdio-rs/src/dsp.rs` (mtime 23:10:46,
seconds before the Rust attempt; shared `sincos_poly`/`poly_sin`/`poly_cos` present,
Python side not yet landed). Rust results below are therefore a transient compile
state, not a parity verdict. Python results are stable against H8's Rust-only edits
because they run against the installed 22:56 wheel.

---

## 1. Currently red tests — verified live (6 red, 74 passed)

Command: `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py tests/test_loader_pipeline_parity.py tests/test_parity_native_locator.py tests/test_rust_dsp_cross_language.py`
→ **6 failed, 74 passed in 15.74s** (exit 1).

| # | Red test (file::function) | Failing surface / exact cause | Owning OQ | Closing chunk | Proof of closure |
|---|---|---|---|---|---|
| 1 | `tests/test_codec_parity_matrix.py::test_p_c03_c2_block_aligned` (assert L311) | Required P-C03 MC3M cell: `rust.mc3m_encode_py("x"*60)` != `MultiChannelEncoder()._prepare_data("x"*60)`; framing 66 vs 57 bytes (payload-length field). Byte loops 222/223/224/255/446/669 B pass. | **OQ-3** zlib backend | **H7** | After H7 + wheel rebuild: this test green; direct probe `mc3m_encode_py("x"*60) == _prepare_data("x"*60)` |
| 2 | `tests/test_codec_parity_matrix.py::test_p_c05_c4_clean` (assert L237) | `rust.zlib_compress(bytes(range(256))*8)` != CPython zlib: 308 vs 296 bytes; also `b"\x00"*1024` 23 vs 17, `b"\xff"*1024` 23 vs 17, `b"\x00\xff"*512` 24 vs 18. S2 byte-identity violated. | **OQ-3** zlib backend | **H7** | Test green; `rust.zlib_compress(v) == zlib.compress(v, 6)` for all four vectors (17/17/18/296 bytes) |
| 3 | `tests/test_codec_parity_matrix.py::test_p_c08_c6_1mib` (assert L237) | 1 MiB deterministic vector: Rust zlib stream 4393 vs Python 4396 bytes. Byte-layer only (no signal at 1 MiB, per §2.2). | **OQ-3** zlib backend | **H7** | Test green; both streams 4396 bytes and `==` |
| 4 | `tests/test_codec_parity_matrix.py::test_mc3m_framing_byte_identical` (R8, assert L466) | Repetitive runs (`"x"*60/200`, `"y"*500`) frame differently (57 vs 66 bytes); short/non-repetitive vectors already match. Same miniz-vs-zlib root cause. | **OQ-3** zlib backend | **H7** | Test green against production `MultiChannelEncoder._prepare_data` for every vector |
| 5 | `tests/test_codec_parity_matrix.py::test_mem3_signal_normalization_pinned` (R3, assert L494) | Python–Python half **exact** since H5b (`memdio_rs == BinaryEncoder`, peak 1.0, incl. `"A"`, `"mémoire"`, `"😀"`, `"日本語"`, `"a\0b"`, `"مرحبا"`, `""`). Native leg differs at last ULP: `"A"` idx 9 py `0.0008689024926202853` vs rs `0.0008689024926202298` (Δ 5.55e-17) — numpy `sin` vs Rust libm `sin`. | **OQ-2** signal ULP | **H8** | Test green with `==` (no tolerance); sha256 of float64 signal arrays identical across `memdio_rs` / `BinaryEncoder` / native for ≥3 payloads |
| 6 | `tests/test_loader_pipeline_parity.py::test_framed_bytes_match_golden_for_every_case_and_payload` (assert L310) | Opt-in case `MEMDIO_USE_RUST=1`, body crossing one RS block (`"x"*500`): native frame declares 54-byte body vs pure-Python golden 46-byte body; same `MEM3` magic/version, different zlib stream → body length + CRC fields differ. Golden here is the **live pure-Python oracle** (`_golden_frames`, L180), not the H1 file. RS and CRC layers verified byte-identical; only S2 diverges. | **OQ-3** zlib backend | **H7** | File green: `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py` → 11 passed |

Audit confirmation (h4a-report2 + live re-run): **none of the six reds is caused by
missing H1 goldens, by a missing H5b pin, or by a test bug.** All are real
implementation divergences at exactly two seams: zlib stream bytes (OQ-3, 5 reds)
and sin last-ULP (OQ-2, 1 red). No assertion was weakened; the matrix contains zero
tolerance predicates (official grep exit 1 on the existing Python parity files).

### Opt-out leg (exit criterion 7) — also red

`MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py`
→ **5 failed, 11 passed** (same five matrix reds). The matrix's native fixture
(`require_native`) is independent of the loader opt-in, so criterion 7 stays red
until **both H7 and H8** land; determinism (4 tests) is green in both legs.

---

## 2. Rust side — status at snapshot

- `cargo test --locked --test dsp_parity_and_ecc --test codec_roundtrip --test dsp_roundtrip`
  → **exit 101: lib does not compile** — 16 errors in the in-flight H8 edit of
  `memdio-rs/src/dsp.rs` (`hexadecimal float literal is not supported` ×13,
  `expected at least one digit in exponent`, `E0610` ×2). **Transient H8 work-in-progress,
  not a parity red.** Re-run once H8 reports done.
- `memdio-rs/tests/byte_parity.rs` — **absent** (H2 reassigned in round 4, in flight;
  no report yet). Exit criterion 2 cannot run.
- `memdio-rs/tests/dsp_parity_and_ecc.rs` — tracked, **unmodified**; still carries
  1e-9 tolerance acceptance at **L92/L95** (H5a not landed; see §4).
- `memdio-rs/Cargo.toml` L30 still `flate2 = "1.1.11"` (default rust_backend /
  miniz_oxide 0.9.1). **H7 not landed** (assigned round 3; no report).

---

## 3. Missing H1 goldens — blocks exit criteria, causes zero reds today

Absent: `memdio-rs/tests/gen_parity_goldens.py`, `tests/parity_vectors/codec_vectors.json`,
`memdio-rs/tests/parity_goldens.rs` (owner **H1a**, recycled; no report yet).
Present: `tests/_parity_native.py` (**H1b** landed; locator suite 11 passed).

Why no red today: the matrix asserts exact bytes against the **live production Python
oracle**; `_require_golden_framed` (matrix L204) additionally pins framed bytes **only
when the golden file exists** (missing file = no pin, never a skip; missing pinned
entry once the file exists = failure). The loader golden is a live pure-Python probe.
Determinism's `test_bench_ordering_matches_h1_goldens` pins **inline constants**
(seed `749717997`, cell order, codec order) — green without the file.

What the gap blocks, and who closes it:

| Blocked item | Effect today | Closing chunk | Proof of closure |
|---|---|---|---|
| Exit crit 1 (`gen_parity_goldens.py --check`) | command cannot run (file absent) | **H1a** | `python memdio-rs/tests/gen_parity_goldens.py --check` → exit 0; two generations byte-identical |
| Exit crit 2 (`cargo test --test byte_parity`) | test file absent | **H2** (consumes H1a output via `include!`; TEMPORARY inline table allowed until H1a lands, then must switch) | `(cd memdio-rs && cargo test --locked --test byte_parity)` → exit 0 |
| Exit crit 3 (`test_native_python_byte_parity.py`) | file absent → pytest usage error (exit 4), not a parity result | **H3a** | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` → exit 0 |
| Exit crit 8 (R5 red leg, wheel-less venv) | cannot demonstrate the *native gate* specifically until H3a's file exists | **H3a** (+ H6a workflow already wired) | scratch wheel-less venv run exits non-zero **because `require_native` fails**, recorded beside the green run |
| Matrix golden-pinning leg (`_require_golden_framed`) | dormant (file absent) | **H1a** activates it; **H7** must land first or the pins reproduce the zlib reds | matrix green with goldens present; goldens generated from Python zlib are the authority — never regenerate to make a host pass |
| CI `parity.yml` green leg | runs `test_native_python_byte_parity.py` (absent) → workflow red; the R5 red leg currently "passes" for the **wrong reason** (file-missing usage error, not wheel-missing gate) | **H3a** unblocks; **H7+H8** make it green | crit 13: `gh run list --workflow=parity.yml --limit 1` success, full matrix |

---

## 4. Green-but-noncompliant rows (not red, but block Phase 5 exit) — owner H5a

H5a (P5-G/P5-H, tolerance removal) has **not landed**: both target files are tracked
and unmodified, and no h5a report exists. These tests pass today only because their
acceptance is tolerance-based, which §3.5 and ruling B forbid:

| File | Noncompliant acceptance | Required change (H5a) | Proof of closure |
|---|---|---|---|
| `tests/test_rust_dsp_cross_language.py` (42/42 green) | **L338, L471**: `np.max(np.abs(...)) < 1e-6` signal acceptance; `_PyMC` used as framing authority (L307–357) | Replace with exact recovery both ways (R); keep diff as printed diagnostic; retarget MC3M framing to production `memdio/core/multichannel.py`; `_PyMC` only for DSP | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_rust_dsp_cross_language.py` → exit 0 with no tolerance acceptance and no `_PyMC` framing |
| `memdio-rs/tests/dsp_parity_and_ecc.rs` | **L92**: `assert!(max_diff < 1e-9, ...)`; **L95**: `(rust_peak - 1.0).abs() < 1e-9` | Retire 1e-9 acceptance; diff becomes diagnostic; acceptance = exact recovery + MC3M invariants | `(cd memdio-rs && cargo test --locked --test dsp_parity_and_ecc)` → exit 0; grep shows no tolerance acceptance |

Note: the official crit-9 grep file set does not name these two files, so their
tolerances do not trip that grep — they violate plan §3.5 ("anywhere in the parity
suite") and the H5 chunk contract nonetheless. The matrix's internal guard
(`test_no_numeric_tolerance_predicates`) scans the four parity modules +
`byte_parity.rs` only.

---

## 5. Chunk status board (evidence-based)

| Chunk | Deliverable | State at snapshot | Evidence |
|---|---|---|---|
| H1a | golden generator + 2 generated outputs | **pending/in flight** (recycled) | files absent; no report |
| H1b | `tests/_parity_native.py` | **landed** | locator suite 11 passed (`locator-tests-report.md`) |
| H2 | `memdio-rs/tests/byte_parity.rs` | **in flight** (reassigned round 4) | file absent; no report |
| H3a | `tests/test_native_python_byte_parity.py` | **pending** | file absent; no report |
| H3b | `tests/test_codec_determinism.py` | **landed, green** | 4 passed (`h3b-report.md`, live re-run) |
| H4a | `tests/test_codec_parity_matrix.py` | **landed**; 7 pass / 5 honest red | `h4a-report.md`, `h4a-report2.md`, `h4a-fixes.md` (23:08), live re-run |
| H4b | `tests/test_loader_pipeline_parity.py` | **landed**; 10 pass / 1 honest red | `h4b-report.md`, live re-run |
| H5a | tolerance removal (2 test files) | **not landed** | both files unmodified; 1e-6 / 1e-9 still present (§4) |
| H5b | normalization pin + unconditional ECC | **landed** | `memdio_rs/__init__.py` L227–229, `encoder.py` L185–187, `lib.rs` normalization; crit-11 grep clean (exit 1); Python–Python R3 half exact |
| H6a | `parity.yml` + one `rust.yml` step | **landed** (untracked/new) | YAML present; `git diff rust.yml` = exactly one added `cargo test --locked --test byte_parity` step in rust-test job; CI green blocked by H3a/H7/H8 |
| H6b | `PARITY.md` | **landed, verified** | `h6b-report.md`: 7/7 checks pass |
| H7 | `Cargo.toml` zlib-compatible backend (+Cargo.lock) | **not landed** (round 3) | L30 `flate2 = "1.1.11"` unchanged; no report |
| H8 | shared polynomial sin/cos (`dsp.rs` + `memdio_rs/__init__.py`) | **in flight** (round 4) | `dsp.rs` mtime 23:10:46 with `sincos_poly`; compile broken mid-edit; `__init__.py` still `np.sin` (L225) |
| M1 | `plans/phase5-test-mapping.md` | **in flight** (reassigned round 4) | file absent; no report |

Authorization: ruling **A** (vote v1797096661, `decisions.md` L144–156) authorizes
H7 + H8, full byte parity, **no exception**; if H8 proves infeasible the implementer
must report back before any exception is recorded. Ruling **B** (L127–142) fixes the
predicate style: per-surface exact `==` assertions, zero tolerance.

---

## 6. Closure playbook — ordering and proving commands

Dependency order: **H7 ∥ H8 ∥ H1a ∥ H5a** (file-disjoint) → **H2 / H3a** (consume H1a)
→ wheel rebuild → full suite → CI (H6a already wired). H5a should land before or with
H8 (see risk R3 below).

1. **H7 (closes reds 1–4 and 6, OQ-3).** Pin a zlib-compatible flate2 backend in
   `memdio-rs/Cargo.toml` (zlib-rs or system-zlib feature; investigate which reproduces
   CPython zlib 1.2.12 bytes for C0–C6 at level 6). **Rebuild the wheel** — the Python
   native leg runs the installed `.so`, not the source tree:
   `maturin build --release --interpreter .venv/bin/python` then
   `pip install --force-reinstall --no-deps <wheel>`.
   Prove: matrix → **11 passed, 1 failed** (only R3 remains until H8); loader →
   **11 passed**; direct probes `rust.zlib_compress(v) == zlib.compress(v, 6)` for
   `b"\x00"*1024` (17 B), `bytes(range(256))*8` (296 B), 1 MiB vector (4396 B), and
   `mc3m_encode_py("x"*60) == MultiChannelEncoder()._prepare_data("x"*60)`;
   `(cd memdio-rs && cargo test --locked)` green.
2. **H8 (closes red 5, OQ-2).** One shared range-reduced polynomial sin/cos, identical
   operation order in Rust and Python, no libm/FMA-dependent path. Rebuild wheel.
   Prove: `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py -k test_mem3_signal_normalization_pinned`
   → pass; with H7 also landed the full matrix → **12 passed**; sha256 of the float64
   signal arrays equal across all three encoders for ≥3 payloads (paste both hashes);
   `(cd memdio-rs && cargo test --locked)` green.
3. **H1a (goldens).** Prove: `python memdio-rs/tests/gen_parity_goldens.py --check` →
   exit 0; two consecutive generations byte-identical; metadata records
   `zlib_version`/`python_version`/`platform`. Generate **after H7** (or from the
   production Python oracle, which is zlib-authoritative either way); the matrix's
   `_require_golden_framed` leg then activates and must be green.
4. **H2.** Prove: `(cd memdio-rs && cargo test --locked --test byte_parity)` → exit 0
   (crit 2); if a TEMPORARY inline table was used, switch to `include!` of
   `parity_goldens.rs` once H1a lands and re-prove.
5. **H3a.** Prove: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py`
   → exit 0 (crit 3), including `test_ecc_reedsolo_equals_handrolled` and the R1
   authority guard; scratch wheel-less venv run exits non-zero via `require_native`
   (crit 8). This also makes `parity.yml`'s green leg and R5 red leg meaningful.
6. **H5a.** Prove: `cargo test --locked --test dsp_parity_and_ecc` exit 0 with
   exact-recovery acceptance; `pytest -q tests/test_rust_dsp_cross_language.py` exit 0
   with no 1e-6 acceptance and no `_PyMC` framing; tolerance greps clean.
7. **Exit sweep (after all land + wheel rebuild).** Run criteria 1–16 of
   `plans/phase5-rust-parity-plan.md` §5 / `exit-criteria-checklist.md`; the red
   inventory is closed when criteria 4, 6, 7 show **0 failed** and criteria 1, 2, 3,
   8, 9, 13 pass. Crit 12 needs `cargo clippy/machete/deny` installed locally (noted
   absent in the checklist toolchain note); crit 14 consumes the frozen Phase 4
   fixture; crit 13/remote items are CI/ops steps, not local reds.

---

## 7. Risks / watch items (QA findings, no action taken)

- **R1 — H8 file-ownership gap (escalate to supervisor).** Round-4 H8 owns only
  `memdio-rs/src/dsp.rs` and `memdio_rs/__init__.py`, but `memdio/core/encoder.py`
  **also synthesizes with `np.sin`** (L182; normalization L185–187) and is the
  ruling-B authority. R3 asserts `memdio_rs == BinaryEncoder == native`. If only
  `memdio_rs` switches to the polynomial, the currently-exact Python–Python half
  **regresses to red**. H8 must cover `encoder.py` synthesis too (or delegate both
  Python paths to one helper); otherwise the worker must STOP and report the obstacle
  per its task text. `encoder.py` L54 also uses `np.sin` (check whether it is a
  synthesis path in scope).
- **R2 — wheel staleness.** Every H7/H8 proof against the native leg requires a wheel
  rebuild + force-reinstall; a Cargo.toml-only or source-only change cannot turn the
  Python reds green. The installed wheel (22:56) predates H8.
- **R3 — H5a/H8 ordering.** `dsp_parity_and_ecc.rs` L92 accepts `max_diff < 1e-9`
  against a libm-based reference. After H8 replaces Rust sin with a polynomial, that
  tolerance could trip before H5a retires it. Land H5a before or with H8, or re-prove
  the Rust DSP test immediately after H8.
- **R4 — CI red leg false-pass.** Until H3a lands, `parity.yml`'s R5 leg exits non-zero
  because the test file is missing (pytest usage error), not because the native gate
  tripped. Do not record crit 8 evidence before H3a exists.
- **R5 — H2 temporary goldens.** Any inline TEMPORARY golden table generated from the
  *current Rust codec* would bake in the OQ-3-divergent zlib bytes; it must be replaced
  by H1a's Python-zlib-generated `parity_goldens.rs`, never regenerated to make a host
  pass (plan §3.4).
- **R6 — duplicate artifact.** Untracked `tests/test_check_relative_links 2.py` exists
  (copy artifact); outside the parity suite, noted for hygiene only.

---

## 8. Evidence (real outputs, this snapshot)

```text
$ MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q --no-header -rf \
    tests/test_codec_parity_matrix.py tests/test_codec_determinism.py \
    tests/test_loader_pipeline_parity.py tests/test_parity_native_locator.py \
    tests/test_rust_dsp_cross_language.py            # 23:11:13
FAILED tests/test_codec_parity_matrix.py::test_p_c03_c2_block_aligned
FAILED tests/test_codec_parity_matrix.py::test_p_c05_c4_clean
FAILED tests/test_codec_parity_matrix.py::test_p_c08_c6_1mib
FAILED tests/test_codec_parity_matrix.py::test_mc3m_framing_byte_identical
FAILED tests/test_codec_parity_matrix.py::test_mem3_signal_normalization_pinned
FAILED tests/test_loader_pipeline_parity.py::test_framed_bytes_match_golden_for_every_case_and_payload
6 failed, 74 passed in 15.74s   (exit 1)

$ MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q \
    tests/test_codec_parity_matrix.py tests/test_codec_determinism.py
5 failed, 11 passed in 1.52s    (same five matrix reds; exit 1)

$ (cd memdio-rs && cargo test --locked --test dsp_parity_and_ecc \
    --test codec_roundtrip --test dsp_roundtrip)     # 23:11:48
error: hexadecimal float literal is not supported   (×13, in-flight H8 dsp.rs)
error[E0610]: `{integer}` is a primitive type ...   (×2)
error: could not compile `memdio-rs` (lib) due to 16 previous errors  (exit 101)

$ grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py \
    tests/test_codec_parity_matrix.py tests/test_codec_determinism.py
(no output; exit 1 — clean)

$ grep -nE 'max_diff *<|1e-[0-9]' memdio-rs/tests/dsp_parity_and_ecc.rs
92:        assert!(max_diff < 1e-9, ...);
95:        assert!((rust_peak - 1.0).abs() < 1e-9);

$ grep -nE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_rust_dsp_cross_language.py
338:    assert np.max(np.abs(py_sig - rust_sig)) < 1e-6, ...
471:    assert np.max(np.abs(...)) < 1e-6 ...   (L237 1e-10 is a divide guard, not acceptance)

$ grep -n 'except ImportError' memdio/core/encoder.py      → exit 1 (crit 11 clean)
$ grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v DSP
                                                           → exit 1 (crit 10 clean)
$ ls tests/parity_vectors/                                 → No such file or directory
$ ls memdio-rs/tests/  → _dbg2.rs _rs_ref.rs codec_roundtrip.rs dsp_parity_and_ecc.rs dsp_roundtrip.rs
                       (no byte_parity.rs, no gen_parity_goldens.py, no parity_goldens.rs)
$ grep -n flate2 memdio-rs/Cargo.toml  → 30:flate2 = "1.1.11"
$ .venv/bin/python -c "import sys,zlib; print(sys.version.split()[0], zlib.ZLIB_VERSION)"
3.14.6 1.2.12
```

Per-file pass counts (main leg): matrix 7/12, determinism 4/4, loader 10/11,
locator 11/11, cross-language 42/42.

**Bottom line:** 6 live reds (5 × OQ-3 → H7, 1 × OQ-2 → H8), the opt-out leg red for
the same five, Rust parity unmeasurable mid-H8, H1 goldens absent (zero reds caused,
criteria 1/2/3/8 + CI blocked via H1a/H2/H3a), and H5a's tolerance removal still
pending on two green-but-noncompliant files. No source was changed by this QA pass.