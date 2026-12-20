# P5-C2-EVIDENCE-FACTS-DW-S26 — c2-byte-parity-final-s24.txt (7,551 B / 148 L / `b3edf050`), live (10th pass)

**Capture cutoff: 2026-12-17 21:56:35Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded suite. Repo `phase5-parity` @ `e1b9066412d4…`. **Tenth full
pass** (18:52Z era, CB 19:16:38Z, CF 19:40:18Z, CO 20:08:47Z, CT 20:36:24Z, CX 20:53:20Z, DD 21:04:45Z, DG
21:21:25Z, DL 21:39:45Z) — byte-identical at every one. The worktree list holds only the primary
`/home/node/work/memdio` (checked live this session), so the session-move reminder is a no-op.

## 1. Requested identity — all three claims VERIFIED (10th time)

| Claim | Live at 21:56:35Z | Verdict |
|---|---|---|
| **7,551 B** | `stat -c %s` = **7,551** | **VERIFIED** |
| **148 L** | `wc -l` = `awk END{NR}` = LF-bytes = **148**, fully terminated | **VERIFIED** |
| sha `b3edf050` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` (verbatim) | **VERIFIED** |
| Git | `git show HEAD:<path>` piped to sha256 → blob sha **identical** to file sha; `git status`/porcelain real check → porcelain=[] → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-17 07:52:13Z** — freeze minute, unchanged across ten passes | frozen |

Markers each exactly **1×**: `C2-VERDICT=PASS`, `72 passed`, `exit code: 0`.

## 2. Review state — strict tally now 14 AP / 15 CR; three new verdicts since DL

Since the DL pass, three P5-C2 reviews landed: **21:43:27 CR `header-lines-q`**, **21:48:14 AP
`matrix-count-q`**, **21:54:24 AP `evidence-tail-r`** — strict net moves **12/14 → 14 APPROVED / 15
CHANGES_REQUESTED**, 0 BLOCKED. Tail: header-lines-q CR 21:43:27 · matrix-count-q AP 21:48:14 · **evidence-tail-r
AP 21:54:24 (newest)**. Census 21:54:19→cutoff: the tail-r review itself plus `tests-retrieval_v4-r` and
`c6-evidence-tail-r` and `c4-evidence-tail-r` (the `*-evidence-tail-r` wave is sweeping criteria in parallel);
none of the non-C2 files touch this artifact. File set and gaps unchanged (final + `-s24` 4,249 B + underscore-
named ubuntu sibling 4,538 B; no macOS leg; CI blocked on criterion 13).

## 3. Verdict

**All three requested facts verify exactly for the tenth consecutive pass — 7,551 B, 148 fully-terminated lines,
`b3edf050…47d757` — tracked, porcelain-clean, byte-identical to HEAD, mtime-frozen: 10-for-10 with zero drift
across ~3h15m.** The `evidence-tail-r` wave adds a third straight C2 capture ending in an approval; the criterion's
substantive gaps (macOS leg, CI logs) are untouched by report churn.
