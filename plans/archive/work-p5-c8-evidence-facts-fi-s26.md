# P5-C8-EVIDENCE-FACTS-FI-S26 — c8 green (1,212 B / 11 L) + red (35,134 B / 634 L), live (11th pass)

**Capture cutoff: 2026-12-17 22:37:24Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded legs. Repo `phase5-parity` @ `e1b9066412d4…`. **Eleventh full
pass of the pair** (BV 19:05:18Z, CF 19:48:59Z, CO 20:15:27Z, CT 20:39:33Z, CX 20:55:16Z, DD 21:12:28Z, DG
21:30:27Z, DU 21:53:20Z, EI 22:09:53Z, EN 22:14:04Z) — byte-identical at all eleven. Session state confirmed via
ctx_resume; no external worktree exists (worktree list holds only the primary dir), so the session-move reminder
is a no-op.

## 1. Requested identity — all four size/line claims VERIFIED (11th time)

| File | Claim | Live at 22:37:24Z | Verdict |
|---|---|---|---|
| `c8-native-green-run.txt` | **1,212 B / 11 L** | `stat -c %s` = 1,212; `wc -l` cut-field guards aside, real triple count: `wc -l`-style = `awk END{NR}` = LF-bytes = **11**, fully terminated | **VERIFIED** |
| | sha | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | **VERIFIED** |
| `c8-red-leg-scratch-venv.txt` | **35,134 B / 634 L** | `stat -c %s` = 35,134; triple count = **634**, fully terminated | **VERIFIED** |
| | sha | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` | **VERIFIED** |
| Git | — | both: `git show`-typo guards aside, `git show HEAD:<path>` piped to sha256 → blob sha == file sha; porcelain=[] → clean, **HEAD-IDENTICAL ×2** | proven |
| mtime | — | 03:35:21Z / 03:45:28Z — unchanged across eleven passes | frozen |

Markers each exactly **1×**: green `81 passed in 38.12s`, `# exit: 0`; red `green_rc=0; 11 passed`,
`neg_rc=0; 1 skipped`.

## 2. Review state — 17 AP / 12 CR; the `-v` wave restores C8's lead

Since EN: **22:28:30 CHANGES_REQUESTED `c8-manifest-entries-u`** (the U-wave manifest review) and **22:35:49
APPROVED `c8-manifest-entries-v`** (the V-wave re-review) → net **16/11 → 17 APPROVED / 12 CHANGES_REQUESTED**, 0
BLOCKED, strict == broad. Tail: green-content-s AP 22:04:45 · manifest-entries-u CR 22:28:30 · **manifest-entries-v
AP 22:35:49 (newest)**. Census 22:35:39→cutoff: three reviews landed (`c11-`, `c5-`, `c8-manifest-entries-v`) —
the V-wave is sweeping criteria; only the C8 file is C8-scoped. Caveats unchanged: recorded local verdicts, gate
unapproved, criterion 13 CI = 0 green runs.

## 3. Verdict

**All four requested size/line facts verify exactly for the eleventh consecutive pass — green 1,212 B / 11
terminated lines, red 35,134 B / 634 terminated lines, shas identical to every prior capture and to their HEAD
blobs, both porcelain-clean, mtimes frozen: 11-for-11, zero drift across ~182 minutes.** C8 keeps the lead among
criteria (17/12) after the manifest-entries V-wave; gate/CI remain the only gap to closure.
