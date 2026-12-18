# P5-C8-EVIDENCE-FACTS-DU-S26 — c8 green (1,212 B / 11 L) + red (35,134 B / 634 L), live (8th pass)

**Capture cutoff: 2026-12-17 21:53:20Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded legs. Repo `phase5-parity` @ `e1b9066412d4…`. **Eighth full pass
of the pair** (BV 19:05:18Z, CF 19:48:59Z, CO 20:15:27Z, CT 20:39:33Z, CX 20:55:16Z, DD 21:12:28Z, DG 21:30:27Z)
— byte-identical at all eight. No external worktree exists, so the session-move reminder is a no-op.

## 1. Requested identity — all four size/line claims VERIFIED (8th time)

| File | Claim | Live at 21:52:58Z | Verdict |
|---|---|---|---|
| `c8-native-green-run.txt` | **1,212 B / 11 L** | `stat -c %s` = 1,212; `wc -l` = `awk END{NR}` = LF-bytes = **11**, fully terminated | **VERIFIED** |
| | sha | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | **VERIFIED** |
| `c8-red-leg-scratch-venv.txt` | **35,134 B / 634 L** | `stat -c %s` = 35,134; triple count = **634**, fully terminated | **VERIFIED** |
| | sha | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` | **VERIFIED** |
| Git | — | both: `git show HEAD:<path>` blob sha == file sha; porcelain=[] → clean, **HEAD-identical ×2** | proven |
| mtime | — | 03:35:21Z / 03:45:28Z — unchanged across eight passes | frozen |

Markers each exactly **1×**: green `81 passed in 38.12s`, `# exit: 0`; red `green_rc=0; 11 passed`,
`neg_rc=0; 1 skipped`.

## 2. Review state — 15 AP / 10 CR; strict and broad nets now coincide

Since DG, C8 gained **21:37:15 APPROVED `review-work-p5-c8-evidence-exist-fix`** (the green-file existence review),
lifting the net to **15 APPROVED / 10 CHANGES_REQUESTED**, 0 BLOCKED — and the strict and broad counts are now
identical (15/10 both), i.e. no foreign "c8"-substring files are polluting this criterion's net. Tail: ls-fix CR
21:02:04 · footer-j AP 21:15:45 · **evidence-exist-fix AP 21:37:15 (newest)**. Census 21:48:45→cutoff: three
reviews landed (`c7-optin-q`, `c1-goldens-lines-q`, `tests-storage-r`), none C8-scoped. Caveats unchanged:
recorded local verdicts, gate unapproved, criterion 13 CI = 0 green runs.

## 3. Verdict

**All four requested size/line facts verify exactly for the eighth consecutive pass — green 1,212 B / 11
terminated lines, red 35,134 B / 634 terminated lines, shas identical to every prior capture and to their HEAD
blobs, both porcelain-clean, mtimes frozen: 8-for-8, zero drift across ~160 minutes.** C8 keeps extending its
lead as the most positively-reviewed criterion (15/10, three straight approval-topped captures); only the standing
gate/CI caveats separate it from closure.
