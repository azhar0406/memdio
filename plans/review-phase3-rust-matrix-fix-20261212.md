APPROVED

# Review R-1: Phase 3 Rust matrix fix (.github/workflows/rust.yml)

Scope: `git diff` shows only `.github/workflows/rust.yml` modified (+27/-4). `ci.yml` identical to HEAD. No builds/benchmarks run; static review only (actionlint not installed; YAML parsed with PyYAML).

## Checks
1. PASS - Job names expose OS + minor: `rust.yml:59` `build wheel (maturin, ${{ matrix.os }}, Python ${{ matrix.python-version }})`. `rust-test` (`:24`) shows minor only (ubuntu-only job, fine).
2. PASS - Interpreter explicitly selected: `setup-python@v5` with `python-version: ${{ matrix.python-version }}` (`:70-73`).
3. PASS - Interpreter verified: step `python-guard` (`:75-93`) compares `sys.version_info` major.minor to the matrix value and exports `sys.executable` via `$GITHUB_OUTPUT` (`:92`).
4. PASS - Mismatch fails before build: guard prints `FAIL: ...` and `exit 1` (`:88-89`); it precedes Set up Rust (`:95`), Install maturin (`:100`), Build wheel (`:103`). `shell: bash` set (`:77`).
5. PASS - maturin uses verified path: `:110` `--interpreter "${{ steps.python-guard.outputs.interpreter }}"` (quoted; id matches `:76`). Old `python${{ matrix.python-version }}` PATH lookup removed. Comment at `:105-109` updated.
6. PASS - 2 OS x 4 minors declared: `:63-65` os [ubuntu-latest, macos-latest] x python [3.11,3.12,3.13,3.14] = 8 cells; `fail-fast: false` retained.
7. PASS - No regression: `ci.yml` unchanged; `rust-test` job untouched; Linux/macOS wheel-invariant steps unchanged (`:112`, `:155`).
8. PASS - YAML parses: rust.yml (jobs rust-test, rust-wheel) and ci.yml (test) load via yaml.safe_load.

## Non-blocking follow-ups
9. Check-name change (`:59`): old required-check names `build wheel (maturin, <os>)` would no longer report. Only historical `.cao-tasks/` notes reference them; confirm branch-protection/rulesets do not require the old names.
10. Optional hardening (`:112`, `:155`): also assert the built wheel filename carries the expected `cp<major><minor>` tag, as a second line of defence after the guard.
11. Unverified on CI: first push should show 8 distinct green jobs; macOS 3.14 availability in setup-python not checked (guard would fail loudly if absent).
12. Housekeeping: stray untracked duplicates `plans/review-d13-lazy-imports-20261212 2.md`, `plans/review-phase2-ci-fix-20261212 2.md` (unrelated).

No Agent37/Mac Mini access performed. Agent37 instance creation: not authorized; requires explicit user approval.
