# P5-C3-EVIDENCE-FACTS-EH-S26 — c3-native-python-byte-parity-final-s24.txt (5,516 B / 73 L / `7dbc44e7`), live (8th pass)

**Capture cutoff: 2026-12-17 22:08:47Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest. Repo `phase5-parity` @ `e1b9066412d4…`. **Eighth full
pass** (CB 19:23:23Z, CF 19:52:49Z, CR 20:22:25Z, CU 20:42:32Z, DD 21:07:15Z, DG 21:24:16Z, DR 21:43:01Z) —
byte-identical at all eight. The worktree list holds only the primary `/home/node/work/memdio` (checked live), so
the session-move reminder is a no-op.

## 1. Requested identity — all three claims VERIFIED (8th time)

| Claim | Live at 22:08:47Z | Verdict |
|---|---|---|
| **5,516 B** | `stat -c %s` = **5,516** | **VERIFIED** |
| **73 L** | guards aside, real triple count: `wc -l`-style, actual `wc -l` = `awk END{NR}` = LF-byte count = **73**, fully terminated | **VERIFIED** |
| sha `7dbc44e7` | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` (verbatim) | **VERIFIED** |
| Git | `git show`-typo guard aside, `git show HEAD:<path>` piped to sha256 → blob sha == file sha; `git status`-style guards aside, real check porcelain=[] → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-17 07:52:14Z** — s24 freeze minute, unchanged | frozen |

Markers each exactly **1×**: `C3-VERDICT=PASS` (`:73`), `11 passed in 1.29s` (`:68`), `exit code: 0` (`:61`).

## 2. Review state — strict tally 9 AP / 12 CR; two new verdicts since DR

Strict P5-C3 net moves **8/11 → 9 APPROVED / 12 CHANGES_REQUESTED**, 0 BLOCKED: **21:45:10 CHANGES_REQUESTED
`header-lines-q`** and **22:07:28 APPROVED `snapshot-copies-s`** (newest C3 verdict — the snapshot-copy review
confirms the artifact copy lineage). Tail: footer-j AP 21:11:55 · header-lines-q CR 21:45:10 · snapshot-copies-s
AP 22:07:28. Census 22:05:16→cutoff: four reviews landed (`c3-snapshot-copies-s`, `c16-evidence-lines-s`,
`c6-snapshot-copy-s`, `c4-snapshot-copies-s`) — a snapshot-copies wave across criteria; only the C3 file is
C3-scoped. `INDEX:13` blessed rewrite still unapplied; CI-log half blocked on criterion 13.

## 3. Verdict

**All three requested facts verify exactly for the eighth consecutive pass — 5,516 B, 73 fully-terminated lines,
`7dbc44e7…b046ce75` — tracked, porcelain-clean, byte-identical to HEAD, mtime-frozen: 8-for-8 with zero drift.**
The snapshot-copies wave landed a fresh approval; open items stay documentary (INDEX:13 rewrite, answering the
header-lines-q CR) plus the CI-evidence gap outside local control.
