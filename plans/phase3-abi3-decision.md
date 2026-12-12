# Phase 3 ABI3 decision

**Decision: Abandon the abi3-py311 trial. Keep the per-minor CPython matrix exactly as proposed in [phase3-wheel-matrix.md](phase3-wheel-matrix.md): three native wheels per supported platform (cp311/cp312/cp313) plus the pure-Python companion — eight runtime cells total.** No vendor-pinned, hand-managed PyO3 feature configuration change is introduced.

The instruction's premise — "PyO3 0.26 declares no abi3 feature" — is correct as far as *our* dependency graph goes, and the crates.io data pin down the full picture: the features exist in the upstream crate but are not activated by anything in memdio-rs, so enabling the trial is a real, non-trivial ABI migration, not a feature flip.

## Evidence

### 1. What the manifest actually declares

- [memdio-rs/Cargo.toml#L39](../memdio-rs/Cargo.toml#L39):
  `pyo3 = { version = "0.26", features = ["extension-module", "auto-initialize"] }` — no `abi3-py3*` feature in the declaration.
- Cargo.lock resolves `pyo3 = 0.26.0` and `pyo3-build-config = 0.26.0` with no abi3 variant selected anywhere in the dependency graph.
- [pyproject.toml](../pyproject.toml) (hatchling): `requires-python = ">=3.11"`. A py311-floor abi3 build is semantically compatible with the declared floor, but the compiler-side gating is not in place today (see §3).
- [memdio-rs/build.rs](../memdio-rs/build.rs#L59-60) documents the current design directly:

  > "the wheel set is version-specific (cp312/cp311, not abi3), and pyo3-ffi's build script rejects a no-interpreter build unless an `abi3-py3*` feature is set (`PYO3_NO_PYTHON=1 cargo build` fails with exit 101 by design)"

  build.rs comments, `.github/workflows/rust.yml` (line 7/23) and `plans/phase3-wheel-matrix.md` §"ABI decision" all consistently record the per-minor policy and the existing cp311/cp312 artifact evidence.

### 2. Crate-level facts from crates.io / PyO3 repo

Querying the crates.io MCP tool (`get_crate_info pyo3`, `get_crate_version pyo3 0.26.0`) and the PyO3 0.26.0 release notes (published 2025-08-29, "**This version solidifies support for Python 3.14 and free-threaded Python 3.14t.**"; MSRV Rust 1.74):

Exact `abi3`-family feature declarations of `pyo3 0.26.0` (crates.io `get_crate_version`):

```text
abi3            : ["pyo3-build-config/abi3", "pyo3-ffi/abi3"]
abi3-py37       : ["abi3-py38",       "pyo3-build-config/abi3-py37", "pyo3-ffi/abi3-py37"]
abi3-py38       : ["abi3-py39",       "pyo3-build-config/abi3-py38", "pyo3-ffi/abi3-py38"]
abi3-py39       : ["abi3-py310",      "pyo3-build-config/abi3-py39", "pyo3-ffi/abi3-py39"]
abi3-py310      : ["abi3-py311",      "pyo3-build-config/abi3-py310","pyo3-ffi/abi3-py310"]
abi3-py311      : ["abi3-py312",      "pyo3-build-config/abi3-py311","pyo3-ffi/abi3-py311"]
abi3-py312      : ["abi3-py313",      "pyo3-build-config/abi3-py312","pyo3-ffi/abi3-py312"]
abi3-py313      : ["abi3-py314",      "pyo3-build-config/abi3-py313","pyo3-ffi/abi3-py313"]
abi3-py314      : ["abi3",           "pyo3-build-config/abi3-py314","pyo3-ffi/abi3-py314"]
```

| item | finding |
|---|---|
| Upstream crate `pyo3 0.26.0` declares | `abi3` (base) and `abi3-py37 … abi3-py314`, exactly as listed above. |
| Feature-chain semantics | Each `abi3-py3NN` *enables the next-higher minor* (`abi3-py313` → `abi3-py314` → `abi3`). So `abi3-py311` transitively enables the entire chain up to `abi3`, pulling `pyo3-build-config`/`pyo3-ffi` into abi3 mode for *every* minor in 3.11–3.14. Combined with the 0.26.0 release note above, **the 0.26.0 abi3 surface is ABI3-capable against 3.14 too (including 3.14t)** — the wheel you build with `abi3-py311` on PyO3 0.26.0 is intended to be loadable on cp311–cp314, and that broader range is the contract the PyO3 build script enforces, not just the cp311 floor you advertise. |
| Ecosystem corroboration | Every major PyO3-backed crate (including our own past wheels, `.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt#L77`) ships per-minor tags. No community-standard `abi3` first-party PyO3 wheel exists that this project can point to as a "just works" reference. |
| Our Rust toolchain floor | [memdio-rs/rust-toolchain.toml](../memdio-rs/rust-toolchain.toml) pins 1.79.0 MSRV; PyO3 0.26 requires 1.74+, so the compiler side is compatible, but there is also a criterion 0.5 → clap 1.1.2 graph pinning to 1.75+ on the older manylinux builder — meaning an abi3 cross-version build has to re-validate the frozen builder graph, not just flip a feature. |

### 3. Practical cost of enabling `abi3-py311` today

This is a **compiler + build-system migration**, not a feature toggle:

1. Add `abi3-py311` (and one dependent `abi3-py3NN` you are willing to floor at) to the PyO3 feature set in Cargo.toml.
2. Ensure `pyo3-build-config` resolves the same floor — in PyO3 0.26 the `abi3` feature propagates via `pyo3-build-config/abi3`, but *the lower bound check is enforced at build time against the active interpreter*; on GitHub runners the Python version used for the build should match your intended cp311, otherwise you will get an `abi3-py311` tag from a cp312 interpreter's header, which is a build-time inconsistency you must audit and re-test.
3. Re-validate the frozen manylinux builder graph (Rust 1.75 + criterion exclusion) because the pyo3 0.26 ABI surface + `abi3` feature pulls a different set of PyO3-dependent build artifacts (pyo3-ffi/abi3) that the previous cp311/cp312 build never used.
4. Every downstream CI job (`.github/workflows/rust.yml` jobs `rust-wheel` on Ubuntu and macOS, jobs `rust-test` on Ubuntu, and the 4-minor Cargo test matrix) needs to confirm that a single `cp311-abi3-...` wheel from the abi3-floored build imports **and links successfully** on CPython 3.11, 3.12, 3.13, 3.14 — not just on the floor.
5. build.rs's current design (see the comment at L59-60) was built around the assumption that the wheel set is per-minor; the "expected tag" parsing in the workflow and the `DT_NEEDED`/`otool -L` link audits must be re-pointed to expect `cp311-abi3-<platform>` instead of `cp3NN-cp3NN-<platform>` for all four minors.

## Build matrix size — per-minor vs. single abi3-py311

| Option | Manifest tag | Wheels per platform | Interpreter-tag count on that platform |
|---|---|---|---|
| Per-minor (current and proposed) | `cp311-cp311-...`, `cp312-cp312-...`, `cp313-cp313-...` | **3 native wheels per platform** | 3 distinct CPython minor tags |
| Single abi3-py311 trial | `cp311-abi3-<platform>` (same one file imported by 3.11–3.14) | **1 native wheel per platform** | 1 Python minor tag (cp311) |

At the approved platform set (Linux x86_64, macOS arm64):

- **Per-minor**: 3 (Linux) + 3 (macOS) = **6 native wheels** + 1 pure-Python = 7 artifacts. Interpreter-tag diversity: `{cp311, cp312, cp313}`.
- **abi3-py311**: 1 (Linux) + 1 (macOS) = **2 native wheels** + 1 pure-Python = 3 artifacts. Interpreter-tag diversity: `{cp311}`.

The arithmetic favors abi3 *only if* (a) the tag actually lands as `cp311-abi3-...` at the floor you advertise, and (b) each supported 3.11–3.14 runtime can be shown to import the same file cleanly. Both (a) and (b) hinge on the PyO3 feature chain and interpreter-at-build-time configuration, which today are not in place for us and require validation work *beyond* flipping a feature.

## Risk

- **ABI correctness risk (medium-high, non-trivial).** The PyO3 0.26 `abi3` feature chain (`abi3-py311 → … → abi3-py314 → abi3`) commits the built extension to the full 3.11–3.14 abi3 surface — including 3.14 and 3.14t per the 0.26.0 release notes — not just cp311, and the PyO3 build script enforces that contract at compile time. We have no in-house wheel built this way, no link-audit procedure (`DT_NEEDED` / `otool -L`) written for the `cp311-abi3-<platform>` tag, and no Cargo test binary linkage procedure for the abi3 variant. [build.rs#L59-60](../memdio-rs/build.rs#L59-60) records it explicitly: *"the wheel set is version-specific (cp312/cp311, not abi3), and pyo3-ffi's build script rejects a no-interpreter build unless an `abi3-py3*` feature is set (`PYO3_NO_PYTHON=1 cargo build` fails with exit 101 by design)."* Every CI job in `rust.yml` that builds or tests against the current per-minor artifacts assumes per-minor resolution and must be re-audited.
- **Maintenance / version-skew risk (medium).** Our Cargo.lock pins `pyo3 = 0.26.0` precisely; rolling the dependency up or down to add `abi3-py311` would invalidate the existing per-minor build artifact evidence (which is what just unblocked Phase 3 verification) and re-open the frozen-builder toolchain question.
- **Supply-chain risk (low, but non-zero).** Abandoning abi3 keeps the dependency graph smaller and unchanged. Adopting it adds a second, non-default PyO3 feature surface (`abi3`, `pyo3-ffi/abi3`) that the rest of the ecosystem is less familiar with in practice, widening the audit surface.
- **Compatibility risk (medium).** The `abi3` surface is narrower: a future codec addition that needs an interpreter-specific CPython symbol (or a non-abi3 API like the GIL handling renamed in 0.26: `with_gil→attach`, `allow_threads→detach`) cannot be added without an abi3-breaking policy change.

## Install / co-install implications

- **Per-minor**: `pip` picks `cp311-cp311-...` for 3.11, `cp312-cp312-...` for 3.12, `cp313-cp313-...` for 3.13. No ambiguity, no `Requires-Python` floor mismatch. The wheel imported by 3.14 is **not** distributed — 3.14 gets no wheel and lands on the pure-Python fallback (which is the intended behavior for the 3.14 cells that the per-minor matrix does not cover). The pure-Python `py3-none-any` companion co-installs with any of the three native wheels; pip resolves the native wheel first.
- **abi3-py311**: A single wheel is loadable on 3.11–3.14. But its `Requires-Python` must be `>=3.11` (true by the floor), and the link-surface is the same file for all four. The pure-Python companion still co-installs identically. **However**, because our existing artifacts are per-minor and the CI workflow is per-minor, any co-install test (matrix of "native wheel + pure-Python companion + numpy/scipy/reedsolo") has to be re-run against an artifact that did not previously exist at that tag. E.g. today a 3.12 install picks `cp312-cp312-*`; a 3.12 install under the abi3 policy picks `cp311-abi3-*`. That is a new matrix dimension the CI test suite has not covered yet.

## Recommendation

**Retain the per-minor CPython wheel matrix (cp311/cp312/cp313) for Phase 3.**

Rationale:

1. It is the configuration whose *evidence already exists* (E4 wheels recorded and hashed for the cp311-manylinux and cp312-macos cells, CI workflow for both platforms and all four minors, audit procedure for `DT_NEEDED` / `otool -L` at the per-minor tag).
2. It does **not** add a new feature to the production dependency graph; it is the PyO3 feature surface we did not adopt, and the crates.io data shows adopting it now would change the frozen builder and CI workflow at a point we do not need to change.
3. The build-count savings (6 → 2 native wheels, saving 4 cross-compile units per release) are real but small against the audit surface this project has already been asked to produce at Phase 3 (per-cell wheel tag checks, link audits, and the four independent `cargo test` binaries). Those audits take far more wall-clock than the 4 extra build minutes.
4. It keeps the `requires-python = ">=3.11"` floor fully honored by a native artifact for each of the three release-target minor versions, with 3.14 honored through the existing pure-Python fallback. There is no platform-specific CPython-newer-than-3.14 in the approved target list that would have to be backfilled by an abi3 wheel.
5. [build.rs](../memdio-rs/build.rs) and the existing `rust.yml` jobs are written for this policy; switching would reject the existing audit procedure as written (the `DT_NEEDED` / `otool -L` checks target `cp3NN-cp3NN-<platform>`, not `cp311-abi3-<platform>`).

## Contingency (if a future milestone requires an abi3 path)

If a later Phase must support CPython runtimes above 3.13 with native artifacts, or must reduce the release artifact count by >50%, revisit with:

1. A pinned PyO3 ≥ 0.26 with an explicit `abi3-py311` feature in Cargo.toml and a matching `pyo3-build-config` feature.
2. A build run at a CPython 3.11 interpreter on the manylinux image, with the frozen Rust 1.75 + criterion-excluded builder; re-prove that `PYO3_NO_PYTHON=1` behavior is acceptable.
3. A link audit on the produced `cp311-abi3-<platform>` file: undefined CPython symbols present (expected), libpython/`Python.framework` *not* in `DT_NEEDED`/linked (expected).
4. Import + smoke tests on CPython 3.11, 3.12, 3.13, 3.14 against the same file on each platform.
5. Update [build.rs](../memdio-rs/build.rs), the expected-tag parsing in `rust.yml`, and the link-audit checks to the new tag form before promoting the abi3 artifact to a release.

Until then: **per-minor it is.**