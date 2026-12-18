# P5-C4 Evidence Files (s26)

**Task:** Check that the C4 evidence files exist and record their sizes and hashes.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T13:0xZ UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Files

Both files are present, tracked (listed by `git ls-files`) and clean (`git status --porcelain` empty).

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 2,818 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` |
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 2,817 | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |

Last commit touching them: `dfdef82` (2026-12-17T08:28:07Z).

## 2. Content check

- Each file has a proper evidence header (criterion 4, command, interpreter Python 3.11.2, pytest 9.2.0, host OS Debian 12, UTC time 2026-12-17T04:35:06Z, working dir).
- `USE_RUST0`: line 21 `12 passed in 14.66s`; line 25 `12 passed / 0 failed / 0 skipped / 0 errored`.
- `USE_RUST1`: line 21 `12 passed in 9.34s`; line 25 same PASS summary.
- Both end with the skip-policy verdict stating 0 skips, so the evidence stands as PASS.
- This matches `phase5-results/INDEX.md:14` (criterion 4 PRESENT, local-only on Debian, both legs exit 0, 12/12 passed, 0 skipped).

## 3. Verdict

Both C4 evidence files exist and are non-empty; sizes and hashes are recorded above. Nothing is missing or modified.
