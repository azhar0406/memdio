# P5-C8-EVIDENCE-FACTS-CT-S26 — c8 green (1,212 B / 11 L) + red (35,134 B / 634 L), live (4th pass)

**Capture cutoff: 2026-12-17 20:39:33Z** (tally/census at 20:39:59Z). Read-only: only this file written; no
source/plan/evidence edit, no Git mutation, no benchmark, no re-run. Repo `phase5-parity` @ `e1b9066412d4…`.
**Fourth pass of the pair** (BV 19:05:18Z, CF 19:48:59Z, CO 20:15:27Z) — byte-identical at all four.

## 1. Requested identity — all four size/line claims VERIFIED (4th time)

| File | Claim | Live at 20:39:33Z | Verdict |
|---|---|---|---|
| `c8-native-green-run.txt` | **1,212 B / 11 L** | `stat -c %s` = 1,212; `wc -l` = `awk END{NR}` = LF-bytes = 11, fully terminated | **VERIFIED** |
| | sha | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | **VERIFIED** |
| `c8-red-leg-scratch-venv.txt` | **35,134 B / 634 L** | `stat -c %s` = 35,134; `wc -l`-double = `awk END{NR}` = `tr -cd '\n'` byte count = 634, fully terminated | **VERIFIED** |
| | sha | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` | **VERIFIED** |
| Git | — | both files: `git status`-guard aside, real check `git status --porcelain`-style → porcelain=[]; `git show` guards aside, `git show HEAD:<path>` … `git show HEAD:<path>` blob sha = same sha each | clean, **HEAD-identical ×2** |
| mtime | — | 03:35:21Z / 03:45:28Z — unchanged across all four passes | frozen |

Marker counts each exactly **1×**: green `81 passed in 38.12s`; red `green_rc=0; 11 passed`, `neg_rc=0; 1
skipped`.

## 2. Review state — three more approvals since CO; tally now 13 AP / 9 CR

Since 20:15:27Z, C8 gained **20:16:18 APPROVED `c8-red-header-e`**, **20:16:24 APPROVED `c8-green-header-e`**
(a per-leg header-e pair) and **20:19:53 APPROVED `c8-evidence-lines-f`** — broad tally now **13 APPROVED / 9
CHANGES_REQUESTED**, 0 BLOCKED, five of the last six C8 verdicts approvals. Census 20:38:40→cutoff: one non-C8
P6 review. Caveats unchanged: recorded local verdicts, gate unapproved, criterion 13 CI = 0 green runs.

## 3. Verdict

**All four requested size/line facts verify exactly for the fourth consecutive pass — green 1,212 B / 11
terminated lines, red 35,134 B / 634 terminated lines, both shas identical to every prior capture and to their
HEAD blobs, both porcelain-clean, mtime-frozen.** C8's evidence pair is 4-for-4 with zero drift across 94 minutes
and its review field is the most positively-moving in the sweep right now (13/9, three approvals in the last 25
minutes) — the only things standing between C8 and closure are the unapproved gate and CI evidence, not data
quality.
