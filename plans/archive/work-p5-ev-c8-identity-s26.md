# WORK — P5 C8 evidence files identity, live (s26)

**Task:** verify the size, line count and SHA-256 of the two C8 evidence files live.

**Mode:** READ-ONLY. Only this report file was written in the workspace. All checks read the files
(`stat`, `wc`, `sha256sum`, `git hash-object`; in-memory Python). No source, test, evidence, plan,
decision or review file was edited; no Git-mutating command; no benchmark or test run.

**Capture:** 2026-12-17T14:39:20Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

## Live measurements

| File | Size | Lines | SHA-256 | Cross-checks |
|---|---:|---:|---|---|
| `phase5-results/c8-red-leg-scratch-venv.txt` | **35,134 bytes** | **634** | **`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`** | `stat` = `wc -c` = 35,134; `wc -l` = `splitlines()` = 634; newline-terminated; Python `hashlib` = `sha256sum` |
| `phase5-results/c8-native-green-run.txt` | **1,212 bytes** | **11** | **`49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f`** | `stat` = `wc -c` = 1,212; `wc -l` = `splitlines()` = 11; newline-terminated; Python `hashlib` = `sha256sum` |

Supporting identity facts:

- **Red leg**: git blob `5e45c44f2c664b5afca1fd8f844e19792a9e8a16`, tracked and clean, mode `0o644`,
  mtime 2026-12-17T03:45:28Z, last commit `dfdef82`.
- **Green run**: git blob `441bd6c8e1c0a8465263fd37996988de96f41b47`, tracked and clean, mode `0o644`,
  mtime 2026-12-17T03:35:21Z, last commit `dfdef82`.

## Consistency with existing reports

All six measured values exactly match the figures recorded across the existing C8 reports:
`work-p5-c8-approval-status-s26.md:29–30`, `work-p5-c8-files-s26.md`/`review-work-p5-c8-files-s26.md:9–10`
(1,212 B / `49e12730…` and 35,134 B / `c2c29cfb…`, "Match"), `work-p5-evidence-map-s26.md:49`, and
`work-p5-exit-path-s26.md:84`. No discrepancy found.

## Verdict

All three requested properties reproduce live for both files: **35,134 B / 634 lines / SHA-256
`c2c29cfb…97a46`** (red leg) and **1,212 B / 11 lines / SHA-256 `49e12730…7fd057f`** (green run),
consistent with every cited report. This was a read-only identity check — no test rerun, regeneration,
criterion acceptance or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-ev-c8-identity-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
