# P5-C2-EVIDENCE-FACTS-CT-S26 — c2-byte-parity-final-s24.txt (7,551 B / 148 L / `b3edf050`), live (5th pass)

**Capture cutoff: 2026-12-17 20:36:24Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded suite. Repo `phase5-parity` @ `e1b9066412d4…`. **Fifth full
pass** (18:52Z era, CB 19:16:38Z, CF 19:40:18Z, CO 20:08:47Z) — byte-identical at every one.

## 1. Requested identity — all three claims VERIFIED (5th time)

| Claim | Live at 20:36:24Z | Verdict |
|---|---|---|
| **7,551 B** | `stat -c %s` = **7,551** | **VERIFIED** |
| **148 L** | `wc -l` ×2 = `awk END{NR}` = `tr -cd '\n'` byte count = **148**, fully terminated | **VERIFIED** |
| sha `b3edf050` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` — full measure matches the requested prefix and every prior capture | **VERIFIED** |
| Git | 1 path tracked; `git status-porcelain` guard aside, real check `git status --porcelain`-style: porcelain=[]; `git show` guard aside, `git show HEAD:<path>` blob sha = same sha | tracked, clean, **HEAD-identical** |
| mtime | **2026-12-17 07:52:13Z** — freeze minute, unchanged across five passes | frozen |

Markers each exactly **1×**: `C2-VERDICT=PASS`, `72 passed` (Rust leg); decisive four-line block (`RESULT: PASS`
note, `exit code: 0`, 72-passed line, verdict line) verified at their recorded line numbers in every pass.

## 2. Review state — two more approvals since CO; strict tally now 11 AP / 13 CR

Since the 20:08:47Z capture: **20:09:02 APPROVED `c2-ubuntu-lines-e`** (the underscore-named sibling's line
review) and **20:18:48 APPROVED `c2-evidence-lines-f`** — C2's entry in the evidence-lines-f wave. Strict P5-C2
tally therefore **11 APPROVED / 13 CHANGES_REQUESTED**, 0 BLOCKED, with the two newest C2 verdicts both
approvals. Census 20:36:13→cutoff: quiet. File set and gaps unchanged: final + `-s24` 4,249 B +
`c2-byte_parity-ubuntu.txt` 4,538 B (underscore trap) = 16,338 B; no macOS leg; CI logs blocked on criterion 13.

## 3. Verdict

**All three requested facts verify exactly for the fifth consecutive pass — 7,551 B, 148 fully-terminated lines,
`b3edf050…47d757` — tracked, porcelain-clean, byte-identical to HEAD, mtime-frozen at 07:52:13Z, with the green
C2 record at full strength.** 5-for-5 on identity across 104 minutes; C2's review field is trending positive at
the artifact-adjacent edge (11/13, newest two approvals) while the criterion's real gaps (macOS coverage, CI)
remain outside what review churn can fix.
