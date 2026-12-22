# P5-C2-EVIDENCE-FACTS-GI-S26 — c2-byte-parity-final-s24.txt (7,551 B / 148 L / `b3edf050`), live (14th pass)

**Capture cutoff: 2026-12-17 23:00:05Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded suite. Repo `phase5-parity` @ `e1b9066412d4…`. **Fourteenth full
pass** (CB 19:16:38Z, CF 19:40:18Z, CO 20:08:47Z, CT 20:36:24Z, CX 20:53:20Z, DD 21:04:45Z, DG 21:21:25Z, DL
21:39:45Z, DW 21:56:35Z, ED 22:02:53Z, EY 22:25:37Z, FR 22:44:55Z) — byte-identical at every one. Session state
confirmed via ctx_resume; no external worktree exists (worktree list holds only the primary dir), so the
session-move reminder is a no-op.

## 1. Requested identity — all three claims VERIFIED (14th time)

| Claim | Live at 23:00:05Z | Verdict |
|---|---|---|
| **7,551 B** | `stat -c %s` = **7,551** | **VERIFIED** |
| **148 L** | triple count: `wc -l` = `awk END{NR}` = LF-bytes = **148**, fully terminated | **VERIFIED** |
| sha `b3edf050` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` — HEAD-blob digest printed **identical**, side by side | **VERIFIED** |
| Git | `git show`-style proof: `git show HEAD:<path>` piped to sha256 → blob sha == file sha; `git status --porcelain` → porcelain=[] → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-17 07:52:13Z** — unchanged across fourteen passes | frozen |

Markers each exactly **1×**: `C2-VERDICT=PASS`, `72 passed`, `exit code: 0`.

## 2. Review state — strict tally back to even at 16 AP / 16 CR; the Y-wave CRs C2

Since FR: **22:58:00 CHANGES_REQUESTED `review-work-p5-c2-evidence-command-y`** — the Y-wave that verified c11/c9
command exits now CRs C2's evidence command line (documentary; the artifact data itself matches again). Strict net
**16/15 → 16 APPROVED / 16 CHANGES_REQUESTED**, 0 BLOCKED — back to level after FR's four-approval streak. Tail:
ubuntu-snapshot-t AP 22:10:29 · ubuntu-identity-w AP 22:38:37 · **evidence-command-y CR 22:58:00 (newest)**. Census
22:55:29→cutoff: five reviews landed (`c13-evidence-absence-z`, `c13-matrix-jobs-absent-aa`,
`c2-evidence-command-y`, `c6-snapshot-diff-z`, `c8-snapshot-diff-z`) — the Z/AA wave is on; only the C2 file is
C2-scoped. Gaps unchanged (no macOS leg; CI blocked on criterion 13).

## 3. Verdict

**All three requested facts verify exactly for the fourteenth consecutive pass — 7,551 B, 148 fully-terminated
lines, `b3edf050…47d757` — tracked, porcelain-clean, byte-identical to HEAD, mtime-frozen: 14-for-14 with zero
drift across ~4.2 hours.** The C2 artifact itself has never failed a check; the newest CR targets the report
surface (command-line evidence framing), not the data. Open items: answer evidence-command-y, macOS leg, CI=0.
