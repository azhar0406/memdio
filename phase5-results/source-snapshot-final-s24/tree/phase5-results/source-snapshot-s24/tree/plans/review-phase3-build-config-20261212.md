CHANGES_REQUESTED

Scope: Read-only review of `plans/phase3-build-config-audit.md` against `memdio-rs/Cargo.toml`, the repository root `pyproject.toml` (no `memdio-rs/pyproject.toml` exists), `memdio-rs/rust-toolchain.toml`, and PyO3 0.26.0 metadata. No source files, runbooks, CI, artifacts, remote hosts, or Agent37 instances were modified or used. The audit identifies useful configuration gaps, but it mixes directly evidenced manifest facts with claims requiring wheel, workflow, lockfile feature, or runbook evidence that is not cited in the requested source set.

## Findings

1. **The claimed clean compilation and E4 proof are unsupported in this read-only audit** (`plans/phase3-build-config-audit.md:8`).
   The sentence says the crate “compiles cleanly today” and that specific wheels were proven, but no command output, artifact path/hash, or cited evidence record is supplied in the audit. The requested manifests establish declared configuration, not successful builds. Replace “proven” with “not established by this manifest review,” or cite the exact immutable evidence and its verification method. No builds were run for this review.

2. **The audit’s scope and conclusions rely on files outside the stated review basis without consistently citing them** (`plans/phase3-build-config-audit.md:3-5,10-15`).
   The audit says it covers `build.rs`, CI, runbooks, wheel contents, hashes, and generated metadata, while the requested R-2b basis is Cargo.toml, Python packaging configuration, rust-toolchain.toml, and PyO3 0.26 facts. Findings B2–B4 and B8 cannot be accepted as established solely from those requested sources. Mark them as out-of-scope observations with separately verifiable evidence, or include precise citations and evidence status for each.

3. **The “no PEP 517 build path” statement is too absolute** (`plans/phase3-build-config-audit.md:10,92-109`).
   The absence of `memdio-rs/pyproject.toml` is directly verifiable, and it does mean that this subdirectory has no local PEP 517 backend declaration. It does not by itself prove that every `pip wheel memdio-rs/` or `python -m build` invocation fails, because build behavior can depend on the invoking directory, backend configuration, and tool. Reword this as “no package-local PEP 517 configuration is declared,” and separately state the expected command behavior only with a captured reproduction.

4. **The proposed package metadata fix is not fully justified by the checked-in project metadata** (`plans/phase3-build-config-audit.md:94-109`).
   `pyproject.toml:14` supports `requires-python = ">=3.11"` for the root `memdio` distribution, but it does not prove that the native `memdio-rs` distribution must or should publish the same Python requirement. The recommendation should explain the native package’s supported interpreter policy and cite the release matrix before prescribing `requires-python` in a new file. Also, the comment that `[project]` metadata necessarily changes the frozen source set is a release-process assertion, not a PEP 517/PyO3 fact; identify the exact hash manifest and regeneration step if retained.

5. **The PyO3 feature conclusion is partly supported but the link-behavior claims are presented without sufficient source evidence** (`plans/phase3-build-config-audit.md:47-52`).
   `memdio-rs/Cargo.toml:39` does prove that the project enables `extension-module` and `auto-initialize`, and the local PyO3 0.26.0 manifest proves those feature names plus `abi3-py311` and the 1.74 Rust floor. The audit’s stronger statements about emitted link directives, `auto-initialize` having no link effect, and `PYO3_NO_PYTHON=1` behavior require citations to the relevant PyO3 build scripts or captured diagnostics. Label those as source-verified implementation facts and cite paths/lines, rather than presenting grep results and conclusions without evidence.

6. **The statement that all CPython 3.11–3.14 cells are supported is under-evidenced** (`plans/phase3-build-config-audit.md:51-52`).
   PyO3 0.26.0’s package metadata records Rust 1.74 and ABI3 feature declarations, but those facts alone do not prove this project’s native extension builds and imports on four Python minors. The audit must separate PyO3’s advertised support from project validation, and cite per-minor build/import evidence before using “all ... cells are supported.”

7. **The toolchain finding is a process requirement, not a demonstrated build blocker** (`plans/phase3-build-config-audit.md:14-15,54-59,129-130`).
   `rust-toolchain.toml:13-15` does omit `clippy`, and the project guidance requests clippy in its verification loop. However, missing clippy does not block the wheel build itself. Keep B5 as a verification-environment recommendation, but do not group it with packaging/build blockers unless the required gate is explicitly the acceptance criterion.

8. **The stale criterion and lockfile claims are not aligned with the cited manifest lines** (`plans/phase3-build-config-audit.md:40-45,132-135`; `memdio-rs/Cargo.toml:13-19`).
   The current lockfile does show `clap_lex 0.7.7`, while `Cargo.toml` comments mention `clap_lex 1.1.2`; that supports a stale-comment finding. It does not, without a cited cargo version or lockfile parser diagnostic, prove that a Rust 1.75 builder “cannot even parse” the lockfile or that the older builder was never viable. State the observable mismatch and cite an explicit compatibility source before asserting parser failure.

9. **The ABI3/per-minor conclusion should cite the project decision rather than infer it from missing features** (`plans/phase3-build-config-audit.md:51,151`).
   The manifest confirms no `abi3-py3NN` feature is declared, and PyO3 0.26.0 confirms those features exist upstream. Missing activation is evidence of the current project configuration, not proof that the per-minor strategy is “approved.” Cite `plans/phase3-abi3-decision.md` as the policy source and distinguish policy from technical consequence.

10. **The audit reports several exact hashes and artifact properties as facts without reproducible evidence in the report** (`plans/phase3-build-config-audit.md:112-127,140-141,163`).
    Hashes, wheel byte sizes, METADATA fields, and working-tree MD5 claims are not derivable from the four requested configuration sources. They may be valid, but the report needs exact command output or immutable evidence-file citations and a clear timestamp/commit identity. Until then, B2, B4, and B8 should be marked “unverified in this review,” rather than definitive blockers or findings.

## Supported observations

- `memdio-rs/Cargo.toml:2-3` declares package name/version `memdio-rs`/`0.1.0`; `:9-11` declares the `memdio_rs_native` library and cdylib/rlib crate types.
- `memdio-rs/Cargo.toml:39` enables `extension-module` and `auto-initialize`; no ABI3 feature is declared there.
- `memdio-rs/rust-toolchain.toml:13-15` pins Rust 1.79.0 with a minimal profile and does not list clippy.
- The root `pyproject.toml:1-3` is Hatchling-based, and `:5-14` describes the separate `memdio` 0.2.0 Python distribution with a Python 3.11 floor.
- The local PyO3 0.26.0 manifest declares Rust 1.74 and ABI3 feature entries, including `abi3-py311` through `abi3-py314` (`pyo3-0.26.0/Cargo.toml:12-16,60-89`).
