# Post-fix parity suite run (s27) — summary

**Capture:** 2026-12-18T09:09Z UTC · repo `/home/node/work/memdio` · HEAD
`e1b9066` · branch `phase5-parity` · runs as root. Full command output:
`plans/work-p5-postfix-parity-run-s27.txt`. No git commit/push; no benchmark.

## Results

| # | Command | Exit | Summary line |
|---|---|---|---|
| 1 | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q` over the 8 named files | **1** | **5 failed, 97 passed, 1 skipped, 4 errors** (37.98s) |
| 1b | same, supplementary with `TMPDIR=/home/node/tmp/opencode/p5pytest` | **1** | **5 failed, 101 passed, 1 skipped** (39.71s) |
| 2 | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_rust_extension.py` | **1** | **1 failed, 17 passed** (0.88s) |
| 3 | `(cd memdio-rs && cargo test --locked)` | **0** | all targets ok: 29 + 72 + 5 + 8 + 1 = **115 passed, 0 failed** |

## Failures

**Run 1 / 1b:** the only test failures are the 5 in
`tests/test_rust_loader_optin.py` (`KeyError: 'memdio_rs._loader'` at
`tests/test_rust_loader_optin.py:63`): the helper reloads
`sys.modules["memdio_rs._loader"]`, which is absent in this environment because
nothing imported that submodule first (`import memdio_rs` does not load it;
`.venv/bin/python -c "import sys, memdio_rs"` → `False`). It is not caused by
the ECC fix and reproduces with and without `MEMDIO_USE_RUST=1`; it is a
test-environment/import-order issue, and tests were not edited.

**Run 1 errors (dsp cross-language):** 4 errors in
`tests/test_rust_dsp_cross_language.py`, `OSError: The temporary directory
/home/node/tmp/pytest-of-root is not owned by the current user` (it is owned by
`node`, the run is `root`). Environmental; with `TMPDIR` redirected (run 1b) all
4 pass, which is why 1b has 101 passed and no errors.

**Run 2:** the single failure is the known environmental
`TestRustSourceCompiles::test_cargo_build`: the cargo build of the test harness
fails to link because `-lpython3.14` is absent (`/usr/bin/ld: cannot find
-lpython3.14`; the environment has Python 3.11). Not a code failure; tests were
not edited.

**Run 3:** no Rust failures; `cargo test --locked` exits 0.

No ECC-related assertion failed in any run.
