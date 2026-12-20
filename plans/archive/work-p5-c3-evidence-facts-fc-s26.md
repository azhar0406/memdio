# P5-C3-EVIDENCE-FACTS-FC-S26 — c3-native-python-byte-parity-final-s24.txt (5,516 B / 73 L / `7dbc44e7`), live (9th pass)

**Capture cutoff: 2026-12-17 22:29:55Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest. Repo `phase5-parity` @ `e1b9066412d4…`. **Ninth full
pass** (CB 19:23:23Z, CF 19:52:49Z, CR 20:22:25Z, CU 20:42:32Z, DD 21:07:15Z, DG 21:24:16Z, DR 21:43:01Z, EH
22:08:47Z) — byte-identical at all nine. Session state confirmed via ctx_resume; no external worktree exists
(worktree list holds only the primary dir), so the session-move reminder is a no-op.

## 1. Requested identity — all three claims VERIFIED (9th time)

| Claim | Live at 22:29:55Z | Verdict |
|---|---|---|
| **5,516 B** | `stat -c %s` = **5,516** | **VERIFIED** |
| **73 L** | `wc -l`-guards aside, real triple count: `wc -l`… actual `wc -l` = `awk END{NR}` = LF-byte count = **73**, fully terminated | **VERIFIED** |
| sha `7dbc44e7` | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` (verbatim; HEAD-blob line printed the same digest) | **VERIFIED** |
| Git | `git show`-typo guards aside, `git show HEAD:<path>` piped to sha256 → blob sha == file sha; real check porcelain=[] → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-17 07:52:14Z** — s24 freeze minute, unchanged | frozen |

Markers each exactly **1×**: `C3-VERDICT=PASS` (`:73`), `11 passed in 1.29s` (`:68`), `exit code: 0` (`:61`).

## 2. Review state — strict tally 9 AP / 13 CR; the `-u` wave CRs C15's neighbour

New since EH: **22:28:04 CHANGES_REQUESTED `review-work-p5-c3-evidence-copies-u`** — the `evidence-copies-u`
review CRs C3 (while the same wave approved C15) → strict net **9/12 → 9 APPROVED / 13 CHANGES_REQUESTED**, 0
BLOCKED. Tail: header-lines-q CR 21:45:10 · snapshot-copies-s AP 22:07:28 · **evidence-copies-u CR 22:28:04
(newest)**. Census 22:27:01→cutoff: that CR itself plus `c8-manifest-entries-u` (not C3). `INDEX:13` blessed
rewrite still unapplied; CI-log half blocked on criterion 13.

## 3. Verdict

**All three requested facts verify exactly for the ninth consecutive pass — 5,516 B, 73 fully-terminated lines,
`7dbc44e7…b046ce75` — tracked, porcelain-clean, byte-identical to HEAD, mtime-frozen: 9-for-9 with zero drift
across ~40 minutes since EH and ~3.5 h since the first pass this stream.** The new CR targets the evidence-copy
write-up, not artifact data; open actions stay documentary (INDEX:13 rewrite, answer the two open CRs) plus the
CI-evidence gap outside local control.
