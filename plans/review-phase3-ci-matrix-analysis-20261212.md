APPROVED

# Review: Phase 3 CI matrix analysis

## Scope

Read-only review of [plans/phase3-ci-matrix-analysis.md](phase3-ci-matrix-analysis.md) against [.github/workflows/rust.yml](../.github/workflows/rust.yml) and [plans/phase3-wheel-matrix.md](phase3-wheel-matrix.md), with archived CI evidence checked where the plan makes historical claims.

## Numbered review items

1. **Matrix declaration and job identity — verified.** `rust-wheel` declares two operating systems and four Python minors, producing eight configured combinations (`.github/workflows/rust.yml:58-65`). Its current job name includes only `matrix.os`, and its build command reconstructs `python${{ matrix.python-version }}` (`.github/workflows/rust.yml:59`, `70-73`, `83-87`). The review subject correctly identifies this as insufficient cell identity and selection verification.

2. **Eight green jobs reduced to two observed wheel cells — verified.** The archived per-job record lists four macOS jobs all observing CPython 3.13 and producing `cp313` wheels, plus four Ubuntu jobs all observing CPython 3.14 and producing `cp314` wheels (`.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md:36-49`). It explicitly concludes that the eight green jobs represent only two distinct interpreters/cells (`.../macos-ci-run-result.md:57-67`). Therefore the plan's statement that the run covered only two distinct OS/interpreter cells is supported. The separate Rust test matrix did cover all four minors on Ubuntu (`.github/workflows/rust.yml:23-38`), and the plan correctly keeps that evidence separate.

3. **Historical limitation versus proposed release targets — verified.** The wheel target plan marks Linux CPython 3.11 and macOS arm64 CPython 3.12 as historical evidence requiring re-verification, while Linux CPython 3.12 and 3.13 remain pending (`plans/phase3-wheel-matrix.md:5-15`). Its matrix table records only Ubuntu/3.14 and macOS/3.13 as observed (`plans/phase3-wheel-matrix.md:23-30`). The analysis therefore correctly avoids treating the green job count as proof for all proposed targets.

4. **OS+minor guard — verified and appropriately specified.** The analysis proposes naming each wheel job with both `matrix.os` and `matrix.python-version`, then immediately checking implementation, major/minor version, and executable before building (`plans/phase3-ci-matrix-analysis.md:13-18`, proposed step at `:20-45`). This directly addresses the current workflow's missing minor in the job name and its unchecked requested executable (`.github/workflows/rust.yml:59`, `70-73`, `83-87`). The same guard is independently required by the wheel plan, including absolute executable capture and failure on a CPython major/minor mismatch (`plans/phase3-wheel-matrix.md:32`). Passing the verified executable to maturin also removes the current reconstruction by interpreter name.

5. **Causal wording — acceptable.** The analysis calls the condition an interpreter identity mismatch but explicitly says the original cause is unproven (`plans/phase3-ci-matrix-analysis.md:9-11`). This matches the archived record, which documents the repeated effective versions and says the workflow/expression cause still needs investigation (`.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md:57-67`). No unsupported root-cause claim was found.

## Verdict

The analysis is accurate, traceable, and aligned with the wheel matrix plan. The key claims are supported by the workflow and archived per-job evidence, and the proposed OS+minor job identity plus fail-closed interpreter check is the correct control for the demonstrated coverage gap.
