# P5-LOADER-NATIVE-TEST — native-present opt-in must select Rust (session 23)

**Task:** implement review item 4 of `plans/review-phase5-ci-workflow-s23.md`: keep the existing
rust=0 subprocess fallback assertions, and add a native-present opt-in assertion that the *actual
loader* selects the Rust backend and that the framed bytes are golden there — in the same
interpreter/environment the tests use.
**Date:** 2026-12-17 · **Branch:** `phase5-parity` @ `64fae9b`.
**Owner file:** `tests/test_loader_pipeline_parity.py` only. **Report:** this file.
**No git mutating commands were run** (no checkout/reset/restore/stash/clean/switch/commit/mv).

---

## 1. Gap being closed

`plans/review-phase5-ci-workflow-s23.md` item 4: the existing opt-in test
(`test_opt_in_values_use_native_when_available`) only keeps `backend()` and `using_rust()`
consistent, so it passes even if the loader silently falls back while `memdio_rs_native` is
importable. Direct native fixtures do not prove the loader chose native. Item 4 therefore requires
an actual `rust` selection in a native-present opt-in case, with the frame validated there.

## 2. Changes (additions only: +111 lines, 0 deletions)

Verified diff: `tests/test_loader_pipeline_parity.py | 111 +++++++++++++++++++++++++++++++++++`,
`1 file changed, 111 insertions(+)` — every pre-existing assertion, including
`test_non_opt_in_values_always_fallback` (the rust=0 subprocess fallback proof), is untouched.

1. **Module docstring** — one new bullet stating that an importable extension plus opt-in must
   *select* Rust; silent fallback is a failure.
2. **`_NATIVE_PROBE`** (L141) — child program that reports `{"ok", "native", "module"/"error",
   "exe", "prefix"}`; `native` is true only if `import memdio_rs_native` succeeds in that child.
3. **`_native_state()`** (L233) — memoised helper running the probe through the existing
   `_run_probe`, i.e. with the same `sys.executable` and the existing `_clean_env()` environment
   (parent env minus the controlled keys `MEMDIO_USE_RUST`, `_MEMDIO_FRAME_TEXT`, `_MEMDIO_TEXTS`).
4. **`_CASE_PROBE` extended** (L124-129) — the existing loader probe now also reports
   `exe`, `prefix` and the `MEMDIO_USE_RUST` value it actually saw, so interpreter/environment
   identity is asserted, not assumed. No existing report key changed.
5. **New test `test_native_present_opt_in_selects_rust_and_frames_match`** (L323) — see matrix.

## 3. Behaviour matrix of the new test

| situation | assertions | outcome |
|---|---|---|
| extension importable (native-present) | probe `exe == sys.executable`, `prefix == sys.prefix`; per opt-in spelling (`1`/`true`/`yes`/`on`) × each payload (`""`, `hello memdio`, `café ☕ 123`, `x`*500): `env_use_rust` equals the injected value, `backend() == "rust"`, `using_rust() is True`, `fallback_reason() is None`, `frame_hex ==` pure-Python golden | **PASS**; any silent fallback fails with the backend and fallback reason in the message |
| extension not importable | same interpreter/env assertions; opt-in is asserted to fall back *honestly* (`python-fallback`, non-empty reason); then `pytest.skip` with the import error | **SKIP** (never a false pass) |

Why this satisfies "not merely allow fallback": the native-present branch has no fallback
alternative — it requires `"rust"` exactly and re-validates the MEM3 frame bytes there. The
extension-absent branch keeps the existing fallback contract and is explicitly skipped, which is
consistent with the phase-5 red-leg design (`c8`).

## 4. Verification

```bash
$ uvx ruff check tests/test_loader_pipeline_parity.py
All checks passed!
# exit 0 (ruff 0.17.7, uv 0.13.5)

$ .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py
12 passed in 15.23s          # exit 0; was 11 tests before, now 11 + the new one

$ .venv/bin/python -m pytest -v -rs \
    tests/test_loader_pipeline_parity.py::test_native_present_opt_in_selects_rust_and_frames_match
...::test_native_present_opt_in_selects_rust_and_frames_match PASSED [100%]
1 passed in 7.71s            # native-present host: the rust branch really executed
```

Environment: `.venv` Python 3.11.2; `memdio_rs_native` importable at
`.venv/lib/python3.11/site-packages/memdio_rs_native/__init__.py` (built earlier this session with
`maturin develop --locked`), so the PASS above is the native-present leg. On a host without the
extension the same test asserts fallback and then skips.

## 5. Notes / limits

- The test does not build or install the extension; it inspects the interpreter it runs in. In the
  parity matrix the `USE_RUST=1` cells have the wheel installed, so the rust branch is enforced
  there; `USE_RUST=0` cells still exercise the existing fallback assertions.
- The probe treats "extension importable" as native-present. If a host has an importable but
  unusable build (loader self-check fails), the test fails with the loader's fallback reason —
  intended, since that is exactly the silent-fallback defect item 4 describes.
- No source files other than the owner test were touched.
