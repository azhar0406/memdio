# P5-C8-EVIDENCE-FACTS-CO-S26 — c8 green (1,212 B / 11 L) + red (35,134 B / 634 L), live (3rd pass)

**Capture cutoff: 2026-12-17 20:15:27Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded legs. Repo `phase5-parity` @ `e1b9066412d4…`. **Third full
pass of the pair** (BV 19:05:18Z, CF 19:48:59Z, plus the 11-line CK dump at 19:54:58Z) — byte-identical.

## 1. Requested identity — all four size/line claims VERIFIED, both shas re-measured exact

| File | Claim | Live at 20:15:27Z | Verdict |
|---|---|---|---|
| `c8-native-green-run.txt` | **1,212 B / 11 L** | `stat -c %s` = 1,212; `wc -l` = `awk END{NR}` = LF-bytes = 11, fully terminated | **VERIFIED** |
| | sha | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | **VERIFIED** |
| `c8-red-leg-scratch-venv.txt` | **35,134 B / 634 L** | `stat -c %s` = 35,134; `wc -l`-style triple: `wc -l` = `awk END{NR}` = LF-bytes = 634, fully terminated | **VERIFIED** |
| | sha | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` | **VERIFIED** |
| Git | — | both files: `git show HEAD:<path>` blob sha == file sha and `git status --porcelain` empty → **HEAD-IDENTICAL + CLEAN ×2**, each 1 path tracked | proven |
| mtime | — | 03:35:21Z / 03:45:28Z — unchanged across all three passes | frozen |

## 2. Marker counts (single-occurrence assertions, all = 1)

Green: `81 passed in 38.12s` → **1×**; `# exit: 0` → **1×**. Red: `green_rc=0; 11 passed` → **1×** (the paired
green control at `:449`, mirrored later in the file's second block); `neg_rc=0; 1 skipped` → **1×** (`:437`,
negative control). The red-exit-1 evidence blocks (`:107`/`:421`, BV-verified) sit above them. C3 cross-reference
at `:441` unchanged. The green file's full 11-line verbatim text is in the CK report (19:54:58Z).

## 3. Review state — completely static since the CF pass

Broad `.*c8` net unchanged at **10 APPROVED / 9 CHANGES_REQUESTED**, 0 BLOCKED; the three newest verdicts are
still 18:24:55 status-facts AP · 18:39:26 ev-c8-identity AP · **19:35:40 APPROVED evidence-header-b**. No C8
review has landed in the last 40 minutes; census 20:15:03→cutoff: quiet.

## 4. Verdict

**All four requested size/line facts verify exactly for the third pass — green 1,212 B / 11 terminated lines,
red 35,134 B / 634 terminated lines, both shas re-measured identical to every earlier capture and to their HEAD
blobs, both porcelain-clean, mtimes frozen at 03:35:21Z / 03:45:28Z.** The red/negative-control/green-control
trio remains recorded and internally consistent (1× markers, no drift); C8's position is unchanged: strongest
local evidence in the phase, 10/9 reviews with the newest an approval, and the same standing gate caveats —
unapproved gate, C3 pairing partial per the exit-criteria reviewer, and zero CI runs (criterion 13).
