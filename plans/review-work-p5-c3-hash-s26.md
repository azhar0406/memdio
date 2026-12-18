# Review — P5 C3 evidence hash (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Hash the actual C3 evidence artifact.** The report labels `tests/test_native_python_byte_parity.py` as the evidence file, but it is the test module; `plans/phase5-ci-evidence-plan.md:26` and `phase5-results/INDEX.md:13` name the recorded local evidence `phase5-results/c3-native-python-byte-parity.txt`. Record its path, exact size (**4,562 bytes**) and SHA-256 (**`e4b223e60651416a420dccf5a3c2b9057361597433a87dbc54233789bf875711`**), using reproducible commands. The evidence records a historical run, not a new test execution by this task.
2. **Correct the separate test-module size** (`plans/work-p5-c3-hash-s26.md:31,52,65–68,83,100`). Its exact size is **17,529 bytes**, not 18,432. `ls -lh` prints rounded `18K`, which does not establish an exact byte count; use `stat -c %s` or `wc -c` and label the test module separately from run evidence.

## Verified

The test module's stated SHA-256 (`1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379`), permissions `0644`, December 16 18:55 UTC modification time and criterion command match live files. Both test-module and evidence-artifact hashes and sizes agree with the final snapshot manifest. No tests, benchmarks, source edits or Git mutations were performed.
