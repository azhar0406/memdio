# P5-C1-L20-33-BY-S26 Verification Report

**Task:** Quote lines 20-33 verbatim of `c1-goldens-check.txt`.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## Verbatim Extraction
The lines 20-33 of `phase5-results/c1-goldens-check.txt` are as follows:

```text
                  tests/_parity_native.py
                  tests/test_codec_determinism.py
                  tests/test_loader_pipeline_parity.py
                  tests/test_native_python_byte_parity.py
                  tests/test_parity_native_locator.py
                This evidence describes exactly that dirty state; it is not a
                clean-HEAD claim.
Interpreter   : Python 3.11.2 — /home/node/work/memdio/.venv/bin/python
Tool versions : uv 0.13.5 (x86_64-unknown-linux-gnu); python 3.11.2
                (Rust toolchain not used by this command; the crate side of the
                repo is pinned to 1.79.0 by memdio-rs/rust-toolchain.toml)
Exact command : uv run python memdio-rs/tests/gen_parity_goldens.py --check
Working dir   : /home/node/work/memdio
Exit code     : 0  →  PASS
```

## Conclusion
Lines 20-33 of `phase5-results/c1-goldens-check.txt` have been recorded verbatim.
