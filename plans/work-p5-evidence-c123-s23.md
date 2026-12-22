# Work note — P5-EVIDENCE-C123 (criteria 1, 2, 3 evidence)

Date: 2026-12-16 (UTC). Branch `phase5-parity`, HEAD `64fae9b`.
Scope: produce `phase5-results/c1-goldens-check.txt`,
`phase5-results/c2-byte_parity-ubuntu.txt`,
`phase5-results/c3-native-python-byte-parity.txt`; no source edits.

## Results (all PASS)

| Criterion | Exact command (run from `/home/node/work/memdio`) | Exit | Result |
|---|---|---|---|
| 1 | `uv run python memdio-rs/tests/gen_parity_goldens.py --check` | 0 | `--check OK: no drift`; `git status` on the golden paths empty |
| 2 | `cd memdio-rs && cargo test --locked --test byte_parity` | 0 | 72 passed, 0 failed, 0 ignored (cargo/rustc 1.79.0 per `memdio-rs/rust-toolchain.toml`) |
| 3 | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` | 0 | 11 passed, 0 failed, 0 skipped (pytest 9.2.0, Python 3.11.2) |

Runs executed in one sequence: 18:47:58Z → 18:48:06Z (c1, c2) and 18:48:06Z →
18:48:08Z (c3). Each evidence file carries host OS, interpreter/tool versions,
UTC timestamps, the exact command and the full stdout/stderr.

## Environment finding (important for other evidence tasks)

The `.venv` on this host was incomplete: it had no `pytest` and no compiled
`memdio_rs_native`, and no `maturin`. The first literal run of the criterion-3
command failed (exit 1, `No module named pytest`). Because the plan treats
`maturin develop --locked` as an auxiliary build pre-step
(`plans/phase5-verify-script-map.md`, step 3) and pytest is in the repo's
`dev` extra, the environment was completed before the recorded run:

1. `uv pip install --python .venv/bin/python pytest maturin` → pytest 9.2.0,
   maturin 1.16.0 (pytest version matches `uv.lock`); `pytest-asyncio 1.5.0`
   added the same way (matches `uv.lock` pin).
2. `cd memdio-rs && ../.venv/bin/maturin develop --locked` → built
   `memdio_rs-0.1.0-cp311-cp311-linux_x86_64.whl`, installed editable, exit 0.
3. `.venv/bin/python -c "import memdio_rs_native"` → resolves in
   `.venv/lib/python3.11/site-packages/memdio_rs_native/__init__.py`.

This is disclosed inside `c3-native-python-byte-parity.txt` so the file is not
mistaken for a run against a pre-existing wheel. No repository source file was
modified; only gitignored build/venv state (`memdio-rs/target`, `.venv`) changed,
plus the three evidence files and this note.

## Non-findings / warnings

- `PytestDeprecationWarning: asyncio_default_fixture_loop_scope unset`
  (pytest-asyncio option default) appears in the c3 output; non-fatal, does not
  affect the parity assertions. Recorded verbatim rather than suppressed.
- c2 ran on glibc x86_64 Linux (Debian 12). The `-macos` sibling of criterion 2
  is a separate run and is NOT produced here.
- The worktree is shared with parallel tasks and was not clean at run time:
  `memdio-rs/tests/gen_parity_goldens.py` was already modified (18:18Z) and
  `memdio-rs/src/dsp.rs`, `memdio-rs/src/lib.rs`, `memdio-rs/tests/byte_parity.rs`
  carried parallel lint/warning cleanups (18:45Z) plus an untracked `deny.toml`.
  All three evidence files disclose this explicitly: the results are for the
  working tree as of the recorded timestamps, not for a bare 64fae9b checkout.
- c3 covers only the native-present leg; the paired red leg (native absent must
  fail) is criterion 8 (`c8-red-leg-scratch-venv.txt`) and is not claimed here.

## Files written

- `phase5-results/c1-goldens-check.txt`
- `phase5-results/c2-byte_parity-ubuntu.txt`
- `phase5-results/c3-native-python-byte-parity.txt`
- `plans/work-p5-evidence-c123-s23.md` (this note)
