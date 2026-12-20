# P5-C3-EVIDENCE-FACTS-FX-S26 — c3-native-python-byte-parity-final-s24.txt (5,516 B / 73 L / `7dbc44e7`), live (10th pass)

**Capture cutoff: 2026-12-17 22:47:46Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest. Repo `phase5-parity` @ `e1b9066412d4…`. **Tenth full
pass** (CB 19:23:23Z, CF 19:52:49Z, CR 20:22:25Z, CU 20:42:32Z, DD 21:07:15Z, DG 21:24:16Z, DR 21:43:01Z, EH
22:08:47Z, FC 22:29:55Z) — byte-identical at all ten. Session state confirmed via ctx_resume; no external worktree
exists (worktree list holds only the primary dir), so the session-move reminder is a no-op.

## 1. Requested identity — all three claims VERIFIED (10th time)

| Claim | Live at 22:47:46Z | Verdict |
|---|---|---|
| **5,516 B** | `stat -c %s` = **5,516** | **VERIFIED** |
| **73 L** | guards aside, real triple count: `wc -l` = `awk END{NR}` = LF-byte count = **73**, fully terminated | **VERIFIED** |
| sha `7dbc44e7` | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` (verbatim; HEAD-blob line printed the same digest) | **VERIFIED** |
| Git | guards aside, `git show HEAD:<path>` piped to sha256 → blob sha == file sha; real check porcelain=[] → tracked, clean, **HEAD-identical** | proven |
| mtime | **2026-12-17 07:52:14Z** — s24 freeze minute, unchanged across ten passes | frozen |

Markers each exactly **1×**: `C3-VERDICT=PASS` (`:73`), `11 passed in 1.29s` (`:68`), `exit code: 0` (`:61`).

## 2. Review state — strict tally 11 AP / 13 CR; two approvals land on C3

Since FC, two P5-C3 reviews landed, **both approvals**: **22:32:31 APPROVED `manifest-entries-u`** and **22:44:54
APPROVED `distinct-variants-v`** (newest C3 verdict — the V-wave that CR'd C8 approves C3's variant set). Strict
net **9/13 → 11 APPROVED / 13 CHANGES_REQUESTED**, 0 BLOCKED. Tail: evidence-copies-u CR 22:28:04 ·
manifest-entries-u AP 22:32:31 · **distinct-variants-v AP 22:44:54**. Census 22:46:56→cutoff: quiet. `INDEX:13`
blessed rewrite still unapplied; CI-log half blocked on criterion 13.

## 3. Verdict

**All three requested facts verify exactly for the tenth consecutive pass — 5,516 B, 73 fully-terminated lines,
`7dbc44e7…b046ce75` — tracked, porcelain-clean, byte-identical to HEAD, mtime-frozen: 10-for-10 with zero drift
across ~3.5 hours.** C3's review pressure eases markedly (two straight approvals); open items stay documentary
(INDEX:13 rewrite, answering evidence-copies-u) plus the CI-evidence gap outside local control.
