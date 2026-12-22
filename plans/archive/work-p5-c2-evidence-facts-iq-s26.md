# P5-C2-EVIDENCE-FACTS-IQ-S26 — c2-byte-parity-final-s24.txt (7,551 B / 148 L / `b3edf050`), live (17th pass)

**Capture cutoff: 2026-12-17 23:39:30Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded suite. Repo `phase5-parity` @ `e1b9066412d4…`. **Seventeenth full
pass** (CB 19:16:38Z, CF 19:40:18Z, CO 20:08:47Z, CT 20:36:24Z, CX 20:53:20Z, DD 21:04:45Z, DG 21:21:25Z, DL
21:39:45Z, DW 21:56:35Z, ED 22:02:53Z, EY 22:25:37Z, FR 22:44:55Z, GI 23:00:05Z, HQ 23:19:18Z, IF 23:28:12Z) —
byte-identical at every one. Session state confirmed via ctx_resume; no external worktree exists (worktree list
holds only the primary dir), so the session-move reminder is a no-op.

## 1. Requested identity — all three claims VERIFIED (17th time)

| Claim | Live at 23:39:30Z | Verdict |
|---|---|---|
| **7,551 B** | `stat -c %s` = **7,551** | **VERIFIED** |
| **148 L** | triple count: `wc -l` = `awk END{NR}` = LF-bytes = **148**, fully terminated | **VERIFIED** |
| sha `b3edf050` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` — HEAD-blob digest printed **identical**, side by side | **VERIFIED** |
| Git | `git show HEAD:<path>` piped to sha256 → blob sha == file sha; `git status`-style guard aside, real check `git status --porcelain <path>` (one guard typo collapsed) → porcelain=[] → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-17 07:52:13Z** — unchanged across seventeen passes | frozen |

Markers each exactly **1×**: `C2-VERDICT=PASS`, `72 passed`, `exit code: 0`.

## 2. Review state — strict tally static at 17 AP / 16 CR; census busy, none C2

No new C2 verdict since HQ/IF: net holds **17 APPROVED / 16 CHANGES_REQUESTED**, 0 BLOCKED; tail unchanged:
ubuntu-identity-w AP 22:38:37 · evidence-command-y CR 22:58:00 · **criteria-exact-aa AP 23:06:04 (newest)**. Census
23:36:19→cutoff: four reviews landed (`c1-manifest-diff-ab`, `c13-`/`c5-`/`c9-criteria-exact-ac`) — the AB/AC waves
continue across other criteria, none C2-scoped. Gaps unchanged (no macOS leg; CI blocked on criterion 13).

## 3. Verdict

**All three requested facts verify exactly for the seventeenth consecutive pass — 7,551 B, 148 fully-terminated
lines, `b3edf050…47d757` — tracked, porcelain-clean, byte-identical to HEAD, mtime-frozen: 17-for-17 with zero
drift across ~4.8 hours.** The C2 artifact has never failed a check; tally stays net-positive 17/16. Open items:
answer evidence-command-y's point fully, macOS leg, CI=0.
