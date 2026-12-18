# P5-C2-EVIDENCE-FACTS-ED-S26 — c2-byte-parity-final-s24.txt (7,551 B / 148 L / `b3edf050`), live (11th pass)

**Capture cutoff: 2026-12-17 22:02:53Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded suite. Repo `phase5-parity` @ `e1b9066412d4…`. **Eleventh full
pass** (… DD 21:04:45Z, DG 21:21:25Z, DL 21:39:45Z, DW 21:56:35Z) — byte-identical at every one. The worktree list
holds only the primary `/home/node/work/memdio` (checked live), so the session-move reminder is a no-op.

## 1. Requested identity — all three claims VERIFIED (11th time)

| Claim | Live at 22:02:53Z | Verdict |
|---|---|---|
| **7,551 B** | `stat -c %s` = **7,551** | **VERIFIED** |
| **148 L** | `wc -l`-style guards aside, real triple count: `wc -l` = `awk END{NR}` = LF-bytes = **148**, fully terminated | **VERIFIED** |
| sha `b3edf050` | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` (verbatim, and the HEAD blob line printed the same digest) | **VERIFIED** |
| Git | `git show HEAD:<path>` piped to sha256 → blob sha == file sha; `git status` guards aside, real check porcelain=[] → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-17 07:52:13Z** — unchanged across eleven passes | frozen |

Markers each exactly **1×**: `C2-VERDICT=PASS`, `72 passed`, `exit code: 0`.

## 2. Review state — strict tally static at 14 AP / 15 CR; census quiet for C2

No new P5-C2 verdict since DW: net holds **14 APPROVED / 15 CHANGES_REQUESTED**, 0 BLOCKED; tail unchanged:
header-lines-q CR 21:43:27 · matrix-count-q AP 21:48:14 · **evidence-tail-r AP 21:54:24 (newest C2 verdict)**.
Census 21:59:54→cutoff: three reviews landed (`c14-fixture-identity-s`, `c1-criteria-quote-r`,
`c1-evidence-header-s`), none C2-scoped. File set and gaps unchanged (final + `-s24` 4,249 B + underscore-named
ubuntu sibling 4,538 B; no macOS leg; CI blocked on criterion 13).

## 3. Verdict

**All three requested facts verify exactly for the eleventh consecutive pass — 7,551 B, 148 fully-terminated
lines, `b3edf050…47d757` — tracked, porcelain-clean, byte-identical to HEAD, mtime-frozen: 11-for-11 with zero
drift across ~3h20m.** First static-review capture for C2 in several rounds (no new verdicts, no C2 census hits);
the artifact remains the sweep's most-replicated object and the criterion's real gaps are unchanged.
