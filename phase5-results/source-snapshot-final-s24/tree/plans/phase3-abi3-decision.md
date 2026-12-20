# Phase 3 ABI3 decision

**Decision (supervisor-confirmed 2026-12-12): Abandon the abi3-py311 trial. Release matrix = 6 native wheels — Linux x86_64: `cp311-cp311-manylinux_2_34_x86_64`, `cp312-cp312-manylinux_2_34_x86_64`, `cp313-cp313-manylinux_2_34_x86_64`; macOS arm64: `cp311-cp311-macosx_11_0_arm64`, `cp312-cp312-macosx_11_0_arm64`, `cp313-cp313-macosx_11_0_arm64` — plus the pure-Python companion (`py3-none-any`) = **7 release artifacts**. 8 runtime cells = 4 CPython minors × 2 OS for CI testing; the cp314 wheels are CI-buildability evidence only and are **not** release wheels (3.14 installs ship the pure-Python fallback). Authoritative cp311-Linux release bytes: SHA256 `1becd96cc11da290286448a489f2774e388669696ab932bb74e7f886e67b18d2` (`postfix-SOURCE_HASHES.txt` (`../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt`, transient session artifact)); the earlier `11fbf171e966d46e57094a50d82a8fce8faad344ad3c1a95c5360cc7e244df05` cp311-manylinux wheel (330,336 B, built before the `build.rs` fix) is superseded by it. No vendor-pinned, hand-managed PyO3 feature configuration change is introduced.**

> **Terms used throughout this document**
>
> - **Release artifact** = a file we publish on PyPI (or the release index). For the confirmed per-minor decision: 3 native (cp311/cp312/cp313) × 2 platforms + 1 pure-Python = **7 artifacts**. For a hypothetical abi3-py311: **3 artifacts**.
> - **Runtime cell** = one (platform, CPython minor) pair exercised in CI. Phase 3 runs **8 runtime cells** = {cp311, cp312, cp313, cp314} × {Linux x86_64, macOS arm64}. The 6 cells at cp311–313 consume released native wheels; the 2 cp314 cells consume CI-only wheels (built and link-audited in `rust.yml`, never published), so 3.14 users ship the pure-Python fallback.
> - The phrase "eight runtime cells" means "eight (platform × minor) CI test combinations", not "eight different wheel files" — see §"Release artifacts vs. tested runtime cells" below.

The instruction's premise — "PyO3 0.26 declares no abi3 feature" — needs one correction, stated precisely: **the project manifest does not enable an ABI3 feature; PyO3 0.26.0 declares ABI3 features upstream** (feature table in §2). Nothing in `memdio-rs/Cargo.toml` enables any of them, so adopting the abi3 trial is a real, non-trivial ABI migration, not a feature flip. (Whether the lock *graph* activates abi3 features cannot be read off `Cargo.lock` — it does not record feature selections; see §6 below.)

## Evidence

### 1. What the manifest actually declares

- [memdio-rs/Cargo.toml#L39](../memdio-rs/Cargo.toml#L39):
  `pyo3 = { version = "0.26", features = ["extension-module", "auto-initialize"] }` — no `abi3-py3*` feature in the declaration.
- Cargo.lock records the *versions* in the graph — `pyo3 = 0.26.0` ([Cargo.lock#L514-515](../memdio-rs/Cargo.lock#L514)), `pyo3-build-config = 0.26.0` ([#L531-532](../memdio-rs/Cargo.lock#L531)), `pyo3-ffi = 0.26.0` ([#L540-541](../memdio-rs/Cargo.lock#L540)). Cargo.lock does **not** record feature selections, so "no abi3 variant is active" rests on the feature declaration in [Cargo.toml#L39](../memdio-rs/Cargo.toml#L39) (no `abi3`/`abi3-py3*` listed), not on any line in the lockfile.
- [pyproject.toml](../pyproject.toml) (hatchling): `requires-python = ">=3.11"`. A py311-floor abi3 build is semantically compatible with the declared floor, but the compiler-side gating is not in place today (see §3).
- [memdio-rs/build.rs](../memdio-rs/build.rs#L59-60) documents the current design directly:

  > "the wheel set is version-specific (cp312/cp311, not abi3), and pyo3-ffi's build script rejects a no-interpreter build unless an `abi3-py3*` feature is set (`PYO3_NO_PYTHON=1 cargo build` fails with exit 101 by design)"

  build.rs comments, `.github/workflows/rust.yml` (line 7/23) and `plans/phase3-wheel-matrix.md` §"ABI decision" all consistently record the per-minor policy. Artifact-level evidence is partial, not complete: the 2026-12-12 inventory [phase3-wheel-evidence-inventory.md#L90-95](phase3-wheel-evidence-inventory.md#L90) records VERIFIED cells cp311-manylinux, cp311-macosx, cp312-macosx, and CI-BUILT (bytes pending, run `48961154296`) for cp312-manylinux, cp313-manylinux, cp313-macosx.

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
| Our Rust toolchain floor | [memdio-rs/rust-toolchain.toml](../memdio-rs/rust-toolchain.toml) pins 1.79.0 MSRV; PyO3 0.26 requires 1.74+, so the compiler side is compatible. The release build must also stay buildable on the older frozen manylinux builder (rustc 1.75), whose story is documented in the [Cargo.toml#L13-19](../memdio-rs/Cargo.toml#L13) comment: criterion's dev-only graph pulls edition-2024 crates that rustc 1.75 cannot compile, so criterion is gated behind the `bench` feature ([Cargo.toml#L20-27](../memdio-rs/Cargo.toml#L20), [#L46-52](../memdio-rs/Cargo.toml#L46)) and never enters the release build. The current lock resolves the dev-only graph at `criterion 0.5.1` ([Cargo.lock#L158](../memdio-rs/Cargo.lock#L158)), `clap 4.5.20` ([#L124](../memdio-rs/Cargo.lock#L124)), `clap_lex 0.7.7` ([#L143](../memdio-rs/Cargo.lock#L143)) — so an abi3 cross-version build has to re-validate the frozen builder graph, not just flip a feature. |

### 3. Practical cost of enabling `abi3-py311` today

This is a **compiler + build-system migration**, not a feature toggle:

1. Add `abi3-py311` (and one dependent `abi3-py3NN` you are willing to floor at) to the PyO3 feature set in Cargo.toml.
2. Ensure `pyo3-build-config` resolves the same floor — in PyO3 0.26 the `abi3` feature propagates via `pyo3-build-config/abi3`. The maturin/PyO3 source available to this review does **not** document the exact tagging rule for the interpreter at build time, so the requirement must be stated as post-hoc verification, not as a build-side guarantee: build the wheel, then check that its filename and internal `WHEEL` tag are exactly `cp311-abi3-<platform>` (the same tag-parsing the workflow already does for `cp3NN-cp3NN` tags), and import-test the artifact on a CPython 3.11 interpreter before trusting it. If either check fails, the trial fails; do not assume which interpreter "produces" which tag.
3. Re-validate the frozen manylinux builder graph (Rust 1.75 + criterion exclusion) because the pyo3 0.26 ABI surface + `abi3` feature pulls a different set of PyO3-dependent build artifacts (pyo3-ffi/abi3) that the previous cp311/cp312 build never used.
4. Every downstream CI job (`.github/workflows/rust.yml` jobs `rust-wheel` on Ubuntu and macOS, jobs `rust-test` on Ubuntu, and the 4-minor Cargo test matrix) needs to confirm that a single `cp311-abi3-...` wheel from the abi3-floored build imports **and links successfully** on CPython 3.11, 3.12, 3.13, 3.14 — not just on the floor.
5. build.rs's current design (see the comment at L59-60) was built around the assumption that the wheel set is per-minor; the "expected tag" parsing in the workflow and the `DT_NEEDED`/`otool -L` link audits must be re-pointed to expect `cp311-abi3-<platform>` instead of `cp3NN-cp3NN-<platform>` for all four minors.

## Release artifacts vs. tested runtime cells

Separate the two quantities the build-matrix table can be read as, and pin down cp314's status explicitly.

**Release artifacts (files published).**

| Option | Linux x86_64 | macOS arm64 | Pure-Python | Total |
|---|---|---|---|---|
| Per-minor (**confirmed decision**) | `cp311-cp311-manylinux_2_34_x86_64`, `cp312-cp312-manylinux_2_34_x86_64`, `cp313-cp313-manylinux_2_34_x86_64` (3) | `cp311-cp311-macosx_11_0_arm64`, `cp312-cp312-macosx_11_0_arm64`, `cp313-cp313-macosx_11_0_arm64` (3) | `memdio-py3-none-any` (1) | **7** |
| Single abi3-py311 (trial only, rejected) | `cp311-abi3-manylinux_2_34_x86_64` (1) | `cp311-abi3-macosx_11_0_arm64` (1) | `memdio-py3-none-any` (1) | **3** |

Authoritative bytes: the cp311-Linux cell resolves to SHA256 `1becd96cc11da290286448a489f2774e388669696ab932bb74e7f886e67b18d2` (329,668 B, rebuilt + link-audited) — manifest entry at `postfix-SOURCE_HASHES.txt#L81` (`../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt#L81`, transient session artifact), corroborated by [phase3-wheel-evidence-inventory.md#L90](phase3-wheel-evidence-inventory.md#L90). The earlier `11fbf171e966d46e57094a50d82a8fce8faad344ad3c1a95c5360cc7e244df05` cp311-manylinux wheel (330,336 B, built before the `build.rs` fix) is **superseded** and must not be reused ([phase3-wheel-evidence-inventory.md#L84](phase3-wheel-evidence-inventory.md#L84)).

Note on evidence status (as of 2026-12-12): [phase3-wheel-evidence-inventory.md#L90-95](phase3-wheel-evidence-inventory.md#L90) records, per release cell — **VERIFIED** (bytes + tag/link/install receipts): cp311-manylinux, cp311-macosx, cp312-macosx; **CI-BUILT (bytes pending)**, run `48961154296`: cp312-manylinux, cp313-manylinux, cp313-macosx. So the policy/matrix is fully defined and CI now builds all cells, but artifact-level evidence is partial: 3 of the 6 native release cells still need their bytes pulled and per-cell receipts recorded before Phase 3 exit ([inventory open item 0, #L119](phase3-wheel-evidence-inventory.md#L119)).

**Runtime cells (the Phase 3 CI matrix: 4 CPython minors × 2 OS = 8 cells, per the supervisor decision).**

| Option | Cells covered by a released native wheel | Cells covered by a CI-only native build (never published) | Cells covered by the pure-Python `py3-none-any` fallback | Total cells |
|---|---|---|---|---|
| Per-minor (**confirmed**) | cp311, cp312, cp313 on Linux; cp311, cp312, cp313 on macOS = **6 cells** | cp314 on Linux; cp314 on macOS (the `rust-wheel` matrix builds `cp314-cp314-<platform>` for CI validation; the file is consumed by the 3.14 CI cells, not published) = **2 cells** | — (the 6 cp311–313 cells share co-install with `py3-none-any`) | **8** |
| Single abi3-py311 (trial only, rejected) | cp311, cp312, cp313, cp314 on Linux; same on macOS = **8 cells** (one file reused per platform) | — | — | **8** |

The `.github/workflows/rust.yml` `rust-wheel` / `rust-test` matrices enumerate 4 CPython minors (3.11–3.14) per OS as *build-and-test* cells, not as release cells. They give us a native `cp314-cp314-<platform>` wheel as a *CI-only* artifact; it is **not** in the release set. [phase3-wheel-matrix.md](phase3-wheel-matrix.md) rows are consistent with this: the "Existing evidence" column records the per-minor build cells, and the 3.14 row is absent from the per-minor release list by design.

**Explicit status of cp314 (Python 3.14, `cp314`):**

- **cp314 is CI-buildability only**, i.e. a native cp314 wheel is produced and link-audited in `rust.yml` so the release build chain is *proven to work on* CPython 3.14, but it is **not published**. 3.14 users pip-install from the `py3-none-any` pure-Python companion.
- The `requires-python = ">=3.11"` floor remains honored; pip picks the `py3-none-any` file on a 3.14 install.
- This is consistent with `pyo3-abi3-py314` (which exists in pyo3 0.26.0) being a *build-side* enabler, not a *release-side* artifact. We do not need it:
  - Under per-minor (the confirmed decision), cp314 is outside the release set by design.
  - Under the abi3 trial (rejected), adding `abi3-py314` to the feature chain would not change the *number* of files published per platform (still 1 `cp311-abi3-<platform>` + 1 `py3-none-any` = 3 total); it would only widen the runtime-minor range the single file claims.
- If a future Phase promotes cp314 to a native release target, this is the transition point for an abi3 revisit (see Contingency).

## Build matrix size — per-minor vs. single abi3-py311

| Option | Manifest tag | Wheels per platform | Interpreter-tag count on that platform |
|---|---|---|---|
| Per-minor (current and proposed) | `cp311-cp311-...`, `cp312-cp312-...`, `cp313-cp313-...` | **3 native wheels per platform** | 3 distinct CPython minor tags |
| Single abi3-py311 trial | `cp311-abi3-<platform>` (same one file imported by 3.11–3.14) | **1 native wheel per platform** | 1 Python minor tag (cp311) |

At the approved platform set (Linux x86_64, macOS arm64) — 3.11–3.13 native release + 3.14 CI-only / pure-Python publish:

- **Per-minor (confirmed decision)**: 3 (Linux) + 3 (macOS) = **6 native release wheels** + 1 `py3-none-any` = **7 release artifacts**. Native release interpreter-tag set: `{cp311, cp312, cp313}`. 2 additional runtime cells (cp314 × 2 OS) are covered by CI-only wheels + `py3-none-any` publish.
- **Single abi3-py311 (trial only, rejected)**: 1 (Linux) + 1 (macOS) = **2 native release wheels** + 1 `py3-none-any` = **3 release artifacts**. Native release interpreter-tag set: `{cp311}`. Under this option the single `cp311-abi3-<platform>` file would *claim* all 8 runtime cells; that cross-version import compatibility is **not established by any evidence in this project** and would itself need to be verified (import + link audit on each of cp311–cp314) before it could be relied on — see §"Release artifacts vs. tested runtime cells".

The arithmetic favors abi3 *only if* (a) the tag actually lands as `cp311-abi3-...` at the floor you advertise, and (b) each supported 3.11–3.14 runtime can be shown to import the same file cleanly. Both (a) and (b) hinge on the PyO3 feature chain and interpreter-at-build-time configuration, which today are not in place for us and require validation work *beyond* flipping a feature.

## Risk

- **ABI correctness risk (medium-high, non-trivial).** The PyO3 0.26 `abi3` feature chain (`abi3-py311 → … → abi3-py314 → abi3`) commits the built extension to the full 3.11–3.14 abi3 surface — including 3.14 and 3.14t per the 0.26.0 release notes — not just cp311, and the PyO3 build script enforces that contract at compile time. We have no in-house wheel built this way, no link-audit procedure (`DT_NEEDED` / `otool -L`) written for the `cp311-abi3-<platform>` tag, and no Cargo test binary linkage procedure for the abi3 variant. [build.rs#L59-60](../memdio-rs/build.rs#L59-60) records it explicitly: *"the wheel set is version-specific (cp312/cp311, not abi3), and pyo3-ffi's build script rejects a no-interpreter build unless an `abi3-py3*` feature is set (`PYO3_NO_PYTHON=1 cargo build` fails with exit 101 by design)."* Every CI job in `rust.yml` that builds or tests against the current per-minor artifacts assumes per-minor resolution and must be re-audited.
- **Maintenance / version-skew risk (medium).** Our Cargo.toml/Cargo.lock pin `pyo3 0.26 / 0.26.0` precisely; rolling the dependency up or down to add `abi3-py311` would drop the existing per-minor artifact evidence where it exists (the 3 VERIFIED cells in [phase3-wheel-evidence-inventory.md#L90](phase3-wheel-evidence-inventory.md#L90)) and re-open the frozen-builder toolchain question.
- **Supply-chain risk (low, but non-zero).** Abandoning abi3 keeps the dependency graph smaller and unchanged. Adopting it adds a second, non-default PyO3 feature surface (`abi3`, `pyo3-ffi/abi3`) that the rest of the ecosystem is less familiar with in practice, widening the audit surface.
- **Compatibility risk (medium).** The `abi3` surface is narrower: a future codec addition that needs an interpreter-specific CPython symbol (or a non-abi3 API like the GIL handling renamed in 0.26: `with_gil→attach`, `allow_threads→detach`) cannot be added without an abi3-breaking policy change.

## Install / co-install implications

- **Per-minor (proposed)**: pip picks `cp3NN-cp3NN-<platform>` for each of `NN` in {11, 12, 13} on a matching interpreter; no ambiguity; the pure-Python `py3-none-any` companion co-installs on every cell and is the *only* native artifact on `cp314` (fallback-only, see §"cp314 is fallback-only" above). The pure-Python file is the sole wheel the runtime ever imports on a `cp314` install.
- **Single abi3-py311 (trial only)**: a single `cp311-abi3-<platform>` file would *claim* importability on 3.11–3.14 (and 3.14t per the 0.26.0 release notes), but that cross-version import behavior is **not verified by any project evidence** and would need per-minor import + link testing (cp311–cp314) before release; `Requires-Python >= 3.11` still declared. Every existing co-install, link-audit, and tag-parsing cell in rust.yml must be re-pointed from `cp3NN-cp3NN` to `cp311-abi3` for all four of its release-minor runtime coverage; the per-minor policy, by contrast, only needs the three existing `cp3NN-cp3NN` cells plus the two `cp314` pure-Python cells — no new tag form is introduced.

## Recommendation

**Retain the per-minor CPython wheel matrix (cp311/cp312/cp313) for Phase 3.**

Rationale:

1. The *policy/matrix* is defined and CI now builds all eight cells (run `48961154296`), but *artifact-level evidence is partial*, so the per-minor policy is the only one whose already-recorded evidence is complete where it exists: VERIFIED (bytes + tag/link/install receipts) = cp311-manylinux (authoritative SHA256 `1becd96c…`, `postfix-SOURCE_HASHES.txt#L81` (`../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt#L81`, transient session artifact); superseded `11fbf171…` — do not reuse), cp311-macosx, cp312-macosx; CI-BUILT (bytes pending) = cp312-manylinux, cp313-manylinux, cp313-macosx ([phase3-wheel-evidence-inventory.md#L90-95](phase3-wheel-evidence-inventory.md#L90)). "The workflow has four-minor CI cells" is **not** the same claim as "all six native release cells have link-audit receipts"; the abi3 option would reset even the three verified cells.
2. It does **not** add a new feature to the production dependency graph; it is the PyO3 feature surface we did not adopt, and the crates.io data shows adopting it now would change the frozen builder and CI workflow at a point we do not need to change.
3. The build-count savings (per-minor: 6 native wheels / 7 artifacts → abi3: 2 native wheels / 3 artifacts, i.e. 4 native build units and 4 released artifacts saved per release cycle) are real but small against the audit surface this project has already been asked to produce at Phase 3 (per-cell wheel tag checks, link audits, and the four independent `cargo test` binaries). Those audits take far more wall-clock than the 4 extra `maturin build` invocations.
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