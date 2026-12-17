CHANGES_REQUESTED

Scope: Reviewed `plans/phase3-abi3-decision.md` only. `plans/phase3-build-config-audit.md` was still absent at review time, so no review of that document is possible. This is a documentation and build-policy review against `memdio-rs/Cargo.toml`, `memdio-rs/Cargo.lock`, `pyproject.toml`, the checked-in workflow/build script, and the locally available PyO3 0.26.0 manifest. No benchmark, remote build, or Agent37 action was performed.

## Findings

1. **The artifact/runtime-cell count is internally inconsistent** (`plans/phase3-abi3-decision.md:3,60-66`).
   The opening decision says “three native wheels per supported platform ... eight runtime cells total,” while the later arithmetic says the approved matrix is 3 Linux + 3 macOS + 1 pure-Python = 7 artifacts, and the workflow currently enumerates four Python versions (3.11–3.14) for both tests and wheel builds. The document must define “runtime cell” and reconcile the release matrix before it can support the decision. The smallest fix is to state separately: release artifacts, tested runtime cells, and whether cp314 is a release wheel or fallback.

2. **The 3.14 fallback claim conflicts with the checked-in workflow** (`plans/phase3-abi3-decision.md:79,91`; `.github/workflows/rust.yml:63-66`).
   The plan says CPython 3.14 is not distributed and uses the pure-Python fallback, but `rust.yml` currently requests a native wheel build for Python 3.14. Either remove 3.14 from the release wheel matrix and describe it as test-only, or update the decision to include cp314 as a native artifact. The current wording cannot be used as an acceptance criterion because it describes a different matrix from the workflow.

3. **The ABI3 tag/build-interpreter claim is not supported and is likely wrong** (`plans/phase3-abi3-decision.md:50-53`).
   The plan says a cp312 interpreter could produce an `abi3-py311` tag “from a cp312 interpreter's header,” and presents matching the active interpreter to the floor as a required compiler-side step. PyO3 0.26.0 declares `abi3-py311` as a Cargo feature (which transitively enables `abi3-py312`, `abi3-py313`, `abi3-py314`, and `abi3`), while `abi3` builds are specifically designed to avoid requiring a target interpreter in the normal case. The plan needs a cited PyO3 build-config source or a reproducer showing the exact maturin/PyO3 tag behavior; otherwise replace this with the narrower, evidenced requirement: pin the Cargo feature and verify the produced wheel tag and imports on every supported runtime.

4. **The “no abi3 feature” premise is described too broadly before being narrowed** (`plans/phase3-abi3-decision.md:5,25-42`).
   The repository manifest does not enable an ABI3 feature, and the lockfile does not record feature selections, but PyO3 0.26.0 itself clearly declares `abi3` and `abi3-py311` through `abi3-py314`. The document should consistently say “the project does not currently enable an abi3 feature,” rather than implying PyO3 0.26 lacks one. This is material because the recommendation is based on distinguishing upstream capability from project configuration.

5. **The evidence for the approved platform set is incomplete** (`plans/phase3-abi3-decision.md:63-68,88`).
   The plan calls Linux x86_64 and macOS arm64 the approved platforms, but the checked-in workflow uses generic `ubuntu-latest` and `macos-latest`; the document does not cite runner architecture evidence or a produced macOS arm64 artifact at the referenced lines. Replace “approved platform set” with the platforms actually evidenced, or add explicit runner/ wheel filename evidence before using the 2-platform artifact arithmetic as a decision input.

6. **The lockfile/build-graph claim needs a reproducible source and more precise wording** (`plans/phase3-abi3-decision.md:13,44,52,73`).
   `memdio-rs/Cargo.lock` confirms `pyo3`, `pyo3-build-config`, and `pyo3-ffi` at 0.26.0, but it does not encode the selected feature set. The plan’s statements that no ABI3 variant is selected, that enabling ABI3 changes the “frozen builder graph,” and that criterion’s transitive graph pins a specific Rust floor are not demonstrated by the cited lockfile excerpt. Cite `cargo tree -e features` (or equivalent captured output) and the relevant package metadata, then distinguish guaranteed dependency changes from changes that require an actual ABI3 resolution/build.

7. **The recommendation overstates existing validation coverage** (`plans/phase3-abi3-decision.md:88-92`).
   The document says evidence exists for all key per-minor audits, but the cited evidence description mentions only cp311-manylinux and cp312-macos artifacts, while the workflow also builds cp314 and does not itself verify wheel filename tags or runtime imports on every matrix cell. Narrow the claim to the artifacts and checks actually recorded, and list the remaining cells as unverified rather than treating the whole per-minor policy as established.

## Already supported

- The project manifest currently enables `extension-module` and `auto-initialize` without an `abi3-py3NN` feature (`memdio-rs/Cargo.toml:31-39`).
- The locally available PyO3 0.26.0 manifest confirms the ABI3 feature family and its transitive feature chain (`pyo3-0.26.0/Cargo.toml:60-89`).
- The plan correctly identifies that adopting ABI3 would require changes to wheel-tag expectations and link/import validation, rather than silently treating it as a no-op (`plans/phase3-abi3-decision.md:48-55,94-102`).
