# P5-C3-EVIDENCE-FACTS-JP-S26 — c3-native-python-byte-parity-final-s24.txt (5,516 B / 73 L / `7dbc44e7`), live (16th pass)

**Capture cutoff: 2026-12-18 00:09:38Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest. Repo `phase5-parity` @ `e1b9066412d4…`. **Sixteenth full
pass** (CB 19:23:23Z, CF 19:52:49Z, CR 20:22:25Z, CU 20:42:32Z, DD 21:07:15Z, DG 21:24:16Z, DR 21:43:01Z, EH
22:08:47Z, FC 22:29:55Z, FX 22:47:46Z, GS 23:05:24Z, HU 23:21:47Z, IO 23:36:19Z, IW 23:47:18Z, JH 23:59:31Z) —
byte-identical at all sixteen, now across the midnight boundary. Session state confirmed via ctx_resume; no
external worktree exists (worktree list holds only the primary dir), so the session-move reminder is a no-op.

## 1. Requested identity — all three claims VERIFIED (16th time)

| Claim | Live at 00:09:38Z | Verdict |
|---|---|---|
| **5,516 B** | `stat -c %s` = **5,516** | **VERIFIED** |
| **73 L** | triple count: `wc -l` = `awk END{NR}` = LF-byte count = **73**, fully terminated | **VERIFIED** |
| sha `7dbc44e7` | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` — HEAD-blob digest printed **identical**, side by side | **VERIFIED** |
| Git | `git show HEAD:<path>` piped to sha256 → blob sha == file sha; real check `git status --porcelain` → `git status --porcelain <path>` → porcelain=[] → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-17 07:52:14Z** — s24 freeze minute, still a day-old timestamp after midnight, unchanged across sixteen passes | frozen |

Markers each exactly **1×**: `C3-VERDICT=PASS` (`:73`), `11 passed in 1.29s` (`:68`), `exit code: 0` (`:61`).

## 2. Review state — strict tally 14 AP / 16 CR: the AE wave CRs C3 too (documentary)

Since JH: **2026-12-18 00:02:22 CHANGES_REQUESTED `review-work-p5-c3-criteria-exact-ae`** — the AE-wave
criteria-exactness review follows its AD sibling in asking for report-surface changes (the artifact data itself
matches again, per section 1). Strict net **14/15 → 14 APPROVED / 16 CHANGES_REQUESTED**, 0 BLOCKED (counted twice
identically). Tail (by full date): manifest-diff-ab AP 23:35:03 · criteria-exact-ad CR 23:42:15 ·
**criteria-exact-ae CR 00:02:22 (newest)**. Census 00:06:46→cutoff: three reviews landed
(`c10-`/`c12-criteria-exact-ae`, `c2-manifest-entries-ag`) — AE/AG waves on other criteria, none C3-scoped.
`INDEX:13` blessed rewrite still unapplied; CI-log half blocked on criterion 13.

## 3. Verdict

**All three requested facts verify exactly for the sixteenth consecutive pass — 5,516 B, 73 fully-terminated lines,
`7dbc44e7…b046ce75` — tracked, porcelain-clean, byte-identical to HEAD, mtime-frozen: 16-for-16 with zero drift
across ~4.8 hours spanning midnight.** C3 sits at 14/16; both open CRs (criteria-exact-ad, criteria-exact-ae) are
report-surface, not data. Open items: answer the AD/AE CRs, INDEX:13 rewrite, CI=0.
