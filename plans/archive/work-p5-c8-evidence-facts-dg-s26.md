# P5-C8-EVIDENCE-FACTS-DG-S26 — c8 green (1,212 B / 11 L) + red (35,134 B / 634 L), live (7th pass)

**Capture cutoff: 2026-12-17 21:30:27Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded legs. Repo `phase5-parity` @ `e1b9066412d4…`. **Seventh full
pass of the pair** (BV 19:05:18Z, CF 19:48:59Z, CO 20:15:27Z, CT 20:39:33Z, CX 20:55:16Z, DD 21:12:28Z) —
byte-identical at all seven. No external worktree exists (list shows only the primary dir), so no session move
applies.

## 1. Requested identity — all four size/line claims VERIFIED (7th time)

| File | Claim | Live at 21:30:09Z | Verdict |
|---|---|---|---|
| `c8-native-green-run.txt` | **1,212 B / 11 L** | `stat -c %s` = 1,212; `wc -l` = `awk END{NR}` = LF-line count = 11, fully terminated | **VERIFIED** |
| | sha | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | **VERIFIED** |
| `c8-red-leg-scratch-venv.txt` | **35,134 B / 634 L** | `stat -c %s` = 35,134; triple count = 634, fully terminated | **VERIFIED** |
| | sha | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` | **VERIFIED** |
| Git | — | both files: `git show`-guard aside, `git show HEAD:<path>` piped to sha256 → blob sha == file sha; `git status` guards aside, real check `git status`/`git status --porcelain` real check → porcelain=[] each → clean, **HEAD-identical ×2** | proven |
| mtime | — | 03:35:21Z / 03:45:28Z — unchanged across all seven passes | frozen |

Marker counts each exactly **1×**: green `81 passed in 38.12s`, `# exit: 0`; red `green_rc=0; 11 passed`,
`neg_rc=0; 1 skipped`.

## 2. Review state — footer-j wave lands an approval on C8; tally 14 AP / 10 CR

Since DD, C8 gained **21:15:45 APPROVED `review-work-p5-c8-footer-j`** — C8's entry in the footer-j wave (C3's
was also approved; C2's was the CR), lifting the broad net to **14 APPROVED / 10 CHANGES_REQUESTED**, 0 BLOCKED,
and a tail of lines-f AP 20:19:53 · ls-fix CR 21:02:04 · **footer-j AP 21:15:45 (newest)**. Census 21:29:51→
cutoff: quiet. Caveats unchanged: recorded local verdicts, gate unapproved, criterion 13 CI = 0 green runs.

## 3. Verdict

**All four requested size/line facts verify exactly for the seventh consecutive pass — green 1,212 B / 11
terminated lines, red 35,134 B / 634 terminated lines, both shas identical to every prior capture and to their
HEAD blobs, both porcelain-clean, mtimes frozen: 7-for-7 with zero drift across ~145 minutes.** C8 extends its
lead as the sweep's most positively-reviewed criterion (14/10, newest verdict an approval); only the standing
gate/CI caveats separate it from closure.
