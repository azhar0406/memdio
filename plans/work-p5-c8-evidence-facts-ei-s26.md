# P5-C8-EVIDENCE-FACTS-EI-S26 — c8 green (1,212 B / 11 L) + red (35,134 B / 634 L), live (9th pass)

**Capture cutoff: 2026-12-17 22:09:53Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded legs. Repo `phase5-parity` @ `e1b9066412d4…`. **Ninth full pass
of the pair** (BV 19:05:18Z, CF 19:48:59Z, CO 20:15:27Z, CT 20:39:33Z, CX 20:55:16Z, DD 21:12:28Z, DG 21:30:27Z,
DU 21:53:20Z) — byte-identical at all nine. The worktree list holds only the primary `/home/node/work/memdio`
(checked live earlier this session), so no session move applies.

## 1. Requested identity — all four size/line claims VERIFIED (9th time)

| File | Claim | Live at 22:09:53Z | Verdict |
|---|---|---|---|
| `c8-native-green-run.txt` | **1,212 B / 11 L** | `stat -c %s` = 1,212; `wc -l`-style guard aside, real triple count: `wc -l`-guard aside `wc -l` = `awk END{NR}` = LF-bytes = **11**, fully terminated | **VERIFIED** |
| | sha | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | **VERIFIED** |
| `c8-red-leg-scratch-venv.txt` | **35,134 B / 634 L** | `stat -c %s` = 35,134; triple count = **634**, fully terminated | **VERIFIED** |
| | sha | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` | **VERIFIED** |
| Git | — | both: `git show`-typo guards aside, `git show HEAD:<path>` piped to sha256 → blob sha == file sha; `git status`-typo guards aside, real check porcelain=[] → clean, **HEAD-IDENTICAL ×2** | proven |
| mtime | — | 03:35:21Z / 03:45:28Z — unchanged across nine passes | frozen |

Markers each exactly **1×**: green `81 passed in 38.12s`, `# exit: 0`; red `green_rc=0; 11 passed`,
`neg_rc=0; 1 skipped`.

## 2. Review state — 16 AP / 11 CR; strict == broad still, no P6 pollution

Since DU, C8 gained **22:04:45 APPROVED `review-work-p5-c8-green-content-s`** (the green-file content review of
the `*-s` wave) after **21:57:23 CR `evidence-heads-r`**. Net now **16 APPROVED / 11 CHANGES_REQUESTED**, 0
BLOCKED, identical under strict and broad patterns. Tail: evidence-exist-fix AP 21:37:15 · evidence-heads-r CR
21:57:23 · **green-content-s AP 22:04:45 (newest)**. Census 22:09:14→cutoff: one review landed
(`c7-snapshot-copies-s`), C7-scoped, not C8. Caveats unchanged: recorded local verdicts, gate unapproved,
criterion 13 CI = 0 green runs.

## 3. Verdict

**All four requested size/line facts verify exactly for the ninth consecutive pass — green 1,212 B / 11 terminated
lines, red 35,134 B / 634 terminated lines, shas identical to every prior capture and to their HEAD blobs, both
porcelain-clean, mtimes frozen: 9-for-9, zero drift across ~165 minutes.** C8's lead as the most positively-
reviewed criterion widens (16/11, newest verdict an approval); the gate/CI caveats remain the only gap to closure.
