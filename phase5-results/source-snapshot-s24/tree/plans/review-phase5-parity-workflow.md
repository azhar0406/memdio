# REVIEW — Item 3: .github/workflows/parity.yml + rust.yml step (vs H6)

Date: 2026-12-12. Read-only review against plans/phase5-harness-chunks.md H6 and
exit-criteria #8 (R5 red-leg).

## Verdict: CHANGES_REQUESTED (1 blocking; 1 non-blocking)

## Blocking item 1 — R5 red-leg still does not exercise the gate (and fails the job)

The "Native-required gate (red leg)" step is unchanged and has two independent defects:

```bash
python -m venv /tmp/parity-empty
/tmp/parity-empty/bin/pip install -e . --no-deps
MEMDIO_PARITY_REQUIRE=1 /tmp/parity-empty/bin/python -m pytest -q \
  tests/test_native_python_byte_parity.py
test $? -ne 0
```

1a. **pytest is never installed in the scratch venv.** `pip install -e . --no-deps`
skips all dependencies, so `/tmp/parity-empty/bin/python -m pytest` fails with
`No module named pytest` (exit 1) before `require_native()` runs. The red leg therefore
does NOT prove "native-required fails hard when the .so is absent" (exit #8); it only
proves pytest is absent. The scratch venv must install `pytest` (and the package's
runtime deps) but NOT the native wheel.

1b. **`set -e` aborts before the assertion.** GHA runs `run:` under `bash -e`; the
pytest command's non-zero exit terminates the script at that line, so `test $? -ne 0`
is never reached and the step fails (ubuntu/py3.11/rust=0 cell goes red). The expected
non-zero exit must be captured without triggering errexit, e.g.:
```bash
python -m venv /tmp/parity-empty
/tmp/parity-empty/bin/pip install pytest           # + runtime deps, NOT the wheel
/tmp/parity-empty/bin/pip install -e . --no-deps
set +e
MEMDIO_PARITY_REQUIRE=1 /tmp/parity-empty/bin/python -m pytest -q \
  tests/test_native_python_byte_parity.py
rc=$?
set -e
test "$rc" -ne 0
```
(Or `if ! …pytest…; then :; else exit 1; fi`.) The identical flawed command also appears
in `PARITY.md` §3.2; fix both.

## Non-blocking note 2 — four sequential pytest commands mask later failures
"Parity pytest" runs the four test files as four separate `pytest` commands under
`set -e`; a failure in the first aborts the remaining three. Prefer a single
`pytest -q <f1> <f2> <f3> <f4>` (or `continue-on-error`) so one red surface does not
hide the others.

## Fixed since prior review
- `matrix.rust` is now `["0", "1"]` (strings), resolving the earlier integer-vs-string
  deviation; `if: matrix.rust == '0'` now compares like-for-like.

## Correct as-is (verified)
- **rust.yml**: exactly one step added — `cargo test --locked --test byte_parity` at
  L61, inside the `rust-test` job (rust-test closes at L62; `rust-wheel` starts L63).
  `working-directory: memdio-rs` matches sibling steps; the rust-wheel matrix (L69-70)
  is untouched; ci.yml untouched.
- **parity.yml matrix**: `os × python-version(3.11–3.14) × rust = 2×4×2 = 16`.
- `MEMDIO_PARITY_REQUIRE: "1"` and `MEMDIO_USE_RUST: ${{ matrix.rust }}` set on the
  parity step.
- maturin wheel build + install present.
- Four parity test files present; 1 MiB excluded via `-k "not test_c6_1mib"`.
- Golden `--check` step, junit/artifact uploads (failure/always) present.
