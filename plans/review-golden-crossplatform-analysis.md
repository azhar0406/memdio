# Review — golden cross-platform analysis (developer 888d1164)

**Verdict: CHANGES_REQUESTED**

The three-environment regeneration results reproduce, but the document's flate2 feature-unification conclusion is incorrect and several portability guarantees are broader than the evidence.

## Required changes

1. **Correct the flate2 feature-unification claim and CI recommendation** (`plans/work-golden-crossplatform-analysis.md` lines 60–64 and 104–107; also the task summary's residual-risk wording).
   - `memdio-rs/Cargo.toml:41` unconditionally enables `flate2/zlib`. Cargo features are additive, so another flate2 user enabling `rust_backend` cannot remove that feature.
   - In the pinned `flate2 1.1.11`, `src/ffi/mod.rs:63-78` selects the C backend whenever `any_c_zlib` is present; miniz_oxide is compiled only under `not(any_zlib)`. Thus enabling defaults/rust_backend alongside `zlib` does **not** silently switch this crate to miniz_oxide.
   - `cargo tree -e features -i flate2 --features flate2/rust_backend` confirms that both feature sets can be enabled simultaneously.
   - Replace the claimed unification hazard with the real hazards: removing/changing the explicit `zlib` selection or deliberately selecting a different C/Python deflate implementation. Change the proposed guard to assert that the effective graph retains the intended C zlib backend; do not fail merely because `rust_backend` or miniz_oxide is also present.

2. **Remove the unsupported guarantee about upstream zlib version bumps** (lines 49–54 and 99–103).
   - Matching output for the tested payloads on upstream 1.2.12, 1.2.13, and 1.3.2 is useful empirical evidence, but it does not establish that only forks can diverge or that every future `upstream zlib >= 1.2.12` is an encode-byte-compatible oracle. Deflate interoperability does not promise identical encoder output across all versions/builds.
   - Scope the conclusion to the tested versions and payloads. For untested emitters, require an encode fingerprint/`--check` before using encode-byte assertions; decode-side interoperability can remain the portable contract. Do not specify an open-ended upstream-version range as a deterministic encode contract.

3. **Qualify the universal host claims** (lines 40–42, 46–48, 65–71, and the bottom line).
   - “Any non-macOS host” is contradicted by the document's own alternate-zlib and rustfmt caveats; metadata does not “always” differ when regeneration runs on the original host; and the signal experiment does not prove that differences are impossible on every OS/Python implementation/architecture.
   - Restate these as results for the three tested CPython/Linux environments plus the committed macOS fixture, with the IEEE-754/libm-free and formatting/toolchain assumptions explicit. Keep the empirical result, but avoid universal wording such as “any”, “always”, and “cannot”.

4. **Correct the reedsolo lock/provenance statement** (lines 85–86 and reproduction lines 123–127).
   - `uv.lock` is ignored (`.gitignore:203`) and is not a committed lockfile; the shown `uv pip install ... numpy reedsolo` command does not consume it. Therefore the general dependency is declared `>=1.7.0`, not reproducibly lock-pinned by this recipe.
   - Record the actually tested reedsolo version via `importlib.metadata` (all three supplied environments report 1.7.0), and either pin it in the reproduction command or describe it as the locally resolved/tested version rather than “lock-pinned”.

## Verification performed

- Re-ran `/tmp/opencode/gx/regen_check.py --rustfmt` and the official `gen_parity_goldens.py --check` under the supplied CPython 3.11.2, 3.12.15, and 3.14.9 environments. All three reproduced `stable_diff_count=0`, identical 829,440-byte `signals.bin`, identical Rust tokens and rustfmt bytes, and `--check OK: no drift`; only the three metadata fields differed.
- Confirmed all three environments use reedsolo 1.7.0.
- Inspected the pinned flate2 source and feature graph as cited above.
- A focused `cargo test --features flate2/rust_backend --test byte_parity` could not build because the existing `build.rs:80` imports the unavailable `pyo3_build_config::pyo3_build_script_impl::resolve_interpreter_config` (E0432). This is an existing workspace/build issue, not a required change for this read-only analysis; the feature-selection finding above is based on the dependency source and feature graph, not on a claimed passing test.
