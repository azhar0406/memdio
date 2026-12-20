# WORK — P5-C1 input hashes and facts verification (s26)

**Task:** verify the input hashes and facts in `plans/work-p5-c1-inputs-fix-s25.md` against live files.

**Mode:** READ-ONLY. Only this report file was written. No source, test, plan, decision or evidence
file was edited; no Git-mutating command; no benchmark. Read-only commands used: `sha256sum`/
`hashlib`, `stat`, `git status`/`git ls-files`, interpreter/version queries, module introspection with
`PYTHONDONTWRITEBYTECODE=1`, and `gen_parity_goldens.py --check`.

**Capture:** 2026-12-17T13:30:50Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`) — matches the fix report's capture.

## Verdict

**All 11 manifest hashes, all sizes and mtimes, and every checkable fact reproduce exactly. No
defect found.** The report's comparison-semantics and cross-environment claims are confirmed by the
live source and JSON metadata.

## 1. Hash manifest (§9, §2, §3, §5) — 11/11 exact

Each path below was hashed from its live bytes (`hashlib.sha256`) and compared with the value in
`work-p5-c1-inputs-fix-s25.md`; size was compared with `stat`.

| File | Hash | Size | Result |
|---|---|---|---|
| `memdio-rs/tests/gen_parity_goldens.py` | `7234676bb8cb10adec0875c40142ac63d9a2ad8537c7536cf47220143751f57a` | 24,047 B | MATCH |
| `memdio_rs/__init__.py` | `3ba5d3b04489751adc3448d76279abbd90683f6e4f54508e8cc08d746c8e0fdd` | 12,748 B | MATCH |
| `memdio/core/encoder.py` | `d55326501666599d5b5c3b6ca9618853fcda0ac736c58f44202e76d33cdeaa40` | 11,060 B | MATCH |
| `memdio/core/multichannel.py` | `53db61781c29a0e3b1d8e3446208e625a358e7cba7b1cfbba4d91bc1e70e1ce4` | 13,153 B | MATCH |
| `memdio/core/ecc.py` | `a13ee10e4420dee1574505d7ffc2ea91ee698a92ef3fabc3e553cdf0f07bcddf` | 824 B | MATCH |
| `memdio/__init__.py` | `3ebbb4065141012142168ecc70776886d2a452d80c3c3c1b19fc94665136fd5c` | 21 B | MATCH |
| `memdio/core/__init__.py` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 0 B | MATCH |
| `.venv/lib/python3.11/site-packages/reedsolo.py` | `8cafe0cec313c70801f5086c66c07f760011688b691c5fd732ace03926f8e4e4` | 70,992 B | MATCH |
| `tests/parity_vectors/codec_vectors.json` | `16a46764360f0229971e22d0fa2b9181fd0ac833e44489b04c461bc67e251ef1` | 2,272,381 B | MATCH |
| `tests/parity_vectors/signals.bin` | `3c2ad100d35d050d209950c3bd38bcd8dd99535bc742a2a4529fb8218e82d1b1` | 829,440 B | MATCH |
| `memdio-rs/tests/parity_goldens.rs` | `ada1c0a5e259b69e21d592005ac17c3524ee43f835c74bd9411cbcbb7823f962` | 324,897 B | MATCH |

All ten repo paths are **git-tracked and clean** (`git status --porcelain -- <path>` empty); the
venv `reedsolo.py` is outside version control, as expected. Scoped `git status` for
`memdio memdio_rs memdio-rs/tests tests/parity_vectors` shows no changes.

**mtimes** match exactly: generator `2026-12-16T18:55:22Z`; `codec_vectors.json` and `signals.bin`
`2026-12-16T12:49:58Z`; `parity_goldens.rs` `2026-12-16T12:49:57Z`.

## 2. Runtime/tooling inputs (§4) — verified

| Input | Report | Live |
|---|---|---|
| Python | 3.11.2 (`.venv/bin/python`) | `3.11.2` |
| NumPy | 2.4.6 | `2.4.6` |
| zlib | 1.2.13 | `1.2.13` (`zlib.ZLIB_VERSION`) |
| rustfmt | 1.11.0-stable, `/root/.cargo/bin/rustfmt` | `rustfmt 1.11.0-stable (20ddd01716 2026-11-25)` at that path |
| system `python3` | fails with `ModuleNotFoundError: No module named 'numpy'` | confirmed (exact message) |
| Host | Debian GNU/Linux 12, x86_64 | consistent with prior captures |

## 3. Generator facts (§2) and module set (§3) — verified

- Embedded constants: `C2_LENGTHS = (222,223,224,255,446,669)` (`:102`), `C2_SEED_BASE = 20_000`
  (`:103`), `_fixed_bytes` = `random.Random(seed).randbytes(length)` (`:79,85`), C5 unicode set has
  **7** texts (`:132–140`), C6 is `bytes(((i*31+7)&0xFF) for i in range(1<<20))` (`:88–89`).
- Bench: `BENCH_GATE_BYTES = b'{"gate":"phase5","version":1}\n'` (`:144`), `bench_seed` = first 8
  hex chars of sha256 (`:148–150`), `BENCH_CELLS = ["mac","agent37","local"]` (`:145`) with
  Fisher–Yates `bench_order` (`:153–158`).
- Live golden counts: **46** vectors, **2** signal refs (C1_B00, C1_BFF), **4** bench keys
  (`bench_gate_hex`, `bench_seed`, `bench_order`, `codec_order`).
- Introspection with the report's exact `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python` command listed
  exactly the **6** repo modules at the documented paths, and `memdio_rs_native` was **not** loaded.

## 4. Comparison semantics and metadata (§5, §6, RC1) — verified

- `stable_document()` (`:457–469`) retains `vectors`, `signal_refs`, `bench` and the three metadata
  keys `generator`, `signal_sidecar`, `signals_sha256`; it excludes only host-dependent provenance.
- `check()` compares `stable_document(want_json) != stable_document(got_json)` (`:591`), uses
  normalized Rust tokens (`:596`), and byte-exact `sidecar.data != SIGNALS_BIN.read_bytes()`
  (`:603–604`). The report's "metadata block is not wholly excluded" correction is correct.
- Recorded metadata (`codec_vectors.json:21–28`): `platform =
  macOS-27.2.1-arm64-arm-64bit-Mach-O` (`:23`, matching the report's corrected literal),
  `python_version = 3.14.6 (…)`, `zlib_version = 1.2.12`, `signals_sha256 = 3c2ad100…` (`:26`) —
  equal to the live `signals.bin` hash. The differing host keys are outside the projection, so the
  report's scoped cross-environment claim is supported, not a general version-independence claim.

## 5. Provenance and live behaviour (§6, §7) — verified

- **Snapshot identity:** all ten repo files above are byte-identical to their copies under
  `phase5-results/source-snapshot-final-s24/tree/`. The snapshot metadata (`README.md:8`,
  `git-info.txt:1`, `manifest.json:6`) gives `captured_at_utc: 2026-12-17T07:51:12Z` and HEAD
  `64fae9be3e4e729893fcbe87dc66d3e42e71062e`, as reported.
- **Live check:** `.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check` printed
  `--check OK: no drift`, empty stderr, exit **0** at this capture. The two session-25 runs at
  11:40:40Z/11:40:41Z are recorded in `plans/work-p5-c1-golden-check-s25.md:5,27–28`.
- **Not an input:** `tests/test_codec_parity_matrix.py` hashes to `32f66104…` (matching the cited
  prefix) and does not appear in the live module set; no snapshot/plan/docs/`.so` file is loaded on
  the `--check` path. Criterion 1 is local-only (`plans/phase5-exit-criteria.md:5`).

## 6. Scope

This verification confirms identity and reproducibility at a single HEAD; it did not regenerate the
goldens, write bytecode (`PYTHONDONTWRITEBYTECODE=1` throughout), run benchmarks, or establish
general cross-version determinism beyond what the report itself claims. No fix was applied — the
fix report was read-only and needed none.

## 7. Files

| Path | Status |
|---|---|
| `plans/work-p5-c1-inputs-facts-s26.md` | created (this report) |

No scratch file inside the repo was created; no Git state changed (the only tracked modification
observed is the pre-existing `M status.md`).
