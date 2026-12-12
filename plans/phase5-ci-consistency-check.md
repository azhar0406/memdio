# Phase 5 CI consistency check — what parity.yml must match in the existing workflows

Sources: `.github/workflows/rust.yml`, `.github/workflows/ci.yml`, `pyproject.toml`,
`plans/phase5-harness-chunks.md` §H6. Item-by-item list so a new `parity.yml`
stays consistent with what already exists, plus the contradictions found.

## 1. Consistency items (parity.yml must match)

| # | Item | Existing convention (today) | What parity.yml must do |
|---|---|---|---|
| 1 | Trigger block | Both `ci.yml` and `rust.yml` use bare `on: push:` + `on: pull_request:` (no path filters, no branch filters) | Same two triggers; no path filter (or, if added, must not exclude the parity test files) |
| 2 | Python matrix | `ci.yml` test job: `["3.11","3.12","3.13"]`; `rust.yml` both jobs: `["3.11","3.12","3.13","3.14"]` | H6 specifies 3.11–3.14 → matches **rust.yml**, superset of ci.yml. Consistent with requires-python `>=3.11` in pyproject.toml L14 |
| 3 | OS matrix | `rust.yml rust-wheel`: `os: [ubuntu-latest, macos-latest]`; `ci.yml`/`rust.yml rust-test`: `ubuntu-latest` only | H6: `[ubuntu-latest, macos-latest]` → matches rust-wheel. Note macos-latest is arm64 — reedsolo and fastembed have wheels, but this doubles wheel-build cost; see §2.4 |
| 4 | setup-python action | `actions/setup-python@v5` with `python-version: ${{ matrix.python-version }}` | Use the same pinned version (`@v5`) and the same interpolation form |
| 5 | Python interpreter guard | `rust.yml rust-wheel` `python-guard` step asserts `sys.version_info` matches the matrix before maturin, because setup-python can silently deliver another minor | **Must be replicated** in parity.yml's wheel-build step (H6 does not mention it); otherwise the same silent wrong-Python wheel the guard exists to catch becomes possible again |
| 6 | Rust toolchain | `dtolnay/rust-toolchain@stable` with `toolchain: "1.79.0"` in both rust.yml jobs | Same action + same pinned `1.79.0` (1.79 matches the local toolchain where `cargo test --locked` is run today) |
| 7 | maturin install | `python -m pip install --upgrade pip maturin` — **no version pin** | Match exactly, or pin an upper bound in both files in the same commit; pinning only parity.yml would make versions drift between workflows |
| 8 | maturin build flags | `maturin build --release --interpreter "<python-guard output>"` | Same flags and same interpreter source (verified interpreter, not `python${{ matrix.python-version }}`) |
| 9 | Lockfile flags | **Contradiction candidate**: rust.yml runs plain `cargo test` (no `--locked`) although the repo carries `memdio-rs/Cargo.lock` (872 lines) and the H5b acceptance command is `cargo test --locked --lib` | parity.yml should run `cargo test --locked` for reproducible parity runs; if added, the rust.yml steps become the inconsistent ones — see §2.1 |
| 10 | Install extras for pytest | `ci.yml`: `pip install ".[search,dev]"` | parity.yml needs the same extras for the Python side. Note `dev` already includes `pytest`, `pytest-asyncio`, `ruff`; **`reedsolo>=1.7.0` is a base dependency** (pyproject L23), so ECC is unconditional at CI time and the H5b "ImportError" path can never trigger there — that is fine, but the R5 red-leg must build its scratch venv **without** the wheel and must not install the native memdio_rs into it |
| 11 | Environment toggles | Nothing sets `MEMDIO_USE_RUST`/`MEMDIO_PARITY_REQUIRE` today | H6: matrix env `MEMDIO_USE_RUST: ["0","1"]` × `MEMDIO_PARITY_REQUIRE=1`. Naming matches the loader contract in `memdio_rs/_loader.py`; no conflict, but the two extra matrix dims multiply the 2-OS × 4-Python matrix to 16 cells |
| 12 | Parity test set | ci.yml runs the whole suite `python -m pytest -q` | H6 names four modules explicitly: `test_native_python_byte_parity.py`, `test_codec_determinism.py`, `test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py` (+ Rust-side `byte_parity.rs` via rust.yml). Explicit naming is correct (D2 review note) — do not rely on a `tests/test_*parity*` glob |
| 13 | Fail-artifact upload | No workflow uploads artifacts today; junit/log upload on failure is new | Use `actions/upload-artifact@v4` with `if: failure()` (or `if: always()` filtered) and `retention-days` consistent with any future convention; nothing to contradict, just the first artifact producer in the repo |
| 14 | Permissions / concurrency | **Neither existing workflow declares `permissions:` or `concurrency:`** (default token, no concurrency group) | parity.yml must match today's reality: either omit both (consistent) or add least-privilege `permissions: contents: read` + a `concurrency: group: parity-${{ github.ref }}` to **all three workflows in the same change** — adding it only to parity.yml would be its own inconsistency |
| 15 | Cache keys | No workflow uses `actions/cache` or `Swatinem/rust-cache` at all (rust.yml deliberately documents "fresh checkout + clean target is the intended baseline") | Match by not caching; if a rust-cache layer is wanted for the 16-cell matrix it must be added to rust.yml too, with a shared key prefix (e.g. `rust-parity-${{ matrix.os }}-${{ matrix.python-version }}`) — see §2.2 |
| 16 | `fail-fast` | Both existing matrices: `fail-fast: false` | Same, so one red Python leg does not cancel the 15 other parity cells |
| 17 | shell discipline | rust.yml invariant steps use `shell: bash`, `set -euo pipefail`, fail-closed awk END-blocks | Reuse the same fail-closed style for the R5 red-leg assertion (`test $? -ne 0` after the scratch-venv pytest) |
| 18 | working-directory | Rust steps use `working-directory: memdio-rs` | Wheel build + `cargo test --test byte_parity` step likewise |

## 2. Contradictions between H6 and ci.yml / rust.yml as they exist today

1. **`--locked` mismatch (highest impact).** H6's ecosystem (and the H5b proof
   command) uses `cargo test --locked`, but rust.yml runs `cargo test` without
   `--locked` in both jobs. If parity.yml adopts `--locked`, CI silently runs
   two different resolution modes; if it drops `--locked`, the parity run is
   not reproducible against the committed `Cargo.lock`. One of the two files
   must change; H6 says "add exactly one `cargo test --test byte_parity` step"
   to rust.yml, which is the natural place to also add `--locked` to both steps
   — but that exceeds the "exactly one step" wording and needs a conscious
   decision.
2. **Python matrix split.** ci.yml tests 3.11–3.13 only, while H6/rust.yml
   claim 3.11–3.14. Parity on 3.14 is asserted by parity.yml but the plain
   Python suite never runs there in ci.yml — a 3.14-only Python regression
   would surface in parity.yml but not ci.yml. Not fatal (H6 says "ci.yml
   unchanged") but it should be recorded as a known asymmetry.
3. **`MEMDIO_PARITY_REQUIRE=1` everywhere.** H6 pins `MEMDIO_PARITY_REQUIRE=1`
   for the whole parity matrix. With `MEMDIO_USE_RUST=0` on a runner where the
   wheel was just built and installed, `require_native` semantics must be
   checked: if `PARITY_REQUIRE=1` means "native must be importable", the
   `USE_RUST=0` legs may be contradictory on their own; the intent (fail hard
   when a parity test silently skips the native path) needs one explicit
   sentence in PARITY.md defining how the two env vars compose, otherwise the
   8 `USE_RUST=0` cells can be red for the wrong reason.
4. **macOS wheel cost vs. bench feature.** rust.yml compiles `--features bench`
   on ubuntu only, and the wheel link invariants split Linux/macOS steps. H6's
   2-OS × 4-Python × 2-toggle matrix implies 8 maturin release builds per push;
   combined with no caching (item 15) that is a real wall-clock cost nothing
   today budgets for. Not a contradiction of correctness, but H6 is silent
   about it.
5. **R5 red-leg vs. extras install.** The red-leg scratch venv must be wheel-less;
   ci.yml's convention `pip install ".[search,dev]"` would pull the built wheel
   only if parity.yml installs the maturin artifact into that venv. H6 must make
   explicit that the scratch venv installs `.[search,dev]` **without** the
   wheel, so the test fails for the intended reason (missing native module) and
   the `test $? -ne 0` assertion is meaningful.
6. **No `concurrency` anywhere** means parallel push + PR events can run
   parity twice per commit; with the 16-cell matrix that doubles runners.
   Optional to fix, but fix it everywhere or nowhere (item 14).

## 3. Bottom line

parity.yml can be assembled consistently by copying rust.yml's toolchain/maturin/
guard/style and ci.yml's extras install, adding the toggle matrix and red-leg.
The only hard contradictions to resolve before writing it are the `--locked`
flag (item 9/§2.1) and the `MEMDIO_PARITY_REQUIRE` × `MEMDIO_USE_RUST=0`
composition (§2.3); everything else is "match or change all files together".
