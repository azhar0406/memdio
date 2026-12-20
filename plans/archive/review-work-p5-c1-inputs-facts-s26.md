# Review — P5 C1 input facts (s26)

**Verdict: CHANGES_REQUESTED**

## Required change

Correct the blanket claim at `plans/work-p5-c1-inputs-facts-s26.md:91–93` that no `.so` file is loaded on the `--check` path, and reassess the matching claim in the audited report. Importing the generator loads NumPy's `_multiarray_umath` and `_umath_linalg` shared objects, as well as standard-library extension modules. The narrower statement that `memdio_rs_native` is not loaded is supported; do not conflate it with all shared objects.

## Verified

All 11 listed sizes and SHA-256 hashes match; the ten repository files are tracked, clean and byte-identical to the cited snapshot copies. Vector and signal counts, metadata projection and runtime version claims reproduce. No source or Git state was changed; no benchmark was run.
