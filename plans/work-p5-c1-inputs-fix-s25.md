# WORK — P5 Criterion 1 golden input inventory, FIX (session 25, read-only)

**Task:** apply the two required changes in `plans/review-work-p5-c1-inputs-s25.md`
(CHANGES_REQUESTED) to `plans/work-p5-c1-inputs-s25.md`; this file is the revised report and
supersedes the original where they differ.
**Mode:** READ-ONLY. Only this file was written. No source, test, plan, decision or evidence file
was edited; no Git mutation; no benchmark. Read-only runs performed for this fix:
`gen_parity_goldens.py --check` (prints and reads only), import-introspection with
`PYTHONDONTWRITEBYTECODE=1`, hashes/sizes, and a scoped `git status`.
**When:** 2026-12-17T13:03–13:04Z.
**Repo / branch / HEAD:** `/home/node/work/memdio`, `phase5-parity`,
**`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`)**.
**Criterion 1 definition:** `plans/phase5-exit-criteria.md:5` —
`python memdio-rs/tests/gen_parity_goldens.py --check` exits 0. **Local-only.**

## 0. Review changes applied

| Review RC | Correction in this fix | Where |
|---|---|---|
| **RC1 — comparison semantics / cross-version explanation / platform literal** | Replaced the claim that the whole `metadata` block is excluded with the actual `stable_document()` projection: `vectors`, `signal_refs`, `bench`, and the retained metadata keys `generator`, `signal_sidecar`, `signals_sha256`; only the host-dependent keys `platform`, `python_version`, `zlib_version` are excluded (`memdio-rs/tests/gen_parity_goldens.py:457–469,591`). Replaced the general "version-independent" explanation with the scoped finding that the live Debian/Python 3.11.2/NumPy 2.4.6/zlib 1.2.13 environment agrees with the recorded macOS/Python 3.14.6/zlib 1.2.12 generated stable projection, which does not by itself establish general version-independence. Corrected the recorded `platform` literal to the exact live JSON value `macOS-27.2.1-arm64-arm-64bit-Mach-O` (`tests/parity_vectors/codec_vectors.json:23`). | §5, §6 |
| **RC2 — import-introspection reproduction command** | Changed the command from system `python3` to `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python`, the interpreter used for the successful introspection and check. Noted that system `python3` fails here with `ModuleNotFoundError: No module named 'numpy'`. | §8 |

**Verification note on the platform literal:** the live JSON at
`tests/parity_vectors/codec_vectors.json:23` reads
`"platform": "macOS-27.2.1-arm64-arm-64bit-Mach-O"` at fix capture; the review's quoted
`macOS-27.2.1-arm-64bit-Mach-O` omits the `arm64-` component. The exact live string is used here
and both point away from the original erroneous `macOS-27.2.1-arm64`.

---

## 1. What "input" means for criterion 1

`gen_parity_goldens.py --check` (a) rebuilds every golden **in memory** from the reference Python
implementation, and (b) compares the result with the three checked-in golden artifacts. Therefore
the true inputs are:

1. the generator script itself (vector payload formulas, seeds, embedded corpus, rendering rules);
2. the Python implementation modules it imports at run time;
3. ambient runtime determinism inputs: Python version, NumPy, zlib and rustfmt;
4. the three checked-in goldens are the **comparison targets** (they are also inputs in the sense
   that drift is detected against them).

All paths below are relative to the repo root, `sha256` as measured live at `e1b9066` and
re-verified for this fix.

## 2. Generator (input #1)

| File | sha256 | Size | mtime | git |
|---|---|---:|---|---|
| `memdio-rs/tests/gen_parity_goldens.py` | `7234676bb8cb10adec0875c40142ac63d9a2ad8537c7536cf47220143751f57a` | 24,047 B | 2026-12-16T18:55:22Z | tracked, clean |

Embedded fixed inputs inside it (no external data files):

- `TEXT_VECTORS` / `BYTE_VECTORS` literals, `C2_LENGTHS = (222,223,224,255,446,669)`,
  `C2_SEED_BASE = 20_000`, MC3M text corpus, C3 fixed seed, C4 corruption/malformed key sets,
  C5 unicode set (7 texts), C6 1 MiB formula `(i*31+7)&0xFF`.
- `_fixed_bytes(length, seed)` = `random.Random(seed).randbytes(length)` — deterministic, never
  `os.urandom`.
- Bench goldens: `bench_gate_hex` fixed bytes `b'{"gate":"phase5","version":1}\n'`, `bench_seed`
  = first 8 hex chars of its sha256, `bench_order` = deterministic Fisher–Yates over
  `["mac","agent37","local"]`, `codec_order` per round.
- Output counts: **46 vectors** (C0–C6), **2 signal refs** (C1_B00, C1_BFF), 4 bench keys.

## 3. Reference implementation modules imported (input #2)

Measured by executing the generator module under `PYTHONDONTWRITEBYTECODE=1` with
`.venv/bin/python` and listing every loaded module under the repo root: **6 repo modules** are
imported (no native extension — `memdio_rs_native` is not loaded on this path, so the golden codec
is the pure-Python fallback). Live re-check at fix capture: `native_loaded=False`, `repo_modules=6`.

| File | sha256 | Size | Role |
|---|---|---:|---|
| `memdio_rs/__init__.py` | `3ba5d3b04489751adc3448d76279abbd90683f6e4f54508e8cc08d746c8e0fdd` | 12,748 B | codec used to build vectors (`ecc_encode`/`encode`/signals), pure Python |
| `memdio/core/encoder.py` | `d55326501666599d5b5c3b6ca9618853fcda0ac736c58f44202e76d33cdeaa40` | 11,060 B | header/zlib framing constants + encoder |
| `memdio/core/multichannel.py` | `53db61781c29a0e3b1d8e3446208e625a358e7cba7b1cfbba4d91bc1e70e1ce4` | 13,153 B | MC3M framing and signal generation |
| `memdio/core/ecc.py` | `a13ee10e4420dee1574505d7ffc2ea91ee698a92ef3fabc3e553cdf0f07bcddf` | 824 B | Reed–Solomon ECC wrapper |
| `memdio/__init__.py` | `3ebbb4065141012142168ecc70776886d2a452d80c3c3c1b19fc94665136fd5c` | 21 B | package marker |
| `memdio/core/__init__.py` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 0 B | package marker (empty file) |

All six are git-tracked and clean; scoped `git status` is empty at fix capture.

## 4. Runtime/tooling inputs (input #3)

| Input | Live value | Why it matters |
|---|---|---|
| Python | 3.11.2 (`.venv/bin/python`) | `random.Random.randbytes`, `json` key ordering, struct packing |
| NumPy | 2.4.6 (`.venv/.../numpy`) | signal normalization math in `memdio_rs`/`multichannel` |
| zlib | 1.2.13 (linked into CPython) | compressed bytes embedded in vectors |
| `reedsolo.py` (vendored in venv) | `8cafe0cec313c70801f5086c66c07f760011688b691c5fd732ace03926f8e4e4` (70,992 B) | RS encode parity symbols |
| `rustfmt` | 1.11.0-stable (`/root/.cargo/bin/rustfmt`) | renders `parity_goldens.rs`; comparison is **token-normalized**, so formatting-only changes cannot cause drift |
| Host | Debian GNU/Linux 12, x86_64 | not part of the stable comparison projection; `metadata.platform` is one of the excluded host-dependent keys |

## 5. Comparison targets — the checked-in goldens (input #4)

| File | sha256 | Size | mtime | git |
|---|---|---:|---|---|
| `tests/parity_vectors/codec_vectors.json` | `16a46764360f0229971e22d0fa2b9181fd0ac833e44489b04c461bc67e251ef1` | 2,272,381 B | 2026-12-16T12:49:58Z | tracked, clean |
| `tests/parity_vectors/signals.bin` | `3c2ad100d35d050d209950c3bd38bcd8dd99535bc742a2a4529fb8218e82d1b1` | 829,440 B | 2026-12-16T12:49:58Z | tracked, clean |
| `memdio-rs/tests/parity_goldens.rs` | `ada1c0a5e259b69e21d592005ac17c3524ee43f835c74bd9411cbcbb7823f962` | 324,897 B | 2026-12-16T12:49:57Z | tracked, clean |

**Comparison semantics** (from `check()` at `gen_parity_goldens.py:578–614` and
`stable_document()` at `:457–469`):

- `codec_vectors.json` → regenerated document and checked-in document are both projected through
  `stable_document()` and compared for equality (`:591`). The projection retains `vectors`,
  `signal_refs`, `bench`, **and a subset of `metadata`**: the keys `generator`, `signal_sidecar`,
  `signals_sha256` are kept when present. Only the host-dependent provenance keys `platform`,
  `python_version`, `zlib_version` are excluded; the whole `metadata` block is **not** excluded.
- `signals.bin` → byte-exact comparison with the in-memory sidecar (`:603–606`).
- `parity_goldens.rs` → normalized Rust token comparison via `rust_tokens()` (`:594–602`).

**Recorded metadata** (`tests/parity_vectors/codec_vectors.json:16–25`) records the **original
generation host**: `platform = macOS-27.2.1-arm64-arm-64bit-Mach-O` (`:23`; exact live string),
`python_version = 3.14.6 (main, Jun 10 2026, 10:03:53) [Clang 21.0.0 …]`,
`zlib_version = 1.2.12`, `signals_sha256 = 3c2ad100…` (matches `signals.bin`). Only the retained
metadata keys (`generator`, `signal_sidecar`, `signals_sha256`) participate in the comparison;
the differing host-dependent keys (`platform`, `python_version`, `zlib_version`) do not.

## 6. Provenance / stability checks

- **Snapshot identity:** every file in §2, §3 and §5 is byte-identical to its copy under
  `phase5-results/source-snapshot-final-s24/tree/` (snapshot captured 2026-12-17T07:51:12Z at
  HEAD `64fae9b`). The input set has therefore not changed since the frozen snapshot, and
  `git status` for `memdio memdio_rs memdio-rs/tests tests/parity_vectors` is empty at fix capture.
- **Live behaviour:** `gen_parity_goldens.py --check` was run twice in session 25 at `e1b9066`
  (`plans/work-p5-c1-golden-check-s25.md`): 2026-12-17T11:40:40Z and 11:40:41Z, both
  `--check OK: no drift`, exit 0, 21-byte output; golden hashes were unchanged before/after.
  Re-run for this fix at `e1b9066`: `--check OK: no drift`, exit 0; scoped `git status` remained
  empty.
- **Cross-environment agreement (scope of the live result):** the committed goldens record
  generation on macOS Python 3.14.6 / zlib 1.2.12, while the live `--check` regenerates on Debian
  Python 3.11.2 / zlib 1.2.13 / NumPy 2.4.6. The live check succeeds because the regenerated
  stable projection — `vectors`, `signal_refs`, `bench`, and the retained metadata keys
  `generator`, `signal_sidecar`, `signals_sha256` — matches the checked-in projection, with the
  host-dependent keys `platform`, `python_version`, `zlib_version` excluded from comparison. This
  shows that **this particular Debian/Python/NumPy/zlib environment agrees with the checked-in
  stable content generated on the recorded macOS environment**; it does not, by itself, establish
  general version-independence across arbitrary Python/NumPy/zlib versions.

## 7. Deliberately *not* inputs

- `tests/test_codec_parity_matrix.py` (`32f66104…`) mirrors the same payload derivations per its
  docstring but is **not imported** by the generator; it is a consumer, not an input.
- Snapshot trees, `phase5-results/*`, `plans/*`, docs and `.so` binaries are never read by
  `--check`.
- The native extension is not on the golden path (pure-Python codec only).

## 8. Reproduce (read-only)

Run from the repo root. Use `.venv/bin/python` for the introspection and check; system `python3`
fails here with `ModuleNotFoundError: No module named 'numpy'`. Keep `PYTHONDONTWRITEBYTECODE=1`
on the introspection command so no bytecode is written.

```bash
cd /home/node/work/memdio
sha256sum memdio-rs/tests/gen_parity_goldens.py memdio_rs/__init__.py memdio/core/{encoder,multichannel,ecc}.py
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -c "import importlib.util,sys,pathlib; p=pathlib.Path('memdio-rs/tests/gen_parity_goldens.py').resolve(); s=importlib.util.spec_from_file_location('g',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); print(sorted({x.__file__ for x in sys.modules.values() if getattr(x,'__file__',None) and '/home/node/work/memdio/memdio' in x.__file__}))"
sha256sum tests/parity_vectors/codec_vectors.json tests/parity_vectors/signals.bin memdio-rs/tests/parity_goldens.rs
.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check
```

## 9. Summary table (copy-ready manifest)

```text
7234676bb8cb10adec0875c40142ac63d9a2ad8537c7536cf47220143751f57a  memdio-rs/tests/gen_parity_goldens.py
3ba5d3b04489751adc3448d76279abbd90683f6e4f54508e8cc08d746c8e0fdd  memdio_rs/__init__.py
d55326501666599d5b5c3b6ca9618853fcda0ac736c58f44202e76d33cdeaa40  memdio/core/encoder.py
53db61781c29a0e3b1d8e3446208e625a358e7cba7b1cfbba4d91bc1e70e1ce4  memdio/core/multichannel.py
a13ee10e4420dee1574505d7ffc2ea91ee698a92ef3fabc3e553cdf0f07bcddf  memdio/core/ecc.py
3ebbb4065141012142168ecc70776886d2a452d80c3c3c1b19fc94665136fd5c  memdio/__init__.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  memdio/core/__init__.py
8cafe0cec313c70801f5086c66c07f760011688b691c5fd732ace03926f8e4e4  .venv/lib/python3.11/site-packages/reedsolo.py
16a46764360f0229971e22d0fa2b9181fd0ac833e44489b04c461bc67e251ef1  tests/parity_vectors/codec_vectors.json
3c2ad100d35d050d209950c3bd38bcd8dd99535bc742a2a4529fb8218e82d1b1  tests/parity_vectors/signals.bin
ada1c0a5e259b69e21d592005ac17c3524ee43f835c74bd9411cbcbb7823f962  memdio-rs/tests/parity_goldens.rs
```

## 10. Files

| Path | Status |
|---|---|
| `plans/work-p5-c1-inputs-fix-s25.md` | created — revised report (this file) |
| `plans/work-p5-c1-inputs-s25.md` | read-only original; superseded where it differs |
| `plans/review-work-p5-c1-inputs-s25.md` | read-only review (CHANGES_REQUESTED) |

*Read-only fix. No source, test, plan, decision or evidence file was edited; no Git mutation;
no benchmark.*
