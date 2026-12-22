# Review: P5-C3 rerun (session 23)

**Verdict: APPROVED**

Reviewed `phase5-results/c3-native-python-byte-parity.txt` and
`plans/work-p5-c3-rerun-s23.md` against criterion 3
(`plans/phase5-exit-criteria.md:5`) and `plans/review-p5-evidence-c123-s23.md`.
All load-bearing facts were re-checked read-only on 2026-12-17.

## Verified

- **Headers present:** exact command, tool versions (Python 3.11.2, pytest 9.2.0,
  numpy 2.4.6, zlib 1.2.13, rustc/cargo 1.79.0), host OS (Debian 12), UTC
  timestamps, full commit SHA `64fae9be3e4e729893fcbe87dc66d3e42e71062e`
  (matches `git rev-parse HEAD`), and a dirty-state disclosure listing 14
  modified tracked files plus the docs-only `plans/phase6-execution-plan.md`
  that appeared mid-window.
- **Current state:** all nine recorded `git hash-object` values for c3-relevant
  sources (dsp.rs, lib.rs, byte_parity.rs, gen_parity_goldens.py, encoder.py,
  `_parity_native.py`, codec_vectors.json, signals.bin,
  test_native_python_byte_parity.py) match the working tree today, so the
  evidence describes the source as it now stands.
- **`MEMDIO_PARITY_REQUIRE=1` pass:** recorded `Exit code: 0`, `11 passed in 68.27s`,
  and only the benign pytest-asyncio deprecation warning on stderr (reproduced
  verbatim, not hidden).
- **Extension provenance (review item 2):** the locator-selected `.so` path is
  reproduced by `tests._parity_native.find_extension()` today, its sha256
  `9db3e059...8ce3` matches the file on disk, the ABI tag matches CPython 3.11
  x86_64, and it was rebuilt from the same snapshot via `maturin develop --locked`.
- **Dirty-state disclosure:** honest and complete. The concurrent
  `phase5_verify.sh` run is disclosed; the changed-set delta is limited to one
  unrelated docs file; blob identities prove the c3 inputs were stable.

Criterion 3's positive (extension-present) half is recorded; the independent
criterion-8 red leg remains separate (`c8-red-leg-scratch-venv.txt`), as the file
itself notes.

Read-only review: only this file was written.
