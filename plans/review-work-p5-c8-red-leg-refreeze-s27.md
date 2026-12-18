# Review — C8 red-leg refreeze artifact (dev 9ed88568, s27)

**Verdict: APPROVED**

Reviewed `phase5-results/c8-red-leg-scratch-venv-refreeze-s27.txt` against criterion 8 (`plans/phase5-exit-criteria.md:12`) and the paired green leg `phase5-results/c8-native-green-run-refreeze-s27.txt`. Read-only; only this file written.

## Live evidence

**Red leg (the new artifact):**
- File exists, 455 lines / 25,014 B, untracked (`??`).
- HEAD pinned in the artifact: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` — matches live `git rev-parse HEAD`.
- Scratch venv `/tmp/opencode/p5-c8-rerun-venv` with no `.so`, no `memdio_rs_native` package; `find_spec('memdio_rs_native')` → `None`; `load_native()` raises `NativeExtensionRequired` (artifact `:38-40,46-52`).
- Red leg A (identified test `test_zlib_stream_c0_c5`): rc=1, ERROR at setup — `NativeExtensionRequired` (`:108`).
- Red leg B (whole file): rc=1, 3 passed / 8 errors — every native-dependent test errors at setup with `NativeExtensionRequired` (`:425`).
- Negative control (flag unset): rc=0, 1 skipped — confirms tests are native-dependent, not import failures (`:449`).
- `RED-VERDICT=FAIL (nonzero as required)` (`:450`).
- Captured output sha256s recorded for all four legs (`:451-455`).

**Green leg (paired control):**
- `phase5-results/c8-native-green-run-refreeze-s27.txt`: 81 passed, exit 0, `GREEN-VERDICT=PASS` (`:53,56`).

**Criterion 8 match** (`plans/phase5-exit-criteria.md:12`): "run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run." The red leg uses exactly this command with `MEMDIO_PARITY_REQUIRE=1`, the scratch venv has no wheel, rc=1 (nonzero), and the green leg is retained alongside. ✓

**Source hashes** (red leg `:31-34`): `test_native_python_byte_parity.py` `1b7c3a75…`, `_parity_native.py` `01aacb2c…`, `memdio_rs/__init__.py` `79db5302…`, `pyproject.toml` `67d66590…` — all four match live `sha256sum` exactly.

## Notes

- The working-tree state (`M memdio_rs/__init__.py`) is correctly recorded in both artifacts.
- No source/tests/docs edited; the only new file is the evidence artifact.
