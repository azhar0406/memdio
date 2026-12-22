# P5 C5 codec determinism evidence — session 24

**Criterion:** 5 · **Run date:** 2026-12-17 · **Working directory:** `/home/node/work/memdio`

Executed exactly:

```text
MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py
```

**Result:** exit 0; 4 passed, 0 skipped, 0 failed (`4 passed in 2.42s`). The output contains no skips or failures. Environment, UTC interval, full `uname`, Python/pytest versions, exact HEAD, and the SHA-256 of `phase5-results/source-snapshot-s24/manifest.json` are recorded in the evidence file.

Evidence: `phase5-results/c5-codec-determinism-s24.txt`.

Read-only with respect to source and Git state; no Git-mutating command was run. The pytest command executed the requested Criterion 5 test file only.
