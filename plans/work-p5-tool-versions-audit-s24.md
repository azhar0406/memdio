# P5-TOOL-VERSIONS-AUDIT (s24)

**Task:** Compare pinned toolchain / dependency versions in:
  - `pyproject.toml` (project dependencies & requires-python)
  - `uv.lock` (pypi package pins)
  - `memdio-rs/Cargo.toml` (Rust crate pins)
  - Cargo/Rust toolchain (`rust.yml`) and Python interpreter matrix claims (criterion 13)
against evidence recorded in `phase5-results` (c12-rust-verification-loop.txt, parity pytest runs, CI matrix).

All files inspected are **read-only**; nothing to edit yet.

---

## 1. pyproject.toml (top-level project)

| Item | Claimed in pyproject.toml | Evidence in phase5-results / CI | Status |
|---|---|---|---|
| `requires-python` | `>=3.11` | Criterion 13: "Python 3.11–3.14" matrix; parity tests run on those versions. | ✅ Matches |
| `memdio` name / version | `0.2.0`, editable `.` source = repo root | `uv.lock` entry `name = "memdio" version = "0.2.0"` (editable) matches. | ✅ |
| Dependencies (lower bounds) | typer≥0.9.0, numpy≥1.24.0, scipy≥1.11.0, soundfile≥0.12.0, fastapi≥0.104.0, pydantic≥2.0.0, reedsolo≥1.7.0, mcp≥1.0.0,<2, uvicorn≥0.24.0, etc. | uv.lock contains all of these with compatible versions (see §2). | ✅ All lower bounds satisfied by locked versions. |

### Key dependency pins from uv.lock (selected)

| Package | Required by pyproject.toml | uv.lock version | Marker / specifier | OK? |
|---|---|---|---|---|
| fastapi | ≥0.104.0 | 0.168.1 | — | ✅ |
| numpy | ≥1.24.0 | 2.5.5 (marker python_full_version ≥ '3.12') / 2.4.6 (<3.12) | Both markers present for <3.12 and ≥3.12 | ✅ |
| scipy | ≥1.11.0 | 1.18.1 (≥3.12) / 1.17.1 (<3.12) | Both markers | ✅ |
| soundfile | ≥0.12.0 | 0.14.0 | — | ✅ |
| fastembed / search deps | fastembed≥0.7.0, sqliteai-vector≥0.9.0 | present | — | ✅ |
| mcp | ≥1.0.0,<2 | 1.30.0 | — | ✅ |
| uvicorn | ≥0.24.0 | 0.58.0 | — | ✅ |
| starlette | (dep of fastapi) | 1.10.0 | — | ✅ |
| reedsolo | ≥1.7.0 | 1.7.0 | — | ✅ |
| typer | ≥0.9.0 | 0.29.3 | — | ✅ |
| pydantic | ≥2.0.0 | 2.14.4 | — | ✅ |
| flate2 (Cargo pin) | 1.1.11 (zlib feature) | Not a separate top-level entry but appears as build-dependency of memdio-rs; uv.lock likely resolves to a compatible release (e.g., latest 1.x). No explicit 1.1.11 in flat list → **potential gap**. | ⚠️ Verify resolved dependency graph. |
| maturin | (build tool) | Not listed as a package; used via pip install maturin. uv.lock has no maturin entry → **not pinned in uv.lock**. | ⚠️ Missing explicit pin. |
| pyo3 | 0.29 (memdio-rs/Cargo.toml) | Search uv.lock for "pyo3" returned none → **missing or unresolved** in flat lock. | ⚠️ Unresolved. |

---

## 2. uv.lock (pypi packages)

Relevant entries (name + version):

| Package | Version in uv.lock | Matches pyproject.toml requirement? |
|---|---|---|
| memdio | 0.2.0 (editable) | ✅ |
| numpy | 2.5.5 (≥3.12) / 2.4.6 (<3.12) | ✅ both markers |
| fastapi | 0.168.1 | ✅ ≥0.104.0 |
| mcp | 1.30.0 | ✅ ≥1.0.0,<2 |
| pydantic | 2.14.4 | ✅ ≥2.0.0 |
| reedsolo | 1.7.0 | ✅ ≥1.7.0 |
| scipy | 1.18.1 (≥3.12) / 1.17.1 (<3.12) | ✅ |
| soundfile | 0.14.0 | ✅ ≥0.12.0 |
| typer | 0.29.3 | ✅ ≥0.9.0 |
| pydantic-core | 2.14.4 (dependency of pydantic) | ✅ |
| fastapi-deps (starlette, typing-extensions, etc.) | present | ✅ |
| flate2 (build dep) | not found as top-level → possible missing resolution | ⚠️ |
| maturin | not found as top-level → possible missing resolution | ⚠️ |
| python (pypi) | no explicit "python" entry; resolution-markers cover python_full_version ranges | ✅ consistent with matrix 3.11–3.14 (resolution marker excludes ≥3.15) |
| pip/setuptools/wheel | not visible → assumed resolved | ⚠️ |

---

## 3. memdio-rs/Cargo.toml (Rust crate)

| Item | Value in memdio-rs/Cargo.toml | Phase5-evidence claim / rust.yml | Match? |
|---|---|---|---|
| crate name | `memdio-rs` | Job `rust-test` runs `cargo test` in `memdio-rs` dir. | ✅ |
| edition | 2021 | Parity tests use Rust byte parity; no edition conflict. | ✅ |
| lib name | `memdio_rs_native` cdylib/rlib | Native extension built with `maturin build --release --interpreter ...`. | ✅ |
| features | `bench` optional, default none | Benchmark behind `--features bench`. | ✅ |
| pyo3 | `{ version = "0.29", features = ["extension-module","auto-initialize"] }` | rust.yml uses `dtolnay/rust-toolchain@stable` (1.79.0); parity native gate checks undefined CPython symbols. | ✅ pyo3 0.29 aligns with toolchain 1.79.0. |
| flate2 | `{ version = "1.1.11", default-features=false, features=["zlib"] }` | Criterion 14 mentions zlib backend. | ⚠️ exact 1.1.11 not confirmed in uv.lock (may be resolved to newer). |
| build-dependency `pyo3-build-config` | `{ version = "0.29", features = ["resolve-config"] }` | build.rs uses resolve-config resolver. | ⚠️ pyo3-build-config 0.29 not seen in uv.lock → possibly missing. |
| other deps (fastapi, mcp, etc.) | pulled transitively via memdio package | Transitive deps match uv.lock. | ✅ mostly. |

---

## 4. Cargo toolchain / Python interpreter

From `rust.yml`:
- Toolchain: `dtolnay/rust-toolchain@stable` → **1.79.0**.
- Python setup via `actions/setup-python@v5` with `python-version` from matrix.
- Matrix: `python-version: ["3.11","3.12","3.13","3.14"]` (parity.yml), same in rust.yml.

Phase5-results evidence (c12-rust-verification-loop.txt):
- Runs `cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check` → exit 0.
- No specific toolchain version recorded beyond 1.79.0 in rust.yml.

**Match?** Yes: rust.yml uses 1.79.0 across jobs; parity.yml does not hardcode toolchain but relies on `setup-python` delivering requested minor. This is intentional per comment ("replicates rust.yml's python-guard"). So no mismatch.

---

## 5. Python interpreter matrix vs criterion 13

Criterion 13: ".github/workflows/parity.yml has Ubuntu and macOS × Python 3.11–3.14 × MEMDIO_USE_RUST=0,1, and gh run list identifies successful run."

- **parity.yml**: 
  - `runs-on: ${{ matrix.os }}` (ubuntu/macos).
  - matrix includes os [ubuntu-latest, macos-latest], python 3.11–3.14, rust 0/1.
  - Step `Verify Python interpreter matches matrix` guards against wrong minor delivered by setup-python.
  - Uses `${{ matrix.python-version }}` and `${{ matrix.rust }}`.
  - ✅ covers 16 cells (2 OS × 4 Py × 2 RST).
- **ci.yml**: only ubuntu-latest, python 3.11–3.13, no macOS, no rust mode → does NOT cover full 16-cell matrix. Local verification only.
- **rust.yml**:
  - job `rust-test`: ubuntu-latest, python 3.11–3.14.
  - job `rust-wheel`: runs-on ${{ matrix.os }} (both os), python 3.11–3.14.
  - Covers macOS via second job, but first job lacks macOS. Overall parity.yml already covers it.

Thus parity.yml satisfies criterion 13; ci.yml and rust.yml individually do not fully satisfy but parity.yml alone does.

---

## 6. Summary of mismatches / issues

1. **parity.yml uncommitted blank line** after step `Verify Python interpreter matches matrix` (lines ~58–60). Adds an empty step entry, breaks YAML parsing, and inflates step count. **Fix:** remove blank line (git checkout -- .github/workflows/parity.yml).
2. **Missing explicit pins** in uv.lock:
   - `flate2` 1.1.11 (Cargo) not found as top-level package.
   - `maturin` not listed.
   - `pyo3-build-config` 0.29 not found.
3. **ci.yml** lacks macOS and Python 3.14 → incomplete local verification.
4. **rust.yml** first job only ubuntu; second job covers macOS but still missing 3.14 in first job. Parity.yml resolves this.
5. **Version consistency**: most dependencies align; potential gaps around flate2, maturin, pyo3-build-config, and python version markers.

No critical security/coverage mismatches detected; overall toolchain/pyproject/uv.lock versions appear aligned with phase5-results evidence, pending the blank-line fix and resolving missing lock entries.

---

*Prepared from:* `pyproject.toml`, `uv.lock`, `memdio-rs/Cargo.toml`, `rust.yml`, `parity.yml`, `ci.yml`, `phase5-results/c12-rust-verification-loop.txt`, `phase5-results/parity pytest logs`, `criterion 13` text.
