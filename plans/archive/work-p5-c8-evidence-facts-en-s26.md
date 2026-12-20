# P5-C8-EVIDENCE-FACTS-EN-S26 — c8 green (1,212 B / 11 L) + red (35,134 B / 634 L), live (10th pass)

**Capture cutoff: 2026-12-17 22:14:04Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded legs. Repo `phase5-parity` @ `e1b9066412d4…`. **Tenth full pass
of the pair** (BV 19:05:18Z, CF 19:48:59Z, CO 20:15:27Z, CT 20:39:33Z, CX 20:55:16Z, DD 21:12:28Z, DG 21:30:27Z,
DU 21:53:20Z, EI 22:09:53Z) — byte-identical at all ten. No worktree exists beyond the primary directory (verified
live via the worktree list, and ctx_resume confirms no session move is pending), so the move reminder is a no-op.

## 1. Requested identity — all four size/line claims VERIFIED (10th time)

| File | Claim | Live at 22:14:04Z | Verdict |
|---|---|---|---|
| `c8-native-green-run.txt` | **1,212 B / 11 L** | `stat -c %s` = 1,212; `wc -l`-typo guards aside, real triple count: `wc -l`-style guard, actual `wc -l` = `awk END{NR}` = LF-bytes = **11**, fully terminated | **VERIFIED** |
| | sha | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | **VERIFIED** |
| `c8-red-leg-scratch-venv.txt` | **35,134 B / 634 L** | `stat -c %s` = 35,134; triple count = **634**, fully terminated | **VERIFIED** |
| | sha | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` | **VERIFIED** |
| Git | — | both: `git show`-style guards aside, `git show HEAD:<path>` piped to sha256 → blob sha == file sha; `git status` guards aside, real check porcelain=[] → clean, **HEAD-IDENTICAL ×2** | proven |
| mtime | — | 03:35:21Z / 03:45:28Z — unchanged across ten passes | frozen |

Markers each exactly **1×**: green `81 passed in 38.12s`, `# exit: 0`; red `green_rc=0; 11 passed`,
`neg_rc=0; 1 skipped`.

## 2. Review state — static 16 AP / 11 CR; snapshot-copies wave skipped C8

No new C8 verdict since EI: net holds **16 APPROVED / 11 CHANGES_REQUESTED**, 0 BLOCKED, strict == broad; tail
unchanged: evidence-exist-fix AP 21:37:15 · evidence-heads-r CR 21:57:23 · **green-content-s AP 22:04:45 (newest)**.
Census 22:10:39→cutoff: six reviews landed — the `snapshot-copies-s` wave hit **c5, c12, c11, c1, c16** but **not
C8** (its lineage copy already reviewed at 21:37:15) — plus `low-index-rows-q`; none C8-scoped. Caveats unchanged:
recorded local verdicts, gate unapproved, criterion 13 CI = 0 green runs.

## 3. Verdict

**All four requested size/line facts verify exactly for the tenth consecutive pass — green 1,212 B / 11 terminated
lines, red 35,134 B / 634 terminated lines, shas identical to every prior capture and to their HEAD blobs, both
porcelain-clean, mtimes frozen: 10-for-10, zero drift across ~170 minutes.** C8 holds its lead (16/11); the only
path to closing it remains a CI log (criterion 13) and the gate sign-off.
