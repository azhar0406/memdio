# work-p5-c16-d5-export-scope-final-verify-s27 — D5 fix2 verification

**Date:** 2026-12-18 · **Task:** read-only verification of
`plans/work-p5-c16-d5-export-scope-fix-s27.md` against live probes,
`plans/work-p5-d5-env-probe-s27.md`, `memdio-rs/Cargo.toml`, `memdio-rs/src/lib.rs`
and `memdio-rs/README.md`. No source, test or README edit; no build; no git mutation.
**Verdict: APPROVED** — every claim in the fix plan reproduces; no discrepancy found.

## 1. Environment claim (fix plan §2) — CONFIRMED

| Interpreter | `importlib.util.find_spec("memdio_rs_native")` (live) | Matches |
|---|---|---|
| system `python3` | `None` | probe doc §1 "System" |
| `.venv/bin/python` | `ModuleSpec(origin='…/.venv/lib/python3.11/site-packages/memdio_rs_native/__init__.py')` | probe doc §1 "Venv" |

- Installed artifact: `.venv/lib/python3.11/site-packages/memdio_rs_native/`
  with `memdio_rs_native.cpython-311-x86_64-linux-gnu.so`.
- dist-info `.venv/…/memdio_rs-0.1.0.dist-info`: `Name: memdio-rs`, `Version: 0.1.0`,
  `WHEEL Generator: maturin (1.16.0)`, `Tag: cp311-cp311-linux_x86_64`.
- `.so` hashes identical (re-checked): `d70bd1e9…bfd6a5` for both the installed
  wheel payload and `memdio-rs/target/debug/libmemdio_rs_native.so`. So the D5
  export table reproduces against the installed artifact, not just the in-tree cdylib.
- The original `work-p5-c16-d5-export-scope-s27.md` §4/:115-117 and §8/:202-204
  claim ("not installed on this host") was indeed wrong for the venv; the fix
  plan's correction is accurate. The probe doc itself already recorded both rows.

## 2. Cargo.toml package/lib names (fix plan §1) — CONFIRMED

- `[package] name = "memdio-rs"` (`memdio-rs/Cargo.toml:2`).
- `[lib] name = "memdio_rs_native"`, `crate-type = ["cdylib", "rlib"]` (`:13-15`).
- `#[pymodule] fn memdio_rs_native` (`memdio-rs/src/lib.rs:686-687`).
- Therefore the maturin wheel/distribution name is `memdio_rs-*.whl` (from the
  package name), while `memdio_rs_native` is only the import module. Live
  dist-info (§1) and CI (`.github/workflows/rust.yml:149,192`,
  `parity.yml:89` install `memdio_rs-*.whl`) agree. README:41 now reads
  `target/wheels/memdio_rs-*.whl`, byte-identical to HEAD's line.

## 3. Export classifications (fix plan & original plan §2, §6) — CONFIRMED

Live native module (`memdio_rs_native` from the venv):

| Name | Native | Fallback `memdio_rs` | Classification |
|---|---|---|---|
| `encode_to_signal_py` | True | False | harness-only PyO3 export |
| `decode_from_signal_py` | True | False | harness-only PyO3 export |
| `mc3m_bytes_to_slots` | False | False | Rust-internal, absent from Python |
| `mc3m_slots_to_bytes` | False | False | Rust-internal, absent from Python |
| `mc3m_encode_py` / `dsp_encode_py` / `MultiChannelEncoder` | True | False | native-only (not in loader contract) |
| `ecc_decode`, `encode`, `decode` | True | True | shared loader contract |

- `mc3m_bytes_to_slots` / `mc3m_slots_to_bytes` are `pub fn` only
  (`multichannel.rs:582,600`); `grep -c pyfunction multichannel.rs` = 0; they appear in
  `lib.rs` only in the Rust `pub use` (`lib.rs:42`). No Python binding exists.
- `encode_to_signal_py` consumers are only the harness/bench:
  `tests/_parity_native.py:62`, `tests/test_rust_dsp_cross_language.py:395,464,490,518,529-535`;
  none in `memdio/` production code.
- Loader contract `memdio_rs/_loader.py:56-70` imports the 13 codec names; the fallback
  branch (`:88-100`) binds the same list. Live check: all 13 present in both the
  fallback and the native module; none missing.

## 4. README over-claim fix (fix plan §1) — CONFIRMED

- HEAD README sha256: `fbf6e9ee8eac2390bfd0f226dd2892fc83473f70eb5df6ad831d1d9014449896` (77 lines).
- Live README sha256: `2f99c7adf722d2f0b97b7f249490cfe73948ded58b11a87873b2c6e218d284c8` (79 lines) —
  matches the fix plan's recorded "after fix2" hash exactly.
- `git diff`: the module-name correction to `memdio_rs_native` (README:12-14), the
  strict-superset/fallback-loader-subset wording (:19-26), and the +2 wheel-name
  rationale lines (:42-43). Line :41 restored to HEAD text.
- `git diff --check`: clean.
- README's fallback list matches `_loader.py:56-70`; live surface check shows the native
  module is a strict superset (23 native-only names; no name required by the loader is
  missing from the fallback).

## 5. Discrepancies / residual notes

- **None** contradicting the fix plan. Only note: `memdio_rs/__init__.py:8` still says
  "exposes the same function names and constants" (and "Public API (matches the Rust
  extension)" at :13) — already recorded as D5 residual in the fix plan §1 / original §7,
  not part of the README-only edit scope.
- Modified tracked files in the tree at verification time (unchanged set plus fix2):
  `PARITY.md decisions.md memdio-issues.md memdio-rs/README.md memdio_rs/__init__.py
  plans/phase5-exception-ledger.md status.md`. Nothing committed.
- No tests run (documentation/evidence-only task); no benchmark.
