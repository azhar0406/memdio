# Review — P5 C5 exit check (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c5-exit-check-s26.md` (SHA-256
`757f76253c1d253709371199071bf769bc3691309d7ea943ef3d32ee1e6fd007`) against the live evidence,
test source, Git blobs, prior current-HEAD rerun, and INDEX at HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Required changes

1. **Correct the criterion citation (`:42–43`).** Criterion 5 is at
   `plans/phase5-exit-criteria.md:9`, not `:5`. Line 5 is criterion 1 (golden vectors). The quoted
   determinism requirement itself belongs to line 9.
2. **Correct the current-HEAD freshness claim (`:74–78`).** A live execution at `e1b9066` is not
   still merely a future requirement: `plans/work-p5-c5-determinism-s25.md:5–6,20–24,39–49,71–82`
   records the exact required command at 11:43:12–15Z, HEAD `e1b9066`, with 4 passed in 2.41 s and
   exit 0. Its preserved raw output also exists at `/home/node/tmp/opencode/c5-determinism-s25.txt`.
   Acknowledge that passing rerun. Formal closure can remain separate: the rerun report has two
   documentation required changes and INDEX row 5 is still PENDING, so do not turn this correction
   into a criterion-closure claim.
3. **Narrow the unchanged-source statement (`:75–76`).** The test file is not byte-unchanged between
   the two named HEADs: blob `09b29e2…` at `64fae9b` differs from current blob `5c4c1eb…` by removal
   of `import hashlib`. The four test definitions/bodies are unchanged, and the current file matches
   both preserved snapshot copies. State those precise facts rather than saying the source is
   unchanged or inferring stability only from the unchanged count.
4. **Correct the plain-status assertion (`:82–83`).** Plain `git status --porcelain` includes
   untracked files; multiple untracked s26 reports already existed when this report was created, so
   it could not have shown only ` M status.md`. If the intended observation was tracked modifications
   only, cite `git status --porcelain --untracked-files=no`; otherwise acknowledge the untracked
   reports. Keep the narrower claim that this task made no tracked source/evidence edit.

## Independently verified

- `phase5-results/c5-codec-determinism-s24.txt` is the only non-snapshot `c5-*` evidence artifact:
  **858 B / 19 lines**, SHA-256
  `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`, Git blob
  `45398588c2b640dcca17b6580545776a5cc0b0b8`, tracked and clean.
- Lines 16, 18, and 19 exactly record `4 passed in 2.42s`, `exit_code=0`, and
  `PASS (4 passed, 0 skipped, 0 failed)`.
- `tests/test_codec_determinism.py` is **222 lines / 7,668 B**, blob
  `5c4c1eb6589e8337cf8a56a9762dd108eb00d2c9`, with exactly four tests at lines 108, 181, 189, and
  205 under the reported names. A fresh cache-disabled, bytecode-disabled `--collect-only` check
  collected exactly those four items and exited 0; no test body ran.
- `phase5-results/INDEX.md:15` still lists the 16-file C5 evidence set as **PENDING**.

No source, evidence, plan input, or Git state was modified. Collection used `-p no:cacheprovider` and
`PYTHONDONTWRITEBYTECODE=1`; no test bodies or benchmarks ran. This review file is the only file
written by this review.
