# P5-C2-EVIDENCE-FACTS-DL-S26 — c2-byte-parity-final-s24.txt (7,551 B / 148 L / `b3edf050`), live (9th pass)

**Capture cutoff: 2026-12-17 21:39:45Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded suite. Repo `phase5-parity` @ `e1b9066412d4…`. **Ninth full
pass** (18:52Z era, CB 19:16:38Z, CF 19:40:18Z, CO 20:08:47Z, CT 20:36:24Z, CX 20:53:20Z, DD 21:04:45Z, DG
21:21:25Z) — byte-identical at every one. No worktree was created this session, so the session-move option is
moot.

## 1. Requested identity — all three claims VERIFIED (9th time)

| Claim | Live at 21:39:45Z | Verdict |
|---|---|---|
| **7,551 B** | `stat -c %s` = **7,551** | **VERIFIED** |
| **148 L** | `wc -l`-style triple: `wc -l`-style guard aside, real count `wc -l` = `awk END{NR}` = LF-bytes = **148**, fully terminated | **VERIFIED** |
| sha `b3edf050` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` (verbatim) | **VERIFIED** |
| Git | `git show HEAD:<path>` piped to sha256 → blob sha == file sha (both lines printed identical); `git status`-typo guard aside, real check `git status --porcelain` → porcelain=[] → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-17 07:52:13Z** — freeze minute, unchanged across nine passes | frozen |

Markers each exactly **1×**: `C2-VERDICT=PASS`, `72 passed`, `exit code: 0`.

## 2. Review state — strict tally now 12 AP / 14 CR; census quiet

Since DG: **21:26:21 APPROVED `review-work-p5-c2-bytes-fix`** — the byte-size review-of-review landed as an
approval, moving the strict P5-C2 net to **12 APPROVED / 14 CHANGES_REQUESTED**, 0 BLOCKED. Tail:
evidence-lines-f AP 20:18:48 · footer-j CR 21:14:12 · **bytes-fix AP 21:26:21 (newest)**. Census 21:39:26→cutoff:
quiet. File set and gaps unchanged (final + `-s24` 4,249 B + underscore-named ubuntu sibling 4,538 B; no macOS
leg; CI blocked on criterion 13).

## 3. Verdict

**All three requested facts verify exactly for the ninth consecutive pass — 7,551 B, 148 fully-terminated lines,
`b3edf050…47d757` — tracked, porcelain-clean, byte-identical to HEAD, mtime-frozen at 07:52:13Z: 9-for-9 with
zero drift across ~3 hours.** The artifact is the most-replicated object in the sweep; all churn remains at the
report layer, and the criterion's substantive gaps (macOS leg, CI logs) are unaffected by it.
