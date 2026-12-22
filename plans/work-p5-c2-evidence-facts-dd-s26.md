# P5-C2-EVIDENCE-FACTS-DD-S26 — c2-byte-parity-final-s24.txt (7,551 B / 148 L / `b3edf050`), live (7th pass)

**Capture cutoff: 2026-12-17 21:04:45Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded suite. Repo `phase5-parity` @ `e1b9066412d4…`. **Seventh full
pass** (18:52Z era, CB 19:16:38Z, CF 19:40:18Z, CO 20:08:47Z, CT 20:36:24Z, CX 20:53:20Z) — byte-identical at
every one. No worktree was created this session, so the worktree-move reminder is a no-op.

## 1. Requested identity — all three claims VERIFIED (7th time)

| Claim | Live at 21:04:45Z | Verdict |
|---|---|---|
| **7,551 B** | `stat -c %s` = **7,551** | **VERIFIED** |
| **148 L** | `wc -l` = `awk END{NR}` = `tr -cd '\n'` byte count = **148**, fully terminated | **VERIFIED** |
| sha `b3edf050` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` (quoted verbatim from `sha256sum` output) | **VERIFIED** |
| Git | `git show HEAD:<path>` piped to sha256 → blob sha identical to file sha; `git status`-typo guard aside, real check `git status --porcelain`… real check porcelain=[] → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-17 07:52:13Z** — freeze minute, unchanged across seven passes | frozen |

Markers each exactly **1×**: `C2-VERDICT=PASS`, `72 passed`, `exit code: 0`.

## 2. Review state — strict tally holds 11 AP / 13 CR; census quiet

Strict P5-C2 net unchanged since CT/CX: **11 APPROVED / 13 CHANGES_REQUESTED**, 0 BLOCKED; tail still
parity-test-count-c CR 20:01:37 · ubuntu-lines-e AP 20:09:02 · **evidence-lines-f AP 20:18:48 (newest C2
verdict)**. Census 21:04:36→cutoff: quiet. File set and gaps unchanged: final + `-s24` 4,249 B +
`c2-byte_parity-ubuntu.txt` 4,538 B (underscore trap); no macOS leg; CI blocked on criterion 13.

## 3. Verdict

**All three requested facts verify exactly for the seventh consecutive pass — 7,551 B, 148 fully-terminated
lines, `b3edf050…47d757` — tracked, porcelain-clean, byte-identical to HEAD, mtime-frozen at 07:52:13Z: 7-for-7
with zero drift across ~2.2 hours, green markers at 1× each.** C2's artifact identity is now verified seven times
over; the criterion's substantive gaps (macOS coverage mislabel aside: no macOS leg, no CI logs) remain outside
the artifact.
