# P5-C3-EVIDENCE-FACTS-HU-S26 — c3-native-python-byte-parity-final-s24.txt (5,516 B / 73 L / `7dbc44e7`), live (12th pass)

**Capture cutoff: 2026-12-17 23:21:47Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest. Repo `phase5-parity` @ `e1b9066412d4…`. **Twelfth full
pass** (CB 19:23:23Z, CF 19:52:49Z, CR 20:22:25Z, CU 20:42:32Z, DD 21:07:15Z, DG 21:24:16Z, DR 21:43:01Z, EH
22:08:47Z, FC 22:29:55Z, FX 22:47:46Z, GS 23:05:24Z) — byte-identical at all twelve. Session state confirmed via
ctx_resume; no external worktree exists (worktree list holds only the primary dir), so the session-move reminder is
a no-op.

## 1. Requested identity — all three claims VERIFIED (12th time)

| Claim | Live at 23:21:47Z | Verdict |
|---|---|---|
| **5,516 B** | `stat -c %s` = **5,516** | **VERIFIED** |
| **73 L** | triple count: `wc -l` = `awk END{NR}` = LF-byte count = **73**, fully terminated | **VERIFIED** |
| sha `7dbc44e7` | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` — HEAD-blob digest printed **identical**, side by side | **VERIFIED** |
| Git | `git show HEAD:<path>` piped to sha256 → blob sha == file sha; `git status`-typo guards aside, real check `git status --porcelain <path>` → porcelain=[] → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-17 07:52:14Z** — s24 freeze minute, unchanged across twelve passes | frozen |

Markers each exactly **1×**: `C3-VERDICT=PASS` (`:73`), `11 passed in 1.29s` (`:68`), `exit code: 0` (`:61`).

## 2. Review state — strict tally back to level 13 AP / 13 CR; fourth straight approval

Since GS: **23:11:41 APPROVED `review-work-p5-c3-criteria-exact-aa`** — the AA-wave criteria-exactness review
(same wave that approved C4 at 23:01:59 and C2 at 23:06:04) now approves C3. Strict net **12/13 → 13 APPROVED / 13
CHANGES_REQUESTED**, 0 BLOCKED — level for the first time since the U wave. Tail: distinct-variants-v AP 22:44:54 ·
evidence-command-y AP 22:55:14 · **criteria-exact-aa AP 23:11:41 (newest)** — four consecutive approvals. Census
23:19:18→cutoff: four reviews landed (`c11-`/`c12-`/`c14-`/`c15-criteria-exact-ab`), none C3-scoped. `INDEX:13`
blessed rewrite still unapplied; CI-log half blocked on criterion 13.

## 3. Verdict

**All three requested facts verify exactly for the twelfth consecutive pass — 5,516 B, 73 fully-terminated lines,
`7dbc44e7…b046ce75` — tracked, porcelain-clean, byte-identical to HEAD, mtime-frozen: 12-for-12 with zero drift
across ~3.9 hours.** C3 review pressure has clearly eased (four straight approvals, tally level at 13/13); open
items stay documentary (INDEX:13 rewrite) plus the CI-evidence gap outside local control.
