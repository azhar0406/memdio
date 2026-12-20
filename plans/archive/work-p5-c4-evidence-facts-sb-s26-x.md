# P5 C4 evidence facts — RUST0/RUST1 (s26)

**Task:** Verify the live C4 codec-matrix evidence files are respectively 2,818 and 2,817 bytes and both have 34 lines.
**Mode:** READ-ONLY. Only this report was written. No source or evidence file was edited; no Git mutation, test, build, or benchmark was run.
**Capture:** 2026-12-18 · branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Result

**Verified.** Both requested artifacts are tracked and have no scoped working-tree modifications.

| Evidence file | Bytes | Lines | SHA-256 | Git blob |
|---|---:|---:|---|---|
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818** | **34** | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | `46270b042a10f257a6221623ad6e6a1615c42d98` |
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817** | **34** | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | `0b56d602425c1a3d287835d11d46760c93f09717` |

Checked with `wc -lc`, `sha256sum`, independent byte/newline counting, `git ls-files --stage`, and scoped `git status --short`. Each artifact has 34 LF newline bytes, ends with LF, and contains no CR bytes. These are the Phase 5 criterion-4 local codec-matrix evidence records for `MEMDIO_USE_RUST=0` and `MEMDIO_USE_RUST=1`, respectively. This verifies current artifact identity; the historical test runs were not repeated.

## Scope compliance

Only `plans/work-p5-c4-evidence-facts-sb-s26-x.md` was created. Evidence files and Git state were left unchanged. No tests or benchmarks were run.

The required memdio memory write failed because the database is locked; no memory entry was confirmed. This does not affect the live-file verification.
