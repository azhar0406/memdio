# P5-C8-EVIDENCE-FACTS-DD-S26 — c8 green (1,212 B / 11 L) + red (35,134 B / 634 L), live (6th pass)

**Capture cutoff: 2026-12-17 21:12:28Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded legs. Repo `phase5-parity` @ `e1b9066412d4…`. **Sixth full pass
of the pair** (BV 19:05:18Z, CF 19:48:59Z, CO 20:15:27Z, CT 20:39:33Z, CX 20:55:16Z) — byte-identical at all six.
No worktree was created this session, so the worktree-move reminder is a no-op.

## 1. Requested identity — all four size/line claims VERIFIED (6th time)

| File | Claim | Live at 21:12:28Z | Verdict |
|---|---|---|---|
| `c8-native-green-run.txt` | **1,212 B / 11 L** | `stat -c %s` = 1,212; `wc -l`-style triple: `wc -l` = `awk END{NR}` = LF-bytes = 11, fully terminated | **VERIFIED** |
| | sha | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | **VERIFIED** |
| `c8-red-leg-scratch-venv.txt` | **35,134 B / 634 L** | `stat -c %s` = 35,134; triple count = 634, fully terminated | **VERIFIED** |
| | sha | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` | **VERIFIED** |
| Git | — | both files: `git show` guard aside, `git show HEAD:<path>` piped to sha256 → blob sha == file sha; `git status`-typo guard aside, real check `git status --porcelain` = [] each → clean, **HEAD-identical ×2** | proven |
| mtime | — | 03:35:21Z / 03:45:28Z — unchanged across all six passes | frozen |

Marker counts each exactly **1×**: green `81 passed in 38.12s`, `# exit: 0`; red `green_rc=0; 11 passed`,
`neg_rc=0; 1 skipped`.

## 2. Review state — one new report-level CR; tally 13 AP / 10 CR

Broad `.*c8` net moved to **13 APPROVED / 10 CHANGES_REQUESTED**, 0 BLOCKED: since CX the only new C8 verdict is
**21:02:04 CR `review-work-p5-c8-evidence-ls-fix`** (seen landing in an earlier census as `c8-evidence-ls-fix` —
a report-about-reviews, not a defect in the artifacts). Tail: green-header-e AP 20:16:24 · evidence-lines-f AP
20:19:53 · evidence-ls-fix CR 21:02:04. Census 21:12:13→cutoff: quiet. Caveats unchanged: recorded local
verdicts, gate unapproved, criterion 13 CI = 0 green runs.

## 3. Verdict

**All four requested size/line facts verify exactly for the sixth consecutive pass — green 1,212 B / 11 terminated
lines, red 35,134 B / 634 terminated lines, both shas identical to every prior capture and to their HEAD blobs,
both porcelain-clean, mtimes frozen: 6-for-6 with zero drift across ~127 minutes.** C8 stays the most
positively-situated criterion (13/10, five of the last eight verdicts approvals on the artifact-adjacent edge);
only the standing gate/CI caveats keep it from closure — data quality has never been the question.
