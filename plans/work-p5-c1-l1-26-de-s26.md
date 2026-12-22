# P5-C1-L1-26-DE-S26 Verification Report

**Task:** Quote lines 1-26 verbatim of `c1-goldens-check.txt`.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## Verbatim Extraction
The lines 1-26 of `phase5-results/c1-goldens-check.txt` are as follows:

```text
================================================================================
CRITERION 1 — GOLDEN VECTORS STABLE (no drift)
Evidence file : phase5-results/c1-goldens-check.txt
Host OS       : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
UTC timestamp : 2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z (end)
Repository    : /home/node/work/memdio · branch phase5-parity
                HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e (full SHA)
Dirty state   : WORKTREE DIRTY at run time — `git status --porcelain` showed
                63 entries just before the run and 72 while composing this file
                (the difference is evidence files created this session). Of
                those entries, 13 are modified tracked files:
                  .github/workflows/parity.yml
                  memdio-rs/src/dsp.rs
                  memdio-rs/src/lib.rs
                  memdio-rs/tests/byte_parity.rs
                  memdio-rs/tests/gen_parity_goldens.py
                  plans/phase5-test-mapping.md
                  scripts/phase5_verify.sh
                  status.md
                  tests/_parity_native.py
                  tests/test_codec_determinism.py
                  tests/test_loader_pipeline_parity.py
                  tests/test_native_python_byte_parity.py
                  tests/test_parity_native_locator.py
                This evidence describes exactly that dirty state; it is not a
                clean-HEAD claim.
```

## Conclusion
Lines 1-26 of `phase5-results/c1-goldens-check.txt` have been recorded verbatim.
