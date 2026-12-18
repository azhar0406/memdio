# README Final-State Verification (s27)

**Mode:** read-only / planning only. Only this file is written. No source, plan, doc,
decision, evidence or fixture edit; no Git mutation; no build/validator run.

**Capture:** 2026-12-18 · root `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066`.

**Reviewed against:**
- `memdio-rs/README.md` (current working tree diff vs HEAD)
- `plans/work-p5-c16-d5-readme-fix-s27.md` (the README fix plan)
- `plans/work-p5-c16-d5-export-scope-fix-s27.md` (s27 export-scope report, exists, 6092 B)
- `review-work-p5-c16-d5-readme-fix-s27.md` (CHANGES_REQUESTED; required changes 1–2)

## Hashes

| Reference | SHA-256 of `memdio-rs/README.md` |
|---|---|
| HEAD (`git show HEAD:…`) | `fbf6e9ee8eac2390bfd0f226dd2892fc83473f70eb5df6ad831d1d9014449896` |
| working tree (current) | `2f99c7adf722d2f0b97b7f249490cfe73948ded58b11a87873b2c6e218d284c8` |
| `git diff --check` | **clean** (`rc=0`) — no whitespace errors |

## Verdict: FINAL STATE CORRECT

Every review requirement on the README is satisfied by the live README.

### 1. Wheel filename `memdio_rs-*.whl` restored — CONFIRMED
Live `README.md:41`:
```
maturin build --release        # produces target/wheels/memdio_rs-*.whl
                               # (wheel name derives from [package] name = "memdio-rs";
                               # the import module is memdio_rs_native via [lib] name)
```
- No stray `memdio_rs_native-*.whl` anywhere in the README (grep → none).
- Authoritative mapping (`memdio-rs/Cargo.toml`): `[package] name = "memdio-rs"` (line 2 →
  distribution/wheel name) vs `[lib] name = "memdio_rs_native"` (line 14 → import module).
  `#[pymodule]` body is `fn memdio_rs_native` (`lib.rs:686-687`). Confirmed the wheel glob is
  `memdio_rs-*.whl` and the module is `memdio_rs_native`.

### 2. Module name `memdio_rs_native` correct — CONFIRMED
Live `README.md:11-15`:
```
Exposes a PyO3 module named `memdio_rs_native` (the `[lib] name` in `memdio-rs/Cargo.toml`;
renamed from `memdio_rs` so the extension can never shadow the Python package below).
```
Matches `Cargo.toml:14` (`name = "memdio_rs_native"`) and `lib.rs:687` (`#[pymodule] fn
memdio_rs_native`).

### 3. Fallback-subset wording — CONFIRMED
Live `README.md:39-41` states the Python fallback mirrors only the subset that `memdio_rs/_loader.py`
binds: `zlib_compress`/`zlib_decompress`, `ecc_encode`/`ecc_decode`, `crc32`, `encode`/`decode`,
`extension_version`, `header_magic`, `HEADER_MAGIC`, `HEADER_SIZE`, `SAMPLE_RATE`, `SEGMENT_LENGTH`.
Cross-checked against `_loader.py:61-74` import list — **all 13 names match exactly**. The false
"same public API" equality claim is removed.

### 4. Rationale accurate — CONFIRMED
- Wheel name: "derives from `[package] name`"; import module: "via `[lib] name`" — matches
  `Cargo.toml:2,14`.
- Shadowing rationale: "so the extension can never shadow the Python package below" — matches
  `_loader.py:51-57` ("Keeping them in separate namespaces means a native install can never
  clobber or shadow the fallback").
- Superset claim: README lists native-only additions (`mc3m_*`, `dsp_*`,
  `encode_to_signal_py`/`decode_from_signal_py`, `MultiChannelEncoder`, `MC3M_*`/`DSP_*` constants,
  `*_py` aliases) — matches the `#[pymodule]` body (`lib.rs:686-726+`, e.g. `mc3m_encode_py`,
  `dsp_decode_py`, `MultiChannelEncoder`, `DSP_SAMPLE_RATE`).

## Provenance note (expected, not a defect)
The HEAD README (`fbf6e9ee…`) reproduces the fix plan's **before** hash exactly. The fix plan's
quoted diff originally changed the wheel line to `memdio_rs_native-*.whl` (`work-p5-c16-d5-readme-fix-s27.md:73-74`); that is the error the review's required change #1 caught. The live README keeps `memdio_rs-*.whl` and adds the corrected package-vs-lib rationale, so its sha (`2f99c7ad…`) does **not** reproduce the fix plan's claimed "after" hash (`f5c67967…`, which reflected the erroneous `memdio_rs_native-*.whl`). The live README is the corrected state the review demanded.

## Scope
- Review required change #1 (README wheel filename + rationale): **satisfied by live README.**
- Review required change #2 (interpreter-distinguished export-scope env claim): concerns
  `plans/work-p5-c16-d5-export-scope-s27.md`, **not** the README — out of scope for this
  verification.
- No changes made; no Git mutation; no build/run.
