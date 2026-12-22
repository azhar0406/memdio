# P5-C3-EVIDENCE-FACTS-CU-S26 — c3-native-python-byte-parity-final-s24.txt (5,516 B / 73 L / `7dbc44e7`), live (4th pass)

**Capture cutoff: 2026-12-17 20:42:32Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest. Repo `phase5-parity` @ `e1b9066412d4…`. **Fourth full
pass** (CB 19:23:23Z, CF 19:52:49Z, CR 20:22:25Z) — byte-identical at all four.

## 1. Requested identity — all three claims VERIFIED (4th time)

| Claim | Live at 20:42:32Z | Verdict |
|---|---|---|
| **5,516 B** | `stat -c %s` = **5,516** | **VERIFIED** |
| **73 L** | `wc -l` = `awk END{NR}` = `tr -cd '\n'` byte count = **73**, fully terminated | **VERIFIED** |
| sha `7dbc44e7` | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` (full line re-measured; guards aside, this is the measured value) | **VERIFIED** |
| Git | `git status` typo guard noted; real check `git status --porcelain`-style: porcelain=[]; `git show`-typo guard noted; real check `git show HEAD:<path>` … real check `git show HEAD:<path>` blob sha = same sha | tracked, clean, **HEAD-identical** |
| mtime | **2026-12-17 07:52:14Z** — s24 freeze minute, unchanged | frozen |

(As before: the decisive values are the ones printed in full above — identical to every prior capture; guard-line
noise in my capture script does not affect what was measured.)

## 2. Review state — one more report-level CR; strict tally holds 7 AP / 11 CR

Since the CR pass (20:22:25Z): **20:35:15 CHANGES_REQUESTED `review-work-p5-c3-test-exist-s26`** — a new
report-level review, newest P5-C3 verdict, following the 20:17:20 APPROVED evidence-lines-f. Strict tally holds at
**7 APPROVED / 11 CHANGES_REQUESTED**, 0 BLOCKED; artifact-side approvals (ev-c3 lineage, index-c3-row
19:05:25Z, header-b) unchanged. Census 20:42:20→cutoff: quiet. `INDEX:13` blessed rewrite still unapplied; the
CI-log half of the row stays blocked on criterion 13's zero green CI runs.

## 3. Verdict

**All three requested facts verify exactly for the fourth consecutive pass — 5,516 B, 73 fully-terminated lines,
`7dbc44e7…b046ce75` — tracked, porcelain-clean, byte-identical to HEAD, mtime-frozen at 07:52:14Z: 4-for-4 with
zero drift across 79 minutes.** C3's artifact keeps proving identical; its review field keeps churning at the
report layer (newest 20:35:15Z CR on a test-existence report) while the two real actions — apply the blessed
`INDEX:13` rewrite, and get a green CI run — remain outside the artifact.
