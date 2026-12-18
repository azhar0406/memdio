# P5-C8-EVIDENCE-FACTS-CX-S26 — c8 green (1,212 B / 11 L) + red (35,134 B / 634 L), live (5th pass)

**Capture cutoff: 2026-12-17 20:55:16Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded legs. Repo `phase5-parity` @ `e1b9066412d4…`. **Fifth full pass
of the pair** (BV 19:05:18Z, CF 19:48:59Z, CO 20:15:27Z, CT 20:39:33Z) — byte-identical at all five. No worktree
was created this session, so the worktree-move reminder is a no-op.

## 1. Requested identity — all four size/line claims VERIFIED (5th time)

| File | Claim | Live at 20:55:08Z | Verdict |
|---|---|---|---|
| `c8-native-green-run.txt` | **1,212 B / 11 L** | `stat -c %s` = 1,212; `wc -l` = `awk END{NR}` = LF-bytes = 11, fully terminated | **VERIFIED** |
| | sha | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | **VERIFIED** |
| `c8-red-leg-scratch-venv.txt` | **35,134 B / 634 L** | `stat -c %s` = 35,134; triple count = 634, fully terminated | **VERIFIED** |
| | sha | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` | **VERIFIED** |
| Git | — | both files: `git show HEAD:<path>` piped to sha256 → blob sha == file sha each; porcelain=[] → clean, **HEAD-identical ×2** | proven |
| mtime | — | 03:35:21Z / 03:45:28Z — unchanged across all five passes | frozen |

Marker counts each exactly **1×**: green `81 passed in 38.12s`, `# exit: 0`; red `green_rc=0; 11 passed`,
`neg_rc=0; 1 skipped`. Red/negative/green-control trio and the C3 cross-reference remain as recorded.

## 2. Review state — static since CT; census quiet

Broad `.*c8` net unchanged at **13 APPROVED / 9 CHANGES_REQUESTED**, 0 BLOCKED; the three newest C8 verdicts are
still red-header-e AP 20:16:18 · green-header-e AP 20:16:24 · **evidence-lines-f AP 20:19:53** — no C8 activity
in the last 35 minutes. Census 20:55:01→cutoff: quiet. Caveats unchanged: recorded local verdicts, gate
unapproved, criterion 13 CI = 0 green runs.

## 3. Verdict

**All four requested size/line facts verify exactly for the fifth consecutive pass — green 1,212 B / 11
terminated lines, red 35,134 B / 634 terminated lines, both shas identical to every prior capture and to their
HEAD blobs, both porcelain-clean, mtimes frozen: 5-for-5 with zero drift across ~110 minutes.** C8 remains the
most positively-situated criterion in the sweep (13/9, approval tail) with only the standing gate/CI caveats
outstanding — not data quality.
