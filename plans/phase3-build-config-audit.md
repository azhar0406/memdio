# Phase 3 — Build-Config Audit (D-5, re-dispatch)

**Date:** 2026-12-12 · **Mode:** read-only (no source edited, no builds run, no benchmarks, no remote hosts used) · **Auditor:** developer agent (Qwen4 Max)
**Scope / evidence basis (review finding 2):** the requested review basis is four sources — `memdio-rs/Cargo.toml`, the repository **root** `pyproject.toml` (the only `pyproject.toml` in the repo; `memdio-rs/pyproject.toml` does not exist), `memdio-rs/rust-toolchain.toml`, and PyO3 0.26.0 crate facts. This audit additionally examines `memdio-rs/build.rs`, CI (`.github/workflows/rust.yml`), runbooks, wheel artifacts, hash manifests, and vendored pyo3 build-script sources. Every finding below is tagged **[BASIS]** (established from the four requested sources) or **[EXTENDED]** (outside that basis; established by separately verifiable evidence — precise file:line citations plus captured read-only commands in §10, or cited immutable evidence records). Extended findings B2/B2a/B3/B4/B8 were **not** re-verified by the reviewer's four-file review; their evidence status is stated per finding.
**Revision:** R-2b fix applied 2026-12-12 (§10.5); review-closure revision applied 2026-12-12 addressing all 10 findings of `plans/review-phase3-build-config-20261212.md` (disposition table: §11). That review's line references target the initial revision of this audit; where R-2b had already fixed an item, §11 says so.

## 0. Release-matrix context (supervisor decision, 2026-12-12)

Recorded verbatim in `plans/phase3-wheel-evidence-inventory.md:3` and `plans/phase3-abi3-decision.md:3`:

- **Release artifacts = 7:** 6 native wheels (Linux x86_64 cp311/cp312/cp313 `manylinux_2_34_x86_64`; macOS arm64 cp311/cp312/cp313) + 1 pure-Python `py3-none-any` (`plans/phase3-wheel-evidence-inventory.md:3`; target rows `plans/phase3-wheel-matrix.md:9–13`; `plans/phase3-linux-targets.md:142–143`).
- **8 runtime cells = 4 minors × 2 OS are CI testing cells**; **cp314 wheels are CI-buildability only, NOT release wheels** — CPython 3.14 installs ship the pure-Python fallback (`plans/phase3-wheel-evidence-inventory.md:3`; `plans/phase3-abi3-decision.md:3,82`).
- **Authoritative cp311-Linux release bytes = SHA256 `1becd96cc11da290286448a489f2774e388669696ab932bb74e7f886e67b18d2`** (329,668 B; `.so` 755,536 B) per the frozen manifest (`.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt:81–84`; `plans/phase3-linux-targets.md:30,44`; `plans/phase3-install-matrix-test-plan.md:24`). The `11fbf171…df05` generation (330,336 B) is **superseded** (`plans/phase3-consistency-check.md:130–140`; `plans/phase3-linux-targets.md:45`).

Consequence for this audit: the `dist/…cp314…whl` files examined below are **buildability evidence only**, not release artifacts; the E4-validated release-lineage wheels are cp311-Linux and cp312-macOS (manifest `postfix-SOURCE_HASHES.txt:77–84`).

## Verdict (TL;DR)

**No builds were run for this audit** (review finding 1). The manifests establish *declared configuration*, not successful compilation; `cargo metadata` (§10.1) confirms the declared configuration only. The statement "the crate builds cleanly for the per-minor matrix" is **not established by this manifest review** — it rests on the cited immutable E4 evidence records and their recorded verification methods: E4 rebuilt-and-validated cp311-manylinux_2_34 and cp312-macOS wheels (`.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt:77–84`; portability PASS rows `.cao-tasks/20261205-phase0-resume/e4-execution-result.md:13–14`, verified there via sha256 identity plus `readelf -d`/`--dyn-syms` (Linux) and `otool -L`/`nm -u` (macOS); cp311 artifact re-validated on a fresh isolated host with sha256 match before install, `postfix-SOURCE_HASHES.txt:84`), built with maturin 1.16.0 (`plans/phase3-linux-targets.md:30` for the Linux wheel; `plans/phase3-remote-runbook-mac.md:62,319–321` for the mac leg) at the pinned Rust 1.79.0 (`memdio-rs/rust-toolchain.toml:13`; `plans/phase3-remote-runbook-agent37.md:36–37,189`). The local cp314-macOS wheel in `dist/` is **buildability evidence only** (artifact `dist/memdio_rs-0.1.0-cp314-cp314-macosx_11_0_arm64.whl`, `dist-info/WHEEL:2` `Generator: maturin (1.16.0)`; CI-buildability only per §0) — not an E4-validated release wheel. No hard compile blocker is *visible in the declared configuration* (`Cargo.toml` / `build.rs` / `rust-toolchain.toml`, §10.1). What blocks a *clean, reproducible multi-target release build* is packaging/CI/runbook configuration:

1. **The native crate has no `pyproject.toml`** (`memdio-rs/pyproject.toml` absent; the repo's only `pyproject.toml` is the root hatchling one) — **no package-local PEP 517 configuration is declared** for `memdio-rs/`, no `Requires-Python` in wheel metadata, maturin version unpinned (B1). [BASIS for absence; EXTENDED for metadata/runbook consequences]
2. **Agent37 runbook integrity gate cites stale source hashes** — following it literally stops the remote build (B2); its recorded wheel SHA256 is also the superseded generation (B2a).
3. **CI floats maturin and omits the manylinux policy flag** — CI wheels are not tag-identical to the release targets (B3).
4. **`dist/memdio_rs-native-…whl` is a mislabeled copy** — its internal distribution name is still `memdio-rs` (B4).
5. **`rust-toolchain.toml` lacks `clippy`** — a **verification-environment recommendation, not a wheel-build blocker**: the project's verify loop requests clippy, but wheel builds do not invoke it (B5, review finding 7). [BASIS]

Details, evidence, and exact fixes with file:line below.

---

## 1. File inventory (what actually exists)

| Requested file | Status |
|---|---|
| `memdio-rs/Cargo.toml` | EXISTS — 63 lines, audited §2 |
| `memdio-rs/pyproject.toml` | **DOES NOT EXIST** (verified: `ls memdio-rs` → bench, build.rs, Cargo.lock, Cargo.toml, README.md, rust-toolchain.toml, src, target, tests — §10.5 command C1). The **only** `pyproject.toml` in the repo is the **root** `./pyproject.toml` (hatchling backend for the pure-Python `memdio` distribution, `pyproject.toml:1–3,63–64`). No `[tool.maturin]` section exists anywhere in the repo (grep over `*.toml` for `maturin|module-name|python-source` matches only a comment in `memdio-rs/rust-toolchain.toml:10` — §10.5 command C2). |
| `memdio-rs/rust-toolchain.toml` | EXISTS — 15 lines, audited §4 |
| `memdio_rs_native/` source dir | **DOES NOT EXIST in the repo** (`find . -maxdepth 3 -type d -name 'memdio_rs*'` → only `./memdio_rs` — §10.5 command C1). The `memdio_rs_native` package is *generated by maturin inside the wheel* (§6). The repo's Python package is `memdio_rs/` (pure fallback). |

maturin therefore builds in **Cargo.toml-fallback mode** (pure-Rust layout): distribution metadata comes from `[package]` (`memdio-rs/Cargo.toml:2–3`), the module name defaults to `[lib] name` (`memdio-rs/Cargo.toml:10`). This works (E4 evidence, §0/Verdict) but is the root of B1/B4.

## 2. `memdio-rs/Cargo.toml` — line-by-line

| Lines | Setting | Assessment |
|---|---|---|
| 2–3 | `name = "memdio-rs"`, `version = "0.1.0"` | OK. **This name becomes the wheel distribution name** — verified in artifact `dist/memdio_rs-0.1.0-cp314-cp314-macosx_11_0_arm64.whl` → `memdio_rs-0.1.0.dist-info/METADATA:2` (`Name: memdio-rs`). It is *not* `memdio_rs_native` — see B4. Version skew vs `memdio` 0.2.0 (`pyproject.toml:7`) noted in B7. |
| 4 | `edition = "2021"` | OK at the 1.79.0 pin (`memdio-rs/rust-toolchain.toml:13`); confirmed by `cargo metadata` (`edition=2021`, §10.1). |
| 9–11 | `[lib] name = "memdio_rs_native"`, `crate-type = ["cdylib", "rlib"]` | OK and required: matches `#[pymodule] fn memdio_rs_native` at `memdio-rs/src/lib.rs:650`. `cdylib` → wheel extension; `rlib` → `cargo test`/bench link target. Confirmed by `cargo metadata` target list (§10.1). |
| 20–27 | `bench = []` feature + `[[bench]] required-features = ["bench"]` | OK. Keeps criterion out of the default/wheel graph. CI compiles it explicitly (`.github/workflows/rust.yml:51–56`). |
| 30 | `flate2 = "1.1.11"` | OK. Locked 1.1.11 (`memdio-rs/Cargo.lock:239–240`); MSRV 1.67.0 (`~/.cargo/registry/src/index.crates.io-1949cf8c6b5b557f/flate2-1.1.11/Cargo.toml:14`) ≤ 1.79. |
| 39 | `pyo3 = { version = "0.26", features = ["extension-module", "auto-initialize"] }` | Functionally OK — see §3. Comment at 31–38 is partially wrong (B6). Locked 0.26.0 (`memdio-rs/Cargo.lock:514–515`). |
| 46–52 | dev-dep `criterion 0.5` (`async_tokio`) | OK, dev-only (`cargo metadata` kind=dev, §10.1). Locked graph: clap 4.5.20 (`memdio-rs/Cargo.lock:124–125`), **clap_lex 0.7.7** (`memdio-rs/Cargo.lock:143–144`, not 1.1.2), half 2.4.1 (`:317–318`), tokio 1.41.1 (`:753–754`). The comments claiming otherwise are stale (B6). |
| 54–55 | `[profile.release] lto = false` | Present in the frozen manifest source (Cargo.toml MD5 `c3ab9fad…` = tag `v0.2.0`, §10.1 item 4). No rationale comment in the file; no evidence either way about intent — not a blocker. Optional future tuning only. |
| 57–63 | build-dep `pyo3-build-config 0.26` + `resolve-config` | OK. Same resolver pyo3-ffi uses (comment `memdio-rs/Cargo.toml:58–60`); build-kind confirmed by `cargo metadata` (§10.1); locked 0.26.0 (`memdio-rs/Cargo.lock:531–532`). Never enters the wheel runtime graph. |

`Cargo.lock` is present and committed (MD5 `f9ab2972…` unchanged since the lock snapshot, `.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt:36`). **Observable mismatch (review finding 8):** the comments at `memdio-rs/Cargo.toml:15–16` name `clap_lex 1.1.2`, while the lock pins `clap_lex 0.7.7` (`memdio-rs/Cargo.lock:143–144`) — a stale-comment fact. **`memdio-rs/Cargo.lock:3` is `version = 4`.** Parser compatibility, with captured diagnostics (§10.4 probe P1): the pinned cargo 1.79.0 reads it (`cargo metadata --locked --offline`, exit 0, §10.1); the oldest installed toolchain, `cargo 1.74.0-nightly (e6aabe8b3 2023-09-26)` (`cargo +nightly-2023-09-30 --version`), rejects it — full `cargo metadata --locked --offline` → exit 101, `error: failed to parse lock file at: …/memdio-rs/Cargo.lock` / `Caused by: lock file version 4 requires -Znext-lockfile-bump`. **Rust 1.75 stable itself was not tested** (not installed; no toolchain install performed in this read-only audit), so the claim is limited to the demonstrated 1.74-era rejection; the comments' 1.75-builder scenario (`memdio-rs/Cargo.toml:16`, `memdio-rs/rust-toolchain.toml:4`) is stale regardless because the pin is 1.79.0 (`memdio-rs/rust-toolchain.toml:13`).

## 3. pyo3 features

All registry citations below are to the vendored crate `~/.cargo/registry/src/index.crates.io-1949cf8c6b5b557f/pyo3-0.26.0/` (the exact locked version, `memdio-rs/Cargo.lock:514–515`).

- **`extension-module`** — declared at `memdio-rs/Cargo.toml:39`; upstream declaration `extension-module = ["pyo3-ffi/extension-module"]` (registry `Cargo.toml:125`). **Source-verified implementation facts (review finding 5):** `is_extension_module()` reads `CARGO_FEATURE_EXTENSION_MODULE` (`pyo3-build-config-0.26.0/src/impl_.rs:870–873`); `is_linking_libpython_for_target()` returns true only for Windows/AIX/Android **or when `extension-module` is NOT enabled** (`impl_.rs:885–892`); pyo3-ffi's build script emits `cargo:rustc-link-lib` only under `if is_linking_libpython() && !interpreter_config.suppress_build_script_link_lines` (`pyo3-ffi-0.26.0/build.rs:199–201`, the sole link-lib emission at `:152–177`). Hence on macOS/Linux with this feature the cdylib keeps CPython symbols undefined — the mechanism documented at `memdio-rs/build.rs:12–19` and empirically confirmed on the E4 wheels (0 DT_NEEDED libpython, 78 undefined Py symbols: `.cao-tasks/20261205-phase0-resume/e4-execution-result.md:14`; mac: 77 undefined Py symbols, no Python.framework, `e4-execution-result.md:13`). The macOS `-undefined`/`dynamic_lookup` cdylib args are pyo3's own convention, emitted by `pyo3-build-config-0.26.0/src/lib.rs:61–69` (`add_extension_module_link_args`, writeln at `:67–68`) and duplicated by `memdio-rs/build.rs:94–95`. CI asserts both invariants fail-closed: Linux `readelf` checks at `.github/workflows/rust.yml:128–169` (wheel glob `:144`), macOS `nm -u`/`otool -L` checks at `rust.yml:171–220` (wheel glob `:187`) — line numbers as of the Verification pass (§10; the file gained an uncommitted 16-line step after the initial audit). [EXTENDED: registry sources + E4 records + CI, all cited]
- **`auto-initialize`** — declared as an empty feature `auto-initialize = []` (registry `Cargo.toml:110`). **Source-verified (review finding 5):** its only code effect is in `pyo3-0.26.0/src/interpreter_lifecycle.rs:90–101` (`ensure_initialized()` calls `initialize()` under `#[cfg(all(feature = "auto-initialize", …))]` at `:98–101`; the comment at `:92–97` states "extension modules don't care about auto-initialize"). It appears **nowhere** in `pyo3-ffi-0.26.0/build.rs` or `pyo3-build-config-0.26.0/src/` (grep, §10.4 P5) — it has no linking semantics. **No `compile_error!` gates the `extension-module` + `auto-initialize` combination in 0.26.0** — `grep -rn 'compile_error!' src/` excluding doc comments returns nothing (§10.1 item 2). The `memdio-rs/Cargo.toml:35–38` comment claiming it "lets pyo3-ffi link the shared Python library for the standalone test/bench binaries" is wrong — that linking is done entirely by `build.rs` (§5). Keep the feature (tests rely on implicit init); fix the comment (B6).
- **No `abi3-py3*` feature** — the abi3 family exists upstream (registry `Cargo.toml:61` ff.) but nothing in memdio-rs activates it (`memdio-rs/Cargo.toml:39`; `cargo metadata` features list, §10.1). **Policy vs consequence (review finding 9):** the per-minor strategy is a *project decision*, cited as such — `plans/phase3-abi3-decision.md:3` ("Abandon the abi3-py311 trial. Keep the per-minor CPython matrix…"), not inferred from the missing feature; the missing feature is only evidence of the current configuration. **Technical consequence (source-verified):** without abi3, a discoverable CPython interpreter is mandatory — `have_python_interpreter()` returns false when `PYO3_NO_PYTHON` is set (`pyo3-build-config-0.26.0/src/impl_.rs:841–843`), and the resolver then fails with `ensure!(abi3_version.is_some(), "An abi3-py3* feature must be specified when compiling without a Python interpreter.")` (`impl_.rs:1955–1959`); the observed exit-101 symptom is recorded at `memdio-rs/build.rs:56–67` (citing `cargo-portability-fix-3-result.md`). Every target cell therefore needs `--interpreter`/`PYO3_PYTHON` pinned, which both runbooks (`plans/phase3-remote-runbook-agent37.md:249–250`; `plans/phase3-remote-runbook-mac.md:314`) and the CI python-guard (`.github/workflows/rust.yml:75–93`) do.
- **MSRV / Python coverage — advertised support vs project validation (review finding 6):** pyo3 0.26.0 declares `rust-version = "1.74"` (registry `Cargo.toml:14`) ≤ pin 1.79.0 ✓, and its release notes advertise "support for Python 3.14 and free-threaded Python 3.14t" (quoted with source at `plans/phase3-abi3-decision.md:29`). **That is PyO3's advertised capability, NOT proof that this project's extension builds and imports on every minor.** Project validation status per cell: **cp311-Linux** — E4 build + link/portability validation recorded (`e4-execution-result.md:14`; `postfix-SOURCE_HASHES.txt:81–84`); **cp312-macOS** — E4 build + validation recorded (`e4-execution-result.md:13`; `postfix-SOURCE_HASHES.txt:77–80`); **cp313** — *pending* wheel/link/install evidence (`plans/phase3-wheel-matrix.md:11`); historical CI shows macOS cp313 wheels built (`plans/phase3-wheel-matrix.md:25`) but no release validation; **cp314** — buildability only (local `dist/` artifact §10.4 P2; CI ubuntu cp314 build record `plans/phase3-wheel-matrix.md:25`), and per §0 cp314 is **not a release target** (3.14 ships the pure-Python fallback). Import-level validation for the release cells is the install-matrix work (`plans/phase3-install-matrix-test-plan.md:24` ff.), not established by this audit.

## 4. `memdio-rs/rust-toolchain.toml`

- `:13` `channel = "1.79.0"` — OK; matches both runbooks (`plans/phase3-remote-runbook-agent37.md:189`; `plans/phase3-remote-runbook-mac.md:158`) and CI (`.github/workflows/rust.yml:42,98`). rustup auto-selects it for any cwd inside `memdio-rs/` — observed active (§10.1: `rustup toolchain list` → `1.79.0-aarch64-apple-darwin (active)`).
- `:14` `profile = "minimal"` + `:15` `components = ["rustfmt", "cargo"]` — **`clippy` is missing** (B5). This is a **process/verification-environment gap, not a wheel-build blocker** (review finding 7): `rust-ai-tooling.md:44` requests clippy in the project verify loop, and on a fresh builder (Agent37 installs `rustup toolchain install 1.79.0 --profile minimal`, `plans/phase3-remote-runbook-agent37.md:189`) `cargo clippy` would fail with "component not installed" — but `maturin build`/`cargo build` never invoke clippy, so wheel production is unaffected.
- No `targets = […]` — fine for the chosen strategy (native builders per platform; no cross-compilation: `plans/phase3-linux-targets.md:40` uses the native `quay.io/pypa/manylinux_2_34_x86_64` container, "x86_64 only; no QEMU/emulation"). If a mac→linux cross build were ever attempted, pyo3 without abi3 additionally needs cross interpreter configuration; the plans correctly avoid this.
- `:4–8` comments about rustc 1.75 / criterion instability are stale (B6; lockfile probe §10.4 P1).

## 5. `memdio-rs/build.rs` (155 lines) — sound

- Target-aware gating via `CARGO_CFG_TARGET_OS`/`CARGO_CFG_TARGET_ENV` (`memdio-rs/build.rs:84–85`), **not** host `cfg!` — cross-safe (rationale documented at `build.rs:69–75`).
- macOS: `-undefined` + `dynamic_lookup` (correct pyo3 spelling, no leading dash on the value) scoped to the cdylib via `cargo:rustc-cdylib-link-arg` (`build.rs:94–95`, spelling note `:90–93`).
- Windows/AIX/Android early-return (`build.rs:101–103`) — pyo3-ffi links libpython itself there.
- libpython re-added **only** for integration tests (`cargo:rustc-link-arg-tests`, `build.rs:124–127`), benches (`:130–133`), and lib unit tests via a generated `#[cfg(test)]` `#[link]` block kept alive by `#[used]` (`build.rs:138–154`, included at `memdio-rs/src/lib.rs:63`). The unscoped `cargo:rustc-link-search` (`build.rs:120`) adds a search path only — cannot leak into the cdylib (rationale `build.rs:46–49`).
- Interpreter resolution failure → emits nothing, never rescues the build (`build.rs:107–110`) — fail-closed, correct.
- No changes needed. (One inherent limitation, not a defect: the resolved interpreter is the build-host's (`build.rs:51–54`); cross-built *test* binaries would link the wrong libpython — irrelevant because cross builds produce only the cdylib and the plans use native builders, `plans/phase3-linux-targets.md:40`.)

## 6. maturin `module-name` / `python-source` and the `memdio_rs_native` layout

**Both settings are unset** — no `memdio-rs/pyproject.toml`, no `[tool.maturin]` anywhere (§1). Effective defaults, verified against the actual wheels in `dist/` (§10.4 commands P2–P3) and the E4 wheel record (`plans/phase3-linux-targets.md:31`):

- `module-name` defaults to `[lib] name` (`memdio-rs/Cargo.toml:10`) → `memdio_rs_native`. Because it differs from the package name (`memdio-rs`, `Cargo.toml:2`), maturin 1.16.0 emits a **generated shim package** rather than a top-level `.so`. Verified listing of `dist/memdio_rs-0.1.0-cp314-cp314-macosx_11_0_arm64.whl` (§10.4 P2):
  ```text
  memdio_rs_native/__init__.py                      # maturin shim:
      from .memdio_rs_native import *
      __doc__ = memdio_rs_native.__doc__
      if hasattr(memdio_rs_native, "__all__"): __all__ = memdio_rs_native.__all__
  memdio_rs_native/memdio_rs_native.cpython-314-darwin.so
  memdio_rs-0.1.0.dist-info/{METADATA,WHEEL,RECORD,sboms/memdio-rs.cyclonedx.json}
  ```
  Identical structure recorded for the E4 cp311 Linux wheel at `plans/phase3-linux-targets.md:31`.
- `python-source` unset → **pure-Rust layout**: the `memdio_rs` fallback is *not* vendored into the native wheel (verified listing above; mac runbook confirms the design, `plans/phase3-remote-runbook-mac.md:322–323`). This is exactly the intended separation (`memdio_rs/_loader.py:48–70`; `tests/test_rust_loader_optin.py:150–172`). **Do not** set `python-source` to the `memdio_rs` dir — it would merge the fallback into the native wheel and break the install-order design (`plans/phase3-wheel-matrix.md:50`).
- Import namespace `memdio_rs_native` ≠ distribution name `memdio-rs` (METADATA:2, §10.4 P2). The loader imports the namespace (`memdio_rs/_loader.py:56–70`, works); anything addressing the *distribution* by `memdio_rs_native` (pip install/uninstall/metadata) will not find it (B4).
- Wheel METADATA (artifact `dist/memdio_rs-0.1.0-cp314-…whl` → `memdio_rs-0.1.0.dist-info/METADATA`, 7 lines, dumped §10.4 P2): `Name: memdio-rs` (:2), `Version: 0.1.0` (:3), **no `Requires-Python`**, no `Requires-Dist` (correct — the extension has no Python deps). `WHEEL:2` `Generator: maturin (1.16.0)`, `WHEEL:4` `Tag: cp314-cp314-macosx_11_0_arm64`. Missing `Requires-Python` is a B1 consequence.
- Root `pyproject.toml:63–64` (`[tool.hatch.build.targets.wheel] packages = ["memdio", "memdio_rs"]`) ships the fallback in the pure `memdio-0.2.0-py3-none-any.whl`; verified it contains exactly `memdio_rs/__init__.py` + `memdio_rs/_loader.py` and zero `.pyc`/`__pycache__` entries (§10.4 P3). No namespace collision between the two wheels. (E4 pure-wheel record: `postfix-SOURCE_HASHES.txt:85–87`, `e4-execution-result.md:15`.)
- Local kache (`.cargo/config.toml:13–14`, `build.rustc-wrapper = "kache"`) applies to local `memdio-rs` builds via directory discovery (comment `.cargo/config.toml:3–4`); it is **not** inside the `memdio-rs`-only tarball the runbooks transfer (`tar -czf memdio-rs.tgz -C .. memdio-rs`, `plans/phase3-remote-runbook-agent37.md:236`), so remote builders are unaffected. Per `rust-ai-tooling.md:25`: do not modify/disable it.

## 7. Blockers and exact settings to change (file:line)

### B1 — HIGH · Native crate has no `pyproject.toml` (`memdio-rs/pyproject.toml` absent; the root `pyproject.toml` is hatchling-only) [BASIS + EXTENDED]
**Evidence:** file absent (§1, §10.5 C1); the repo's only `pyproject.toml` declares `hatchling` for the root `memdio` project (`pyproject.toml:1–3,6–7`) and packages `memdio`/`memdio_rs` (`pyproject.toml:63–64`) — **no package-local PEP 517 configuration is declared for `memdio-rs/`** (review finding 3 wording). `memdio-rs/README.md:29–34` documents only the maturin CLI. Wheel METADATA lacks `Requires-Python` (§6, §10.4 P2). No maturin version is pinned anywhere in the repo: CI floats it (`.github/workflows/rust.yml:101`), the Agent37 runbook installs it unpinned (`plans/phase3-remote-runbook-agent37.md:184`); the mac host merely happens to have 1.16.0 (`plans/phase3-remote-runbook-mac.md:62`), and the Linux plan explicitly demands the pin (`plans/phase3-linux-targets.md:44`). **No claim is made about the outcome of `pip wheel memdio-rs/` or `python -m build`**: no reproduction was captured (read-only audit); build behavior can depend on the invoking directory, tool, and backend configuration (review finding 3). [BASIS for absence/root-backend facts; EXTENDED for wheel-metadata/runbook facts, cited]
**Fix — create `memdio-rs/pyproject.toml`** (new file; metadata mirrors `memdio-rs/Cargo.toml:2–3` and root `pyproject.toml:14`):
```toml
[build-system]
requires = ["maturin~=1.16.0"]
build-backend = "maturin"

[project]
name = "memdio-rs"            # KEEP: CI globs memdio_rs-*.whl (rust.yml:144,187; tag-assert glob :123) and runbook filename gates depend on it
version = "0.1.0"             # keep in sync with Cargo.toml:3
requires-python = ">=3.11"    # native interpreter policy, justified below (review finding 4)

[tool.maturin]
module-name = "memdio_rs_native"   # pin the default explicitly; matches Cargo.toml:10 and src/lib.rs:650
# python-source: deliberately UNSET (pure-Rust layout; see §6)
```
**`requires-python` justification (review finding 4):** the root floor `>=3.11` (`pyproject.toml:14`) alone does not dictate the native distribution's policy. The native policy comes from the release matrix: native wheels target cp311/cp312/cp313 only, and CPython 3.14 installs use the pure-Python fallback (`plans/phase3-wheel-evidence-inventory.md:3`; `plans/phase3-abi3-decision.md:3`; target rows `plans/phase3-wheel-matrix.md:9–13`). `>=3.11` therefore matches the lowest supported native minor (cp311); the upper end is enforced by the per-minor wheel tags themselves (a cp314 interpreter finds no matching native wheel and falls back), not by `requires-python`. If the supervisor later narrows the native floor, this field must change with the matrix.
**Sync note:** with `[project]` present, maturin reads version/name from it — keep the two files synchronized (or use `dynamic = ["version"]` so maturin keeps taking it from Cargo.toml).
**Release-process requirement (not a PEP 517/PyO3 fact; review finding 4):** adding this file changes the frozen-source set tracked by the hash manifest `.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt:28–49` (lock-snapshot table). Regeneration step: recompute `md5 -q <path>` for every changed/added file, update the manifest's current-MD5 column, and update the runbook freeze tables that gate remote builds (`plans/phase3-remote-runbook-mac.md:232–250`, v0.2.0-tag-based; `plans/phase3-remote-runbook-agent37.md:239–242`) before any remote build (see B2).

### B2 — HIGH (Agent37 leg) · Stale integrity hashes in the runbook
**Evidence status (review findings 2, 10):** EXTENDED-basis observation — outside the reviewer's four-file basis; verified by the read-only `md5 -q` / `git show v0.2.0:<path> | md5 -q` captures in §10.1 item 4 (2026-12-12, HEAD `68fbb79`) plus the cited runbook/manifest lines. Audit-verified; not re-verified by the reviewer.
**Evidence:** `plans/phase3-remote-runbook-agent37.md:240–241` cites `lib.rs → 91ec9acd…`, `Cargo.toml → 31182713…`. Current committed files (verified `md5 -q`, §10.1 item 4; identical to tag `v0.2.0`):
- `memdio-rs/src/lib.rs` → `2d4695c4ffa1f90340366129f130f79e`
- `memdio-rs/Cargo.toml` → `c3ab9fad24b76c8c9f5ac1b616bbb4fd`
- `memdio-rs/build.rs` → `8ecf0a8ea337d392625eb87882d64dca`
`31182713…` matches **no** recorded Cargo.toml hash (prior `6c57efad…`, current `c3ab9fad…`, `.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt:35`). The runbook's fail-closed MD5 gate (§6.1, `plans/phase3-remote-runbook-agent37.md:239–242`) stops if applied to its own examples. The current column of `postfix-SOURCE_HASHES.txt:34–38` is correct.
**Fix:** `plans/phase3-remote-runbook-agent37.md:240–241` — replace the example hashes with `lib.rs → 2d4695c4…`, `Cargo.toml → c3ab9fad…` (or point solely at the postfix-SOURCE_HASHES current column). The **mac runbook is already consistent**: its v0.2.0 freeze table (`plans/phase3-remote-runbook-mac.md:232–250`) matches every current file hash (verified §10.1 item 4).

### B2a — HIGH (Agent37 leg) · Runbook records the SUPERSEDED wheel SHA256
**Evidence status (review findings 2, 10):** EXTENDED-basis observation — verified by the `grep -rn '11fbf171'` capture (§10.4 P4) and the cited immutable manifest/consistency-check records; supervisor decision recorded at `plans/phase3-wheel-evidence-inventory.md:3`. Audit-verified; not re-verified by the reviewer.
**Evidence:** `plans/phase3-remote-runbook-agent37.md:274–278` labels `11fbf171e966d46e57094a50d82a8fce8faad344ad3c1a95c5360cc7e244df05` (330,336 B; `.so` 761,400 B) as "Recorded SHA256". Per the supervisor decision (§0) the authoritative release bytes are `1becd96c…b18d2` (329,668 B; `.so` 755,536 B) per the frozen manifest (`postfix-SOURCE_HASHES.txt:81–84`); `11fbf171…` is superseded (`plans/phase3-consistency-check.md:130–140`; `plans/phase3-linux-targets.md:44–45`; `plans/phase3-wheel-evidence-inventory.md:3`). This exact discrepancy is already flagged by `plans/phase3-consistency-check.md:130–140`, which also notes the runbook's §6.3 treats the freshly-built SHA as source-of-truth, so it does not hard-block — but the "recorded" label must not point at superseded bytes.
**Fix:** `plans/phase3-remote-runbook-agent37.md:275–278` — replace the recorded SHA256/size/SO-size with the manifest values (`1becd96c…b18d2`, 329,668 B, 755,536 B; `postfix-SOURCE_HASHES.txt:81–84`).

### B3 — HIGH (release reproducibility) · CI floats maturin, omits manylinux policy
**Evidence status (review findings 2, 10):** EXTENDED-basis observation — verified by direct reads of the working-tree `.github/workflows/rust.yml` (§10.1 item 3; note the uncommitted +16-line drift, B8) and the cited plan/runbook lines. Audit-verified; not re-verified by the reviewer.
**Evidence:** `.github/workflows/rust.yml:101` `python -m pip install --upgrade pip maturin` (unpinned) vs `plans/phase3-linux-targets.md:44` "pin the exact version used for the E4 wheel, **1.16.0** … Do not float `latest`". `rust.yml:110` `maturin build --release --interpreter …` has **no `--compatibility`** → maturin auto-detects the build host's glibc policy; the recorded E5 finding F5 shows a plain build "may tag the host glibc 2_36 instead of 2_34" (`plans/phase3-remote-runbook-agent37.md:259–261`; wrong-filename recovery `:377–378`). Any host-dependent tag ≠ the release floor `manylinux_2_34_x86_64` (`plans/phase3-wheel-matrix.md:9–11`). The Agent37 runbook already pins the flag (`plans/phase3-remote-runbook-agent37.md:249–252`). The new uncommitted CI tag-assert step (`rust.yml:112–127`) checks the *Python* tag only — it does not address the platform policy or the maturin pin.
**Fix (exact):**
- `rust.yml:101` → `run: python -m pip install --upgrade pip "maturin==1.16.0"`
- `rust.yml:110` (Linux leg) → add `--compatibility manylinux_2_34`, e.g. split the step or use an `if: runner.os == 'Linux'` variant: `(cd memdio-rs && maturin build --release --compatibility manylinux_2_34 --interpreter "…")`. Alternatively (preferred per plan): declare CI wheels *build-proof only* and produce release wheels exclusively in `quay.io/pypa/manylinux_2_34_x86_64` (`plans/phase3-linux-targets.md:40–45,75`). macOS leg needs no flag (default `macosx_11_0_arm64` matches the E4 mac wheel, `postfix-SOURCE_HASHES.txt:77`).

### B4 — MED · Mislabeled distribution artifact
**Evidence status (review findings 2, 10):** EXTENDED-basis observation — verified by `cmp -s` (exit 0), `ls -l dist/` sizes, and `unzip -p … METADATA` captures (§10.1 item 5, §10.4 P2; 2026-12-12, HEAD `68fbb79`). Audit-verified; not re-verified by the reviewer.
**Evidence:** `dist/memdio_rs-native-0.1.0-cp314-cp314-macosx_11_0_arm64.whl` is **byte-identical** (`cmp -s` exit 0, §10.1 item 5; 289318 B each, `ls -l dist/`) to `dist/memdio_rs-0.1.0-cp314-…whl`; its METADATA still says `Name: memdio-rs` and its dist-info is `memdio_rs-0.1.0.dist-info` (§10.4 P2). Renaming the file does **not** rename the distribution: pip installs/uninstalls it as `memdio-rs`. `tests/test_rust_loader_optin.py:152` docstring ("ships as its own distribution (`memdio_rs_native`)") describes the *import namespace*, not a real distribution name — the test body asserts only namespace separation and loader behavior (`tests/test_rust_loader_optin.py:165–172`), never a metadata name, so nothing fails, but the artifact and docstring mislead the install matrix.
**Fix:** remove the renamed copy from `dist/` (artifact hygiene, not source), and correct the docstring at `tests/test_rust_loader_optin.py:152` to say distribution `memdio-rs`, import namespace `memdio_rs_native`. Do **not** rename the distribution to `memdio_rs_native` in Phase 3: it would break the CI wheel globs (`rust.yml:144,187`), the runbook fail-closed filename checks (`plans/phase3-remote-runbook-mac.md:321,325`), and the E4 artifact lineage (`postfix-SOURCE_HASHES.txt:77–84`).

### B5 — RECOMMENDATION (verification environment; NOT a build blocker) · Toolchain missing clippy [BASIS]
Reclassified per review finding 7: missing clippy does not block `maturin build`/`cargo build`; it is a gap against the project's own verify-loop guidance (`rust-ai-tooling.md:44`), which is a process requirement, not an explicitly stated release acceptance criterion.
**Fix:** `memdio-rs/rust-toolchain.toml:15` → `components = ["rustfmt", "cargo", "clippy"]`. Enables the `rust-ai-tooling.md:44` verify-loop step on fresh minimal builders (`plans/phase3-remote-runbook-agent37.md:189`); zero effect on wheel content. (Changes the frozen hash `922b98ce…` (`postfix-SOURCE_HASHES.txt:37`) → re-freeze with B1/B2.)

### B6 — LOW · Stale/incorrect comments (no behavior change) [BASIS + EXTENDED (registry/lock)]
- `memdio-rs/Cargo.toml:13–19` — claims criterion pulls `clap_lex 1.1.2` (edition2024) and references a rustc 1.75 builder; the lock actually pins `clap_lex 0.7.7` / `clap 4.5.20` (`memdio-rs/Cargo.lock:143–144,124–125`), and the pin is 1.79.0 (`memdio-rs/rust-toolchain.toml:13`). The bench-gating rationale stands; the specifics are stale.
- `memdio-rs/Cargo.toml:31–38` — attributes test/bench libpython linking to `auto-initialize`; the real mechanism is `build.rs` (§5). `auto-initialize` is an empty feature with no linking semantics (registry `Cargo.toml:110`, §3).
- `memdio-rs/rust-toolchain.toml:4–8` — same 1.75/criterion story. The lockfile-v4 probe (§10.4 P1) shows a 1.74-era nightly rejecting `Cargo.lock:3` (`version = 4`) with an explicit parser diagnostic; **1.75 stable was not tested** (not installed), so no claim is made about it — the comments are stale regardless because the pin is 1.79.0 (`memdio-rs/rust-toolchain.toml:13`).

### B7 — LOW · Version skew (release coordination, not a build blocker) [BASIS]
`pyproject.toml:7` `memdio 0.2.0` vs `memdio-rs/Cargo.toml:3` `0.1.0` vs `memdio_rs/__init__.py:38` `__version__ = "0.1.0"`; `extension_version()` returns `CARGO_PKG_VERSION` (`memdio-rs/src/lib.rs:582–584`). Decide one native-version policy before tagging Phase 3 wheels.

### B8 — INFO · Manifest drift on rust.yml (updated at verification)
**Evidence status (review findings 2, 10):** EXTENDED-basis observation — verified by `md5 -q` and `git diff HEAD` captures (§10.1 item 4, §10.2 row 4; 2026-12-12, HEAD `68fbb79`). Audit-verified; not re-verified by the reviewer.
At initial audit: working-tree MD5 `b37f2cdc98fc8641ac862ad5add8648e` ≠ re-frozen `f93482fbde4ba91d2295b79b3b943a2a` (`.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt:42`) with an empty `git diff HEAD` (stat-cache noise). **At the verification pass (§10) the file has a real uncommitted change:** `git diff HEAD` = +16 lines inserting an "Assert wheel tag matches matrix Python" step (`.github/workflows/rust.yml:112–127`, tag glob `:123`); working-tree MD5 now `676cbd77baf49197fa20c5f36c9f540a`, still ≠ the re-frozen manifest value. This shifted the link-invariant step/glob line numbers (corrections applied in §3, B1, B4). Not a maturin input; commit and re-freeze the manifest row when B3 lands.

### Minor observation (out of build scope) [EXTENDED]
`memdio_rs/__init__.py:36` imports numpy while its docstring at `memdio_rs/__init__.py:27` claims "No numpy … is required" — doc inconsistency in the fallback only; the pure wheel's numpy dependency comes via root `pyproject.toml:17`.

## 8. Verified NOT blockers

- `#[pymodule]` name ↔ `[lib] name` match (`memdio-rs/src/lib.rs:650` ↔ `memdio-rs/Cargo.toml:10`) — pyo3 hard requirement satisfied; confirmed by `cargo metadata` (§10.1).
- `extension-module` link contract + CI fail-closed invariant checks (`.github/workflows/rust.yml:128–169,171–220`) present; empirically PASS on the E4 wheels (`e4-execution-result.md:13–14`).
- pyo3 0.26.0 MSRV 1.74 (registry `Cargo.toml:14`) ≤ 1.79.0 pin (`memdio-rs/rust-toolchain.toml:13`); flate2 MSRV 1.67 (registry `Cargo.toml:14`); CI compiles the bench graph at 1.79 on every push (`.github/workflows/rust.yml:51–56`); historical green record: 12 successful jobs at `6f7ba48` (`plans/phase3-wheel-matrix.md:25`, citing `.cao-tasks/20261205-phase0-resume/ci-status-20261211.md:73`).
- Per-minor (no abi3) config matches the recorded **project policy decision** (`plans/phase3-abi3-decision.md:3`; policy vs technical consequence separated in §3, review finding 9); interpreter pinning present in both runbooks (`plans/phase3-remote-runbook-agent37.md:249–250`; `plans/phase3-remote-runbook-mac.md:314`) and the CI python-guard (`.github/workflows/rust.yml:75–93`).
- `build.rs` platform gating is target-aware (`memdio-rs/build.rs:84–85`); macOS linker flags correctly spelled (`:94–95`); no libpython leak path (`:120–133`; E4 evidence `e4-execution-result.md:13–14`).
- Native/fallback namespace separation intact in both wheels (§6 listings, §10.4 P2–P3; `memdio_rs/_loader.py:48–70`); no `__pycache__` in the pure wheel (§10.4 P3).
- kache wrapper config untouched (`.cargo/config.toml:13–14`; `rust-ai-tooling.md:25`) and absent from remote tarballs (`plans/phase3-remote-runbook-agent37.md:236`).

## 9. Suggested execution order (when edits are authorized — none performed here)

1. B1 + B5 (source-config changes) → commit → re-freeze MD5/SHA manifests (B2, B2a, B8).
2. B2/B2a runbook hash fixes; B3 CI pin + policy flag (or container-only release builds).
3. B4 artifact/docstring cleanup; B6 comment fixes; B7 version decision.
4. Re-run the verify loop per `rust-ai-tooling.md:40–49` (fmt/check/clippy/test/machete/deny via rust-mcp), then the release matrix per §0 (`plans/phase3-wheel-evidence-inventory.md:3`) and the install-order plan (`plans/phase3-install-matrix-test-plan.md:24` ff.; `plans/phase3-wheel-matrix.md:50`).

*All hashes/line numbers were captured read-only on 2026-12-12 from the working tree at HEAD `68fbb79` (tag `v0.2.0` = `b2467ac`); memdio-rs config files are committed and clean. `rust.yml` line numbers reflect the verification-pass state (§10) after an uncommitted +16-line drift.*

---

## 10. Verification (2026-12-12, read-only, same day as audit)

Supervisor request: confirm the audit's claims via `cargo metadata --no-deps` and pyo3 feature inspection; correct anything wrong. **Result: all substantive claims hold; four line-number/wording corrections applied (listed below). No blocker changed.** R-2b then required file:line evidence for every claim — see §10.4–10.5.

### 10.1 Commands run and results

1. **`cargo metadata --no-deps`** — run two ways, both read-only:
   - MCP `rust-mcp cargo-metadata` with `no_deps=true, locking_mode="frozen"` (first call returned decorated output; retried with JSON-line extraction → parsed OK).
   - Literal CLI: `cd memdio-rs && cargo metadata --no-deps --locked --offline --format-version 1` → **exit 0** (`--locked --offline` guarantee no lockfile write and no network).
   - Toolchain actually used: `rustup toolchain list` shows `1.79.0-aarch64-apple-darwin (active)` inside `memdio-rs/`; `cargo --version` → `cargo 1.79.0 (ffa9cf99a 2024-06-03)` — confirms §4's pin claim.
   - Output confirms every §2 claim:
     ```text
     workspace_members: [path+…/memdio-rs#0.1.0]   resolve: null (--no-deps)
     package: name=memdio-rs version=0.1.0 edition=2021 rust_version=null license=MIT
     features: {"bench": []}
     lib target: name=memdio_rs_native kind=[cdylib, rlib]
     dep: pyo3 req=^0.26 kind=normal features=[extension-module, auto-initialize] uses_default_features=true
     dep: flate2 req=^1.1.11 kind=normal
     dep: criterion req=^0.5 kind=dev features=[async_tokio]
     dep: pyo3-build-config req=^0.26 kind=build features=[resolve-config]
     ```
     Also listed: 5 integration-test targets (`_rs_ref`, `dsp_parity_and_ecc`, `_dbg2`, `codec_roundtrip`, `dsp_roundtrip`), the `benchmark` bench target, and `build-script-build` — consistent with §5's test/bench link scoping.
2. **pyo3 feature inspection** (vendored `pyo3-0.26.0` registry source, `~/.cargo/registry/src/index.crates.io-1949cf8c6b5b557f/pyo3-0.26.0/`):
   - `Cargo.toml:14` `rust-version = "1.74"` ✓ (≤ 1.79 pin).
   - `[features]`: `auto-initialize = []` (`Cargo.toml:110`, empty — no linking semantics, confirming the B6 comment finding), `extension-module = ["pyo3-ffi/extension-module"]` (`:125`), `default = ["macros"]` (`:119`), full `abi3` family (`:61` ff.) present but **not activated** by memdio-rs ✓ (§3 per-minor claim).
   - `grep -rn 'compile_error!' src/` (excluding doc comments) → **no matches**: no feature-conflict gate for `extension-module` + `auto-initialize` ✓.
3. **Line-citation re-checks** (all confirmed at verification time): `rust.yml:101` (unpinned maturin) ✓, `rust.yml:110` (no `--compatibility`) ✓, `rust.yml:56` (bench test) ✓, `rust.yml:42,98` (1.79.0) ✓; `plans/phase3-remote-runbook-agent37.md:240–241` (stale `91ec9acd…`/`31182713…`) ✓; `src/lib.rs:650` (`fn memdio_rs_native`), `:582–584` (`extension_version`), `:63` (generated link include) ✓; `Cargo.lock:3` `version = 4` ✓; locked `clap_lex 0.7.7` (`Cargo.lock:143–144`) ✓; root `pyproject.toml:7` (0.2.0), `:14` (>=3.11), `:63–64` (hatch packages) ✓; `memdio_rs/__init__.py:36` `import numpy as np` ✓; `rust-toolchain.toml:13–15` (1.79.0/minimal/[rustfmt,cargo]) ✓; `memdio-rs/pyproject.toml` still absent ✓.
4. **Hash re-check** (`md5 -q`): `Cargo.toml c3ab9fad…`, `build.rs 8ecf0a8e…`, `lib.rs 2d4695c4…`, `rust-toolchain.toml 922b98ce…`, `Cargo.lock f9ab2972…` — all identical to §7/B2, to the manifest current column (`postfix-SOURCE_HASHES.txt:34–38`) and to tag `v0.2.0` (`git show v0.2.0:<path> | md5 -q`) ✓. `rust.yml` **changed** between audit and verification (see B8, corrected).
5. **Wheel identity**: `cmp -s dist/memdio_rs-0.1.0-cp314-…whl dist/memdio_rs-native-0.1.0-cp314-…whl` → exit 0 (**byte-identical**, 289318 B each per `ls -l dist/`); renamed wheel's METADATA `Name: memdio-rs` ✓ (B4 strengthened from "same size" to byte-identical).
6. **Read-only guarantee**: `git status --porcelain memdio-rs` empty before and after every command batch; no builds, no edits outside this file.
7. **Evidence identity and captured outputs (review finding 10).** All commands below ran on **2026-12-12**, cwd `/Users/azhar/Documents/E-Drive/Projects/memdio`, working tree at **HEAD `68fbb79`** (tag `v0.2.0` = `b2467ac`); `memdio-rs/` clean, `.github/workflows/rust.yml` carrying the uncommitted +16-line drift (B8). Exact outputs:
   ```text
   $ md5 -q memdio-rs/Cargo.toml memdio-rs/build.rs memdio-rs/src/lib.rs \
         memdio-rs/rust-toolchain.toml memdio-rs/Cargo.lock .github/workflows/rust.yml
   c3ab9fad24b76c8c9f5ac1b616bbb4fd   (Cargo.toml)
   8ecf0a8ea337d392625eb87882d64dca   (build.rs)
   2d4695c4ffa1f90340366129f130f79e   (src/lib.rs)
   922b98ce0cbbf5a852d2b4621047f717   (rust-toolchain.toml)
   f9ab297218649f25379f9416366069ef   (Cargo.lock)
   676cbd77baf49197fa20c5f36c9f540a   (rust.yml, working tree; initial-audit value b37f2cdc98fc8641ac862ad5add8648e)
   $ ls -l dist/*.whl   (sizes)
   289318  memdio_rs-0.1.0-cp314-cp314-macosx_11_0_arm64.whl
   289318  memdio_rs-native-0.1.0-cp314-cp314-macosx_11_0_arm64.whl
   55820   memdio-0.2.0-py3-none-any.whl
   $ cmp -s dist/memdio_rs-0.1.0-cp314-…whl dist/memdio_rs-native-0.1.0-cp314-…whl ; echo $?
   0
   ```
   The first five values match the manifest current column (`postfix-SOURCE_HASHES.txt:34–38`) and tag `v0.2.0` (`git show v0.2.0:<path> | md5 -q`, identical outputs). Wheel METADATA/WHEEL fields quoted in §6/B1/B4 are from the `unzip -p` captures in P2.

### 10.2 Corrections applied at verification

| # | Was | Now | Why |
|---|---|---|---|
| 1 | §3: Linux checks `rust.yml:113–148`, macOS `:149–187` | Linux step `:128–169` (glob `:144`), macOS step `:171–220` (glob `:187`) | Uncommitted +16-line "Assert wheel tag" step (`:112–127`) inserted after `:110` shifted everything below |
| 2 | B1/B4: CI wheel globs `rust.yml:127,163` | `rust.yml:144,187` (+ new tag-assert glob `:123`) | same shift |
| 3 | B4: "byte-identical in size" | "byte-identical (`cmp -s` verified)" | stronger evidence gathered |
| 4 | B8: "diff empty, stat-cache noise, md5 b37f2cdc…" | real uncommitted +16-line change; md5 `676cbd77baf49197fa20c5f36c9f540a`; still ≠ re-frozen `f93482fb…` | rust.yml drifted again between audit and verification (concurrent work; HEAD still `68fbb79`) |

### 10.3 Supplements (new facts, no claim contradicted)

- `cargo metadata` reports `rust_version=null`: **`memdio-rs/Cargo.toml` declares no `rust-version` field**, so MSRV is enforced only by `rust-toolchain.toml` (and dependency MSRVs), not by cargo itself. Optional hardening: add `rust-version = "1.79"` to `[package]` when B1 is implemented.
- `uses_default_features=true` on pyo3 → the `macros` default feature is also active (registry `Cargo.toml:119`; needed for `#[pymodule]`/`#[pyfunction]`); audit §3's feature list was about *explicit* features and remains correct.
- The new CI tag-assert step (`rust.yml:112–127`) fail-closes wrong-Python wheels — it complements, and does not replace, the B3 fixes (maturin pin + manylinux policy are still absent at `:101`/`:110`).

### 10.4 R-2b evidence probes (read-only commands and results)

- **P1 — lockfile-v4 readability probe.** `cd memdio-rs && cargo +nightly-2023-09-30 metadata --locked --offline --format-version 1` (cargo `1.74.0-nightly (e6aabe8b3 2023-09-26)`, the oldest installed toolchain) → **exit 101**: `error: failed to parse lock file at: …/memdio-rs/Cargo.lock` / `Caused by: lock file version 4 requires -Znext-lockfile-bump`. Control on the pin: `cargo metadata --locked --offline --format-version 1` (1.79.0, full resolve) → **exit 0**. Method note: with `--no-deps` the same nightly exits 0 — `--no-deps` skips lockfile validation, so the full-metadata form is the meaningful probe. `git status --porcelain memdio-rs` clean after both. This replaces the earlier unverified "cargo ≥ 1.78" bound with empirical evidence (§2).
- **P2 — native wheel internals.** `unzip -l` / `unzip -p` on `dist/memdio_rs-0.1.0-cp314-cp314-macosx_11_0_arm64.whl` and `dist/memdio_rs-native-0.1.0-cp314-cp314-macosx_11_0_arm64.whl`: 6 members each — `memdio_rs_native/__init__.py` (147 B shim, content quoted §6), `memdio_rs_native/memdio_rs_native.cpython-314-darwin.so` (653648 B), `memdio_rs-0.1.0.dist-info/{METADATA,WHEEL,sboms/memdio-rs.cyclonedx.json,RECORD}`. METADATA (7 lines): `:2 Name: memdio-rs`, `:3 Version: 0.1.0`, no `Requires-Python`/`Requires-Dist`. WHEEL: `:2 Generator: maturin (1.16.0)`, `:3 Root-Is-Purelib: false`, `:4 Tag: cp314-cp314-macosx_11_0_arm64`. Both wheels' METADATA identical; `cmp -s` byte-identical (§10.1 item 5).
- **P3 — pure wheel internals.** `unzip -l dist/memdio-0.2.0-py3-none-any.whl`: `memdio_rs/` entries are exactly `__init__.py` (10145 B) and `_loader.py` (4384 B); `grep -c pyc` → 0. (Note: this local 2026-12-05 pure wheel is 55820 B; the E4-validated pure wheel in the manifest is 61538 B, `postfix-SOURCE_HASHES.txt:85–87` — different generations, both fallback-only.)
- **P4 — release-byte authority.** `grep -rn '11fbf171' plans .cao-tasks` → supersession documented at `plans/phase3-consistency-check.md:130–140,152`, `plans/phase3-linux-targets.md:45`, `plans/phase3-install-matrix-test-plan.md:24`, `plans/phase3-wheel-evidence-inventory.md:3`; manifest value at `postfix-SOURCE_HASHES.txt:81–84` and `e4-execution-result.md:14`. Runbook occurrence at `plans/phase3-remote-runbook-agent37.md:276` (→ B2a).
- **P5 — pyo3 link-behavior source reads (review finding 5).** Read-only inspection of the vendored registry sources (`~/.cargo/registry/src/index.crates.io-1949cf8c6b5b557f/`): `pyo3-build-config-0.26.0/src/impl_.rs:870–873` (`is_extension_module`), `:885–892` (`is_linking_libpython_for_target` — Windows/AIX/Android or `!is_extension_module()`), `:841–843` (`have_python_interpreter` / `PYO3_NO_PYTHON`), `:1955–1959` (no-interpreter `ensure!(abi3_version.is_some(), …)`); `pyo3-ffi-0.26.0/build.rs:152–177,199–201` (sole `cargo:rustc-link-lib` emission, gated); `pyo3-build-config-0.26.0/src/lib.rs:61–69` (macOS `-undefined`/`dynamic_lookup` cdylib args); `pyo3-0.26.0/src/interpreter_lifecycle.rs:90–101` (only `auto-initialize` code effect). `grep -rn 'auto-initialize' pyo3-ffi-0.26.0/build.rs pyo3-build-config-0.26.0/src/` → **no matches** (no build-script/linking usage). These are source-verified implementation facts, cited per claim in §3.

### 10.5 R-2b revision log (this revision)

Reviewer finding R-2b: the audit mixed evidenced manifest facts with unsupported claims (wheel/workflow/lockfile/runbook evidence not cited; pyproject path confusion). Actions:

1. **Citations added** for every previously uncited claim: E4 wheel provenance (Verdict, §3, §8 → `postfix-SOURCE_HASHES.txt:77–87`, `e4-execution-result.md:13–15`, `plans/phase3-linux-targets.md:30–31`, mac runbook `:62,319–323`); locked dependency versions (§2 → `Cargo.lock:124–125,143–144,239–240,317–318,514–515,531–532,753–754`); registry feature/MSRV lines (§3 → pyo3 `Cargo.toml:14,61,110,119,125`, flate2 `Cargo.toml:14`); wheel METADATA/WHEEL/layout claims (§6, B1, B4 → artifact members, P2); pure-wheel contents (§6 → P3); kache/tarball claims (§6, §8 → `.cargo/config.toml:13–14`, agent37 runbook `:236`, `rust-ai-tooling.md:25`); clippy mandate (B5 → `rust-ai-tooling.md:44`, runbook `:189`); CI green history (§8 → `plans/phase3-wheel-matrix.md:25`); python-guard range corrected to `rust.yml:75–93`; loader-test docstring citation corrected `:154` → `:152` and asserts cited `:165–172`.
2. **Unsupported claims deleted or replaced with evidence:**
   - "readable only by cargo ≥ 1.78" (external bound, unverified) → replaced by empirical P1 probe results (§2).
   - "`lto = false` deliberate per E4 reproducibility" (intent, no evidence) → replaced by "present in frozen source; no rationale comment; not a blocker" (§2).
   - "`pip wheel memdio-rs/` / `python -m build` cannot build" (behavioral claim, not executed) → replaced by the structural fact "no PEP 517 backend is declared for the native crate; only the maturin CLI is documented" (B1).
   - "ubuntu-latest (24.04, glibc 2.39) → manylinux_2_39" (runner facts, unverified) → replaced by the recorded E5 finding F5 host-glibc evidence (B3, agent37 runbook `:259–261,377–378`).
   - "E4 cp311 and cp312/cp314-macOS wheels" (cp314 is not an E4 wheel) → corrected: E4 = cp311-Linux + cp312-macOS (manifest); cp314-macOS = local buildability artifact, CI-only per §0 (Verdict).
3. **pyproject path disambiguated everywhere:** `memdio-rs/pyproject.toml` is always marked ABSENT (proposed new file in B1); the existing root `./pyproject.toml` (hatchling, `memdio` distribution) is always cited as `pyproject.toml:<line>` at repo root (§1, B1, B7, §6).
4. **New section §0** records the supervisor release-matrix decision with file citations; **new finding B2a** (superseded SHA256 in agent37 runbook `:274–278`) added with manifest/consistency-check citations; §9 execution order updated to include B2a and the §0 matrix.

**Conclusion:** B1–B8 (incl. B2a) stand as written with full citations and per-finding evidence status. No compile blocker is visible in the declared configuration at the pinned toolchain; successful builds are evidenced by the cited E4 records, not by this review (Verdict, review finding 1). The blockers remain packaging/CI/runbook-level; B5 is a verification-environment recommendation, not a build blocker (review finding 7). Release scope is governed by §0 (7 artifacts; cp314 CI-buildability only; authoritative cp311-Linux bytes `1becd96c…b18d2`).

---

## 11. Review response — `plans/review-phase3-build-config-20261212.md` (CHANGES_REQUESTED)

All 10 findings addressed in this revision. The review's audit line references target the **initial** revision; the R-2b revision (§10.5) had already fixed several items — both are noted below. Only `plans/phase3-build-config-audit.md` was edited.

| # | Finding (review file line) | Disposition | Where |
|---|---|---|---|
| 1 | "compiles cleanly / E4 proven" unsupported (`review:7–8`) | FIXED — Verdict now states no builds were run; the clean-build claim is explicitly "not established by this manifest review" and rests on cited immutable E4 records **with their verification methods** (sha256 identity, readelf/otool/nm, fresh-host re-validation). `cargo metadata` is labeled declared-configuration-only. R-2b had added the citations; this revision adds the evidence-status framing. | Verdict; §10.1; Conclusion |
| 2 | scope relies on files outside the four-source basis (`review:10–11`) | FIXED — header now defines the requested basis vs extended evidence and the [BASIS]/[EXTENDED] convention; B2, B2a, B3, B4, B8 each carry an explicit "Evidence status" line (audit-verified via §10 captures; not re-verified by the reviewer). | Header; B1–B8 evidence-status lines |
| 3 | "no PEP 517 build path" too absolute (`review:13–14`) | FIXED — reworded to "no package-local PEP 517 configuration is declared for `memdio-rs/`"; explicit statement that **no claim is made** about `pip wheel` / `python -m build` outcomes (no reproduction captured; read-only). R-2b had already deleted the behavioral claim; wording now matches the review's prescription. | Verdict item 1; B1 Evidence |
| 4 | `requires-python` prescription unjustified; frozen-set assertion unlabeled (`review:16–17`) | FIXED — new justification paragraph derives the native floor from the release matrix (cp311–cp313 native, cp314 fallback; inventory:3, abi3-decision:3, wheel-matrix:9–13), with the root floor cited as corroboration only; upper end explained via per-minor tags. Frozen-set note relabeled "Release-process requirement (not a PEP 517/PyO3 fact)" with the exact manifest (`postfix-SOURCE_HASHES.txt:28–49`) and regeneration steps (md5 recompute, manifest column update, runbook freeze tables mac:232–250 / agent37:239–242). | B1 |
| 5 | pyo3 link-behavior claims lack source evidence (`review:19–20`) | FIXED — §3 now cites the exact build-script/source lines for every implementation fact: `impl_.rs:870–873,885–892` (extension-module → no libpython link on macOS/Linux), `pyo3-ffi/build.rs:152–177,199–201` (sole link-lib emission + gate), `lib.rs:61–69` (macOS cdylib args), `interpreter_lifecycle.rs:90–101` + empty declaration `Cargo.toml:110` + zero build-script grep matches (auto-initialize has no link effect), `impl_.rs:841–843,1955–1959` (PYO3_NO_PYTHON/abi3 gate). Captured as probe P5. | §3; §10.4 P5 |
| 6 | "all 3.11–3.14 cells supported" under-evidenced (`review:22–23`) | FIXED — §3 splits PyO3's *advertised* support (release notes via abi3-decision:29) from *project validation*: cp311-Linux and cp312-macOS E4-validated (cited), cp313 pending (wheel-matrix:11), cp314 buildability-only and not a release target (§0); import-level validation assigned to the install-matrix plan. The "all cells supported ✓" phrasing is deleted. | §3 last bullet; §0 |
| 7 | clippy finding is process, not build blocker (`review:25–26`) | FIXED — B5 reclassified to "RECOMMENDATION (verification environment; NOT a build blocker)"; Verdict item 5 and §4 state wheel builds never invoke clippy; grouped separately from packaging/build blockers. | Verdict item 5; §4; B5 |
| 8 | 1.75 "cannot even parse" lacks cited diagnostic (`review:28–29`) | FIXED — §2 states the observable comment-vs-lock mismatch, then the parser claim with the captured diagnostic: `cargo 1.74.0-nightly (e6aabe8b3 2023-09-26)` full-metadata exit 101 `lock file version 4 requires -Znext-lockfile-bump` (P1), 1.79 control exit 0; explicitly notes **1.75 stable was not tested** (not installed) and limits the claim accordingly; B6 softened to match. R-2b had replaced the unverified "≥1.78" bound with P1; this revision adds the version string and the 1.75-not-tested limitation. | §2; B6; §10.4 P1 |
| 9 | per-minor "approved" inferred from missing features (`review:31–32`) | FIXED — §3 abi3 bullet now separates **policy** (project decision cited: `plans/phase3-abi3-decision.md:3`) from **technical consequence** (no abi3 → interpreter required, source-cited); missing activation is labeled evidence of current configuration only. R-2b had added the decision citation; framing now explicit. | §3 abi3 bullet; §8 |
| 10 | hashes/artifact facts lack reproducible evidence + identity (`review:34–35`) | FIXED — §10.1 item 7 adds evidence identity (date 2026-12-12, HEAD `68fbb79`, tag `v0.2.0`=`b2467ac`, working-tree state) and captured outputs (full MD5s, wheel sizes, `cmp` exit 0); P2/P3 carry the METADATA/WHEEL/listing captures; B2/B4/B8 marked audit-verified with commands, reviewer-unverified (finding 2 status lines). | §10.1 item 7; §10.4 P2–P3; B2/B4/B8 |

The review's "Supported observations" (`review:39–43`) required no change; they agree with §1–§4 of this audit.