# P5 C4 evidence facts — RUST0/RUST1 (s26)

**Task:** Verify that the two live criterion-4 codec-matrix evidence records are 2,818 B and 2,817 B, respectively, and both have 34 lines.
**Mode:** READ-ONLY. Only this report was written. No source or evidence file was edited; no Git mutation, benchmark, build, or test run was performed.
**Capture:** 2026-12-18 · branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Verdict

**Verified.** Both requested evidence files exist at their canonical `phase5-results/` paths, are tracked and clean, and have the requested byte sizes and line counts.

| Evidence file | Bytes (`wc -c`) | Lines (`wc -l`) | SHA-256 | Git blob |
|---|---:|---:|---|---|
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818** | **34** | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | `46270b042a10f257a6221623ad6e6a1615c42d98` |
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817** | **34** | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | `0b56d602425c1a3d287835d11d46760c93f09717` |

Checks used `wc -lc`, `sha256sum`, Python byte counting, `git ls-files --stage`, and scoped `git status --short`. For each file, newline count is 34, the file is LF-terminated, and there are no CR bytes. The evidence-file working-tree status is clean. Current mtimes are 2026-12-17 04:35:42Z (RUST0) and 04:35:51Z (RUST1).

The records identify the same Phase 5 criterion-4 local codec-matrix check and 12-test set; RUST0 records `MEMDIO_USE_RUST=0` and RUST1 records `MEMDIO_USE_RUST=1`. This report verifies the present artifact identities and contents only; it does not re-run or independently certify the historical pytest executions quoted in those files.

## Scope compliance

The only file created for this task is `plans/work-p5-c4-evidence-facts-qf-s26.md`. No benchmark or test was run, and no evidence/source file or Git state was changed.

The required `memdio encode` memory write timed out; no memory entry was confirmed. Verification continued and this report contains the findings.
