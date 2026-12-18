# Review — P5 C16 D5 export-scope fix (s27)

**Verdict: APPROVED**

Reviewed `plans/work-p5-c16-d5-export-scope-fix-s27.md` against live probes at HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (branch `phase5-parity`, uncommitted tree). Read-only review; only this file written. Cross-checked against `plans/work-p5-c16-d5-export-scope-final-verify-s27.md`, `decisions.md` (D5-h ruling) and `plans/review-work-p5-c16-d5-readme-fix2-s27.md`.

## 1. README fix2 (review item 1) — confirmed

- Wheel name derives from `[package] name = "memdio-rs"` (`memdio-rs/Cargo.toml:2`); `[lib] name = "memdio_rs_native"` (`:13-15`); `#[pymodule] fn memdio_rs_native` (`memdio-rs/src/lib.rs:686-687`). OK
- `memdio-rs/README.md:41` reads `maturin build --release        # produces target/wheels/memdio_rs-*.whl`, byte-identical to `git show HEAD:memdio-rs/README.md:33`. OK
- Live dist-info `.venv/lib/python3.11/site-packages/memdio_rs-0.1.0.dist-info/`: `Name: memdio-rs`, `Version: 0.1.0`, `WHEEL Generator: maturin (1.16.0)`, `Tag: cp311-cp311-linux_x86_64`. OK
- CI installs `memdio_rs-*.whl`: `.github/workflows/rust.yml:128,149,192`, `.github/workflows/parity.yml:89`. OK
- `plans/phase3-linux-targets.md:30-31,158-160` names `memdio_rs-0.1.0-…whl` with a `memdio_rs_native/` payload. OK
- Live README sha256 `2f99c7adf722d2f0b97b7f249490cfe73948ded58b11a87873b2c6e218d284c8`, 79 newline-terminated lines; HEAD blob `bdb86eb…` sha256 `fbf6e9ee…9896`. Both match the report's table (`:47-51`). `git diff --check memdio-rs/README.md` is clean. OK
- Diff contains exactly the module-name correction (`README:12-14`), the superset/loader-subset wording (`:19-26`) and the +2 rationale lines (`:42-43`); line 41 unchanged vs HEAD. OK

## 2. Environment-claim correction (review item 2) — confirmed

- System `/usr/bin/python3`: `importlib.util.find_spec("memdio_rs_native")` → `None`. OK (matches `plans/work-p5-d5-env-probe-s27.md` §1 "System")
- `.venv/bin/python`: `ModuleSpec(origin='…/.venv/lib/python3.11/site-packages/memdio_rs_native/__init__.py')`. OK (probe doc §1 "Venv")
- Installed artifact `.venv/…/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` exists. OK
- SHA-256 of installed `.so` and `memdio-rs/target/debug/libmemdio_rs_native.so` both `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`. OK
- So `plans/work-p5-c16-d5-export-scope-s27.md:115-117,202-204` ("not installed on this host") is indeed wrong for the venv; the fix's per-interpreter correction is accurate. OK

## 3. D5 classification unchanged (against decisions.md D5-h) — confirmed

- `decisions.md:234-244` records the ruling: "D5-h: harness-only internal surface" (6 of 9 votes), citing that native-only exports are not bound by `memdio_rs/_loader.py` (the shipped import point).
- Loader contract `memdio_rs/_loader.py:56-70` imports exactly 13 codec names; live probe: all 13 present in both native and fallback.
- `encode_to_signal_py`/`decode_from_signal_py` consumers are tests/harness only (`tests/_parity_native.py:62-63`, `tests/test_rust_dsp_cross_language.py:395-535`); `rg` finds no reference under `memdio/` production code.
- `mc3m_bytes_to_slots`/`mc3m_slots_to_bytes` are `pub fn` only (`memdio-rs/src/multichannel.rs:582,600`); `rg -c pyfunction memdio-rs/src/multichannel.rs` = 0; they appear in `lib.rs:42` only as a Rust `pub use`. No Python binding.
- Consistent with D5-h: the README over-claim was the defect, not a shipped divergence.

## 4. Notes (non-blocking, no change required)

- The report's line counts use Python `splitlines()` ("77 lines" for the HEAD README), not `wc -l` (which counts 69 newline-terminated lines). This is stated in `plans/review-work-p5-c16-d5-readme-fix2-s27.md:19` and is internally consistent; hashes are the authoritative check and they match exactly.
- `memdio_rs/__init__.py:8` still says "exposes the same function names and constants" and `:13` "Public API (matches the Rust extension)" — already recorded as a D5 residual in the fix plan §1 / original §7, outside this README-only task scope.

## 5. Tree state

Modified tracked files at review time (unchanged set plus the README fix2): `PARITY.md`, `decisions.md`, `memdio-issues.md`, `memdio-rs/README.md`, `memdio_rs/__init__.py`, `plans/phase5-exception-ledger.md`, `status.md`. Nothing committed by this review; no tests or benchmarks run (documentation/evidence-only task).
